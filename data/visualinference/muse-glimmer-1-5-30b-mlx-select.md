# VisualInference/Muse-Glimmer-1.5-30B-MLX-Select

## Resumen

Muse-Glimmer-1.5-30B-MLX-Select es una conversión cuantizada a MLX del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, realizada por VisualInference. El checkpoint original en BF16 se ha convertido a pesos afines MLX de precisión mixta 4/6/8 bits, con el objetivo de ejecutar el modelo en Apple Silicon mediante la librería `mlx-lm` (texto) y `mlx-vlm` (visión). El resultado es un modelo de pipeline image-text-to-text orientado a conversación multimodal.

La relevancia de esta ficha radica en que se trata de un release candidate: todos los shards de pesos están presentes, pero la validación en Apple Silicon y las pruebas de agentes multi-turno siguen en curso, y el informe completo de benchmarks no está publicado. El autor reporta mediciones parciales de fidelidad frente al checkpoint BF16 original (divergencia KL media de 0,0269 nats y 94,5 % de acuerdo top-1 en 820 posiciones), que no deben interpretarse como garantía de fiabilidad en agentes.

El tamaño del repositorio es de 23,5 GB. Los pesos de lenguaje ocupan 19,58 GB y el checkpoint completo, incluyendo el vision tower en BF16 y el proyector, ocupa 23,42 GB antes de las cabeceras de fichero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text; el checkpoint incluye vision tower y proyector) |
| Parametros totales | no disponible (el identificador indica 30B, pero el recuento de parametros no esta verificado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | precision mixta 4/6/8 bits (pesos afines MLX); tambien existe una cuantizacion uniforme 4-bit group 64 como referencia de comparacion |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), libreria mlx |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base (tipo de transformer, mecanismo de atencion, número de capas o dimensión de los estados ocultos). La información disponible indica que es un modelo multimodal de tipo image-text-to-text que incorpora un vision tower en BF16 y un proyector, y que el pipeline declarado es conversacional.

El proceso de conversión realizado por VisualInference consiste en transformar el checkpoint BF16 de Meta a pesos afines MLX de precisión mixta 4/6/8 bits, calibrados mediante 416 perturbaciones de proyección sobre un prompt de calibración separado. La fidelidad medida frente a Transformers BF16 en una pantalla inicial de MLX CUDA sobre 820 posiciones de next-token fue de una divergencia KL media de 0,0269 nats y un 94,5 % de acuerdo top-1; la cuantización uniforme 4-bit group 64 obtuvo 0,1145 nats y 86,7 %. El autor advierte explícitamente que estas sondas cortas no establecen fiabilidad en agentes. No se incluyen la destilación INT4 ni el speculative drafter que Meta distribuye por separado.

## Capacidades

- Generación de texto conversacional multimodal (entrada de imagen y texto).
- Procesamiento de imágenes mediante vision tower y proyector incluidos en el checkpoint.
- Soporte de function calling mediante llamadas a función ATEM y canales de destinatario separados en la plantilla upstream.
- Tokens de parada definidos: 200008 y 200001.
- Capacidades de agente multi-turno: en evaluación según el autor, sin resultados publicados.
- Razonamiento, código, matemáticas y capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Asistente conversacional con imágenes en Apple Silicon: el modelo puede recibir una imagen y texto y mantener una conversación multi-turno mediante `mlx-vlm`, aprovechando que el checkpoint incluye el vision tower y el proyector en el mismo repositorio.
- Automatización de atención al cliente con capturas o fotos: integrado en una aplicación macOS o iOS, el modelo puede describir y responder preguntas sobre imágenes enviadas por el usuario en un flujo conversacional.
- Extracción de información de documentos escaneados: el pipeline image-text-to-text permite pasar una imagen de documento y solicitar campos concretos en formato estructurado, siempre que se valide la fiabilidad en producción.
- Prototipado de agentes con tool calling: la plantilla upstream soporta llamadas a función ATEM y canales de destinatario separados, lo que permite conectar el modelo a herramientas externas en un bucle de razonamiento multi-paso.
- Evaluación comparativa de cuantizaciones: el repositorio sirve como referencia para medir el impacto de la precisión mixta 4/6/8 bits frente a 4-bit uniforme en tareas de visión y lenguaje sobre hardware Apple.
- Despliegue local en estaciones de trabajo Mac: al estar en formato MLX y con 19,58 GB de pesos de lenguaje, es adecuado para inferencia local en equipos Apple Silicon con memoria unificada suficiente, sin depender de servicios en la nube.
- Investigación en conversión de checkpoints: los datos de divergencia KL y acuerdo top-1 publicados permiten reproducir y extender el análisis de fidelidad de cuantizaciones MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor solo reporta métricas de fidelidad de la cuantización frente al checkpoint BF16:

