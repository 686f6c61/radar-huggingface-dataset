# WaveCut/Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all

## Resumen
Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all es una cuantizacion mixta del modelo multimodal Hy4.1-flash de Tencent, distribuida por WaveCut para el runtime NInfer-all. Empaqueta en un unico fichero el encoder de imagen, el proyector, un modelo borrador de decodificacion especulativa (DFly2.1) y los pesos del modelo de texto, con expertos enrutados a una media de 2,38 bits por peso y matrices STQ de 5 bits para el resto. Requiere ademas una tabla Engram cuantizada externa de 23,26 GiB, por lo que la descarga total es de 75,0 GB.
La relevancia de esta ficha es practica: demuestra que un MoE multimodal de gran tamano del ecosistema Hunyuan puede servirse con una GPU NVIDIA de 24 GB si se admite residencia de expertos en memoria host. Su publicacion (26 de diciembre de 2026) y su tamano de descarga (10.208 descargas registradas en la ID de Hugging Face) indican interes creciente en cuantizaciones agresivas con decodificacion especulativa. Los idiomas soportados no estan documentados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (Hunyuan/Hy4.1-flash) con encoder de imagen, proyector y borrador especulativo DFly2.1; componentes "Engram" |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | configurable en el servidor NInfer-all; 4096 tokens en el ejemplo de ejecucion documentado |
| Tipos de cuantizacion | OrbitQuant STQ mixta: expertos enrutados a 2,38 bits de media; resto de matrices del texto a 5 bits; pesos de vision a 4 bits STQ con entradas INT8 rotadas (calibrados con 26 imagenes); tabla Engram con filas de longitud variable |
| Idiomas soportados | no disponible |
| Licencia | other / tencent-hy-license (enlace LICENSE en el repositorio) |
| Formato de pesos | .ninfer (formato propio de NInfer-all); no compatible con safetensors ni GGUF |

## Arquitectura y entrenamiento
El modelo base tencent/Hy4.1-flash es un transformer con mezcla de expertos y capacidad multimodal de entrada (imagen y texto). Esta publicacion no incluye entrenamiento adicional: es una cuantizacion post-entrenamiento (base_model_relation: quantized) generada con OrbitQuant, que aplica STQ con precision mixta. Los expertos enrutados se almacenan a 2,38 bits por peso de media, las matrices densas de texto a 5 bits y el modulo de vision a 4 bits, con un error cuadratico relativo medido de 0,003075 sobre 11 imagenes de calibracion y prueba (frente a 0,023829 para 4 bits sin calibracion).

El fichero incorpora un componente DFly2.1 que actua como modelo borrador para decodificacion especulativa y verifica los tokens generados; segun la model card, esta verificacion puede alterar el redondeo y las palabras generadas, por lo que la salida determinista no esta garantizada. La tabla Engram de OrbitQuant, obligatoria, se mantiene en SSD y almacena filas de longitud variable, reduciendo el espacio frente a una representacion de longitud fija. El encoder y el proyector de vision provienen de la conversion BF16 a GGUF publicada por Xylolabs, y el componente de vision anade unos 289 MiB. No hay informacion sobre volumen de tokens de entrenamiento, composicion del dataset ni tecnicas de alineamiento (RLHF/DPO) del modelo base en la informacion suministrada.

## Capacidades
- Generacion de texto y razonamiento conversacional mediante la API de chat completions de NInfer-all.
- Entrada multimodal imagen-texto: acepta imagenes en la interfaz web local y en el campo `image_url` (data URL PNG) de la API.
- Descripcion de imagenes, lectura de numeros en imagenes y analisis de graficos (escenarios usados en la evaluacion del modulo de vision).
- Decodificacion especulativa con DFly2.1 para reducir la latencia de generacion, activable o desactivable mediante `--spec dfly2` / `--spec none`.
- Gestion de residencia de expertos: los expertos enrutados pueden residir en memoria host y el modulo de vision puede mantenerse residente en GPU (`--vision-residency resident`) o superpuesto (`overlay`).
- Soporte de inferencia CUDA; se proporcionan imagenes Docker con `cuda13.4` y `cuda12.9` (esta ultima para Pascal y Volta).
- Soporte de tool calling, agentes, funciones matematicas y modo "thinking": no documentados en la informacion disponible.

## Casos de uso
- Analisis de documentos escaneados en local: el modulo de vision, ajustado con 26 imagenes de calibracion que incluyen cuatro imagenes de numeros y cuatro graficos, permite extraer texto numerico y valores de ejes de facturas o informes escaneados sin enviar datos a la nube.
- Asistente de escritorio multimodal sin conexion: NInfer-all ofrece builds para Linux y Windows, de modo que un equipo con una unica GPU de 24 GB puede ejecutar el modelo completo y el encoder de imagen como servicio local en `127.0.0.1:8080`.
- Interpretacion de graficos para informes tecnicos: el modo de vision con residencia superpuesta (`--vision-residency overlay`) permite describir series temporales o diagramas de barras en un paso de preprocesado antes de alimentar al modelo de texto.
- Servicio de chat en produccion con presupuesto de memoria estricto: fijando `--max-context 4096 --max-concurrency 1` y `--expert-residency host`, el modelo cabe en 24 GiB de VRAM mas RAM del sistema, util para despliegues en una sola maquina.
- Prototipado de pipelines de VQA sobre imagenes propias: la API de chat completions acepta `image_url` con data URL PNG, lo que simplifica integrar el modelo en scripts de evaluacion sin intermediarios.
- Pruebas de decodificacion especulativa: al disponer de DFly2.1 dentro del mismo fichero, permite medir el efecto de la verificacion del borrador sobre calidad y latencia en cargas reales.
- Ahorro de espacio en entornos de almacenamiento limitado: la tabla Engram de filas de longitud variable y los 2,38 bits de media reducen la huella del MoE a 46,54 GiB mas 23,26 GiB de tabla, frente a los cientos de GiB de los pesos BF16 del modelo base.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

