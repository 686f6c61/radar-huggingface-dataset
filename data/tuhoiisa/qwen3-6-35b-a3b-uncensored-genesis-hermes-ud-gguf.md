# tuhoiisa/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-UD-GGUF

## Resumen
`tuhoiisa/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-UD-GGUF` es un repositorio de cuantizaciones GGUF de precisión mixta (perfiles Unsloth Dynamic con calibración imatrix) del modelo `LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-GGUF`, a su vez derivado de la base `Qwen/Qwen3.6-35B-A3B` mediante un proceso de "uncensoring" (base HauhauCS), un ajuste fino Hermes de DJLougen y una estabilización espectral denominada Genesis. Lo publica el usuario `tuhoiisa`, que se limita a generar y distribuir los ficheros cuantizados; no es el autor del modelo original.

El modelo es de arquitectura MoE con 35,5 mil millones de parámetros totales y 3 mil millones activos (según la nomenclatura A3B), lo que permite inferencia con coste computacional de un modelo de ~3B manteniendo la capacidad de un modelo de 35B. Incluye perfil multimodal de imagen-texto mediante un proyector de visión opcional en F16 (0,84 GiB) y soporte declarado de function calling.

Su relevancia inmediata es práctica: ofrece siete perfiles de cuantización con tamaños desde 13,13 GiB (UD-IQ3_XXS) hasta 30,48 GiB (UD-Q6_K_XL), de modo que el modelo puede ejecutarse en GPU de consumo de 16 GB o 24 GB con `llama.cpp`, LM Studio u Ollama. La ficha, no obstante, debe tratarse con cautela: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no aporta benchmarks ni documentación de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del linaje Qwen3.6-35B-A3B; cuantizacion GGUF de precision mixta |
| Parametros totales | 35.505.251.456 (~35,5 B) |
| Parametros activos | 3 B (designacion A3B; cifra no detallada en la model card) |
| Longitud de contexto | No disponible en la model card (el ejemplo de arranque usa `--ctx-size 32768`) |
| Tipos de cuantizacion | UD-IQ3_XXS (13,13 GiB), UD-IQ4_XS (17,34 GiB), UD-IQ4_NL (17,63 GiB), UD-Q4_K_XL (21,65 GiB), UD-Q5_K_XL (25,59 GiB), UD-Q6_K_XL (30,48 GiB); proyector de vision F16 (0,84 GiB) |
| Idiomas soportados | Ingles, ruso, chino y multilingue (etiquetas del Hub; sin evaluacion publicada) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` GGUF F16 para vision |
| Tamano del repositorio | 136,0 GB en total (todos los perfiles) |
| Pipeline declarado | image-text-to-text (multimodal, vision) |
| Funciones declaradas | function-calling / conversational |

## Arquitectura y entrenamiento
La arquitectura subyacente es un transformer con mezcla de expertos (MoE) del linaje Qwen3.6-35B-A3B, con 35.505.251.456 parámetros totales y 3B activos por token según la nomenclatura A3B. El repositorio no documenta el número de expertos, las dimensiones de atención ni el mecanismo de enrutamiento, por lo que esos datos figuran como no disponibles.

El pipeline de construcción es en tres etapas según los créditos de la model card: base sin censura de HauhauCS (`HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive`), transferencia de pesos sin pérdida desde el ajuste fino Hermes de DJLougen (`DJLougen/hermes-qwen3.5-35b-a3b-GGUF`) y estabilización espectral "Genesis" en el repositorio de LuffyTheFox; sobre esa reconstrucción se aplica la cuantización imatrix con perfiles Unsloth Dynamic, que asignan distinto número de bits según la sensibilidad de cada capa. No se informa de número de tokens de entrenamiento, composición de datos, ni uso de RLHF o DPO.

## Capacidades
- Generación de texto conversacional multilingüe (inglés, ruso, chino y, en general, multilingüe).
- Razonamiento y código: capacidad heredada de la serie Qwen, sin mediciones publicadas en esta model card.
- Vision multimodal: pipeline `image-text-to-text` con proyector `mmproj` F16 opcional; requiere pasar `--mmproj` en `llama.cpp`.
- Tool calling / function calling: etiqueta y compatibilidad declaradas (`--jinja` en el ejemplo de llama-server).
- Uso en agentes y razonamiento multi-paso: declarado por la naturaleza conversacional y de function calling, sin demostraciones ni evals en el repositorio.
- Estilo "uncensored": el autor indica que se ha reducido la censura del modelo base, pensado para prompts que el modelo original rechaza o matiza.
- System prompts incluidos: `System_Prompt_Base_EN.txt` y `System_Prompt_Base_RU.txt`.
- Compatibilidad con endpoints y runtimes GGUF: llama.cpp, LM Studio, Ollama.

## Casos de uso
- Ejecución local en hardware de consumo: con UD-IQ3_XXS (13,13 GiB) o UD-IQ4_XS (17,34 GiB) el modelo cabe en GPUs de 16 GB, permitiendo asistencia de chat y code completion sin depender de la nube.
- Análisis de imágenes en local: cargando el `mmproj` F16 junto con un cuantizado 4-bit se pueden hacer descripciones, extracción de texto de capturas e interpretación de gráficos sin enviar imágenes a terceros.
- Agente con herramientas en flujos internos: el soporte de function calling y `--jinja` permite conectar el modelo a APIs corporativas mediante llama-server, resuelto en 3B activos por token para mantener baja latencia.
- Generación y revisión de código en pipelines de desarrollo: integración vía `llama-server` con un contexto de 32 768 tokens para revisar diffs de varios ficheros o completar boilerplate de forma local.
- Asistencia multilingüe inglés-ruso-chino en soporte técnico: con system prompts específicos por idioma (los incluidos en el repo) para equipos que operan en esos mercados.
- Investigación en seguridad y red teaming: al tratarse de una variante sin censura, sirve para estudiar la eficacia de los filtros de modelos alineados y para generar conjuntos adversarios controlados en entornos aislados.
- Prototipado de IA en entornos sin conectividad o con estrictos requisitos de privacidad: despliegue íntegro en un solo equipo con cuantización Q4/Q5 y sin llamadas externas.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El repositorio cuantizado no incluye evaluaciones (MMLU, HumanEval, GSM8K u otras) ni comparativas cuantitativas con el modelo original o con otras variantes.

## Requisitos de hardware
- VRAM estimada (solo pesos del modelo, sin KV cache): 13,13 GiB para UD-IQ3_XXS; 17,34 GiB para UD-IQ4_XS; 17,63 GiB para UD-IQ4_NL; 21,65 GiB para UD-Q4_K_XL; 25,59 GiB para UD-Q5_K_XL; 30,48 GiB para UD-Q6_K_XL. Añadir 0,84 GiB si se activa el proyector de visión F16.
- GPU recomendadas por perfil: UD-IQ3_XXS cabe en GPUs de 16 GB (por ejemplo, RTX 4060 Ti 16 GB, RTX 4080); UD-IQ4_XS y UD-IQ4_NL encajan en 24 GB (RTX 3090, RTX 4090); UD-Q4_K_XL es ajustado en 24 GB y requiere desalojo parcial a RAM; UD-Q5_K_XL y UD-Q6_K_XL son aptos para A6000 (48 GB), A100 40/80 GB, H100.
- Cálculo de memoria adicional: la longitud de contexto declarada en el ejemplo es de 32 768 tokens; el KV cache para un MoE de 35B con ese contexto consume varios GiB adicionales no contabilizados arriba.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`), LM Studio, Ollama y otros runtimes GGUF.
- Latencia y throughput: no disponibles; el autor no publica mediciones. Con 3B activos por token, la inferencia en 4090 se sitúa habitualmente en el rango de decenas de tokens por segundo para cuantizaciones 4-bit, pero esta cifra no está verificada en la documentación del repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Este repositorio (UD GGUF) | 35,5 B totales / 3 B activos | No disponible (ejemplo con 32 768) | GGUF con perfiles 3-6 bits | Apache 2.0 | Variante sin censura + Hermes + Genesis; 0 descargas |
| Qwen/Qwen3.6-35B-A3B (base) | 35,5 B / 3 B activos (A3B) | No disponible en esta información | Safetensors | Apache 2.0 (según upstream) | Referencia oficial de arquitectura; con censura y sin ajuste Hermes |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | Base Qwen3.6-35B-A3B | No disponible | No disponible | No disponible | Base sin censura del pipeline |
| LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-GGUF | 35,5 B / 3 B activos | No disponible | GGUF | Apache 2.0 | Modelo base directo de esta cuantización |

