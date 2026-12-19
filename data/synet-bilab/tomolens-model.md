# SynET-Bilab/tomolens-model

## Resumen

TomoLens Models es un conjunto de bundles de modelos de segmentacion y preprocesado para tomografia electronica criogenica (cryo-ET) mantenido por SynET-Bilab. No se trata de un modelo de lenguaje, sino de una coleccion de redes de vision 3D orientadas a la segmentacion de estructuras subcelulares en volumenes de celulas intactas y preparaciones FIB, asi como a tareas de preprocesado de tomogramas.

El repositorio agrupa tres familias: modelos multihead (segmentacion de sinapsis en celulas intactas, sinapsis en preparacion FIB7 y amiloide en FIB), modelos de preprocesado (IsoNet1 en formato ONNX e IsoNet2 en checkpoint de PyTorch) y modelos derivados de nnInteractive para segmentacion interactiva (RoI de sinapsis, volumen de RE y mitocondrias, hendidura sinaptica y particulas como ribosomas, TRiC y granulos). Cada bundle incluye su propia descripcion, definiciones de etiquetas, configuracion de inferencia y sumas de comprobacion.

Su relevancia radica en que estandariza en un unico repositorio de 2,9 GB el pipeline completo de analisis cryo-ET, desde la deconvolucion y el denoising hasta la segmentacion interactiva asistida por prompts, con licencias diferenciadas por bundle. La model card advierte explicitamente de que estos modelos requieren su runtime documentado y no se ofrece un pipeline generico de inferencia en Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Multihead (redes 3D de segmentacion), ONNX y PyTorch; arquitecturas concretas por bundle no disponibles |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de vision 3D, no de lenguaje) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | tomolens-per-model-licenses; CC BY-NC 4.0 en bundles multihead e IsoNet, CC BY-NC-SA 4.0 en modelos nnInteractive |
| Formato de pesos | ONNX (IsoNet1), checkpoint de PyTorch (IsoNet2), bundles multihead y nnInteractive con formato no especificado |
| Tamano del repositorio | 2,9 GB |
| Pipeline de inferencia | No disponible (requiere runtime propio; inference: false) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna de las redes. Los bundles se organizan en tres grupos funcionales. Los modelos multihead cubren la segmentacion de sinapsis en celulas intactas (con preprocesado IsoNet1), sinapsis en preparacion FIB7 y amiloide en FIB. Los modelos de preprocesado incluyen IsoNet1, distribuido en ONNX y recomendado tras deconvolucion cuando el tamano de voxel es superior a 15 A/voxel o el grosor supera 200 nm, e IsoNet2, checkpoint de PyTorch con configuracion isonet2-n2n, unet-large y cube size 128 para un tamano de pixel de 12,18 A/voxel.

Los modelos nnInteractive son redes de segmentacion interactiva derivadas de nnInteractive y adaptadas a resoluciones especificas: el modelo RoI de sinapsis opera a 68,57 A/voxel con prompts de puntos y cajas 2D; el modelo de volumen (RE y mitocondrias) y el de particulas (ribosoma, TRiC y granulo) operan a 12,18 A/voxel con puntos, cajas 2D, scribbles y lasso; el modelo de hendidura sinaptica opera a 17,14 A/voxel con puntos y cajas 2D. No se dispone de datos sobre volumen de entrenamiento, composicion del dataset ni uso de tecnicas de ajuste como RLHF o DPO.

## Capacidades

- Segmentacion 3D de sinapsis en tomogramas de celulas intactas y en preparaciones FIB (FIB7).
- Segmentacion de depositos de amiloide en preparacion FIB.
- Preprocesado de tomogramas: deconvolucion seguida de IsoNet1 (ONNX) e IsoNet2 (denoising n2n con U-Net large y cubos de 128).
- Segmentacion interactiva guiada por prompts: puntos, cajas 2D, scribbles y lasso segun el bundle.
- Segmentacion de instancias de region de interes (RoI) de sinapsis y de instancia seleccionada.
- Segmentacion de volumen relleno de reticulo endoplasmico y mitocondrias.
- Segmentacion de hendidura sinaptica.
- Segmentacion de particulas: ribosomas, complejo TRiC y granulos.
- No soporta generacion de texto, razonamiento, codigo, tool calling ni capacidades multilingues, al no ser un modelo de lenguaje.

## Casos de uso

