# ObscuroStudio/Burg-1-4B-GGUF

## Resumen

Burg-1-4B-GGUF es la colección de cuantizaciones en formato GGUF del modelo ObscuroStudio/Burg-1-4B, un modelo de generación de texto de 4.326.350.848 parámetros derivado de Qwen/Qwen3.5-4B y publicado por Obscuro Studio el 23 de diciembre de 2026. El modelo está orientado a uso agéntico y a tool calling, con soporte nativo de llamadas a herramientas en XML y un modo de razonamiento opcional.

La relevancia de este repositorio radica en que no se limita a exportar pesos: incluye Modelfiles con ajustes anti-bucle, una configuración por defecto sin modo thinking activado y unos parámetros de muestreo recomendados (temperature 0.7, top_p 0.8, top_k 20, presence_penalty 1.5) que buscan evitar bucles infinitos de razonamiento en despliegues locales con Ollama y llama.cpp.

El modelo declara soporte para inglés e hindi, con etiqueta específica para hinglish, y se distribuye bajo licencia Apache 2.0. El repositorio ocupa 7.1 GB e incluye tres ficheros de cuantización: un proyector multimodal BF16, un Q4_K_M y un Q6_K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el model card no detalla la arquitectura interna; el tag qwen3.5 y la atribución a Qwen/Qwen3.5-4B sugieren una arquitectura tipo transformer de la familia Qwen 3.5) |
| Parametros totales | 4.326.350.848 (4B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens por defecto; 32.768 tokens en el Modelfile de modo thinking |
| Tipos de cuantizacion | BF16 (proyector multimodal mmproj), Q4_K_M (4 bits), Q6_K (6 bits) |
| Idiomas soportados | en, hi (con soporte declarado para hinglish) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors no disponible en este repositorio; los pesos de 16 bits están en ObscuroStudio/Burg-1-4B) |

## Arquitectura y entrenamiento

El model card no proporciona detalles sobre la arquitectura interna, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La única información estructural disponible es la atribución explícita a Qwen/Qwen3.5-4B como modelo origen y la existencia de un proyector multimodal BF16 (Burg-1-4B.BF16-mmproj.gguf), lo que indica que el modelo base incorpora capacidades de visión que se conservan en la versión GGUF mediante el fichero mmproj.

La innovación técnica destacable de este repositorio no está en los pesos, sino en el empaquetado: los GGUF se exportan desde los pesos de 16 bits parcheados con el modo no-thinking fijado por defecto en los metadatos, lo que evita los bucles de etiquetas think. Además, se incluyen Modelfiles específicos: uno universal anti-bucle, uno con RENDERER y PARSER nativos de qwen3.5 para Ollama 0.32.12+ y uno de razonamiento profundo opcional con contexto de 32.768 tokens.

## Capacidades

- Generación de texto conversacional en inglés e hindi, con soporte declarado para hinglish.
- Tool calling nativo mediante etiquetas XML `<tool_call>`, compatible con Ollama y con `llama.cpp --jinja`.
- Uso agéntico y razonamiento multi-paso, según los tags agentic y tool-calling del repositorio.
- Modo de razonamiento opcional (thinking) activable mediante el Modelfile.thinking, con contexto ampliado a 32.768 tokens.
- Capacidades multimodales a través del proyector BF16 (Burg-1-4B.BF16-mmproj.gguf), utilizable con `llama.cpp --mmproj`.
- Modo no-thinking por defecto, pensado para reducir latencia y evitar bucles de razonamiento.
- Compatibilidad con endpoints compatibles (tag endpoints_compatible).

## Casos de uso