| Metrica | MLX Select (4/6/8-bit) | MLX 4-bit uniforme group 64 |
|---|---|---|
| Divergencia KL media (nats) | 0,0269 | 0,1145 |
| Acuerdo top-1 (%) | 94,5 | 86,7 |
| Posiciones evaluadas | 820 | 820 |

El autor indica que la validación en Apple Silicon y las pruebas de agentes multi-turno están en curso y que el informe completo de benchmarks se publicará más adelante.

## Requisitos de hardware

- VRAM/memoria unificada estimada: los pesos de lenguaje ocupan 19,58 GB y el checkpoint completo 23,42 GB antes de cabeceras; hay que añadir memoria para el sistema operativo, caché y buffers temporales.
- Hardware objetivo: Apple Silicon con memoria unificada suficiente para alojar el checkpoint completo más el margen del sistema (orientativamente equipos con 32 GB o más de memoria unificada).
- GPU recomendadas: no disponible para CUDA; el autor menciona una pantalla inicial de MLX CUDA, pero el formato está orientado a MLX en Apple Silicon.
- Cabe en GPU consumer: no disponible; no se especifican requisitos para GPUs NVIDIA.
- Opciones de despliegue: `mlx-lm` 0.32.2 para texto y `mlx-vlm` para visión. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría con datos verificables de parámetros, contexto o rendimiento.

## Limitaciones y advertencias

- Release candidate: todos los shards están presentes, pero la validación en Apple Silicon y las pruebas de agentes multi-turno siguen en curso; no hay informe completo de benchmarks.
- Las métricas de fidelidad (0,0269 nats de KL, 94,5 % top-1) provienen de 820 posiciones de next-token y no establecen fiabilidad en agentes ni en tareas largas.
- La cuantización introduce degradación respecto al BF16 original; la precisión mixta 4/6/8 bits reduce la divergencia frente a 4-bit uniforme, pero no la elimina.
- No se incluyen la destilación INT4 ni el speculative drafter de Meta, por lo que el rendimiento y las capacidades pueden diferir del checkpoint upstream.
- Sesgos conocidos: no disponible.
- Riesgo de alucinación: no disponible; debe evaluarse antes de uso en producción.
- Limitaciones de contexto e idioma: no disponible.
- Licencia Apache 2.0, pero el autor remite a la política de uso upstream (`USAGE_POLICY.md`), que puede imponer restricciones adicionales para uso comercial.
- El recuento de parámetros no está verificado; no deben inferirse tamaño de pesos ni requisitos de VRAM a partir del identificador 30B.
- Los pesos están en formato MLX, por lo que no son directamente utilizables en stacks CUDA sin reconversión.

## Enlaces

- Hugging Face: https://huggingface.co/VisualInference/Muse-Glimmer-1.5-30B-MLX-Select
- Checkpoint base BF16: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Licencia: LICENSE (referenciada en el repositorio)
- Política de uso upstream: USAGE_POLICY.md (referenciada en el repositorio)
