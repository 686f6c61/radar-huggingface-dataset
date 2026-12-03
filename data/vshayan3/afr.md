# Vshayan3/AFR

## Resumen

AFR (Antithetic Flow-Matching Residuals) es un modelo de deteccion y localizacion de anomalias industriales desarrollado por Shayan Shashaani, Marco Tasca y Jawad Tayyub, presentado en el articulo arXiv 2612.01546. A diferencia de los detectores de anomalias clasicos, AFR utiliza un unico modelo de flow-matching por dataset, entrenado exclusivamente con imagenes normales de todas las categorias y sin etiquetas de categoria, lo que permite abordar el escenario multi-clase con un solo checkpoint.

La arquitectura combina un Diffusion Transformer de tipo DiT-B con 130,7 millones de parametros que opera sobre caracteristicas de parches extraidas de un DINOv2 ViT-B/14 congelado (con registers) a resolucion de 448 x 448 pixeles. El mecanismo clave consiste en anadir ruido a la imagen de test en 10 niveles con un unico par de ruido antittetico (+e, -e) compartido entre niveles; la puntuacion de anomalia de cada parche es la media sobre niveles del residuo medio del par, normalizado por la varianza normal de cada canal.

El modelo es relevante porque unifica la deteccion multi-categoria sin reentrenamiento por clase y publica resultados estado del arte en MVTec AD, VisA y BTAD bajo licencia MIT, con checkpoints de aproximadamente 520 MB (pesos EMA) listos para cargar desde el repositorio de GitHub del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion Transformer (DiT-B) sobre features congeladas de DINOv2 ViT-B/14 con registers; flow-matching con ruido antittetico |
| Parametros totales | 130,7 M (backbone DiT-B); DINOv2 ViT-B/14 congelado como extractor |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision por parches a 448 x 448 px) |
| Tipos de cuantizacion | no disponible (checkpoints en precision original, pesos EMA) |
| Idiomas soportados | no disponible (modelo de vision, sin procesamiento de lenguaje) |
| Licencia | MIT |
| Formato de pesos | `.pt` (PyTorch), aproximadamente 520 MB por checkpoint |

## Arquitectura y entrenamiento

AFR es un modelo de deteccion de anomalias basado en flow-matching. La entrada son caracteristicas de parches de un DINOv2 ViT-B/14 congelado (con registers) extraidas a 448 x 448 pixeles. Sobre esas caracteristicas opera un Diffusion Transformer DiT-B de 130,7 M de parametros que aprende a transformar ruido en las features normales. En inferencia, la imagen de test se corrompe con ruido en 10 niveles usando un unico par antittetico (+e, -e) compartido por todos los niveles; el residuo medio del par, promediado sobre niveles y normalizado por la varianza normal por canal, produce el mapa de anomalia por parche. Este diseno reduce la varianza del score y evita el coste de muestrear pares independientes por nivel.

El entrenamiento es no supervisado en el sentido de que solo usa imagenes normales de todas las categorias del dataset, sin etiquetas de clase, lo que da lugar a un unico modelo multi-clase por dataset. Se publican tres checkpoints: `afr_mvtec.pt` (MVTec AD, 15 categorias, 40k pasos), `afr_visa.pt` (VisA, 12 categorias, 95k pasos) y `afr_btad.pt` (BTAD, 3 productos, 20k pasos). Los pesos distribuidos son los de EMA. La model card no detalla la composicion exacta del dataset de entrenamiento ni si se aplico RLHF/DPO (no aplicable en vision).

## Capacidades

- Deteccion de anomalias a nivel de imagen (I-AUROC) en escenarios multi-clase con un solo modelo por dataset.
- Localizacion de defectos a nivel de pixel mediante mapas de anomalia (P-AUROC, AUPRO, P-F1max).
- Funcionamiento sin etiquetas de categoria ni ejemplos de defectos en entrenamiento.
- Generalizacion a multiples categorias con el mismo checkpoint (15 en MVTec AD, 12 en VisA, 3 en BTAD).
- Segmentacion de mascaras de defecto con evaluacion en modo loose y strict (redimensionado nearest-neighbor).
- No soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingues: es un modelo puramente visual de inspeccion.

## Casos de uso

