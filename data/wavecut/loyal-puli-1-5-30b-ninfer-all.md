# WaveCut/Loyal-Puli-1.5-30B-NInfer-all

## Resumen

Loyal-Puli-1.5-30B-NInfer-all es una conversion independiente del modelo Loyal Puli 1.5 30B de LoyalAI, preparada por WaveCut para el runtime NInfer-all. El repositorio distribuye un unico fichero `.ninfer` de 17,53 GiB que empaqueta el modelo en cuantizacion Q4_K_M junto con un drafter especulativo DFlash2 de Meta, asi como la configuracion y los recursos de chat procedentes de la liberacion NVFP4 de Meta. Segun la model card, el archivo acepta unicamente texto porque Loyal no incluyo la torre de vision.

El modelo base es de 30.000 millones de parametros, con una ventana de contexto declarada por Puli de 131.072 tokens (incluida la respuesta), aunque la configuracion heredada de Meta especifica 1.048.576 tokens, por lo que el autor recomienda limitar explicitamente el contexto. La relevancia de esta publicacion radica en que es un artefacto muy reciente (25 de diciembre de 2026) que no puede ejecutarse con los runners habituales como llama.cpp, Ollama, vLLM o TGI: exige el runtime NInfer-all en version 2026-12-23.1 o superior.

Se trata de una conversion de bajo nivel que preserva los bloques matriciales del GGUF Q4_K_M sin recuantizar, restaura el orden de filas de query y key y rellena las tablas de embedding y salida con 64 filas de ceros. La licencia del modelo base es Apache-2.0, pero los cambios de Loyal se publican bajo la No Anthropic License v1.0, que restringe el uso por parte de Anthropic y la integracion automatizada con sus productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo derivado de Loyal Puli 1.5 30B; el autor no detalla el tipo de transformer ni si es denso o MoE) |
| Parametros totales | 30.000 millones (30B), segun el nombre del modelo y del modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | 131.072 tokens segun la especificacion de Puli (incluida la respuesta); la configuracion heredada de Meta declara 1.048.576 tokens, pero debe respetarse el limite de Puli |
| Tipos de cuantizacion | Q4_K_M (cuantizacion GGUF heredada, sin recuantizar en el artefacto `.ninfer`); existe una publicacion NVFP4 de Meta como origen de configuracion |
| Idiomas soportados | no disponible |
| Licencia | No Anthropic License v1.0 para los cambios de Loyal; Apache-2.0 para el modelo base y el drafter de Meta |
| Formato de pesos | fichero unico NInfer v4 (`.ninfer`, 17,53 GiB) con drafter DFlash2 incluido; el modelo base esta en GGUF y la referencia de configuracion en NVFP4 |

## Arquitectura y entrenamiento

El artefacto no es un entrenamiento nuevo, sino una conversion tecnica: WaveCut partio del GGUF Q4_K_M publicado por LoyalAI, lo convirtio a NInfer v4 y anadio el drafter DFlash2 de Meta (procedente del repositorio Muse-Glimmer-1.5-30B-NVFP4-assistant), entrenado por Meta sobre los pesos de Muse Glimmer y sin entrenamiento alguno sobre Puli. La conversion conserva los bloques matriciales originales sin recuantizacion, restaura el orden de filas de query y key y rellena con 64 filas de ceros las tablas de embedding y de salida. El informe de conversion lista cada tensor y los 627 tensores de texto coinciden con los bytes de origen tras esos dos ajustes de disposicion.

La configuracion, el tokenizador, la plantilla de chat y la configuracion de generacion provienen de la liberacion de Loyal Puli 1.5 30B, mientras que los recursos de configuracion de inferencia se toman de la liberacion NVFP4 de Meta. El autor no documenta datos de entrenamiento (tokens, composicion del dataset), ni procesos de RLHF o DPO, ni innovaciones propias del modelo base. La decodificacion especulativa se implementa mediante el drafter DFlash2, que puede desactivarse con `--spec none`. El fichero registra en su procedencia el conversor NInfer v4, la receta GGUF, el archivo original y el drafter anadido.

## Capacidades

