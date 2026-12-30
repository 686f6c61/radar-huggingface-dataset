# OIST-MLDS-Unit/phijepa-vith16

## Resumen
PhiJEPA ViT-H/16 es un codificador visual auto-supervisado desarrollado por OIST-MLDS-Unit (Unidad de Aprendizaje Automatico y Ciencia de Datos del Instituto de Ciencia y Tecnologia de Okinawa). Se trata del modelo de mayor tamano de la familia PhiJEPA, presentada en el articulo arXiv:2611.27516, y su proposito es aprender representaciones visuales robustas para modelos del mundo (world models) mediante prediccion latente con eliminacion de ruido.

El metodo parte de Simple I-JEPA (Joint-Embedding Predictive Architecture con un unico codificador) y anade vistas corrompidas y dos etapas de prediccion: un predictor CA3 que predice los tokens del profesor EMA sobre parches objetivo bajo una corrupcion independiente, y una cabeza CA1 (MLP de dos capas token a token) que mapea esa prediccion a los tokens de la imagen limpia. El resultado son caracteristicas visuales mas robustas que las de I-JEPA o DSeq-JEPA, con mejoras notables en segmentacion lineal sobre VOC y ADE20K.

Es relevante ahora porque ofrece un codificador ViT-H/16 de 631M de parametros, entrenado solo con el conjunto de entrenamiento de ImageNet-1K sin etiquetas (400 epocas a 224 px), con pesos publicados en formato PyTorch y un protocolo de evaluacion congelado reproducido frente a checkpoints publicos de I-JEPA y DSeq-JEPA. El repositorio ocupa 8,0 GB e incluye el codificador EMA (2,5 GB) y el modelo completo (5,5 GB).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-H/16 (32 bloques, ancho 1280, parches de 16 px); predictor de 4 bloques y 16 cabezas; cabeza CA1 MLP token a token de ancho oculto 2048 |
| Parametros totales | 631M en el codificador; modelo completo (estudiante, profesor EMA, predictor y CA1) no detallado en la informacion disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica; entrada de imagen de cualquier tamano divisible por 16 (16x16 tokens por parche); entrenado a 224 px, evaluado a 448 px |
| Tipos de cuantizacion | no disponible (pesos en float32) |
| Idiomas soportados | no disponible (modelo de vision, sin capacidad de texto) |
| Licencia | oist-license (licencia "other", enlace a github.com/oist/PhiJEPA/blob/main/LICENSE) |
| Formato de pesos | PyTorch (.pth) con diccionario `{"model": state_dict, "config": {...}}` en float32 |

## Arquitectura y entrenamiento
PhiJEPA ViT-H/16 es un transformer de vision con 32 bloques y dimension de 1280 (arquitectura `vit_huge_patch16`), que procesa imagenes mediante parches de 16x16 pixeles y devuelve tokens por parche de dimension 1280 tras la LayerNorm final. Sobre ese codificador se anaden un predictor CA3 de 4 bloques con 16 cabezas y una cabeza CA1, un MLP token a token de dos capas con ancho oculto 2048. El entrenamiento es auto-supervisado al estilo JEPA: el estudiante codifica un contexto disperso (25 % de los parches) de una imagen con corrupcion fotometrica aleatoria, el predictor CA3 predice los tokens del profesor EMA de los parches objetivo bajo otra corrupcion independiente y CA1 traduce esa prediccion a los tokens del profesor sobre la imagen limpia. La probabilidad de corrupcion es p = 1 y el peso de la perdida de CA1 es 0,5.

El preentrenamiento uso unicamente las imagenes de entrenamiento de ImageNet-1K sin etiquetas, a 224 px, con `RandomResizedCrop(0.2, 1)` y volteo horizontal. Se entrenaron 400 epocas con 40 de calentamiento y decaimiento coseno, batch efectivo de 8192 (128 x 16 de acumulacion x 4 GPU), tasa base 3,75e-5 con pico 1,2e-3 escalada como base x batch / 256, optimizador AdamW (0,9, 0,95) con weight decay 0,1 y recorte de gradiente 1,0. La media movil del profesor uso momentos 0,999, 0,9995 y 0,9999 en la primera mitad, el tercer cuarto y el ultimo cuarto de las actualizaciones respectivamente. Se entreno con autocast en bf16 (predictor en fp32) en 4 H100.

