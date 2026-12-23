# wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix

## Resumen

Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix es un empaquetado para el motor de inferencia Infernix del checkpoint cuantizado en NVFP4 de NVIDIA de Qwen3.8-Flash-Next, un modelo multimodal (image-text-to-text) de arquitectura MoE con 48 capas, 512 expertos enrutados por capa (top-10) y un drafter MTP integrado. Lo publica el usuario wallawalla47 (no un laboratorio) como trabajo de aficionado, y su proposito es hacer ejecutable un modelo de escala muy grande en una unica GPU de consumo RTX 5090 de 32 GB mediante un esquema de offload: los 24.576 expertos enrutados (63 GiB) residen en RAM del host fijada (pinned), una cache en VRAM mantiene los expertos calientes, la CPU calcula parte de los fallos de cada capa y la tabla PLE de n-gramas (52 GB) se lee en bloques aleatorios de 4 KiB desde un NVMe.

La relevancia del artefacto es de ingenieria de sistemas mas que de modelado: el modelo principal y la torre de vision son bit-exactos respecto al checkpoint de NVIDIA (todos los pesos que computa el modelo completo son los de NVIDIA, palabra por palabra); solo el drafter MTP, que propone tokens para que el modelo completo los verifique, esta cuantizado adicionalmente. El repositorio ocupa 133,1 GB y se distribuye en tres ficheros `.infernix` mas un volumen `.ngram` separado.

La informacion disponible no detalla el numero total de parametros, la longitud de contexto nominal, los idiomas soportados ni resultados de benchmarks del modelo base; esta ficha recoge unicamente los datos presentes en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal con drafter MTP; 48 capas, 512 expertos enrutados por capa (top-10), 24.576 expertos enrutados en total |
| Parametros totales | no disponible |
| Parametros activos | no disponible (top-10 expertos por capa sobre 512 enrutados) |
| Longitud de contexto | no disponible (la card reporta medidas de decodificacion "de 8K a 250K tokens de contexto") |
| Tipos de cuantizacion | NVFP4 en el checkpoint base; el drafter MTP cuantizado adicionalmente; tabla PLE en FP8 (volumen recomendado) |
| Idiomas soportados | no disponible |
| Licencia | nvidia-open-model-license (etiquetada como "other" en HF); se incluye tambien Qwen Community License 1.0 en el repositorio |
| Formato de pesos | `.infernix` (formato propio del motor Infernix, en 3 partes) + volumen `.ngram` separado; no incluye safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base es Qwen3.8-Flash-Next en su variante NVFP4 de NVIDIA. Segun la card, tiene 48 capas con 512 expertos enrutados por capa y top-10 por token, lo que da 24.576 expertos enrutados cuyo peso conjunto es de 63 GiB. Incluye un drafter MTP (multi-token prediction) y una torre de vision, y el pipeline declarado es `image-text-to-text`. El artefacto es una conversion cuantizada (`base_model_relation: quantized`) del checkpoint `nvidia/Qwen3.8-Flash-Next-NVFP4`, no un modelo entrenado de nuevo.

El detalle tecnico distintivo no esta en el entrenamiento (la card no documenta datos de entrenamiento, numero de tokens, composicion del dataset ni etapas de RLHF o DPO) sino en la receta de ejecucion: los expertos enrutados viven en RAM del host, una cache en VRAM retiene los expertos mas usados, la CPU participa en el calculo de los fallos de cache por capa y la tabla PLE de n-gramas (320.001.536 filas) se lee desde disco NVMe en bloques aleatorios de 4 KiB. La conversion se documenta en un fichero `conversion.json` de 901.847 bytes con fuentes, metodos y formatos por objeto. La card advierte explicitamente de que el artefacto, la receta de conversion, el motor y buena parte de la documentacion se generaron con asistencia de IA y de que es trabajo de aficion, probablemente incompleto o no del todo exacto.

## Capacidades

