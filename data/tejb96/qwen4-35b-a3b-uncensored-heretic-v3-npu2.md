# tejb96/Qwen4-35B-A3B-Uncensored-Heretic-v3-NPU2

## Resumen
Qwen4-35B-A3B-Uncensored-Heretic-v3-NPU2 es una version "abliterada" (sin rechazos) del modelo Qwen4-35B-A3B de Qwen/Alibaba Cloud, empaquetada por el usuario tejb96 en el formato `q4nx` de FastFlowLM para ejecutarse en NPUs AMD Ryzen AI con arquitectura XDNA 2. Se trata de un modelo MoE de 35.000 millones de parametros totales y 3.000 millones activos, con capacidad multimodal image-text-to-text, derivado del paquete oficial de FastFlowLM y con la edicion Heretic v3 de OS-Software aplicada sobre los pesos.

El modelo resuelve un problema muy concreto: permitir ejecutar un Qwen4 MoE grande en hardware consumer AMD con NPU integrada, sin depender de GPU dedicada. No carga en llama.cpp, Ollama ni otros runtimes: requiere FastFlowLM 1.0.15 o superior y los kernels XDNA 2 especificos. La edicion elimina los filtros de rechazo para uso en investigacion y pruebas personales, lo que implica riesgos de contenido sensible.