- Analisis de conectividad sinaptica en celulas intactas: el bundle multihead de sinapsis con preprocesado IsoNet1 permite segmentar sinapsis sobre tomogramas de celulas intactas, un escenario donde la relacion senal-ruido es baja y el preprocesado previo mejora la deteccion.
- Reconstruccion de circuitos en muestras FIB: el bundle multihead FIB7 segmenta sinapsis en preparaciones FIB, adecuado para volumenes laminares obtenidos por FIB-SEM o FIB milling donde la orientacion y el grosor son distintos a los de celulas intactas.
- Caracterizacion de patologia amiloide: el modelo Amyloid FIB segmenta depositos de amiloide en tomogramas FIB, util en estudios de agregacion proteica y neurodegeneracion.
- Curacion interactiva de segmentaciones: los modelos nnInteractive permiten al investigador corregir o refinar una segmentacion con puntos, cajas 2D, scribbles o lasso, reduciendo el tiempo de anotacion manual en volumenes grandes.
- Segmentacion de organulos para analisis morfometrico: el modelo de volumen (RE y mitocondrias a 12,18 A/voxel) permite obtener instancias rellenas para medir volumen, superficie y distribucion espacial de organulos.
- Analisis de la hendidura sinaptica: el modelo especifico a 17,14 A/voxel segmenta la hendidura, util para medir su anchura y clasificar tipos de sinapsis.
- Cuantificacion de particulas macromoleculares: el modelo de particulas segmenta ribosomas, TRiC y granulos, permitiendo contar y localizar complejos en el volumen para estudios de traduccion y plegamiento de proteinas.
- Integracion en pipelines de analisis cryo-ET: los bundles de preprocesado IsoNet1/IsoNet2 se encadenan antes de los modelos de segmentacion, formando un flujo reproducible con checksums y configuraciones documentadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 2,9 GB en disco, pero el consumo en memoria depende del tamano de los cubos de entrada (IsoNet2 usa cubos de 128) y del volumen procesado.
- GPU recomendadas: no disponible. Los modelos operan sobre volumenes 3D de cryo-ET, por lo que se requiere GPU con memoria suficiente para el cubo de inferencia; no se especifican modelos concretos.
- Cabe en GPU consumer: no disponible.
- Opciones de despliegue: runtime propio documentado en cada bundle; IsoNet1 en ONNX (compatible con runtimes ONNX), IsoNet2 como checkpoint de PyTorch. No se ofrece pipeline generico de Transformers ni integracion con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Resolucion / contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TomoLens Models (SynET-Bilab) | Bundles de segmentacion y preprocesado cryo-ET | Multiples: 12,18 / 17,14 / 68,57 A/voxel segun bundle | CC BY-NC 4.0 y CC BY-NC-SA 4.0 por bundle | Hugging Face, runtime propio |
| nnInteractive (original) | Segmentacion interactiva 3D | No disponible en la informacion proporcionada | CC BY-NC-SA 4.0 | Los modelos TomoLens derivan de el y retienen su licencia |
| IsoNet (original) | Preprocesado y denoising de tomogramas cryo-ET | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Los bundles IsoNet1/IsoNet2 de TomoLens lo empaquetan |

No se dispone de datos suficientes para comparar parametros, contexto ni rendimiento con alternativas concretas.

## Limitaciones y advertencias

- Licencias no comerciales: todos los bundles son CC BY-NC 4.0 o CC BY-NC-SA 4.0, por lo que no se permite uso comercial sin autorizacion.
- Condicion ShareAlike: los modelos derivados de nnInteractive (RoI, volumen, hendidura sinaptica y particulas) obligan a compartir bajo la misma licencia las obras derivadas.
- Licencia por bundle: la licencia aplica a cada bundle por separado; es necesario consultar la model card y el aviso de licencia incluido en cada uno.
- Sin pipeline generico: la model card indica inference: false y que estos modelos requieren su runtime documentado; no funcionan con un pipeline generico de Transformers.
- Resolucion fija: cada modelo nnInteractive esta entrenado para un tamano de pixel concreto (12,18, 17,14 o 68,57 A/voxel); usarlo con otra resolucion puede degradar la segmentacion.
- Prompts limitados por bundle: el modelo RoI y el de hendidura sinaptica solo aceptan puntos y cajas 2D, no scribbles ni lasso.
- Documentacion incompleta: los bundles de sinapsis FIB y amiloide FIB figuran como "Not yet documented" en cuanto a procesamiento de entrada.
- Riesgo de alucinacion: no aplica como modelo generativo, pero si existe riesgo de falsos positivos y falsos negativos en la segmentacion, que debe validarse manualmente.
- Sesgos: no disponibles; dependen de la composicion de los datasets de entrenamiento, no documentada.
- Idiomas: no aplica.
- Uso en produccion: verificar checksums, respetar la resolucion de pixel documentada y validar las segmentaciones antes de extraer conclusiones cuantitativas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SynET-Bilab/tomolens-model
- Licencia del repositorio: https://huggingface.co/SynET-Bilab/tomolens-model/blob/main/README.md#license
- CC BY-NC 4.0: https://creativecommons.org/licenses/by-nc/4.0/
- CC BY-NC-SA 4.0: https://creativecommons.org/licenses/by-nc-sa/4.0/
- Bundle Multihead Synapse / Intact Cell: multihead/synapse_intact_cell/README.md (dentro del repositorio)
- Bundle Multihead Synapse / FIB (FIB7): multihead/synapse_fib/README.md (dentro del repositorio)
- Bundle Amyloid FIB: multihead/amyloid_fib/README.md (dentro del repositorio)
- Preprocesado IsoNet1: preprocess/isonet1/README.md (dentro del repositorio)
- Preprocesado IsoNet2: preprocess/isonet2/README.md (dentro del repositorio)
- nnInteractive RoI: nninteractive/roi/README.md (dentro del repositorio)
- nnInteractive Volume: nninteractive/volume/README.md (dentro del repositorio)
- nnInteractive Synaptic cleft: nninteractive/synaptic%20cleft/README.md (dentro del repositorio)
- nnInteractive Particle: nninteractive/particle/README.md (dentro del repositorio)
