# YanNoun/OpenSfM

## Resumen

OpenSfM models es un repositorio de pesos de inferencia publicado por YanNoun que reúne los modelos que la librería de fotogrametría OpenSfM (mantenida por Mapillary) descarga en tiempo de ejecución. No es un modelo de lenguaje ni un modelo fundacional único, sino un paquete de dos familias de redes neuronales empaquetadas en ONNX y Core ML: SAM 3 de Meta para segmentación semántica guiada por texto, y LaMa (big-lama) para inpainting de ortofotos. El repositorio actúa como artefacto de distribución con versiones fijadas mediante un `manifest.json` que lista tamaños, hashes SHA-256 e interfaces de cada fichero.

La relevancia práctica está en que resuelve el problema de despliegue reproducible de modelos pesados de visión dentro de un pipeline de reconstrucción 3D: en lugar de que cada usuario exporte sus propios grafos, el repositorio ofrece exportaciones ya optimizadas para ONNX Runtime (CPU y CUDA) y para Core ML en Apple Silicon, con particionado de ventanas, atención por trozos y decodificadores que evitan `topk` en GPUs de Apple. La segmentación se hace independiente de la taxonomía: los embeddings de texto se calculan una vez por prompt y se inyectan como entrada.

El tamaño del repositorio es de 4,1 GB, la licencia global es `other` (SAM License para la familia `sam3/`, Apache-2.0 para `lama/`), la librería declarada es ONNX y el pipeline en Hugging Face es `image-segmentation`. No se declaran idiomas soportados ni parámetros totales del conjunto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3 (Segment Anything with Concepts, encoder de imagen + encoder de texto CLIP BPE + decodificador con prompts) y LaMa (inpainting con convoluciones de Fourier) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; contexto de texto limitado a 32 tokens (`ctx32`) en el encoder de texto de SAM 3 |
| Tipos de cuantizacion | fp16 (SAM 3 en ONNX y Core ML), fp32 (LaMa en ONNX), fp16 (LaMa en Core ML) |
| Idiomas soportados | no disponible (los prompts de texto se tokenizan con CLIP BPE; el modelo card no declara lista de idiomas) |
| Licencia | SAM License para `sam3/`; Apache-2.0 para `lama/`; licencia global del repo: `other` |
| Formato de pesos | ONNX (opset 18, con ficheros `.onnx.data` externos), Core ML `.mlpackage`, embeddings `.npz`, tokenizer JSON |

## Arquitectura y entrenamiento

La familia `sam3/` deriva del checkpoint oficial `sam3.pt` de Meta y se exporta con la implementación de Ultralytics SAM 3 más los parches de exportación de `greenjava/sam3-onnx`. Se divide en tres componentes: un encoder de imagen que acepta `pixel_values` de forma [1,3,1008,1008] en fp16 normalizado (RGB/255, media 0,5, desviación 0,5) y produce tres niveles de features FPN (`fpn_feat_0..2` con resoluciones 288², 144² y 72², 256 canales); un encoder de texto que recibe `input_ids` [N,32] int64 con tokenización CLIP BPE (inicio 49406, fin 49407, padding con 0) y devuelve `text_features` [32,N,256] y `text_mask`; y un decodificador con prompts de 16 ranuras que calcula mapas de puntuación por prompt y, en la variante `inst`, índices de instancia y cajas para las 64 mejores detecciones por prompt.

Las innovaciones técnicas del export incluyen: atención calculada por trozos de consulta mediante un operador `Scan` (16 trozos de 324 consultas) para evitar matrices de atención de 6,4 GiB en fp16, con resultados bit a bit idénticos al grafo sin trocear en ONNX Runtime CUDA 1.31.1; selección de las 64 mejores detecciones mediante un producto one-hot sobre los rangos en lugar de `topk`, porque los índices de `topk` salen incorrectos en GPUs de Apple; y conversión a Core ML ML Program (macOS 15+) con constantes movidas al blob de pesos. La familia `lama/` usa el checkpoint `big-lama` entrenado por sus autores sobre Places2 y aplica inpainting sobre recortes de 512×512 de la ortofoto, enmascarando de una vez todos los píxeles a rellenar.

## Capacidades

- Segmentación semántica guiada por texto: etiqueta imágenes con las clases de una taxonomía, donde cada clase es una lista de prompts textuales ("building", "roof", etc.).
- Independencia de la taxonomía: los embeddings de texto son una entrada, calculados una vez por prompt y reutilizables.
- Segmentación con instancias: la variante `inst` devuelve `instance_index` por prompt y píxel, `instance_scores` e `instance_boxes` para las 64 mejores detecciones.
- Procesamiento de imágenes aéreas y de calle: el modelo card menciona imágenes desde nivel de calle hasta aéreas nadir y oblicuas.
- Inpainting de objetos: eliminación de vehículos y sus sombras en ortofotos rellenando los píxeles enmascarados.
- Inferencia en dos backends: ONNX Runtime (CPU y CUDA) y Core ML en Apple Silicon.
- No se declaran capacidades de generación de texto, razonamiento, código, matemáticas, tool calling, agentes ni audio.

## Casos de uso

