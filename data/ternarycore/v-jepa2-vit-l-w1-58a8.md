# Ternarycore/V-JEPA2-ViT-L-W1.58A8

## Resumen

V-JEPA2-ViT-L-W1.58A8 es una version ternaria del modelo de mundo de video V-JEPA 2 ViT-L de Meta FAIR, destilada por TernaryCore. Concretamente, cuantiza a pesos ternarios de 1,58 bits (valores {-1, 0, +1} con una escala fp32 por matriz) tanto el encoder como el predictor, manteniendo activaciones en int8 por token. El modelo base es `facebook/vjepa2-vitl-fpc64-256`, un ViT-L con 24 bloques de encoder y 12 bloques de predictor, orientado a comprension de video y prediccion en espacio latente.

La relevancia de esta variante es demostrar que un world model de video puede comprimirse a pesos ternarios con perdida minima: segun la model card, el encoder ternario alcanza un 88,98% de top-1 en una sonda lineal sobre UCF101 frente al 89,93% del modelo en precision completa (el 99% del rendimiento original). El objetivo es explorar la viabilidad de modelos de video ternarios para hardware especializado tipo BitNet, aunque la cuantizacion simulada en PyTorch no aporta aceleracion real en GPU.

El modelo se distribuye con licencia MIT, pesa 0,3 GB en el repositorio y cuenta con 326.117.464 parametros totales segun los metadatos del Hub.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ViT-L (encoder de 24 bloques) + predictor de 12 bloques, estilo V-JEPA 2 |
| Parametros totales | 326.117.464 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de video, no de texto; procesa 16 frames a 256x256 en el ejemplo de uso) |
| Tipos de cuantizacion | Pesos ternarios 1,58 bits (W1.58) con escala fp32 por matriz; activaciones int8 (A8) por token |
| Idiomas soportados | No disponible (modelo de vision/video, no de lenguaje) |
| Licencia | MIT |
| Formato de pesos | safetensors (`<module>.weight_ternary` int8 + `<module>.weight_scale` fp32) |

## Arquitectura y entrenamiento

El modelo replica la arquitectura V-JEPA 2 ViT-L: un encoder de 24 bloques transformer y un predictor de 12 bloques que opera sobre representaciones latentes enmascaradas. Todas las capas lineales de ambos componentes (query/key/value/proj, fc1/fc2; 216 matrices, 323M pesos) se sustituyen por pesos ternarios {-1, 0, +1} con una escala absmean fp32 por matriz. El patch embedding, las proyecciones de entrada y salida del predictor, las normas y los sesgos permanecen en fp16. Se aplica SubLN (RMSNorm antes de `proj` y `fc2`) y las activaciones se cuantizan a int8 por token en tiempo de ejecucion con esquema absmax/127.

El entrenamiento se hizo en dos fases sobre UCF101 split-1, con clips de 16 frames a 256x256. Primero se destilo el encoder desde el encoder en precision completa con una perdida combinada de 1 - coseno + MSE sobre patch embeddings normalizados con layer norm (4.000 pasos x 8 clips). Despues, con el encoder congelado, se ternarizo y destilo el predictor mediante prediccion enmascarada (L1 frente a la salida del predictor FP + L1 frente a los embeddings objetivo del encoder FP), 3.000 pasos x 8 clips, aproximadamente 60 minutos en una RTX 5070 Ti. El metodo sigue las lineas de BitNet b1.58 y BitDistill.

## Capacidades

- Comprension de video: extraccion de representaciones de clips de video (16 frames, 256x256) mediante el encoder congelado.
- Clasificacion de video mediante sonda lineal sobre caracteristicas del encoder (evaluado en UCF101, 101 clases).
- Prediccion en espacio latente (world model): prediccion de embeddings de regiones enmascaradas del video a partir del contexto visible.
- Salida de embeddings de 1024 dimensiones por token de patch (forma (B, 2048, 1024) en el ejemplo de uso).
- No soporta generacion de texto, codigo, tool calling ni agentes: es un modelo puramente de vision/video.
- No dispone de capacidades multilingues ni de modo de razonamiento textual.

## Casos de uso