- Inspeccion de calidad en linea de produccion: AFR puntua y localiza defectos en imagenes de camara industrial usando un unico checkpoint entrenado con las piezas correctas de todas las referencias, lo que simplifica el despliegue cuando la fabrica rota entre productos.
- Control de defectos en fabricacion de semiconductores y PCB: los mapas de pixel permiten senalar la region exacta del defecto (rayado, mancha, pieza faltante) para que un operario o un brazo robotico actue sobre la unidad.
- Verificacion de piezas textiles y de cuero: con AUPRO de 96,12 en MVTec AD, el modelo localiza rasgaduras y manchas en tejidos donde la variabilidad natural del material complica los umbrales fijos.
- Inspeccion de alimentos y agricultura: deteccion de magulladuras, cuerpos extranos o piezas deformadas en lineas de envasado, usando el score por parche para descartar unidades individuales.
- Auditoria de datasets de inspeccion: AFR puede usarse como referencia para etiquetar automaticamente imagenes normales y anomalas en nuevos dominios industriales, reduciendo el coste de anotacion manual.
- Investigacion en deteccion de anomalias: el codigo y los checkpoints permiten reproducir los resultados de MVTec AD, VisA y BTAD y servir de baseline para comparar metodos de flow-matching y diffusion en inspeccion visual.

## Benchmarks y rendimiento

Resultados publicados en la model card en configuracion multi-clase (medias por categoria). mAD es la media de I-AUROC, I-AP, I-F1max, P-AUROC, P-AP, P-F1max y AUPRO.

| Dataset | I-AUROC | P-AUROC | AUPRO | mAD (mascaras loose) | mAD (mascaras strict) |
|---|---|---|---|---|---|
| MVTec AD | 99,70 | 98,67 | 96,12 | 91,25 | 90,48 |
| VisA | 99,12 | 99,15 | 95,82 | 86,57 | 85,48 |
| BTAD | 97,36 | 98,41 | 82,07 | 88,61 | 88,17 |

No se han publicado en la informacion disponible comparaciones numericas directas con otros metodos (Dinomaly, INP-Former u otros) mas alla de la mencion a su protocolo de evaluacion de mascaras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con backbone DiT-B de 130,7 M y DINOv2 ViT-B/14 congelado, la inferencia cabe holgadamente en GPUs consumer de 8-12 GB, aunque el consumo exacto depende del tamano de lote y de la resolucion de 448 x 448.
- GPU recomendadas: cualquier GPU con soporte CUDA y al menos 8 GB de VRAM para lotes pequenos; A100/H100 no son necesarias para inferencia, pero aceleran el procesamiento por lotes en produccion.
- Cabe en GPU consumer: si, previsiblemente en RTX 3060/4060 en adelante; no confirmado en la model card.
- Opciones de despliegue: el codigo oficial del repositorio de GitHub (`python -m afr.features`, `afr.score`, `afr.evaluate`); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de vision).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos numericos de modelos comparables (por ejemplo Dinomaly o INP-Former, citados solo por su protocolo de evaluacion de mascaras). La siguiente tabla recoge lo que se puede afirmar con la informacion disponible.

| Modelo | Parametros | Contexto / entrada | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AFR | 130,7 M (DiT-B) + DINOv2 ViT-B/14 congelado | Imagenes 448 x 448 px | Flow-matching con ruido antittetico | MIT | Hugging Face + GitHub |
| Dinomaly | no disponible | no disponible | no disponible | no disponible | no disponible |
| INP-Former | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo especifico de vision para deteccion de anomalias: no genera texto, no razona, no soporta tool calling ni agentes.
- Requiere un checkpoint por dataset; no hay un modelo universal entrenado fuera de MVTec AD, VisA y BTAD.
- Depende de un extractor DINOv2 ViT-B/14 congelado, lo que anade coste de inferencia y requisitos de memoria no cuantificados en la model card.
- El rendimiento en dominios industriales distintos a los tres datasets evaluados no esta verificado; BTAD muestra un AUPRO notablemente inferior (82,07) al de MVTec AD y VisA.
- Los resultados son medias por categoria en configuracion multi-clase; el rendimiento por categoria individual puede variar y no se publica en la model card.
- Riesgo de falsos positivos en escenarios con alta variabilidad natural (iluminacion, texturas) no cuantificado; se recomienda calibracion de umbral por linea de produccion.
- Licencia MIT permite uso comercial, pero el autor no ofrece garantias ni soporte; la responsabilidad de validacion en produccion recae en el integrador.
- Sesgos conocidos: no documentados en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Vshayan3/AFR
- Articulo arXiv: https://arxiv.org/abs/2612.01546
- Codigo en GitHub: https://github.com/Vshayan/Antithetic-Flow-Matching