La unica metrica cuantitativa publicada es la calidad del modulo de vision tras la cuantizacion STQ, medida como error cuadratico medio por imagen dividido por la norma al cuadrado de las filas de referencia:

| Bits por peso STQ | Tamano de matriz (MB) | Error cuadratico relativo |
|---|---:|---:|
| 3 | 168,0 | 0,008927 |
| 3,5 | 195,9 | 0,004788 |
| 3,5 con proyector de 4 bits | 198,1 | 0,004622 |
| 4 sin calibracion | 223,8 | 0,023829 |
| 4 (ajustado) | 223,8 | 0,003075 |
| 4 con proyector de 5 bits | 228,2 | 0,002944 |
| 5 | 279,6 | 0,001604 |
| 6 | 335,4 | 0,001138 |

## Requisitos de hardware
- VRAM recomendada: 24 GiB en GPU NVIDIA con `--expert-residency host`, reservando ademas memoria host suficiente para los expertos enrutados.
- Componente de vision: unos 289 MiB adicionales; puede quedar residente en GPU o superpuesto con `--vision-residency overlay`.
- GPU compatibles: imagenes CUDA 13.4 para generacion actual y CUDA 12.9 para Pascal y Volta; la documentacion cita "una GPU NVIDIA de 24 GB" sin enumerar modelos, por lo que H100, A100 o RTX 4090 no estan confirmados explicitamente.
- Cabe en GPU de consumo: si, segun el autor, en cualquier NVIDIA de 24 GB (por ejemplo, familia RTX 4090) con residencia de expertos en memoria host; no se documenta ejecucion completamente en GPU ni en CPU.
- Opciones de despliegue: exclusivamente NInfer-all (builds Linux y Windows, o Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` / `cuda12.9`), version 2026-12-30.7 o posterior; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Parametros del servidor: `--ngram-table`, `--expert-residency host`, `--max-context 4096`, `--max-concurrency 1`, `--vision`, `--vision-residency overlay|resident`, `--vision-max-merged 1024`, `--spec dfly2|none`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Runtime |
|---|---|---|---|---|---|
| Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all (esta ficha) | no disponible | configurable (4096 en el ejemplo) | STQ mixta 2,38 bits (expertos) / 5 bits (texto) | tencent-hy-license | NInfer-all |
| tencent/Hy4.1-flash | no disponible | no disponible | pesos completos (base) | tencent-hy-license | no disponible |
| Xylolabs/Hy4.1-flash-GGUF (conversion citada) | no disponible | no disponible | GGUF BF16 (proyector de vision) | no disponible | no disponible |

La informacion disponible solo identifica el modelo base y la conversion GGUF citada como fuente del encoder de vision; no hay datos suficientes para comparar parametros, ventana de contexto o rendimiento con alternativas de la misma categoria.

## Limitaciones y advertencias
- Exclusividad de runtime: la model card indica que "solo funciona en NInfer-all"; no se garantiza compatibilidad con otros motores de inferencia.
- Version minima obligatoria: NInfer-all 2026-12-30.7 o posterior; versiones anteriores no cargaran el fichero.
- Dependencia de la tabla Engram: sin la tabla obligatoria (23,26 GiB) el modelo no opera; debe residir en SSD.
- No determinismo: la verificacion del borrador DFly2.1 puede modificar el redondeo y las palabras generadas, por lo que dos ejecuciones de la misma peticion pueden diferir.
- Riesgo de alucinacion inherente al modelo base: no se documentan estudios de fidelidad del modelo cuantizado; ademas, la cuantizacion a 2,38 bits en expertos y 5 bits en el resto puede introducir degradacion adicional no medida en texto.
- Cobertura de vision limitada del proceso de calibracion: OrbitQuant uso 26 imagenes de calibracion y la validacion del proyector se hizo sobre 11 imagenes, con solo 4 imagenes numericas y 4 graficos, lo que puede no generalizar a dominios visuales distintos.
- Prestaciones desconocidas: no hay datos publicados de latencia, throughput ni consumo de RAM host con `--expert-residency host`.
- Licencia: tencent-hy-license (marcada como "other"); deben revisarse las condiciones especificas del repositorio antes de cualquier uso comercial, ya que la informacion disponible no detalla los terminos.
- Idiomas y regimen de concurrencia: los idiomas soportados no estan documentados y el ejemplo oficial limita `--max-concurrency 1`, lo que restringe el despliegue a una peticion simultanea por defecto.
- Sostenibilidad del proyecto: el autor senala que financia el alquiler de GPU de su bolsillo y busca patrocinio, lo que supone un riesgo para el mantenimiento continuo del runtime.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Fichero de modelo con vision y DFly2.1: https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all/blob/main/Hy4.1-flash-OrbitQuant-STQ-2.4bit-ninferall-v4.ninfer
- Tabla Engram obligatoria: https://huggingface.co/WaveCut/Hy4.1-flash-OrbitQuant-STQ-2.4bit-NInfer-all/blob/main/Hy4.1-flash-Engram-OrbitQuant-ninferall-v4.ninfer
- Proyector de vision GGUF BF16 citado: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/blob/main/mmproj-Hy4.1-flash-BF16.gguf
- NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release de referencia 2026-12-30.7: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-30.7
- Guia de Hy4-Flash (colocacion de dispositivos): https://iamwavecut.github.io/ninfer-all/docs/hy4-flash.html#images
- Contacto del autor: https://selit.ski/#contact
