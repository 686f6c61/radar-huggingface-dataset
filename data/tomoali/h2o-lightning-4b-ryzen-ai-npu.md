# Tomoali/h2o-lightning-4b-ryzen-ai-npu

## Resumen

Tomoali/h2o-lightning-4b-ryzen-ai-npu es una conversión no oficial de h2oai/h2o-lightning-4b, el modelo de decisión de 4B de H2O.ai orientado a preguntas sí/no, elección, puntuación y detección de cajas (box) sobre texto e imágenes. El autor, Tomoali, ha exportado el modelo en formato ONNX Runtime GenAI con cuantización int4 asimétrica para ejecutarlo en la NPU XDNA 2 de los procesadores AMD Ryzen AI mediante Ryzen AI Software 1.9.0.

El paquete se distribuye en dos carpetas: `language-npu/` (4,81 GB, modelo de lenguaje int4 k_quant con bloques de 128) y `vision-npu/` (0,61 GB, encoder de visión para 1.024, 4.096 y 8.192 parches), con un total de 5,42 GB en 42 archivos. La inferencia se sirve mediante un runtime propio en GitHub que sustituye a vLLM, con soporte para prefill agrupado de hasta seis preguntas simultáneas sobre la misma captura de pantalla.

Es relevante porque demuestra la ejecución local de un modelo multimodal de 4B en hardware de consumo con NPU dedicada: en un Ryzen AI 7 PRO 350 se miden unos 5 segundos para 12 preguntas sobre una captura de 1280×800, con un uso de memoria privada del motor de 2,92 GB al arranque.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (modelo de lenguaje + encoder de visión), exportado a ONNX Runtime GenAI |
| Parámetros totales | 4B (según el modelo base h2oai/h2o-lightning-4b) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | hasta 4.096 tokens por lectura en el modelo de lenguaje; encoder de visión para 1.024, 4.096 y 8.192 parches |
| Tipos de cuantización | int4 asimétrico k_quant con bloques de 128 (modelo de lenguaje); BF16 para la tabla de embeddings en CPU; vision encoder en NPU |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (onnxruntime-genai), con archivos dd_metastate de ruta relativa para Ryzen AI |

## Arquitectura y entrenamiento

El modelo base h2oai/h2o-lightning-4b es un modelo de decisión de 4B parámetros de H2O.ai diseñado para responder preguntas estructuradas (sí/no, elección entre opciones, puntuación y localización de cajas delimitadoras) sobre texto e imágenes. En esta conversión, el modelo de lenguaje se ha cuantizado a int4 asimétrico k_quant en bloques de 128, incluyendo el prompt head, y se ha exportado con el builder de ONNX Runtime GenAI 0.14.1 de PyPI. Las constantes de normalización y decaimiento se restauran a float32 antes de la exportación.

El encoder de visión deriva de amd/Qwen3.5_4B_rai_1.9.0_npu, cuyos 297 pesos de visión son bit-idénticos a los de h2o-lightning-4b. Las imágenes se rellenan con sus propios grupos de parches; la interpolación posicional y los cos/sin rotatorios se ejecutan en CPU con frecuencias en float32 de referencia. La fusión de tokens de Ryzen AI 1.9.0 ejecuta las lecturas de prompt y de tokens de caja en la NPU, compartiendo buffers entre pasado y presente en memoria NPU; la CPU mantiene la tabla de embeddings original en BF16 y convierte solo las filas permitidas por la gramática de cajas a float32 para el scoring. Esta versión lee en un solo sentido (one-way); para lecturas bidireccionales existe la etiqueta `rai-1.8.0` con Ryzen AI Software 1.8.0.

No se dispone de datos sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF o DPO en la información proporcionada.

## Capacidades

- Respuesta a preguntas de decisión: sí/no, elección entre opciones, puntuación y localización de cajas delimitadoras sobre texto e imágenes.
- Procesamiento multimodal imagen-texto: entrada de imágenes con encoder de visión para 1.024, 4.096 y 8.192 parches.
- Preguntas agrupadas: hasta seis preguntas cortas que comparten el mismo prefijo de captura de pantalla, cada una con su propio estado de atención (modo 5 de prefill).
- Reutilización del prefijo de imagen entre preguntas de cajas, con caché de prefijo configurable (`BOX_PREFIX_CACHE`).
- Ejecución en NPU AMD Ryzen AI (XDNA 2) con Ryzen AI Software 1.9.0 y shim oficial de AMD.
- Servidor HTTP local mediante runtime propio que sustituye a vLLM.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking en la información disponible.

## Casos de uso

- Automatización de QA visual sobre capturas de pantalla: el modelo puede responder hasta 12 preguntas sobre una captura de 1280×800 en unos 5 segundos en un Ryzen AI 7 PRO 350, lo que permite flujos de verificación de interfaz en local sin GPU dedicada.
- Detección y localización de elementos UI: las preguntas de tipo box permiten obtener coordenadas de elementos visibles en pantalla (50 de 54 objetivos localizados con IoU ≥ 0,5 en la benchmark del autor), útil para pruebas automatizadas de aplicaciones.
- Clasificación binaria de contenido en local: preguntas sí/no sobre texto o imágenes ejecutadas en la NPU del portátil, adecuadas para filtrado de contenido o verificación de cumplimiento sin enviar datos a la nube.
- Selección entre opciones en pipelines de decisión: preguntas de elección sobre alternativas predefinidas, por ejemplo para enrutar solicitudes o etiquetar casos en un flujo de trabajo.
- Puntuación de candidatos: asignación de scores a respuestas o elementos para ranking en procesos de evaluación automática.
- Asistentes de escritorio con privacidad: al ejecutarse íntegramente en NPU local con Ryzen AI Software, es apto para aplicaciones donde los datos no pueden salir del dispositivo.
- Procesamiento por lotes de preguntas sobre la misma imagen: el modo de prefill agrupado (hasta seis preguntas por prefijo) reduce la latencia en escenarios de inspección sistemática de capturas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí publica mediciones de latencia del runtime en un Ryzen AI 7 PRO 350:

| Métrica | Modo 4 (tres a la vez) | Modo 5 (seis a la vez) | Ahorro |
|---|---:|---:|---:|
| 12 preguntas por captura 1280×800 (orden 4→5) | 5,387 s | 4,992 s | 7,3% |
| 12 preguntas por captura 1280×800 (orden 5→4) | 5,361 s | 4,957 s | 7,5% |

| Métrica (runtime anterior vs actualizado) | Anterior (86690d7) | Actualizado (734fb03) |
|---|---:|---:|
| Tiempo mediano por petición | 20,90 s | 16,86 s |
| Bytes privados del motor al arranque | 4,20–4,21 GB | 2,92 GB |
| Pico de bytes privados combinados en peticiones de cajas | 13,20 GB | 12,13 GB |

En la benchmark de cajas, ambas versiones localizaron los mismos 50 de 54 objetivos visibles con IoU ≥ 0,5 y las probabilidades de presencia coincidieron en las 76 preguntas. Las 264 respuestas y probabilidades del modo 5 coincidieron con el modo 4.

## Requisitos de hardware

- NPU AMD Ryzen AI (XDNA 2) obligatoria para el modelo de lenguaje y el encoder de visión; el shim oficial de Ryzen AI Software 1.9.0 se descarga por separado.
- Memoria: 2,92 GB de bytes privados del motor al arranque y hasta 12,13 GB de pico combinado durante peticiones de cajas (medido en Ryzen AI 7 PRO 350).
- Espacio en disco: 5,42 GB para los archivos del modelo (42 archivos) más 5 GB libres adicionales para compilar las proyecciones fusionadas y la DLL de compuertas CPU.
- CPU: la DLL nativa de compuertas CPU requiere Visual Studio C++ x64 Build Tools, Windows SDK y soporte AVX-512F/BW.
- GPU: no aplica; el despliegue es específico para NPU Ryzen AI, no para CUDA.
- Despliegue: runtime propio en GitHub (`serve.ps1`) sobre ONNX Runtime GenAI y Ryzen AI Software 1.9.0; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia medida: mediana de 16,86 s por petición con tres o cuatro preguntas de cajas; unos 5 s para 12 preguntas por captura en modo 5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Tomoali/h2o-lightning-4b-ryzen-ai-npu | 4B | 4.096 tokens por lectura | Modelo de decisión multimodal en NPU Ryzen AI | Apache 2.0 | Hugging Face, conversión no oficial |
| h2oai/h2o-lightning-4b | 4B | no disponible | Modelo de decisión multimodal original | no disponible en la información | Hugging Face (modelo base) |
| amd/Qwen3.5_4B_rai_1.9.0_npu | 4B | no disponible | Modelo multimodal para NPU Ryzen AI 1.9.0 | no disponible en la información | Hugging Face (fuente del encoder de visión) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Conversión no oficial: el autor indica explícitamente que el paquete es no oficial y remite a un archivo `NOTICE`.
- Modelo de decisión, no de generación libre: está orientado a preguntas sí/no, elección, puntuación y cajas; el autor recomienda el modo por defecto (`0`) para texto, generación de cajas o conversiones personalizadas.
- Lectura en un solo sentido en esta versión; las lecturas bidireccionales requieren la etiqueta `rai-1.8.0` con Ryzen AI Software 1.8.0.
- Dependencia fuerte de hardware y software: requiere NPU Ryzen AI (XDNA 2), Ryzen AI Software 1.9.0, Windows, Visual Studio C++ Build Tools y AVX-512F/BW para la DLL de compuertas CPU.
- Las coordenadas y puntuaciones de confianza de las cajas pueden variar, especialmente para objetivos ausentes.
- La aceleración con caché de prefijo de cajas es inconsistente cuando hay una sola caja por imagen.
- Idiomas soportados no disponibles en la información; no se puede garantizar cobertura multilingüe.
- Riesgo de alucinación y sesgos: no se documentan en la información disponible, pero al ser un modelo de decisión conviene validar las probabilidades devueltas en producción.
- Licencia Apache 2.0 permite uso comercial, pero el runtime y el shim de AMD tienen sus propias condiciones que deben revisarse.

## Enlaces

- Hugging Face: https://huggingface.co/Tomoali/h2o-lightning-4b-ryzen-ai-npu
- Modelo base: https://huggingface.co/h2oai/h2o-lightning-4b
- Encoder de visión de referencia: https://huggingface.co/amd/Qwen3.5_4B_rai_1.9.0_npu
- Repositorio del runtime: https://github.com/tomhda/h2o-lightning-4b-ryzen-ai-npu
- Documentación técnica: https://github.com/tomhda/h2o-lightning-4b-ryzen-ai-npu/blob/main/docs/how-it-works.md
- Documentación técnica en japonés: https://github.com/tomhda/h2o-lightning-4b-ryzen-ai-npu/blob/main/docs/ja/how-it-works.md
- Tiempos por petición: https://github.com/tomhda/h2o-lightning-4b-ryzen-ai-npu/blob/721c63dcaf27c0093ca9fa0a1e5a89425aabf1a2/docs/six-questions.csv