- Generacion de texto: el artefacto es de tipo text-generation y, segun la model card, acepta solo texto; no incluye torre de vision porque Loyal la omitio.
- Modo razonamiento: la plantilla de generacion incluye etiquetas think y la propia card muestra la opcion `--no-thinking` en el comando de ejemplo, lo que indica que el modelo admite un modo de razonamiento desactivable.
- Decodificacion especulativa: soportada mediante el drafter DFlash2 incluido en el mismo fichero, desactivable con `--spec none`.
- Contexto largo: hasta 131.072 tokens (respuesta incluida) segun la especificacion de Puli; debe pasarse `--max-context` de forma explicita porque la configuracion heredada de Meta es mayor.
- Capacidades multilingues: no disponibles (el repositorio no declara idiomas).
- Tool calling y function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Vision, audio u otras modalidades: no disponibles; solo texto.
- Ejecucion restringida: requiere exclusivamente NInfer-all 2026-12-23.1 o superior, con builds para Linux y Windows o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (`cuda12.9` para Pascal y Volta).

## Casos de uso

- Asistente de texto autocontenido en local: el modelo puede ejecutarse como CLI (`ninfer`) para preguntas y respuestas en una maquina con una sola GPU de 24 GB, como acredita la verificacion del autor con una RTX 4090, lo que resulta adecuado para entornos donde no se quiere depender de APIs externas.
- Procesamiento de documentos largos: con un limite de 131.072 tokens es viable resumir o extraer informacion de contratos, informes o codigo fuente extenso en una sola pasada, siempre que se pase `--max-context` de forma explicita para respetar el limite de Puli.
- Despliegue en servidor propio con `ninfer-serve`: al ser un runtime de inferencia propio, encaja en infraestructura controlada con GPUs NVIDIA (una o varias), aunque la capa de servicio debe anadir manualmente el credito de atribucion requerido por la licencia en cada respuesta o cabecera.
- Laboratorio de investigacion sobre decodificacion especulativa: la combinacion de un modelo de 30B con el drafter DFlash2 entrenado sobre otros pesos permite estudiar la eficacia de la especulacion cruzada de modelos y comparar con `--spec none`.
- Evaluacion comparativa de cuantizaciones: al conservarse los bloques Q4_K_M sin recuantizar y documentarse tensor a tensor en el informe de conversion, el fichero sirve como referencia reproducible para medir el impacto de la cuantizacion frente a NVFP4.
- Entornos educativos o de prototipado con hardware moderado: un solo fichero de 17,53 GiB y un unico comando de descarga y ejecucion reducen la friccion para experimentar con un modelo de 30B en una GPU de gama alta para consumidor.
- Procesamiento por lotes en Windows o Linux con imagen Docker: la disponibilidad de builds nativos y de la imagen CUDA 13.4 (o 12.9 en Pascal y Volta) permite integrar la inferencia en pipelines automatizados, siempre que el log de cada ejecucion incluya el credito exigido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta una verificacion funcional: una RTX 4090 (24 GB) con Linux, NInfer-all 2026-12-25.4, CUDA 13.4 y una peticion simultanea, sin datos de latencia ni de throughput. Tampoco hay porcentajes de aceptacion del drafter DFlash2.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero en disco ocupa 17,53 GiB, por lo que debe caber en 24 GB de VRAM con margen para la cache KV y el contexto; el autor no publica cifras exactas de consumo.
- GPU recomendadas: RTX 4090 (verificada por el autor); no se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- GPU de consumidor: si, cabe en una RTX 4090 de 24 GB segun la verificacion del autor; en GPUs de 16 GB o menos no puede confirmarse.
- Compatibilidad de arquitectura: la imagen Docker `cuda13.4` cubre CUDA moderno y `cuda12.9` esta destinada a Pascal y Volta.
- Opciones de despliegue: exclusivamente NInfer-all (CLI `ninfer`, servidor `ninfer-serve`, builds para Linux y Windows e imagen Docker). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al tratarse de un formato propietario `.ninfer`.
- Nota de memoria: NInfer-all anade el drafter DFlash2 dentro del mismo fichero; puede desactivarse con `--spec none` si se necesita reducir consumo o aislan resultados de especulacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Runtime | Notas |
|---|---|---|---|---|---|
| WaveCut/Loyal-Puli-1.5-30B-NInfer-all | 30B | 131.072 tokens (limite de Puli) | No Anthropic License v1.0 (cambios) + Apache-2.0 (base y drafter) | Solo NInfer-all | Conversion Q4_K_M con drafter DFlash2; solo texto |
| LoyalAI/Loyal-Puli-1.5-30B | 30B | 131.072 tokens | No Anthropic License v1.0 | Estandar (GGUF, safetensors) | Modelo original; sin datos de vision publicados en este artefacto |
| LoyalAI/Loyal-Puli-1.5-30B-GGUF | 30B | 131.072 tokens | No Anthropic License v1.0 | llama.cpp y compatibles GGUF | Origen de la conversion; sin drafter especulativo |
| meta-models/Muse-Glimmer-1.5-30B-NVFP4 | 30B | 1.048.576 tokens en configuracion heredada | Apache-2.0 | no disponible en la informacion | Origen de configuracion y del drafter DFlash2; no entrena sobre Puli |