- Generacion de texto conversacional (`conversational` en los tags) con arquitectura MoE de gran escala.
- Procesamiento multimodal de imagen y texto (`image-text-to-text`, torre de vision incluida y bit-exacta respecto al checkpoint de NVIDIA).
- Decodificacion especulativa nativa mediante el drafter MTP incluido en el modelo.
- Decodificacion especulativa alternativa con el drafter externo DFlash2 de Inco AI (776 MB en formato Infernix), que segun la card decodifica entre un 8 % y un 11 % mas rapido que el MTP propio con `--draft-tokens auto`, y hasta un 26 % en codigo muestreado.
- Capacidades de razonamiento y codigo: no documentadas de forma explicita en la informacion disponible; los tags incluyen `qwen4_exp` y `moe`, pero no se describen funciones concretas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (el campo de idiomas de Hugging Face figura como no disponible).
- La card menciona un "loop adapter" (Looped Qwen3.8-Flash-Next, de Jason Titus, basado en alesha-pro, licencia MIT) distribuido en la carpeta `loop-adapter/`, sin detallar su funcionamiento.

## Casos de uso

- Inferencia local de un MoE de gran escala en una sola GPU de consumo: el artefacto permite ejecutar Qwen3.8-Flash-Next NVFP4 en una RTX 5090 de 32 GB descargando expertos a RAM del host y la tabla PLE a un NVMe, lo que resulta adecuado para laboratorios o desarrolladores que quieren evaluar el modelo sin acceso a nodos H100/B200.
- Evaluacion reproducible bit-exacta frente a NVIDIA: al conservar sin cambios los pesos del modelo principal y de la torre de vision, sirve para comparar resultados de inferencia contra el checkpoint original de NVIDIA sin la deriva que introduce una cuantizacion adicional.
- Experimentacion con decodificacion especulativa: la combinacion de drafter MTP propio y drafter DFlash2 externo permite medir ganancias de throughput (8-11 % y hasta 26 % en codigo) sobre el mismo modelo, util para investigacion en tecnicas de speculative decoding.
- Prototipado multimodal sobre imagen y texto: el pipeline `image-text-to-text` y la torre de vision habilitan tareas de descripcion de imagenes, VQA o extraccion de informacion de documentos, siempre que el entorno tenga el almacenamiento NVMe y la RAM necesarios.
- Servicio de chat conversacional con contexto muy largo: las medidas de la card cubren de 8K a 250K tokens de contexto con 108-131 tok/s en este artefacto, lo que permite conversaciones multi-turno con historiales extensos en un unico equipo.
- Banco de pruebas para motores de inferencia CUDA: al ser un formato propietario (`.infernix`) con particionado en tres ficheros y volumen n-gram separado, es un caso de estudio util para desarrolladores que trabajan en offload de expertos, caches de VRAM y lectura aleatoria de tablas de embeddings desde disco.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks academicos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La card si reporta metricas de rendimiento del propio artefacto en una RTX 5090:

| Metrica | Este artefacto | Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix |
|---|---|---|
| Velocidad de decodificacion (8K-250K contexto) | 108-131 tok/s | 136-160 tok/s (aprox. 22 % mas rapido) |
| Tiempo hasta el primer token a 8K | referencia | hasta un 7 % menor |
| Perplejidad medida | 4,666 | 4,654 |
| Exactitud de pesos | Bit-exacta respecto al checkpoint de NVIDIA (modelo principal y torre de vision) | Expertos NVFP4 y tabla n-gram bit-exactos; proyecciones densas y `lm_head` en 8 bits |

Con el drafter DFlash2 externo y `--draft-tokens auto`, la card indica una decodificacion entre un 8 % y un 11 % mas rapida que con el drafter MTP propio, y un 26 % en codigo muestreado.

## Requisitos de hardware

