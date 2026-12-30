# OIST-MLDS-Unit/phijepa-vitl16

## Resumen

PhiJEPA ViT-L/16 es un encoder de vision preentrenado mediante aprendizaje autosupervisado por el autor OIST-MLDS-Unit, publicado junto al articulo *PhiJEPA: Robust Visual Representations for World Models via Denoising Latent Predictions* (arXiv:2611.27516). El modelo sigue el paradigma JEPA (Joint Embedding Predictive Architecture) y esta pensado para extraer representaciones visuales robustas utilizables como backbone en modelos del mundo y tareas de vision por computador.

La arquitectura es un Vision Transformer de tamano Large con parches de 16x16 (24 bloques, anchura 1024, 303 millones de parametros en el encoder). El pipeline declarado en Hugging Face es `image-feature-extraction`: el checkpoints principal contiene el encoder EMA teacher, el predictor CA3 y una cabeza CA1, mientras que el archivo `phijepa-vitl16-encoder.pth` aisla el encoder teacher, que es el que se emplea en todas las evaluaciones.

Su relevancia radica en que anade al esquema Simple I-JEPA dos vistas corrompidas fotometricamente de forma independiente y una etapa adicional de prediccion (CA1) que mapea las predicciones del predictor a los tokens del profesor sobre la imagen limpia, lo que segun el articulo mejora la transferencia a segmentacion lineal y clasificacion con sonda atentiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16), JEPA con encoder estudiante/EMA teacher, predictor CA3 y cabeza CA1 |
| Parametros totales | 303 millones en el encoder ViT-L/16 (el checkpoint completo incluye ademas student, teacher, predictor y CA1) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica: vision por parches, cualquier tamano de imagen divisible por 16 |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; se recomienda bf16 en inferencia) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidades linguisticas) |
| Licencia | oist-license (licencia propietaria "other", enlace en el repositorio) |
| Formato de pesos | `.pth` (checkpoints de PyTorch, `state_dict` con campo `model` y `config`, float32) |

## Arquitectura y entrenamiento

PhiJEPA ViT-L/16 es un encoder ViT con 24 bloques, anchura 1024 y parches de 16x16. El metodo parte de Simple I-JEPA (un solo encoder) y anade dos etapas de prediccion: el estudiante codifica un contexto disperso (25 % de los parches) de la imagen bajo una corrupcion fotometrica aleatoria; el predictor CA3 (4 bloques, 16 cabezas) predice los tokens del profesor EMA de los parches objetivo bajo una corrupcion independiente; y la cabeza CA1 (MLP token a token con anchura oculta 2048) mapea cada prediccion de CA3 a los tokens del profesor sobre la imagen limpia.

El entrenamiento se realizo sobre el conjunto de entrenamiento de ImageNet-1K (sin etiquetas) a 224 px durante 400 epocas, con 40 epocas de calentamiento y decaimiento coseno, `RandomResizedCrop(0.2, 1)` con volteo horizontal. Se uso tamano de lote efectivo 8192 (256 x 8 de acumulacion x 4 GPU), optimizador AdamW (0.9, 0.95) con weight decay 0.1, clipping de gradiente 1.0, lr base 7.5e-5 (pico 2.4e-3), momentum del profesor 0.996/0.999/0.9999 en tres fases, probabilidad de corrupcion p=1 y peso de la perdida CA1 de 0.5. El entrenamiento se ejecuto en bf16 (predictor en fp32) sobre 4 H100. El checkpoint publicado corresponde a la epoca 399.

## Capacidades

- Extraccion de caracteristicas visuales densas: devuelve tokens por parche `[B, (H/16)(W/16), 1024]` tras la LayerNorm final, para imagenes de cualquier resolucion divisible por 16.
- Aprendizaje autosupervisado con caracteristicas congeladas que muestran buena transferencia a segmentacion lineal y clasificacion con sonda atentiva.
- Base para modelos del mundo visuales (world models) segun la motivacion del articulo.
- No soporta generacion de texto, tool calling, agentes, razonamiento simbolico ni capacidades multilingues.
- No incluye cabezas de clasificacion, deteccion ni segmentacion entrenadas: solo codificacion de caracteristicas.
- Permite extraer tambien el predictor CA3 y la cabeza CA1 si se carga el checkpoint completo `phijepa-vitl16.pth`.

## Casos de uso

- Segmentacion semantica con cabezas lineales: las caracteristicas congeladas del encoder alcanzan 74,7 mIoU en VOC y 35,4 mIoU en ADE20K a 448 px, por lo que es un backbone listo para entrenar cabezas lineales baratas sobre datos propios.
- Clasificacion de imagenes con sonda atentiva: alcanza 79,1 % top-1 en ImageNet con el protocolo de sonda atentiva, util para clasificar dominios especificos con pocas etiquetas.
- Modelos del mundo y planificacion visual: el articulo presenta PhiJEPA como base para representaciones robustas de mundo, adecuado para pipelines de aprendizaje por refuerzo basado en modelo donde se necesitan embeddings estables frente a cambios de iluminacion o color.
- Recuperacion por similitud visual: los tokens por parche permiten construir indices vectoriales para busqueda de imagenes y retrieval semantico a nivel de region.
- Preentrenamiento para dominios medicos o industriales: como encoder congelado, sirve de inicializacion para tareas donde el etiquetado es escaso, aprovechando sus representaciones autosupervisadas.
- Investigacion en aprendizaje autosupervisado: el checkpoint completo (student, teacher, predictor y CA1) permite reproducir el pipeline de PhiJEPA y estudiar variantes del predictor o de la corrupcion.