No se dispone de benchmarks comparativos entre estos modelos en la informacion proporcionada, por lo que la comparacion en rendimiento queda como no disponible.

## Limitaciones y advertencias

- Dependencia total de un runtime concreto: el artefacto solo funciona en NInfer-all 2026-12-23.1 o superior; no es compatible con las herramientas habituales de la comunidad (llama.cpp, Ollama, vLLM, TGI).
- Solo texto: al haberse omitido la torre de vision, cualquier caso de uso multimodal no es posible con este fichero.
- Discrepancia de contexto: la configuracion heredada de Meta declara 1.048.576 tokens, pero Puli especifica 131.072; el autor advierte de que hay que pasar `--max-context` explicitamente y mantenerse dentro del limite de Puli.
- Drafter ajeno al modelo: DFlash2 fue entrenado por Meta sobre pesos de Muse Glimmer y no ha visto datos de Puli, por lo que su tasa de aceptacion puede diferir de la de un drafter afinado; puede desactivarse con `--spec none`.
- Licencia restrictiva: la No Anthropic License v1.0 obliga a leer las secciones 10 y 11 antes de cualquier uso, incluido el privado; la seccion 11 restringe el uso por Anthropic, la integracion automatizada con productos de Anthropic, compartir pesos con ellos y usar el modelo o sus salidas para mejorarlos.
- Obligacion de atribucion: debe mostrarse el credito "Based on Loyal Puli 1.5 by Loyal (https://loyal.ai) - NInfer-all Q4_K_M with Meta DFlash2" junto al selector o salida en interfaces, al inicio de la CLI o junto a cada resultado, y en el log o metadatos de cada ejecucion desatendida; en APIs, en la documentacion y en las cabeceras o metadatos de cada respuesta. `ninfer-serve` no anade este credito por si mismo.
- Sin aval oficial: la conversion es independiente y no cuenta con el respaldo de Loyal.
- Ausencia de datos de evaluacion: no hay benchmarks, informes de sesgos, tasas de alucinacion ni datos multilingues publicados; debe validarse internamente antes de usarlo en produccion.
- Riesgo de alucinacion: no cuantificado en la informacion disponible, por lo que se recomienda aplicar las precauciones habituales en modelos de generacion de texto de 30B.
- Versionado reciente: el artefacto y el runtime tienen menos de una semana de vida en la fecha de la ficha, con lo que la estabilidad del ecosistema NInfer-all no esta contrastada.

## Enlaces

- Hugging Face (este artefacto): https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-NInfer-all
- Modelo base Loyal Puli 1.5 30B: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B
- GGUF de origen Q4_K_M: https://huggingface.co/LoyalAI/Loyal-Puli-1.5-30B-GGUF
- Liberacion NVFP4 de Meta (configuracion): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4
- Drafter DFlash2 de Meta: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-NVFP4-assistant
- Runtime NInfer-all en GitHub: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Release concreta de verificacion (2026-12-25.4): https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-25.4
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal y Volta)
- Fichero de pesos unico: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-NInfer-all/resolve/main/Loyal-Puli-1.5-30B-Q4_K_M-ninferall-v4.ninfer
- Licencia No Anthropic License v1.0: https://huggingface.co/WaveCut/Loyal-Puli-1.5-30B-NInfer-all/blob/main/LICENSE-NAL.txt
- Sitio del autor de la conversion / contacto: https://selit.ski/#contact
- Loyal AI: https://loyal.ai