- VRAM: el objetivo declarado es una unica RTX 5090 de 32 GB. Los pesos del modelo se reparten entre VRAM (cache de expertos calientes), RAM del host fijada (los 24.576 expertos enrutados, 63 GiB) y disco NVMe (volumen PLE de 52 GB); no se publica un requisito minimo de VRAM distinto del de 32 GB.
- GPU recomendadas: RTX 5090 (Blackwell, tag `blackwell` y `rtx-5090` en la card). No se documenta compatibilidad con A100, H100 ni otras GPU en la informacion disponible.
- Cabe en GPU de consumo: si, en RTX 5090 de 32 GB, condicionado a disponer de RAM del host suficiente para los 63 GiB de expertos y de una unidad NVMe para el volumen n-gram.
- Almacenamiento: repositorio de 133,1 GB (tres ficheros `.infernix` de 32 GB, 32 GB y 16,37 GB, mas el `.ngram` de 52,43 GB). La card recomienda colocar el volumen n-gram en un NVMe y pasarlo con `--ngram-volume`.
- Opciones de despliegue: exclusivamente el motor Infernix (`infernix-serve`), en C++/CUDA, con el repositorio en github.com/Wallawalla47/Infernix. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el campo `inference: false` de la card indica que no hay inferencia gestionada en Hugging Face.
- Latencia y throughput: 108-131 tok/s de decodificacion de 8K a 250K tokens de contexto con este artefacto; 136-160 tok/s con la variante Dense8; primer token hasta un 7 % antes a 8K con Dense8.
- Volumenes n-gram alternativos: FP8 (52,43 GB, recomendado), BF16 sin cuantizar (109,23 GB), BF16 P12 (81,92 GB), NVFP4 (29,13 GB) e IQ4_NL (tamano no disponible en la informacion proporcionada).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix (este) | no disponible (48 capas, 512 expertos top-10) | no disponible (medido hasta 250K) | 108-131 tok/s en RTX 5090; perplejidad 4,666 | nvidia-open-model-license | Hugging Face, formato `.infernix` |
| Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix | mismo modelo base | no disponible | 136-160 tok/s; perplejidad 4,654 | nvidia-open-model-license | Hugging Face, formato `.infernix` |
| nvidia/Qwen3.8-Flash-Next-NVFP4 (modelo base) | no disponible | no disponible | no disponible | nvidia-open-model-license | Hugging Face |
| Qwen3.8-Flash-Next-FP8-Infernix | mismo modelo base | no disponible | no disponible | nvidia-open-model-license | Hugging Face, formato `.infernix` |
| Qwen3.8-Flash-Next-DFlash2-Infernix (drafter) | 776 MB | no aplica | 8-11 % mas rapido que el MTP propio | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de otros laboratorios en la informacion proporcionada.

## Limitaciones y advertencias

- La propia card declara que el artefacto, la receta de conversion, el motor y buena parte de la documentacion se generaron con asistencia de IA y que es trabajo de aficion, probablemente incompleto o no del todo exacto; no debe tratarse como un release verificado.
- Dependencia de hardware muy especifica: requiere una RTX 5090 (Blackwell) para NVFP4, RAM del host para 63 GiB de expertos y un NVMe para el volumen n-gram de 52 GB. El rendimiento depende de la velocidad del disco y de la RAM.
- El formato `.infernix` es propietario del motor Infernix; no hay conversion documentada a GGUF ni a safetensors, y no es compatible con vLLM, llama.cpp, Ollama o TGI.
- La licencia NVIDIA Open Model License es distinta de las licencias abiertas habituales; hay que revisar sus terminos antes de cualquier uso comercial. El repositorio incluye ademas la Qwen Community License 1.0, lo que anade condiciones.
- El drafter MTP esta cuantizado adicionalmente respecto al checkpoint de NVIDIA, por lo que la salida no es bit-exacta en ese componente (aunque el modelo completo verifica los tokens propuestos).
- Riesgo de alucinacion, sesgos conocidos y calidad multilingue: no documentados en la informacion disponible.
- El campo de idiomas de Hugging Face figura como no disponible, por lo que no se puede garantizar cobertura de castellano.
- El artefacto tiene 100 descargas y 2 likes en el momento de la consulta, lo que indica una validacion comunitaria muy limitada.
- No se documentan resultados de benchmarks del modelo base, por lo que no hay evidencia publicada de su calidad frente a alternativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Infernix
- Modelo base: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
- Motor Infernix: https://github.com/Wallawalla47/Infernix
- Variante Dense8 (mas rapida): https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-NVFP4-Dense8-Infernix
- Drafter DFlash2 para Infernix: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-DFlash2-Infernix
- Drafter DFlash2 original de Inco AI: https://huggingface.co/incoai/Qwen3.8-Flash-Next-DFlash2
- Volumenes n-gram BF16 y BF16 P12: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-FP8-Infernix
- Volumen n-gram NVFP4: https://huggingface.co/Wallawalla47/Qwen3.8-Flash-Next-NVIDIA-FP4-Local-Infernix
- Licencia NVIDIA Open Model License: https://www.nvidia.com/en-us/agreements/enterprise-software/nvidia-open-model-license/
