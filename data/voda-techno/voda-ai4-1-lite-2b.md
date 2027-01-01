# VoDa-Techno/VoDa-AI4.1-Lite-2b

## Resumen
VoDa-AI4.1-Lite-2b es un modelo conversacional de aproximadamente 1,88 mil millones de parámetros publicado por VoDa-Techno (ВоДа) bajo licencia Apache 2.0, con soporte exclusivo para el idioma ruso. Se distribuye principalmente en formato GGUF y mediante plantilla de Ollama, lo que facilita su ejecución local en equipos con recursos moderados. El nombre de la serie (4.1) sugiere una iteración consolidada dentro de la línea VoDa-AI, aunque el autor no documenta detalles de versiones anteriores.

El modelo resuelve el problema de disponer de un asistente conversacional en ruso que pueda ejecutarse sin infraestructura de servidor, ideal para despliegues locales o en entornos con restricciones de privacidad. Su tamaño compacto (2B) permite cuantizaciones agresivas y baja huella de memoria, mientras que la licencia Apache 2.0 elimina restricciones comerciales habituales en modelos abiertos.

Es relevante ahora como una opción ligera específicamente orientada al ruso, un idioma con menor cobertura en el ecosistema open source que el inglés. La model card proporciona una configuración lista para Ollama con parámetros recomendados (contexto de 8192 tokens, temperatura 0.5, top_p 0.9) y menciona la existencia de un proyector multimodal opcional (`mmproj.gguf`), aunque no se detalla su funcionalidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (pipeline no especificado; la plantilla de Ollama usa renderizador/parser `qwen3.5`, lo que sugiere una arquitectura tipo transformer compatible con Qwen) |
| Parametros totales | 1.881.825.088 (~1,88 B) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | 8192 tokens (configurado en el Modelfile con `num_ctx 8192`) |
| Tipos de cuantizacion | Q8_0 (GGUF); otros niveles de cuantizacion no disponibles |
| Idiomas soportados | ruso (`ru`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`VoDa-AI4.1-Lite-2b-Q8_0.gguf`), con proyector opcional `VoDa-AI4.1-Lite-2b-mmproj.gguf` |

## Arquitectura y entrenamiento
La información pública no especifica la arquitectura exacta ni el proceso de entrenamiento. El repositorio contiene pesos en formato GGUF y un Modelfile de Ollama que declara `RENDERER qwen3.5` y `PARSER qwen3.5`, lo que indica compatibilidad con el formato de plantilla y herramientas de parsing de la familia Qwen 3.5. Dado el tamaño de pesos (1,88 B parámetros) y la distribución exclusiva en GGUF, es probable que se trate de un transformer denso ajustado o destilado, aunque esto no se confirma en la model card.

No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO o SFT. Tampoco se describen innovaciones técnicas como decodificación especulativa o atención lineal. La existencia de un archivo `mmproj.gguf` sugiere soporte multimodal opcional (proyección de imágenes), pero el autor no detalla qué modalidades cubre ni cómo se activa.

## Capacidades
- Generación de texto conversacional en ruso, con instrucción de sistema orientada a respuestas "breves, precisas y al grano".
- Configuración de inferencia recomendada por el autor: `temperature 0.5`, `top_k 20`, `top_p 0.9`, `presence_penalty 1.5`, `num_ctx 8192`.
- Compatible con el ecosistema Ollama mediante etiqueta `beebosofficial/VoDa-AI4.1:Lite-2b` o importación manual del GGUF.
- Soporte potencial multimodal: la model card menciona un proyector `mmproj.gguf` opcional, aunque no se documenta qué entradas acepta.
- No se documenta soporte explícito de tool calling, function calling, agentes, razonamiento multi-paso, modo "thinking" ni otras capacidades avanzadas.
- Capacidades multilingües limitadas al ruso según los metadatos del Hub.

