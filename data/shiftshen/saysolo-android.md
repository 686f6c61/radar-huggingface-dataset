# shiftshen/saysolo-android

## Resumen
SaySolo-android es un repositorio de artefactos cuantizados destinados a la aplicación móvil SaySolo para Android, no un modelo entrenado de forma independiente. Su autor, shiftshen, publica aquí una carpeta por cada versión para que la app los descargue una sola vez y los ejecute en el dispositivo, en modo offline. El repositorio agrupa tres modelos de origen distintos bajo licencia Apache 2.0: un ASR basado en Qwen3-ASR-0.6B, un modelo de transcripción de CohereLabs y un modelo de traducción de Tencent, todos con alrededor de 1,79 mil millones de parámetros de pesos en metadatos del Hub y un tamaño total de 2,3 GB.

La relevancia de este repositorio no reside en una innovación arquitectónica propia, sino en el pipeline de cuantización y empaquetado para ejecución local en móvil: exports ONNX de sherpa-onnx con decodificadores cuantizados a 8 y 4 bits, embeddings a 4 bits, un export int8 de Cohere sin modificar y un GGUF Q4_K_M de Hy-MT3-1.8B. Para desarrolladores de aplicaciones de voz y traducción offline en Android, el repositorio muestra un patrón de distribución de artefactos por carpetas versionadas e inmutables.

