# prithivMLmods/StreamDuo-8B-GGUF

## Resumen

StreamDuo-8B-GGUF es la distribucion cuantizada en formato GGUF de StreamDuo-8B, un modelo de respuesta a preguntas sobre video en streaming (streaming video question answering) desarrollado por VCLab, el laboratorio de vision por computador de la Universidad Politecnica de Hong Kong (PolyU). El modelo parte de Qwen/Qwen3-VL-8B-Instruct (~8.190 millones de parametros en pesos, ~9B contando el codificador de vision) y se ajusta mediante destilacion on-policy complementaria sobre el conjunto de datos StreamDuo-56K.

La innovacion principal es su mecanismo de memoria dual: durante la inferencia combina hasta 16 fotogramas historicos muestreados uniformemente (resumidos en leyendas de memoria) con hasta 4 fotogramas recientes a 1 fps, de modo que el modelo armoniza la recuperacion a largo plazo con la percepcion visual inmediata. En los benchmarks de video en streaming reportados por el autor alcanza un 74,51% global en OVO-Bench y un 83,31% en las 2.498 preguntas de comprension visual en tiempo real de StreamingBench.

Esta version GGUF, publicada por prithivMLmods, permite ejecutar el modelo con llama.cpp en hardware de consumo sin necesidad de adaptadores externos ni de cargar el checkpoint BF16 completo de 10 shards. El repositorio incluye cuantizaciones desde Q4_K_S hasta Q8_0, ademas de los ficheros de proyeccion multimodal (mmproj) necesarios para las capacidades de vision.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal Qwen3-VL (Qwen3VLForConditionalGeneration), vision-language |
| Parametros totales | 8.190.735.360 (~8,19B en pesos; ~9B incluyendo codificador de vision) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_S, Q4_K_M, Q5_K_S, Q5_K_M, Q6_K, Q8_0; mmproj en BF16 y Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base se distribuye en Safetensors BF16 en 10 shards |

## Arquitectura y entrenamiento

StreamDuo-8B se construye sobre Qwen3-VL-8B-Instruct, un transformer multimodal que procesa texto e imagenes. El ajuste se realiza con destilacion on-policy complementaria (Complementary On-Policy Self-Distillation) sobre el dataset StreamDuo-56K: se destila la divergencia KL inversa de vocabulario completo desde dos profesores congelados Qwen3-VL-8B-Instruct, un profesor de historial que lee leyendas de clips anteriores y un profesor en tiempo real que observa los fotogramas recientes. Ambas senales se fusionan en un unico estudiante mediante actualizaciones LoRA de rango 16 combinadas sobre las proyecciones de atencion y MLP del lenguaje.

El resultado es un unico modelo que integra memoria de leyendas (hasta 16 fotogramas previos muestreados uniformemente) y percepcion reciente (hasta 4 fotogramas a 1 fps) en la misma pasada de inferencia. El checkpoint se distribuye como 10 shards BF16 de Safetensors con scripts de demostracion en `inference/demo.py`, y se carga directamente en Transformers mediante `Qwen3VLForConditionalGeneration` sin adaptadores externos. La version GGUF anade los ficheros mmproj (BF16 de 1,16 GB o Q8_0 de 752 MB) que proyectan las caracteristicas visuales al espacio del modelo de lenguaje.

## Capacidades

- Respuesta a preguntas sobre video en streaming (streaming video question answering), con memoria de fotogramas historicos y percepcion de fotogramas recientes.
- Comprension de imagenes y texto (pipeline image-text-to-text).
- Razonamiento visual en tiempo real sobre secuencias de video.
- Generacion de texto conversacional (etiqueta conversational en el Hub).
- Integracion con llama.cpp (llama-cli, llama-cpp) y text-generation-inference via formato GGUF.
- Capacidades de vision mediante ficheros mmproj separados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Multilingue: limitado al ingles segun los metadatos del modelo.

## Casos de uso