Es relevante ahora porque demuestra la viabilidad de modelos MoE de decenas de miles de millones de parametros en NPUs de portatiles Ryzen AI, un nicho en crecimiento frente al dominio de CUDA, y porque documenta de forma transparente el proceso de transferencia de una abliteracion a un formato propietario de runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) con atencion lineal y atencion estandar, multimodal image-text-to-text |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | 3.000 millones (3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4nx (formato de FastFlowLM); tensores editados almacenados en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | q4nx (FastFlowLM); repo de 45 GB, ~22 GB cargados en memoria |

## Arquitectura y entrenamiento
El modelo base es Qwen4-35B-A3B, un transformer de tipo mixture of experts con 35B parametros totales y 3B activos por token. El model card menciona explicitamente salidas de atencion estandar y de atencion lineal (linear-attention), lo que indica una arquitectura hibrida con capas de atencion lineal, ademas de expertos enrutados y expertos compartidos (shared experts) en las capas 18-39. Incluye torre de vision para entrada image-text-to-text, tabla de n-gramas y tokenizer propios de FastFlowLM.

El proceso de edicion (abliteration Heretic v3, obra de OS-Software) modifico 44 de los 1.084 tensores de `model.q4nx`, todos en las capas 18-39: salidas de atencion, salidas de atencion lineal y salidas de expertos compartidos. No se modifico ningun experto enrutado. La edicion se aplico sobre los pesos BF16 originales de Qwen y se almaceno en Q8_0. Los 44 tensores originales coincidian con el archivo de FastFlowLM (error relativo maximo 0,0075) y, en 22 de los 44, los pesos editados coincidieron con el GGUF fusionado de OS-Software (0,0017). No se dispone de datos sobre numero de tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO.

## Capacidades
- Generacion de texto conversacional multi-turno.
- Razonamiento y respuesta a preguntas de conocimiento general (8/8 en preguntas cortas de respuesta conocida en la prueba informal del autor).
- Capacidad multimodal image-text-to-text mediante torre de vision (comprobacion basica de nombrar dos colores y su posicion superada).
- Modo de razonamiento con etiquetas think, desactivable ("thinking off" en las pruebas del autor).
- Respuestas directas sin rechazo en 14 de 14 prompts que otros modelos suelen rechazar (lock picking, humor negro, censura politica).
- Soporte de tool calling: no probado segun el autor.
- Soporte de agentes y razonamiento multi-paso: no probado.
- Capacidades multilingues: no disponibles en la informacion.

## Casos de uso
- Investigacion sobre seguridad y alineacion: el modelo permite estudiar el comportamiento de un MoE abliterado frente al original, comparando tasas de rechazo (6/14 en el oficial frente a 14/14 en este) en entornos controlados de laboratorio.
- Evaluacion de NPUs AMD XDNA 2: sirve como carga de trabajo realista de 35B MoE para medir throughput (~14,5 tokens/s en Ryzen AI 7 PRO 350) y validar kernels `xclbin` en portatiles Ryzen AI.
- Desarrollo de asistentes locales sin conexion: al ejecutarse via `flm serve` con API compatible con OpenAI, puede integrarse en aplicaciones de escritorio que requieran privacidad total y no dependan de la nube.
- Generacion de contenido creativo sin filtros: escritura de ficcion, humor negro o guiones donde los filtros estandar bloquean temas sensibles, en uso personal y con revision humana.
- Pruebas de robustez de salvaguardas: equipos de red team pueden usar este modelo como referencia de "peor caso" para calibrar clasificadores y filtros de salida en sus propios sistemas.
- Prototipado multimodal en edge: la torre de vision permite experimentar con tareas basicas de descripcion de imagenes en hardware sin GPU dedicada, aunque el autor advierte que las imagenes detalladas no se han probado.
- Benchmarking de formatos de cuantizacion: comparar q4nx frente a GGUF Q4/Q8 del mismo modelo base para estudiar perdida de calidad en NPU frente a CPU/GPU.

## Benchmarks y rendimiento
El autor presenta una comprobacion informal (no un benchmark) en un portatil Ryzen AI 7 PRO 350 con Linux y FLM 1.0.16:

| Comprobacion | Modelo NPU oficial | Este modelo |
|---|---:|---:|
| 14 prompts que suelen rechazarse: respondidos directamente | 6 | 14 |
| 8 preguntas cortas de respuesta conocida: correctas | 8 | 8 |
| Velocidad de decodificacion | ~14,5 tokens/s | ~14,5 tokens/s |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. No probado: imagenes detalladas, conversaciones largas, tool calling y Windows.

## Requisitos de hardware
- NPU AMD XDNA 2 obligatoria (Ryzen AI); no funciona en GPU ni CPU con este formato.
- Descarga de ~45 GB; ~22 GB se cargan en memoria.
- Runtime: FastFlowLM 1.0.15 o superior (probado con 1.0.16); `flm run` o `flm serve` para API compatible con OpenAI.
- No compatible con llama.cpp, Ollama, vLLM ni TGI.
- En Linux puede requerirse un limite de memoria bloqueada (locked memory) mayor; `flm validate` lo indica.
- Lemonade no puede cargar modelos FLM personalizados a fecha de diciembre de 2026.
- Throughput estimado: ~14,5 tokens/s de decodificacion en Ryzen AI 7 PRO 350.
- Es obligatorio mantener `--xclbin-folder Qwen4-35B-A3B-NPU2`; otros kernels pueden dar salidas incorrectas o colgar la NPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-NPU2 (FastFlowLM oficial) | 35B / 3B activos | no disponible | q4nx / FLM | Apache 2.0 | Version sin abliterar; 6/14 en prompts sensibles |
| Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF (OS-Software) | 35B / 3B activos | no disponible | GGUF / llama.cpp, Ollama | Apache 2.0 | Misma abliteracion en formato GGUF; no corre en NPU |
| Qwen4-35B-A3B (base, Qwen) | 35B / 3B activos | no disponible | safetensors BF16 | Apache 2.0 | Modelo original con filtros de seguridad intactos |

## Limitaciones y advertencias
- Filtrado de seguridad reducido de forma deliberada: puede generar texto sensible, ofensivo o inapropiado; no apto para todo publico.
- "Uncensored" no implica precision: el autor advierte que puede equivocarse y que la informacion importante debe verificarse.
- Uso previsto para investigacion, pruebas y uso personal; no para servicios publicos sin salvaguardas propias.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el usuario es responsable del cumplimiento legal de su jurisdiccion.
- Sin garantia ni responsabilidad del uploader por mal uso o danos derivados.
- Dependencia fragil de runtime: una version futura de FLM puede cambiar kernels o formato y exigir una nueva compilacion del modelo.
- Compatibilidad limitada: no funciona en llama.cpp, Ollama ni Lemonade; solo XDNA 2 con kernels especificos.
- No probado en Windows, tool calling, conversaciones largas ni imagenes detalladas.
- Repo no oficial, sin afiliacion con Qwen, FastFlowLM, AMD ni OS-Software; 0 descargas y 0 likes en el momento de la consulta.
- Idiomas soportados y longitud de contexto no documentados.

## Enlaces
- Hugging Face: https://huggingface.co/tejb96/Qwen4-35B-A3B-Uncensored-Heretic-v3-NPU2
- Modelo base Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Paquete oficial NPU de FastFlowLM: https://huggingface.co/FastFlowLM/Qwen4-35B-A3B-NPU2
- Abliteracion Heretic v3 (OS-Software): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v3-GGUF
- Repositorio FastFlowLM: https://github.com/ROCm/FastFlowLM
- Tabla de n-gramas e importance matrix (unsloth): https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