- Agentes locales con tool calling: el modelo emite llamadas a herramientas en XML nativo, por lo que puede integrarse en flujos agénticos sobre Ollama o llama.cpp sin capas de parseo adicionales, ejecutando funciones locales en máquinas de 8 GB de VRAM o menos con Q4_K_M.
- Asistentes de atención al cliente en inglés e hindi: el soporte declarado de hinglish y de ambos idiomas permite atender conversaciones multi-turno en mercados del sur de Asia, con un contexto de 16.384 tokens suficiente para historiales extensos.
- Automatización de tareas de oficina en CPU: la cuantización Q4_K_M (2,62 GB) permite ejecutar el modelo en equipos sin GPU dedicada mediante llama.cpp, gestionando resúmenes, extracción de datos y clasificación de texto.
- Razonamiento profundo puntual: el Modelfile.thinking con 32.768 tokens de contexto sirve para análisis de documentos largos o problemas que requieren cadena de pensamiento, activando el modo thinking solo cuando aporta valor.
- Procesamiento de documentos con imágenes: el proyector mmproj BF16 permite pasar capturas o páginas escaneadas a llama.cpp junto con el modelo de texto para tareas de extracción y descripción.
- Integración en pipelines de desarrollo: el repositorio incluye run_llama_cpp.txt con los flags óptimos de muestreo, lo que facilita incorporar el modelo a scripts de CI o a herramientas internas de generación de código y documentación con parámetros reproducibles.
- Prototipado de agentes en entornos con recursos limitados: al ser un modelo de 4B con licencia Apache 2.0, es adecuado para validar arquitecturas agénticas antes de escalar a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model card no incluye métricas de MMLU, HumanEval, GSM8K ni de evaluaciones de tool calling.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,6 GB con Q4_K_M y 3,3 GB con Q6_K, más el espacio de contexto (el model card recomienda 8 GB o más de VRAM para Q6_K).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM para Q6_K; Q4_K_M funciona en GPUs de 4 GB o en CPU.
- Cabe en GPU de consumo: sí, en tarjetas de 8 GB como RTX 3060, RTX 4060 o RTX 4070 con Q6_K, y en GPUs de 4 GB con Q4_K_M.
- Opciones de despliegue: Ollama (`ollama run hf.co/ObscuroStudio/Burg-1-4B-GGUF:Q6_K` o importación local con Modelfile), llama.cpp (`llama-cli` con `--jinja`, `--mmproj` para visión y los flags de muestreo incluidos en run_llama_cpp.txt).
- Latencia y throughput estimados: no disponible; el model card no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Burg-1-4B-GGUF | 4,33B | 16.384 (32.768 en modo thinking) | Apache 2.0 | GGUF en Hugging Face, Ollama, llama.cpp | Derivado de Qwen3.5-4B; tool calling XML; en e hi |
| Qwen/Qwen3.5-4B | no disponible en la informacion | no disponible en la informacion | no disponible en la informacion | Pesos originales en Hugging Face | Modelo origen declarado por el autor |
| ObscuroStudio/Burg-1-4B | 4,33B | no disponible en la informacion | Apache 2.0 | Pesos de 16 bits en Hugging Face | Versión sin cuantizar del mismo modelo |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada, por lo que la comparación se limita a parámetros, licencia y formato de distribución.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en el model card; al estar entrenado principalmente en inglés e hindi, es previsible un rendimiento inferior en castellano y otros idiomas no declarados.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; como modelo de 4B, la precisión en tareas factuales y de tool calling puede degradarse con contextos largos o peticiones ambiguas.
- Limitaciones de contexto e idioma: el contexto por defecto es de 16.384 tokens; ampliarlo a 32.768 requiere el Modelfile.thinking y activa el modo razonamiento. El soporte multilingüe se limita a inglés, hindi y hinglish según los metadatos.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se debe conservar la atribución a Obscuro Studio y a Qwen/Qwen3.5-4B según el NOTICE incluido.
- Caveats para producción: el model card advierte de bucles infinitos de etiquetas think si no se usa el modo no-thinking por defecto o los parámetros de muestreo anti-bucle; el repositorio tiene 0 descargas y 0 likes, por lo que no hay evidencia comunitaria de estabilidad en producción. La fecha de creación (diciembre de 2026) y la ausencia de benchmarks publicados recomiendan validar el modelo con evaluaciones propias antes de desplegarlo.

## Enlaces

- Repositorio GGUF: https://huggingface.co/ObscuroStudio/Burg-1-4B-GGUF
- Pesos de 16 bits: https://huggingface.co/ObscuroStudio/Burg-1-4B
- Modelo origen citado: https://huggingface.co/Qwen/Qwen3.5-4B
- Licencia: https://huggingface.co/ObscuroStudio/Burg-1-4B-GGUF/blob/main/LICENSE
- NOTICE: https://huggingface.co/ObscuroStudio/Burg-1-4B-GGUF/blob/main/NOTICE