- Vigilancia y analisis de video en directo: el modelo puede responder preguntas sobre eventos ocurridos minutos antes en un flujo de camara, combinando las leyendas de hasta 16 fotogramas historicos con los 4 fotogramas recientes a 1 fps.
- Asistentes para revision de grabaciones deportivas: permite consultar acciones pasadas concretas ("quien marco el ultimo gol") sin reprocesar el video completo, gracias a la memoria de leyendas del historial.
- Moderacion de contenido en streaming: al evaluar fotogramas recientes a 1 fps puede detectar contenido inapropiado en emisiones en directo con baja latencia, ejecutandose en local con llama.cpp.
- Soporte a operadores de videollamadas o teleasistencia: el modelo puede resumir lo mostrado en los ultimos minutos de una sesion y responder preguntas del usuario sobre lo ocurrido.
- Analisis de trafico o aforo en camaras IP: con cuantizacion Q4_K_M (5,03 GB) se despliega en GPUs de consumo para consultas en lenguaje natural sobre el flujo de una camara.
- Prototipado de agentes de vision en investigación: al cargarse directamente en Transformers con `Qwen3VLForConditionalGeneration`, sirve como base para experimentos de memoria visual a largo plazo sin adaptadores adicionales.
- Indexacion y busqueda semantica sobre archivos de video: las leyendas de memoria generadas por el modelo pueden almacenarse como indice textual para recuperar segmentos relevantes.

## Benchmarks y rendimiento

| Benchmark | StreamDuo-8B | StreamDuo-4B |
|---|---|---|
| OVO-Bench (global) | 74,51% | 72,65% |
| StreamingBench (2.498 preguntas de comprension visual en tiempo real) | 83,31% | 82,67% |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (solo pesos del modelo de lenguaje): ~4,8 GB con Q4_K_S, ~5,03 GB con Q4_K_M, ~5,72 GB con Q5_K_S, ~5,85 GB con Q5_K_M, ~6,73 GB con Q6_K y ~8,71 GB con Q8_0. A esto hay que sumar el fichero mmproj (752 MB en Q8_0 o 1,16 GB en BF16) y la memoria de la cache KV y de los fotogramas de entrada.
- VRAM total recomendada: entre 8 y 12 GB para Q4_K_M con mmproj Q8_0; entre 12 y 16 GB para Q6_K o Q8_0.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4080, RTX 4090 para cuantizaciones Q4-Q8; A100 o H100 si se necesita mayor throughput o el checkpoint BF16 completo.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando Q4_K_S o Q4_K_M con mmproj Q8_0; con 12 GB o mas se pueden usar Q5_K_M y Q6_K con holgura.
- Opciones de despliegue: llama.cpp (llama-cli, llama-cpp), text-generation-inference (etiqueta endpoints_compatible), Transformers con el checkpoint BF16 original. No se menciona soporte explicito de vLLM u Ollama en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| StreamDuo-8B (GGUF) | ~8,19B (+ vision) | No disponible | OVO-Bench 74,51%; StreamingBench 83,31% | Apache 2.0 | GGUF y Safetensors BF16 |
| StreamDuo-4B | ~4B (estimado) | No disponible | OVO-Bench 72,65%; StreamingBench 82,67% | No disponible en la informacion | No disponible en la informacion |
| Qwen/Qwen3-VL-8B-Instruct | ~8B (modelo base) | No disponible | No disponible en la informacion | No disponible en la informacion | Safetensors (modelo base del que deriva StreamDuo) |

No se dispone de datos de contexto, licencia ni benchmarks de los modelos comparables en la informacion proporcionada, salvo los valores indicados.

## Limitaciones y advertencias

- El modelo esta entrenado y evaluado principalmente en ingles; el soporte de otros idiomas no esta garantizado por los metadatos.
- La longitud de contexto no se especifica en la informacion disponible, lo que dificulta planificar despliegues con historiales de video muy largos.
- La memoria de historial se limita a hasta 16 fotogramas historicos resumidos en leyendas y 4 fotogramas recientes a 1 fps; eventos entre fotogramas muestreados pueden perderse.
- Los benchmarks reportados (OVO-Bench y StreamingBench) provienen del autor del modelo; no se han publicado evaluaciones independientes en la informacion disponible.
- Riesgo de alucinacion en preguntas sobre eventos no capturados en los fotogramas muestreados o en leyendas de memoria imprecisas.
- La cuantizacion GGUF puede degradar la calidad respecto al checkpoint BF16, especialmente en tareas de vision; se recomienda Q5_K_M o superior para produccion.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3-VL-8B-Instruct.
- El repositorio GGUF no incluye scripts de despliegue especificos para servidores de produccion (solo referencias a llama.cpp y text-generation-inference).
- No se dispone de informacion sobre sesgos conocidos del modelo en la documentacion proporcionada.

## Enlaces

- Repositorio GGUF: https://huggingface.co/prithivMLmods/StreamDuo-8B-GGUF
- Modelo base (BF16): https://huggingface.co/VCLab-PolyU/StreamDuo-8B
- Modelo Qwen3-VL-8B-Instruct (base del ajuste): https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Perfil del cuantizador: https://huggingface.co/prithivMLmods