- Reconstrucción fotogramétrica con etiquetado semántico: el paso `segment` de OpenSfM usa el encoder de imagen y el decodificador de SAM 3 para asignar clases a imágenes de calle y aéreas, lo que permite filtrar o clasificar geometría por tipo de superficie.
- Generación de máscaras de edificios y tejados: definiendo clases con prompts como "building" o "roof", el decodificador devuelve mapas de puntuación por prompt que se pueden umbralizar para obtener máscaras binarias.
- Limpieza de ortofotos: LaMa rellena los píxeles de vehículos y sombras previamente enmascarados sobre recortes de 512×512, produciendo ortofotos sin elementos móviles.
- Despliegue en estaciones de trabajo Apple: los `.mlpackage` permiten ejecutar encoder y decodificador en Core ML (CPU + GPU) sin depender de CUDA; en un M5 Pro el encoder tarda 0,42 s y el decodificador 0,8 s por imagen.
- Procesamiento por lotes en servidores con GPU: los grafos ONNX con atención troceada reducen el consumo del decodificador de ~25 GB a ~7 GB en una RTX 5090, con 211 ms por decodificación, lo que facilita el procesado de conjuntos grandes de imágenes.
- Integración en pipelines de mapas: al fijar una revisión del repositorio y verificar hashes SHA-256 del `manifest.json`, se puede garantizar reproducibilidad en producción al actualizar OpenSfM.
- Precomputación de prompts multilingües o de dominio: el fichero `embeddings/sam3-text-ctx32-fp16.npz` permite almacenar embeddings de prompts una sola vez y reutilizarlos en múltiples ejecuciones sin volver a pasar por el encoder de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo card únicamente aporta medidas de latencia y memoria:

| Metrica | Valor declarado |
|---|---|
| Encoder de imagen SAM 3 en Apple M5 Pro (Core ML, CPU + GPU) | 0,42 s por imagen |
| Decodificador SAM 3 en Apple M5 Pro (Core ML, CPU + GPU) | 0,8 s por imagen |
| Coincidencia de mapas de etiquetas con la referencia PyTorch (`Sam3Model`, 1008 px) | ~97 % de los píxeles |
| Memoria del decodificador en RTX 5090 (ONNX Runtime CUDA, arena creciente) | ~7 GB (antes ~15 GB) |
| Memoria del decodificador en RTX 5090 con valores por defecto de ONNX Runtime | ~7 GB (antes ~25 GB) |
| Memoria del decodificador en CPU | ~12 GB de RAM (antes más de 24 GB) |
| Latencia de decodificación en RTX 5090 | 211 ms (antes 221 ms) |

## Requisitos de hardware

- VRAM estimada para el decodificador SAM 3: ~7 GB en RTX 5090 con ONNX Runtime CUDA y arena creciente; el modelo card no detalla la VRAM del encoder de imagen.
- RAM para inferencia en CPU: ~12 GB para el decodificador tras el troceado de atención (antes más de 24 GB).
- GPU recomendadas: RTX 5090 para el decodificador ONNX (datos medidos); Apple M5 Pro para Core ML (CPU + GPU); no se detallan requisitos para A100 o H100.
- Cabe en GPU de consumo: sí, al menos el decodificador en una RTX 5090 según las cifras publicadas; no hay datos para GPUs de gama media.
- Opciones de despliegue: ONNX Runtime (CPU y CUDA, probado con 1.31.1) y Core ML ML Program en macOS 15 o superior; el modelo card no menciona vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelos.
- Latencia y throughput: 0,42 s de encoder y 0,8 s de decodificador por imagen en M5 Pro; 211 ms por decodificación en RTX 5090; no se publica throughput agregado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenSfM models (SAM 3 exportado) | no disponible | imagen 1008×1008, texto 32 tokens | ~97 % de coincidencia con la referencia PyTorch; 0,8 s por decodificación en M5 Pro | SAM License | Hugging Face (`YanNoun/OpenSfM`) |
| SAM 3 original (`sam3.pt`, Meta) | no disponible | checkpoint PyTorch de referencia | referencia de comparación del export | SAM License | GitHub `facebookresearch/sam3` |
| `greenjava/sam3-onnx` | no disponible | export ONNX base | no disponible | no disponible | Hugging Face |
| LaMa `big-lama` (Suvorov et al., WACV 2022) | no disponible | recortes 512×512 | no disponible | Apache-2.0 | GitHub `advimman/lama` |

No se dispone de datos de benchmarks que permitan comparar calidad frente a otras alternativas de segmentación o inpainting.

## Limitaciones y advertencias

- La licencia SAM License debe acompañar cualquier redistribución de los ficheros de `sam3/`; la licencia global del repositorio es `other`, por lo que el uso comercial debe revisarse contra los términos de la SAM License.
- El encoder de texto está limitado a 32 tokens por prompt, lo que restringe la complejidad de las descripciones textuales.
- El decodificador está limitado a 16 ranuras de prompt y a las 64 mejores detecciones por prompt; prompts adicionales deben repetirse para rellenar ranuras.
- La variante de decodificador sin instancias pierde detecciones en GPUs de Apple, según advierte el modelo card; debe usarse la variante `inst` en ese hardware.
- El modelo card no declara sesgos conocidos ni tasas de alucinación; al ser un modelo de visión, el riesgo principal es la clasificación errónea de píxeles, no la generación de texto.
- No se declaran idiomas soportados; el comportamiento multilingüe de los prompts depende del tokenizador CLIP BPE y no está documentado.
- Los `.mlpackage` requieren macOS 15 o superior.
- El rendimiento medido corresponde a hardware concreto (M5 Pro y RTX 5090); no hay garantías de latencia en otras GPUs.
- El repositorio está pensado para consumo interno de OpenSfM con revisiones fijadas; no se documenta una API estable fuera de ese uso.

## Enlaces

- Hugging Face: https://huggingface.co/YanNoun/OpenSfM
- OpenSfM (GitHub): https://github.com/mapillary/OpenSfM
- SAM 3 (GitHub): https://github.com/facebookresearch/sam3
- Export ONNX de SAM 3: https://huggingface.co/greenjava/sam3-onnx
- LaMa (GitHub): https://github.com/advimman/lama