- Clasificacion de acciones en video: usar el encoder congelado para extraer caracteristicas y entrenar un clasificador ligero (sonda lineal) sobre un dominio concreto. El modelo base demuestra 88,98% top-1 en UCF101, adecuado para prototipado rapido de pipelines de reconocimiento de acciones.
- Prediccion de movimiento y world modeling en robótica o simulacion: el predictor permite anticipar representaciones de regiones no observadas del video, util para planificacion basada en modelos latentes.
- Investigacion en cuantizacion extrema: sirve como referencia reproducible para estudiar el impacto de pesos ternarios en modelos de vision, con codigo de entrenamiento incluido (`training/jepa_distill.py`, `jepa_pred_distill.py`).
- Prototipado en entornos con memoria limitada: al ocupar 0,3 GB en disco, permite cargar un ViT-L de video en GPUs de gama media para experimentos de investigacion.
- Deteccion de anomalias en video: extrayendo embeddings del encoder y midiendo distancias frente a un conjunto de referencia, aplicable a vigilancia o control de calidad industrial.
- Recuperacion y busqueda de video: indexar embeddings de clips para busqueda por similitud semantica en archivos de video.
- Evaluacion de hardware ternario: el modelo esta pensado como banco de pruebas para kernels y hardware que exploten aritmetica ternaria, una vez disponibles.

## Benchmarks y rendimiento

Resultados publicados en la model card:

Comprension de video (sonda lineal sobre caracteristicas congeladas del encoder, UCF101 split 1, 101 clases, 3.783 clips de test):

| Encoder | Top-1 |
|---|---|
| FP V-JEPA 2 ViT-L | 89,93% |
| Ternary (este modelo) | 88,98% (99% del FP) |

World model (prediccion enmascarada; 600 clips de test de UCF101, 4 bloques espaciales 7x7 aleatorios como tubos objetivo, objetivos enmascarados en la entrada del encoder; L1 y coseno de los embeddings predichos frente a los del encoder FP con layer norm del clip limpio):

| Encoder + predictor | L1 (menor es mejor) | Coseno (mayor es mejor) |
|---|---|---|
| FP + FP (pesos publicados) | 0,599 | 0,531 |
| FP + FP, fine-tuned con la misma receta (baseline justo) | 0,596 | 0,538 |
| Ternary + ternary (este modelo) | 0,597 | 0,539 |
| Ternary + ternary, antes de la destilacion | 0,899 | 0,168 |

Nota de la model card: el encoder de HF no tiene enmascaramiento de tokens, por lo que se aproxima el encoding solo-contexto de V-JEPA enmascarando pixeles. Los resultados en bruto estan en `eval/`.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 326M parametros en fp16 (los parametros no ternarios) y pesos ternarios en int8, la huella es de aproximadamente 0,5-1 GB, manejable en cualquier GPU consumer.
- GPU recomendadas: el entrenamiento se realizo en una RTX 5070 Ti; para inferencia basta una GPU consumer con 4 GB o mas de VRAM.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna (RTX 3060 o superior).
- Opciones de despliegue: el modelo se carga mediante `ternary_load.py` incluido en el repositorio, que implementa cuantizacion simulada en PyTorch (no es un kernel rapido). No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; la model card advierte que la cuantizacion simulada no es mas rapida que FP en GPU y que las ganancias requieren hardware o kernels ternarios.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (UCF101 top-1) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| V-JEPA2-ViT-L-W1.58A8 (este modelo) | 326M | No disponible | 88,98% | MIT | Hugging Face |
| V-JEPA 2 ViT-L (facebook/vjepa2-vitl-fpc64-256) | No disponible en la informacion | No disponible | 89,93% | MIT | Hugging Face |
| Otros modelos ternarios de video | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos sobre otras alternativas ternarias de modelos de video en la informacion proporcionada. El unico comparable directo documentado es el modelo base en precision completa.

## Limitaciones y advertencias

- Distilado y evaluado exclusivamente en UCF101; otros dominios de video no han sido probados y el rendimiento fuera de ese dataset es incierto.
- La cuantizacion es simulada en PyTorch: no ofrece aceleracion real en GPUs y los beneficios requieren hardware o kernels ternarios especificos.
- Riesgo de alucinacion en predicciones latentes: el predictor puede generar representaciones plausibles pero incorrectas para regiones enmascaradas, especialmente fuera de la distribucion de entrenamiento.
- El encoder de HF no implementa enmascaramiento de tokens nativo; la evaluacion del world model aproxima el encoding solo-contexto enmascarando pixeles, lo que introduce diferencias respecto al entrenamiento original de V-JEPA 2.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; es un modelo reciente sin validacion comunitaria independiente.
- La licencia MIT permite uso comercial sin restricciones, pero el modelo base V-JEPA 2 tambien es MIT, por lo que no hay conflictos de licencia conocidos.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y las etiquetas de idioma no aplican.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternarycore/V-JEPA2-ViT-L-W1.58A8
- Modelo base: https://huggingface.co/facebook/vjepa2-vitl-fpc64-256
- Repositorio de V-JEPA 2 (Meta FAIR): https://github.com/facebookresearch/vjepa2
- Perfil del autor: https://huggingface.co/Ternarycore
