# NTRanch/dino_v3_vit_l

## Resumen

DINOv3 ViT-L/16 es un codificador visual (vision encoder) desarrollado por Meta, distribuido originalmente en el repositorio `facebook/dinov3-vitl16-pretrain-lvd1689m`. Este repositorio concreto, `NTRanch/dino_v3_vit_l`, es un espejo (mirror) de esos pesos reempaquetados en el formato single-file `clip_vision` de ComfyUI, con el fichero `dino_v3_vit_l.safetensors`. No es un modelo nuevo ni un fine-tuning: es una re-serializacion del checkpoint oficial.

El modelo resuelve el problema de extraccion de caracteristicas visuales de proposito general. DINOv3 se entrena con auto-supervision (sin etiquetas) y produce embeddings densos utiles para clasificacion, segmentacion, deteccion y recuperacion, ademas de servir como backbone en pipelines generativos. Su relevancia practica en este repositorio es la compatibilidad directa con ComfyUI, lo que permite usarlo como codificador de vision en flujos de generacion de imagen.

La arquitectura es un Vision Transformer (ViT) con parches de 16x16 y variante Large (L). El checkpoint corresponde al preentrenamiento sobre el dataset LVD-1689M. El repositorio ocupa 1.2 GB y el fichero safetensors pesa 1.212.559.776 bytes, con 415 tensores en su tabla.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (ViT-L/16), parches 16x16 |
| Parametros totales | no disponible (variante ViT-L; cifra exacta no indicada en la informacion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de vision, sin contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos en safetensors de precision original; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | no aplica (codificador visual, sin capacidades linguisticas) |
| Licencia | DINOv3 License (Meta) |
| Formato de pesos | safetensors (single-file `clip_vision` de ComfyUI) |

## Arquitectura y entrenamiento

Arquitectura Vision Transformer de tipo Large con patch size 16. El preentrenamiento es auto-supervisado mediante el metodo DINOv3 sobre el dataset LVD-1689M (1.689 millones de imagenes, segun la nomenclatura del checkpoint). No se documentan en la informacion proporcionada detalles sobre numero de tokens de entrenamiento, composicion del dataset, ni fases de RLHF/DPO (no aplicables a un encoder auto-supervisado).

La innovacion principal del linaje DINOv3 es producir caracteristicas visuales densas de alta calidad sin supervision, con buena transferencia a tareas downstream. En este repositorio el unico cambio tecnico respecto al checkpoint oficial es el reempaquetado: la tabla de tensores (415 tensores con nombres, dtypes, formas y offsets) es identica al fichero oficial, y muestras de payload comparadas byte a byte coinciden. La unica diferencia es la serializacion de cabecera (1.212.559.776 frente a 1.212.559.808 bytes).

## Capacidades

- Extraccion de caracteristicas visuales densas (embeddings por parche y globales).
- Base para clasificacion de imagenes, segmentacion semantica y deteccion por transferencia.
- Recuperacion de imagenes por similitud (image retrieval) mediante embeddings.
- Uso como codificador de vision (`clip_vision`) en pipelines de ComfyUI.
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso.
- No tiene capacidades multilingues (no procesa lenguaje).
- No es un modelo generativo de imagen por si mismo; actua como encoder en un pipeline mayor.

## Casos de uso

- Codificador de vision en ComfyUI: cargar `dino_v3_vit_l.safetensors` como nodo `clip_vision` para condicionar modelos de generacion de imagen; el formato single-file esta pensado exactamente para este flujo.
- Segmentacion semantica por transferencia: congelar el encoder y entrenar una cabeza ligera sobre las caracteristicas densas para separar regiones en imagenes medicas o de satelite.
- Recuperacion visual: indexar embeddings globales de un catalogo de imagenes y servir busqueda por similitud en un motor vectorial.
- Clasificacion de imagenes con pocas etiquetas: usar los embeddings como entrada a un clasificador lineal o k-NN cuando no hay presupuesto para entrenar desde cero.
- Control de calidad industrial: extraer caracteristicas de imagenes de producto y detectar anomalias por distancia respecto a la distribucion de referencia.
- Backbone en investigacion de representacion visual: evaluar transferencia a tareas downstream o comparar contra otros encoders (CLIP, SigLIP) en experimentos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card de este mirror no incluye metricas y no se aportan cifras del checkpoint oficial.

## Requisitos de hardware

- El fichero pesa 1.2 GB; la VRAM de inferencia depende de la precision (fp32/fp16/bf16) y del tamano de lote y resolucion de entrada, no documentados aqui.
- GPU recomendadas: no disponibles de forma especifica; un encoder ViT-L cabe en GPUs consumer modernas con precision reducida, pero no se aportan cifras verificadas.
- Cabe en GPU consumer: probable en fp16/bf16 con lotes pequenos, sin datos confirmados.
- Despliegue: ComfyUI (formato nativo de este fichero); otros runners (PyTorch, ONNX, TensorRT) requeririan conversion no documentada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv3 ViT-L/16 (este mirror) | ViT-L (cifra no indicada) | no aplica | no disponible | DINOv3 License | Hugging Face (mirror) |
| DINOv3 ViT-L/16 oficial (Meta) | ViT-L | no aplica | no disponible | DINOv3 License | Hugging Face (facebook/) |
| Alternativas de encoder visual (CLIP, SigLIP) | no disponible | no aplica | no disponible | varian | Hugging Face |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no soporta tool calling.
- Es un mirror no oficial; la procedencia se documenta como identica al checkpoint de Meta, pero la responsabilidad de verificacion recae en el usuario.
- La licencia DINOv3 License impone condiciones especificas de uso y redistribucion; revisar `LICENSE.md` antes de uso comercial.
- El reempaquetado single-file puede no ser compatible con cargadores que esperen el formato original multi-fichero.
- No se documentan sesgos, tasas de alucinacion (no aplica a un encoder) ni limitaciones de idioma.
- Sin benchmarks publicados en esta ficha, no se puede avalar su rendimiento frente a alternativas.

## Enlaces

- Repositorio del mirror: https://huggingface.co/NTRanch/dino_v3_vit_l
- Checkpoint oficial: https://huggingface.co/facebook/dinov3-vitl16-pretrain-lvd1689m
- Licencia DINOv3: https://github.com/facebookresearch/dinov3/blob/main/LICENSE.md
- Repositorio DINOv3 (Meta): https://github.com/facebookresearch/dinov3