## Benchmarks y rendimiento

Resultados reportados en el articulo con caracteristicas congeladas del ultimo bloque. VOC y ADE20K: segmentacion lineal (BatchNorm + cabeza lineal) sobre caracteristicas de imagen completa a 448 px, mIoU en validacion. ImageNet: sonda atentiva, top-1.

| Modelo | Preentrenamiento | VOC mIoU | ADE20K mIoU | ImageNet atentivo (%) |
|---|---|---|---|---|
| PhiJEPA ViT-B/16 | 400 ep., 1 bloque predictor | 69,3 | 30,7 | 75,6 |
| PhiJEPA ViT-L/16 (este modelo) | 400 ep., 4 bloques predictor | 74,7 | 35,4 | 79,1 |
| PhiJEPA ViT-H/16 | 400 ep., 4 bloques predictor | 75,9 | 36,7 | 80,5 |

El autor indica que no habia checkpoints publicos de I-JEPA ni DSeq-JEPA en ViT-L/16 entrenados en ImageNet-1K, por lo que la comparacion con esos metodos se realiza solo a nivel ViT-B y ViT-H.

## Requisitos de hardware

- El encoder ViT-L/16 en float32 ocupa unos 1,2 GB en disco; en memoria de GPU, aproximadamente 1,2 GB de pesos mas activaciones segun el tamano del lote y la resolucion.
- El checkpoint completo `phijepa-vitl16.pth` pesa 2,7 GB y contiene student, teacher, predictor y CA1, por lo que duplica el consumo de memoria si se carga entero.
- Cabe en GPU de consumo: una RTX 4090 (24 GB) o una RTX 3090 ejecutan inferencia en bf16 con lotes de decenas de imagenes a 224 px; tambien en GPUs de 12-16 GB con lotes pequenos.
- Para entrenamiento de cabezas lineales o sonda atentiva sobre caracteristicas cacheadas se recomienda A100 40/80 GB o H100, y el preentrenamiento completo se realizo en 4 H100 con bf16.
- Opciones de despliegue: PyTorch y torchvision con el paquete `phijepa` del repositorio; no se publican conversiones a GGUF, ONNX ni integraciones con vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput no disponibles en la informacion proporcionada; dependen del tamano de imagen, ya que el encoder admite resoluciones arbitrarias divisibles por 16.

## Comparativa con modelos similares

| Modelo | Parametros encoder | Contexto/resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| PhiJEPA ViT-L/16 | 303M | Cualquier tamano divisible por 16 | VOC 74,7 mIoU; ADE20K 35,4 mIoU; IN 79,1 % | oist-license | HF, `.pth` |
| PhiJEPA ViT-B/16 | no disponible (modelo pequeno de la familia) | Igual | VOC 69,3; ADE20K 30,7; IN 75,6 | oist-license | HF, `.pth` |
| PhiJEPA ViT-H/16 | no disponible (modelo grande de la familia) | Igual | VOC 75,9; ADE20K 36,7; IN 80,5 | oist-license | HF, `.pth` |
| I-JEPA ViT-L/16 | no disponible en la informacion | no disponible | No comparable en el articulo a ViT-L (sin checkpoint publico) | no disponible | no disponible |
| DSeq-JEPA ViT-L/16 | no disponible en la informacion | no disponible | No comparable en el articulo a ViT-L (sin checkpoint publico) | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia "oist-license" (categoria `other`): es necesario revisar el enlace en GitHub para conocer las condiciones de uso comercial antes de desplegar en produccion.
- Los pesos se entrenaron con ImageNet-1K; el autor advierte de que los usuarios deben cumplir tambien las condiciones de acceso de ImageNet.
- El modelo solo produce caracteristicas visuales; no genera texto, etiquetas ni cajas, y carece de cabezas entrenadas para tareas concretas.
- Al ser un metodo autosupervisado sin etiquetas, las representaciones pueden heredar sesgos del conjunto ImageNet-1K y de la distribucion de las corrupciones fotometricas empleadas en el entrenamiento.
- Los checkpoints se publican en float32 y en `.pth`, sin versiones cuantizadas ni formatos de despliegue estandar; sera necesario convertirlos para usarlos con motores de inferencia optimizados.
- El articulo no publica comparativa directa con I-JEPA ni DSeq-JEPA en ViT-L/16 por falta de checkpoints publicos, por lo que las cifras de rendimiento relativo a esos metodos no estan disponibles.
- No se reportan resultados de robustez especifica frente a distribuciones fuera de dominio mas alla de lo indicado en el articulo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OIST-MLDS-Unit/phijepa-vitl16
- Modelo ViT-B/16: https://huggingface.co/OIST-MLDS-Unit/phijepa-vitb16
- Modelo ViT-H/16: https://huggingface.co/OIST-MLDS-Unit/phijepa-vith16
- Codigo: https://github.com/oist/PhiJEPA
- Licencia: https://github.com/oist/PhiJEPA/blob/main/LICENSE
- Articulo: https://arxiv.org/abs/2611.27516
