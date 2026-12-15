# zelusmeetai/Nemotron-3.5-Bolt-E2B-Q4_0-GGUF

## Resumen

Nemotron-3.5-Bolt-E2B-Q4_0-GGUF es una cuantizacion pura en Q4_0 del modelo NVIDIA-Nemotron-3.5-Bolt-E2B-BF16, publicada por el usuario zelusmeetai en Hugging Face. El objetivo declarado es proporcionar pesos en formato GGUF cuyo bloque de pesos se mantenga integramente en Q4_0, ya que el backend Qualcomm Hexagon (NPU) de llama.cpp y el autotest de GPU del autor requieren ese tipo de bloque, y los GGUF publicados oficialmente mezclaban otros tipos de cuantizacion.

El modelo base es un modelo multimodal (incluye un proyector de vision `mmproj` en f16 y Q8_0) de aproximadamente 4.647.450.147 parametros de pesos completos, derivado a su vez de Gemma 4 (Apache-2.0). La cuantizacion ocupa 2.650.803.008 bytes para el modelo principal, lo que lo hace apto para despliegue en dispositivo (on-device) y en telefonos, con soporte de llama.cpp y de la NPU Hexagon.

Su relevancia actual reside en que facilita la ejecucion de un modelo de ~4,6B parametros con capacidad de vision en hardware de consumo y en NPU Qualcomm, con una licencia OpenMDW-1.1 y una cadena de derivacion documentada (Gemma 4 -> Nemotron-3.5-Bolt-E2B -> Q8_0 -> Q4_0 puro).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer multimodal con proyector de vision; detalles no especificados en la informacion proporcionada) |
| Parametros totales | 4.647.450.147 (metadatos del Hub, pesos completos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_0 (modelo principal, puro); proyector de vision en F16 y Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW-1.1 (etiqueta `other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (llama.cpp) |

Datos adicionales del repositorio: tamano total del repo 4.2 GB; descargas 777; likes 0; creado el 2026-12-11 y actualizado el 2026-12-12; pipeline no disponible; libreria `gguf`; tags `gguf`, `q4_0`, `llama.cpp`, `hexagon`, `on-device`, `endpoints_compatible`, `conversational`.

Ficheros incluidos:

| Fichero | Tamano (bytes) | SHA-256 |
|---|---|---|
| `Nemotron-3.5-Bolt-E2B-Q4_0.gguf` | 2.650.803.008 | `d134dc21426cc1090f1416b9e27a3392473799e5f6f5f7f4a1ecbbe3fe8054ef` |
| `mmproj-Nemotron-3.5-Bolt-E2B-f16.gguf` | 985.655.040 | `c3ec8e49a039957476d4dac00ff550d3d34a1454e0d90842dfd45f3984b2a87c` |
| `mmproj-Nemotron-3.5-Bolt-E2B-Q8_0.gguf` | 553.109.248 | `cefd9357a1446f2601363593672672e0c2dccb5920b12f05f3b8f86d4bcae7f1` |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimensiones, uso de MoE o SSM). Lo que si se documenta es que el modelo es multimodal: el repositorio incluye un proyector de vision (`mmproj`) que se distribuye en dos precisiones, F16 (985.655.040 bytes) y Q8_0 (553.109.248 bytes), lo que confirma capacidad de procesamiento de imagenes junto con texto.

El proceso de cuantizacion esta documentado con precision: el modelo se deriva de `NVIDIA-Nemotron-3.5-Bolt-E2B-BF16.Q8_0.gguf` del repositorio `mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-GGUF` (commit `97ac11af5611b2887ff5cb69b725bd2f241eb252`, SHA-256 `629d1185492b62d855d833cc7c6eaa30071b6d871e419abe4b27f86dbe95da5e`), y se genera con `llama-quantize` de la release b13042 de llama.cpp mediante el comando `llama-quantize --allow-requantize --pure NVIDIA-Nemotron-3.5-Bolt-E2B-BF16.Q8_0.gguf Nemotron-3.5-Bolt-E2B-Q4_0.gguf Q4_0`. El proyector F16 se copia sin cambios del repositorio fuente y el Q8_0 se obtiene con `llama-quantize --allow-requantize`. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni fases de RLHF/DPO del modelo base.

## Capacidades

- Generacion de texto conversacional (tag `conversational` en el Hub).
- Procesamiento multimodal de imagenes mediante el proyector de vision incluido (`mmproj` en F16 o Q8_0).
- Compatibilidad con endpoints de inferencia (`endpoints_compatible`).
- Ejecucion en dispositivo (on-device) y en NPU Qualcomm Hexagon a traves del backend de llama.cpp.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Modo de razonamiento extendido (etiquetas think): no disponible en la informacion proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente conversacional en movil: el modelo Q4_0 ocupa unos 2,65 GB, lo que permite ejecutarlo en telefonos con NPU Qualcomm Hexagon mediante llama.cpp, ofreciendo un asistente local sin conexion a la nube.
- Descripcion y analisis de imagenes en dispositivo: usando el proyector `mmproj-Q8_0.gguf` (553 MB) junto al modelo Q4_0, se pueden procesar fotos capturadas por la camara del telefono para tareas de accesibilidad, clasificacion o extraccion de texto.
- Autotest de GPU y validacion de backends: el autor indica que su autotest de GPU necesita bloques Q4_0 puros; este repositorio sirve como referencia para validar el correcto funcionamiento de kernels de cuantizacion Q4_0 en llama.cpp.
- Desarrollo de aplicaciones on-device con llama.cpp: al ser un GGUF `endpoints_compatible`, puede integrarse en servidores locales compatibles con la API de endpoints para prototipar aplicaciones de escritorio o movil.
- Evaluacion comparativa de cuantizaciones: al existir la variante Q8_0 en mradermacher y esta Q4_0 pura, permite medir la perdida de calidad y la ganancia de velocidad/memoria entre precisiones en un modelo de ~4,6B parametros.
- Despliegue en entornos con memoria limitada: con 2,65 GB de pesos, cabe en dispositivos con 4-8 GB de RAM/VRAM, habilitando inferencia local en portatiles modestos o Raspberry Pi con aceleracion adecuada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 2,65 GB para los pesos Q4_0, mas overhead de contexto y KV cache; el proyector de vision anade 553 MB (Q8_0) o 986 MB (F16).
- GPU recomendadas: no disponible en la informacion proporcionada; el autor menciona el backend Qualcomm Hexagon (NPU) de llama.cpp y un autotest de GPU, sin especificar modelos concretos.
- Cabe en GPU de consumo: si, por el tamano de los pesos (2,65 GB) es compatible con GPUs consumer con 4 GB o mas de VRAM, aunque la informacion no confirma modelos concretos.
- Opciones de despliegue: llama.cpp (release b13042 o posterior), backend Qualcomm Hexagon (NPU), y cualquier runtime compatible con GGUF; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Nemotron-3.5-Bolt-E2B-Q4_0-GGUF (este) | 4.647.450.147 (pesos completos) | no disponible | GGUF Q4_0 puro | OpenMDW-1.1 | Incluye proyector de vision; orientado a Hexagon/on-device |
| NVIDIA-Nemotron-3.5-Bolt-E2B-BF16 (base) | 4.647.450.147 | no disponible | BF16 | OpenMDW-1.1 | Modelo original de NVIDIA; mayor precision y tamano |
| mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-GGUF (Q8_0) | 4.647.450.147 | no disponible | GGUF Q8_0 mixto | OpenMDW-1.1 | Fuente de esta cuantizacion; bloques mixtos, no puro Q4_0 |
| Gemma 4 (origen declarado) | no disponible | no disponible | no disponible | Apache-2.0 | Modelo del que deriva la cadena; detalles no disponibles |

No se dispone de datos de benchmarks ni de contexto para una comparativa de rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion Q4_0 introduce perdida de precision respecto al BF16 original; no hay evaluaciones publicadas que cuantifiquen esa degradacion.
- El modelo base es una derivacion de Gemma 4, por lo que hereda las condiciones de la licencia Apache-2.0 de Gemma ademas de OpenMDW-1.1; deben revisarse `LICENSE`, `LICENSE-Apache-2.0-Gemma` y `NOTICE` antes de uso comercial.
- No se especifican los idiomas soportados, por lo que el rendimiento en castellano no esta garantizado ni documentado.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni comportamiento en produccion del modelo base.
- El repositorio tiene 0 likes y 777 descargas, con una comunidad muy reducida; no hay evidencia de validacion independiente de la cuantizacion.
- El proyector de vision en F16 ocupa casi 1 GB; en dispositivos con memoria ajustada conviene usar la variante Q8_0 (553 MB).
- No se indica la longitud de contexto soportada; planificar despliegues con contextos largos requiere verificacion empirica.
- El modelo esta pensado para on-device y NPU Hexagon; el rendimiento en otras plataformas (GPU de escritorio, CPU) no esta documentado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zelusmeetai/Nemotron-3.5-Bolt-E2B-Q4_0-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16
- Repositorio fuente de la cuantizacion Q8_0: https://huggingface.co/mradermacher/NVIDIA-Nemotron-3.5-Bolt-E2B-BF16-GGUF
- Licencia OpenMDW-1.1: fichero `LICENSE` en el repositorio
- Licencia Apache-2.0 de Gemma: fichero `LICENSE-Apache-2.0-Gemma` en el repositorio
- Avisos de origen: fichero `NOTICE` en el repositorio