## Casos de uso
- Asistente conversacional local en ruso: el modelo puede integrarse en aplicaciones de escritorio o servidores pequeños mediante Ollama, gestionando conversaciones multi-turno con hasta 8192 tokens de contexto sin depender de APIs externas.
- Atención al cliente en ruso con requisitos de privacidad: al ejecutarse localmente y bajo licencia Apache 2.0, permite desplegar un chatbot en entornos con datos sensibles sin enviar información a terceros.
- Generación de borradores y resúmenes en ruso: útil para redactar correos, notas o resúmenes breves ajustando los parámetros recomendados por el autor para obtener respuestas concisas.
- Prototipado rápido de asistentes conversacionales: la disponibilidad en Ollama con un único comando (`ollama run`) permite validar ideas de producto en minutos con hardware de consumo.
- Educación y práctica del idioma: al estar orientado a respuestas directas en ruso, puede servir como herramienta de conversación para estudiantes que necesiten respuestas rápidas y controladas.
- Despliegue en entornos con recursos limitados: su tamaño de 2B parámetros y la cuantización Q8_0 permiten ejecutarlo en GPUs de gama media o incluso en CPU, siendo adecuado para aplicaciones embebidas o Raspberry Pi con suficiente RAM.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: con cuantización Q8_0 y ~1,88 B parámetros, el archivo GGUF ocupa aproximadamente 2 GB; se recomienda al menos 3-4 GB de VRAM o RAM libre para cargar el modelo y gestionar el contexto de 8192 tokens.
- GPU recomendadas: no hay recomendaciones oficiales; por tamaño, funciona en GPUs consumer como RTX 3060 (6 GB), RTX 4060 (8 GB), RTX 4090 o superiores. En GPUs de datacenter (A100, H100) funcionaría sin problemas pero sería sobredimensionada.
- Cabe en GPU consumer: sí, en cualquier GPU con 4 GB o más de VRAM; también puede ejecutarse en CPU con llama.cpp u Ollama.
- Opciones de despliegue: Ollama (vía `beebosofficial/VoDa-AI4.1:Lite-2b` o importación manual con Modelfile), llama.cpp (formato GGUF nativo) y otros motores compatibles con GGUF. No se mencionan vLLM ni TGI, que requerirían pesos en safetensors no disponibles en el repositorio.
- Latencia y throughput: no disponible. El tamaño compacto sugiere generación rápida en GPU consumer, pero no hay cifras oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Benchmarks |
|---|---|---|---|---|---|---|
| VoDa-AI4.1-Lite-2b | ~1,88 B | 8192 | ruso | Apache 2.0 | GGUF | no disponible |
| Qwen2.5-1.5B (referencia por tamaño y renderizador qwen3.5) | 1,5 B | 32k (configurable) | multilingüe | Apache 2.0 | safetensors, GGUF | publicados |
| Llama 3.2 1B | 1,23 B | 128k | multilingüe | Llama 3.2 Community | safetensors, GGUF | publicados |

La comparativa se limita a alternativas de tamaño similar ampliamente conocidas; el autor no proporciona referencias a modelos competidores ni benchmarks que permitan una comparación objetiva. VoDa-AI4.1-Lite-2b se diferencia por su enfoque exclusivo en ruso y su distribución lista para Ollama, mientras que las alternativas citadas ofrecen mayor contexto y cobertura multilingüe con benchmarks públicos.

## Limitaciones y advertencias
- Sesgos conocidos: no documentados; un modelo entrenado exclusivamente en ruso puede presentar sesgos culturales y lingüísticos específicos de ese dominio.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad o tasas de alucinación; como en todo modelo de 2B parámetros sin benchmarks, el riesgo es significativo en tareas factuales.
- Limitaciones de contexto e idioma: contexto máximo de 8192 tokens según la configuración recomendada y soporte exclusivo de ruso; no se garantiza un rendimiento aceptable en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución sin restricciones adicionales, siempre que se conserve el aviso de licencia.
- Caveats para producción: el repositorio tiene 0 descargas y 0 likes en el momento de redactar la ficha, lo que indica ausencia de validación comunitaria; no hay benchmarks públicos, pipeline declarado ni documentación sobre el proceso de entrenamiento. La existencia de un proyector multimodal no está documentada en cuanto a su funcionamiento. Se recomienda evaluar el modelo en las tareas objetivo antes de integrarlo en producción.

## Enlaces
- Hugging Face: https://huggingface.co/VoDa-Techno/VoDa-AI4.1-Lite-2b
- Ollama (etiqueta referenciada en la model card): `beebosofficial/VoDa-AI4.1:Lite-2b`
- Resultados de búsqueda web: no se han encontrado enlaces relevantes al modelo; los resultados obtenidos corresponden a entidades no relacionadas (Vodafone, VODA muebles de baño, VODA ventiladores, Wikipedia y un videoclip musical).