Al estar orientado exclusivamente al consumo de la app, carece de model card técnica detallada, benchmarks, idiomas declarados o pipeline definido en el Hub. Quien busque información completa debe consultar los modelos originales enlazados por el autor.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (depende del modelo original: ASR y traduccion; los base son de tipo transformer de Qwen, Cohere y Tencent) |
| Parametros totales | 1.791.080.448 segun metadatos del Hub (suma/reflejo de los modelos incluidos) |
| Parametros activos | no aplica o no disponible (no se describe como MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX int8, ONNX decodificador 8-bit y 4-bit con embeddings 4-bit (Qwen3-ASR), ONNX int8 (Cohere), GGUF Q4_K_M (Hy-MT3-1.8B) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX y GGUF |

## Arquitectura y entrenamiento
El repositorio no entrena ningún modelo propio; redistribuye y cuantiza artefactos de terceros para ejecución en Android. Concretamente, la carpeta `v1/qwen3-asr-0.6b-q8` y `v1/qwen3-asr-0.6b-q4` parte del export ONNX realizado por sherpa-onnx de Qwen/Qwen3-ASR-0.6B, y le añade una cuantización block-wise del decodificador (pesos de 8 y 4 bits, embeddings de 4 bits); el resto de archivos permanece igual que en el export int8 de sherpa-onnx. La carpeta `v1/cohere-transcribe-2.0-nano-q8` es el export int8 ONNX sin cambios de CohereLabs/cohere-transcribe-2.0-nano, y `v1/hy-mt3-1.8b-q4km` es un GGUF con cuantización Q4_K_M de tencent/Hy-MT3-1.8B.

El autor indica explícitamente que los archivos publicados no cambian nunca: cada nueva versión se publica en una carpeta nueva. Este esquema de versionado por carpetas permite a la app gestionar actualizaciones sin descargar de nuevo carpetas ya instaladas y garantiza reproducibilidad de los artefactos. Los derechos de autor siguen siendo de Qwen (Alibaba Cloud), Cohere Labs y Tencent, y SaySolo no está afiliado ni respaldado por ellos. No se documentan detalles de entrenamiento, datasets, RLHF/DPO ni innovaciones propias más allá de la cuantización descrita.

## Capacidades
- Reconocimiento automático del habla (ASR) offline mediante los artefactos exportados de Qwen3-ASR-0.6B y Cohere transcribe.
- Traducción automática offline mediante el GGUF Q4_K_M de Hy-MT3-1.8B.
- Ejecución completamente local en el dispositivo Android, sin conexión a red tras la descarga inicial.
- Distribución de artefactos versionados (carpetas `v1/...` inmutables) pensada para consumo por la aplicación SaySolo.
- Soporte de formatos ONNX y GGUF compatibles con runtimes orientados a móvil (ONNX Runtime, llama.cpp en Android).
- No se documentan capacidades de tool calling, funciones de agente, modo de razonamiento explícito ni vision.

## Casos de uso
- Discriminación y transcripción de voz offline en apps Android: la app descarga los artefactos ONNX una vez y ejecuta la transcripción localmente sin servidor, lo que reduce costes de inferencia en la nube y funciona sin cobertura.
- Traducción en tiempo real sin conexión para viajes o zonas de baja conectividad: el GGUF Q4_K_M de Hy-MT3-1.8B puede ejecutarse con llama.cpp en el dispositivo tras la descarga inicial.
- Asistentes de notas o actas de reuniones con privacidad estricta: al no salir los audios del teléfono, se evita el tratamiento de datos sensibles en infraestructura de terceros.
- Aplicaciones de accesibilidad (subtitulado en directo para personas con discapacidad auditiva) donde la latencia local y la disponibilidad sin red son requisitos críticos.
- Replicabilidad de pipelines de cuantización: este repositorio sirve como ejemplo documentado de cómo cuantizar un decoder ONNX block-wise (8/4-bit con embeddings 4-bit) partiendo de un export int8 de sherpa-onnx.
- Distribución OTA de modelos a través de Hugging Face como CDN fiable: la app puede consultar las carpetas versionadas y descargar actualizaciones atómicas sin romper instalaciones previas.
- Escenarios embebidos de traducción de subtítulos o metadatos: ejecución puntual de Hy-MT3 en Q4_K_M cuando el coste de mantener un servicio de traducción en cloud no es viable.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia en móvil: no disponible en la información proporcionada; el tamaño total del repositorio es de 2,3 GB, lo que orienta a un dispositivo Android con al menos varios GB libres de almacenamiento para los artefactos descargados.
- Los tres modelos base están en el rango 0,6-1,8 B de parámetros, por lo que encajan en GPUs de consumo (RTX 3060 12 GB, RTX 4070, RTX 4090) si se ejecutan en escritorio; para móvil, cabe esperar ejecución en CPU/NPU vía quantización 4-bit/8-bit, aunque no hay datos concretos publicados.
- Opciones de despliegue: ONNX Runtime y sherpa-onnx para los artefactos ONNX; llama.cpp/llama.cpp Android para el GGUF Q4_K_M; Ollama no es un destino típico para Android aunque podría cargar el GGUF en escritorio; vLLM y TGI no aplican de forma directa a ONNX/GGUF móvil.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Tipo | Parametros | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| say solo-android (este repo) | Paquete cuantizado (ASR + traduccion) | 1,79 B (metadatos) | ONNX, GGUF | Apache 2.0 | Solo distribucion para app SaySolo; sin benchmarks |
| Qwen/Qwen3-ASR-0.6B (base) | ASR | 0,6 B aprox. segun denominacion | safetensors / ONNX export | Apache 2.0 (heredada) | Modelo original con documentacion y benchmarks propios |
| CohereLabs/cohere-transcribe-2.0-nano | ASR | nano (no disponible cifra exacta) | safetensors | Apache 2.0 | Export int8 incluido sin cambios |
| tencent/Hy-MT3-1.8B | Traduccion | 1,8 B | safetensors / GGUF | Apache 2.0 | Cuantizado en Q4_K_M en este repo |

No hay información pública en el repositorio sobre comparativas de rendimiento frente a los modelos originales o frente a otros paquetes ASR móviles. Para evaluar calidad real se deben consultar las model cards de Qwen, Cohere y Tencent.

## Limitaciones y advertencias
- El autor indica explícitamente que este repositorio existe solo para que la app SaySolo descargue los archivos y recomienda acudir a los modelos originales para cualquier otro uso.
- No hay benchmarks ni evaluación de calidad documentados: la cuantización block-wise del decodificador (8/4-bit) puede degradar la precisión del ASR respecto al modelo original, pero no se publican métricas que lo cuantifiquen.
- No se declaran idiomas soportados, por lo que el soporte multilingüe no es verificable a partir de este repo.
- No se especifica pipeline ni longitud de contexto, datos que dependen de cada modelo base.
- Riesgo de alucinación heredado de los modelos base: especialmente relevante en ASR cuando el audio es ruidoso o ininteligible, y en traducción en dominios muy técnicos.
- La licencia Apache 2.0 se mantiene, pero conviene revisar las condiciones específicas de cada modelo original (Qwen, Cohere, Tencent) si se redistribuyen derivados.
- Al estar orientado a Android, no garantiza compatibilidad con runtimes de servidor tipo vLLM/TGI.
- Repositorio recién publicado sin descargas ni likes al momento de la consulta: no hay evidencia de uso en producción.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/shiftshen/saysolo-android
- Modelo base 1: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Modelo base 2: https://huggingface.co/CohereLabs/cohere-transcribe-2.0-nano
- Modelo base 3: https://huggingface.co/tencent/Hy-MT3-1.8B
- sherpa-onnx: https://github.com/k2-fsa/sherpa-onnx
- Los resultados de búsqueda web solo incluyen un enlace a un comparativo de plataformas de streaming sin relación con el modelo, por lo que no se incluye.