## Limitaciones y advertencias
- Sesgos y calidad no verificados: no hay evaluaciones publicadas; el ajuste a partir de datos Hermes y una base "uncensored" puede degradar capacidades matemáticas o de seguridad.
- Riesgo de alucinación: sin benchmarks de razonamiento, la fiabilidad factual no está acreditada y el ajuste conversacional puede favorecer respuestas plausibles pero incorrectas.
- Contenido sensible: la etiqueta "uncensored" implica que el modelo puede generar contenido restrictivo en modelos alineados; no es adecuado para producción orientada a público sin filtros y moderación propios.
- Idiomas: solo se declaran inglés, ruso, chino y multilingüe; no hay evaluación de castellano.
- Licencia: Apache 2.0 en el repositorio, pero los créditos enlazan tres repositorios intermedios (HauhauCS, DJLougen, LuffyTheFox) cuya licencia no se detalla en la model card; conviene verificarlas antes de uso comercial.
- Reputación del repositorio: 0 descargas y 0 likes en el momento de la consulta; el autor no es el autor original del modelo y el repositorio es de 136 GB.
- Requisitos de contexto y memoria: el KV cache a 32 768 tokens no está incluido en los tamaños de fichero y puede provocar desbordamiento de VRAM en GPUs de 24 GB con cuantizaciones Q4 o superiores.
- Estabilidad del cuantizado: los perfiles UD-IQ3_XXS pueden degradar la calidad de forma medible; los UD-Q4_K_XL o superiores son la opción recomendada para uso serio.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/tuhoiisa/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-UD-GGUF
- Modelo base directo: https://huggingface.co/LuffyTheFox/Qwen3.6-35B-A3B-Uncensored-Genesis-Hermes-GGUF
- Base sin censura HauhauCS: https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Ajuste fino Hermes: https://huggingface.co/DJLougen/hermes-qwen3.5-35b-a3b-GGUF
- Arquitectura base Qwen3.6-35B-A3B: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Perfiles de cuantización Unsloth Dynamic: https://huggingface.co/unsloth
- Enlace de apoyo del autor: https://buymeacoffee.com/tuhoiisa