## Capacidades
- Extraccion de caracteristicas visuales por parche: devuelve tensores [B, (H/16)(W/16), 1280] listos para clasificacion, segmentacion o recuperacion con cabezas congeladas
- Representaciones auto-supervisadas sin etiquetas, adecuadas como backbone para tareas densas (segmentacion semantica) y de clasificacion
- Evaluacion con protocolo de sonda lineal (BatchNorm + cabeza lineal) en VOC y ADE20K a 448 px, y sonda atencional en ImageNet-1K
- Acepta imagenes de cualquier resolucion divisible por 16, con normalizacion media/desvio de ImageNet
- Soporte de carga parcial (solo codificador EMA) o completa (estudiante, profesor, predictor y CA1)
- No dispone de generacion de texto, razonamiento simbolico, tool calling, capacidades de agente ni multilingues: es un modelo puramente visual
- No incluye modo de pensamiento ni modularidades de audio o video en la informacion disponible

## Casos de uso
- Segmentacion semantica con backbone congelado: el codificador ViT-H/16 alcanza 75,9 mIoU en VOC y 36,7 mIoU en ADE20K con una cabeza lineal sobre caracteristicas a 448 px, por lo que sirve como extractor fijo en pipelines de segmentacion sin reentrenar el backbone.
- Clasificacion de imagenes con sonda atencional: con 80,5 % top-1 en ImageNet mediante attentive probe, es adecuado cuando se quiere evaluar o reutilizar un backbone preentrenado sin ajuste fino completo.
- Modelos del mundo y planificacion visual: el diseno JEPA con prediccion latente y eliminacion de ruido busca representaciones robustas para world models, de modo que el codificador puede usarse como modulo de percepcion en agentes que planifican en espacio latente.
- Recuperacion de imagenes por similitud: los tokens por parche de 1280 dimensiones permiten indexar caracteristicas densas y construir sistemas de busqueda visual con distancias coseno o cabezas ligeras.
- Investigacion en aprendizaje auto-supervisado: el checkpoint completo (estudiante, profesor EMA, predictor CA3 y CA1) permite reproducir el metodo, estudiar la dinamica EMA o comparar variantes de corrupcion sin reentrenar desde cero.
- Deteccion y tareas densas con backbone preentrenado: al aceptar resoluciones arbitrarias divisibles por 16, puede integrarse en detectores o segmentadores que requieren mapas de caracteristicas a distintas escalas.
- Transferencia a dominios con pocas etiquetas: las representaciones congeladas reducen la necesidad de datos etiquetados, util en escenarios industriales o cientificos donde solo se dispone de unas pocas anotaciones por clase.

## Benchmarks y rendimiento

Resultados publicados en el articulo con caracteristicas congeladas del ultimo bloque. VOC y ADE20K: segmentacion lineal (BatchNorm + cabeza lineal) sobre caracteristicas de imagen completa a 448 px, mIoU en validacion. ImageNet: sonda atencional, top-1.

| Modelo | Preentrenamiento | VOC mIoU | ADE20K mIoU | ImageNet sonda atencional (%) |
|---|---|---|---|---|
| PhiJEPA ViT-B/16 | 400 ep., 1 bloque predictor | 69,3 | 30,7 | 75,6 |
| PhiJEPA ViT-L/16 | 400 ep., 4 bloques predictor | 74,7 | 35,4 | 79,1 |
| PhiJEPA ViT-H/16 (este modelo) | 400 ep., 4 bloques predictor | 75,9 | 36,7 | 80,5 |
| I-JEPA ViT-H/14 | checkpoint publico, 300 ep. | 68,5 | 30,9 | 80,3 |
| DSeq-JEPA ViT-H/14 | checkpoint publico | 68,9 | 32,5 | 80,6 |

Nota: I-JEPA y DSeq-JEPA ViT-H/14 usan parches de 14 px y se evaluaron con los mismos protocolos en el articulo.

## Requisitos de hardware
- VRAM estimada para inferencia del codificador ViT-H/16: con 631M de parametros en float32 los pesos ocupan unos 2,5 GB; en bf16/fp16 aproximadamente 1,3 GB, mas activaciones segun resolucion y tamano de lote (no se publican cifras estimatorias detalladas)
- GPU recomendadas: el entrenamiento del articulo uso 4 x H100 con bf16; para inferencia son recomendables A100, H100 o L40S por su memoria y ancho de banda
- Cabe en GPU de consumo: no hay datos publicados, pero un codificador de 631M en bf16 (aprox. 1,3 GB de pesos) es compatible con GPUs de 12 GB o mas si se reduce el tamano de lote y la resolucion; con el modelo completo (5,5 GB en float32) se necesitan GPUs de 16 GB o superiores
- Opciones de despliegue: PyTorch y torchvision junto con el paquete `phijepa` del repositorio de GitHub; no se documentan integraciones con vLLM, llama.cpp, Ollama, TGI ni exportaciones ONNX/TensorRT en la informacion disponible
- Latencia y throughput: no disponibles en la informacion proporcionada

## Comparativa con modelos similares

| Modelo | Parametros (codificador) | Parche | Preentrenamiento | VOC mIoU | ADE20K mIoU | ImageNet sonda atencional (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|---|---|
| PhiJEPA ViT-H/16 | 631M | 16 px | ImageNet-1K, 400 ep. | 75,9 | 36,7 | 80,5 | oist-license | Pesos publicos en HF |
| I-JEPA ViT-H/14 | no detallado | 14 px | ImageNet-1K, 300 ep. | 68,5 | 30,9 | 80,3 | no disponible | Checkpoint publico |
| DSeq-JEPA ViT-H/14 | no detallado | 14 px | ImageNet-1K | 68,9 | 32,5 | 80,6 | no disponible | Checkpoint publico |
| PhiJEPA ViT-L/16 | no disponible | 16 px | ImageNet-1K, 400 ep. | 74,7 | 35,4 | 79,1 | oist-license | Pesos publicos en HF |

La ventaja de PhiJEPA ViT-H/16 frente a I-JEPA y DSeq-JEPA ViT-H/14 se concentra en tareas densas (diferencias de +7,0 y +6,8 mIoU en VOC; +5,8 y +4,2 mIoU en ADE20K), mientras que en clasificacion con sonda atencional las cifras son cercanas (80,5 frente a 80,3 y 80,6).

## Limitaciones y advertencias
- Sesgos: el preentrenamiento usa exclusivamente ImageNet-1K, con las clases y distribuciones de esa base de datos; no se documentan analisis de sesgo ni evaluaciones fuera de dominio
- Riesgo de alucinacion: no aplica generacion de texto, pero las representaciones pueden no ser fiables en dominios visuales muy alejados de ImageNet
- Contexto e idioma: modelo solo visual, sin soporte de texto ni idiomas; las capacidades multilingues no aplican
- Licencia: la licencia oist-license debe consultarse antes de cualquier uso comercial; el autor solo enlaza a la licencia en el repositorio de GitHub y no detalla terminos en la model card
- Datos de acceso: al haberse entrenado con ImageNet-1K, el usuario debe cumplir tambien las condiciones de acceso de ImageNet
- Estado del arte limitado: la model card no publica resultados de deteccion (COCO), recuperacion ni transferencia fuera de ImageNet, por lo que el rendimiento en esas tareas no esta verificado
- Formato de pesos: solo PyTorch (.pth) en float32; no hay versiones GGUF, safetensors, ONNX ni cuantizadas publicadas
- Advertencia de despliegue: el uso requiere instalar el paquete `phijepa` del repositorio y cargar el state dict manualmente; no se documentan integraciones con servidores de inferencia estandar

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OIST-MLDS-Unit/phijepa-vith16
- Variante ViT-B/16: https://huggingface.co/OIST-MLDS-Unit/phijepa-vitb16
- Variante ViT-L/16: https://huggingface.co/OIST-MLDS-Unit/phijepa-vitl16
- Articulo (arXiv): https://arxiv.org/abs/2611.27516
- Codigo en GitHub: https://github.com/oist/PhiJEPA
- Licencia: https://github.com/oist/PhiJEPA/blob/main/LICENSE
