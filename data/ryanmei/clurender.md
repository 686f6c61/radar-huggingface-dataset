# RyanMei/clurender

## Resumen

CluRender es un metodo de aprendizaje autosupervisado para nubes de puntos 3D que combina clustering y renderizado neuronal. Este repositorio de Hugging Face, publicado por RyanMei, contiene los encoders DGCNN preentrenados con dicho metodo sobre ShapeNetCore, tal como se describe en el articulo "Unsupervised Point Cloud Representation Learning by Clustering and Neural Rendering" (IJCV 2024). No se trata de un modelo de lenguaje, sino de un backbone de vision 3D orientado a extraccion de caracteristicas.

El modelo resuelve el problema de aprender representaciones utiles de nubes de puntos sin etiquetas, un escenario habitual en vision 3D donde anotar datos es costoso. Para ello agrupa los puntos en clusters y entrena un decodificador que renderiza vistas 2D (RGB o caracteristicas DINOv2) a partir de las representaciones aprendidas, comparando la reconstruccion con las vistas reales mediante una perdida de Wasserstein segmentada.

Es relevante para investigadores que necesiten un encoder 3D preentrenado listo para tareas downstream como clasificacion, segmentacion o deteccion sobre nubes de puntos, con pesos publicados en formato PyTorch y dos variantes de preentrenamiento. El repositorio no incluye pesos en safetensors ni GGUF, y no dispone de pipeline de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DGCNN (Dynamic Graph CNN) como encoder, con decodificadores U-Net point-transformer o MLP por punto |
| Parametros totales | no disponible (el encoder se instancia con `emb_dims=1024, k=20`) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada de 1024 puntos por nube, 4 vistas de 256 x 256 px en preentrenamiento |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (modelo de vision 3D) |
| Licencia | no disponible |
| Formato de pesos | `.pth` (state dict de PyTorch) junto a `config.json` |

## Arquitectura y entrenamiento

El encoder es una DGCNN que procesa nubes de puntos de dimension B x 3 x N y devuelve caracteristicas globales y por punto. El preentrenamiento sigue el paradigma de CluRender: los puntos se agrupan en 64 clusters y un decodificador renderiza vistas 2D que se comparan con las vistas reales mediante una perdida de Wasserstein segmentada con 128 proyecciones. Se emplean 1024 puntos muestreados por farthest point sampling y 4 vistas de 256 x 256 pixeles.

Se publican dos variantes. En `dgcnn-rgb-ep100` el decodificador es una U-Net con point-transformer que colorea los puntos y se compara con vistas RGB. En `dgcnn-dino-ep100` el decodificador es un MLP por punto que predice un vector de 64 dimensiones, proyectado sobre la rejilla de parches y comparado con caracteristicas de parche de DINOv2 ViT-B/14 reducidas por PCA a 64 dimensiones. El entrenamiento uso AdamW con learning rate 0.001 decaido por 0.7 cada 20 epocas y batch de 32 sobre 4 GPUs; en la variante RGB, de la epoca 45 a 100 se uso 2 GPUs con el mismo batch total y desde la epoca 57 se redujeron iteraciones de Sinkhorn (1000) y proyecciones (64), ademas de activar TF32. Los datos son mallas de ShapeNetCore v2 excluyendo los objetos de test de ShapeNetPart, renderizadas con `prepare_shapenet.py`, distintas de las del articulo original.

## Capacidades

- Extraccion de caracteristicas globales de nubes de puntos 3D para clasificacion.
- Extraccion de caracteristicas por punto para segmentacion semantica o de partes.
- Aprendizaje de representaciones sin etiquetas (autosupervisado), util como inicializacion para fine-tuning.
- Dos objetivos de preentrenamiento: renderizado RGB y destilacion de caracteristicas DINOv2.
- No soporta tool calling, agentes, texto, vision 2D ni audio.
- No dispone de capacidades multilingues (no procesa lenguaje).

## Casos de uso

- Clasificacion de objetos 3D: usar las caracteristicas globales con un SVM lineal o una cabeza ligera, como en la evaluacion ModelNet40 del autor, para catalogar mallas o escaneos.
- Segmentacion semantica de nubes de puntos: aprovechar las caracteristicas por punto como entrada a un decodificador de segmentacion tras fine-tuning.
- Inicializacion de modelos 3D con pocas etiquetas: partir de los pesos preentrenados y ajustar con un conjunto reducido en dominios como robotica o inspeccion industrial.
- Preprocesado en pipelines de vision 3D: generar embeddings de nubes de puntos para busqueda por similitud o clustering de activos 3D.
- Investigacion en aprendizaje autosupervisado: reproducir o comparar el metodo CluRender frente a otros esquemas de preentrenamiento 3D.
- Destilacion de caracteristicas 2D a 3D: emplear la variante DINOv2 como base para experimentos de transferencia entre modalidades.

## Benchmarks y rendimiento

| Variante | Clustering | Objetivo de renderizado | Decodificador | Epocas | ModelNet40 SVM (exactitud, %) |
|---|---|---|---|---|---|
| `dgcnn-rgb-ep100` | si | vistas RGB | U-Net point-transformer | 100 | 91.1 |
| `dgcnn-dino-ep100` | si | mapas de caracteristicas DINOv2 | MLP por punto | 100 | 91.7 |

La metrica corresponde a un SVM lineal (C = 0.002) sobre caracteristicas globales congeladas de 1024 puntos, estandarizadas con media y desviacion tipica del split de entrenamiento, ajustado sobre el split oficial de entrenamiento y evaluado sobre el de test. El autor advierte que las puntuaciones difieren de las del articulo porque las renderizaciones no son las mismas.

## Requisitos de hardware

- Inferencia del encoder DGCNN: ligera en comparacion con modelos de lenguaje; cabe en GPU consumer (por ejemplo, RTX 3060 o superior) para lotes moderados de 1024 puntos.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA; para entrenamiento con 4 vistas y batch 32 se usaron 4 GPUs en el preentrenamiento original.
- Despliegue: al ser un state dict de PyTorch, se carga con `torch.load` y las clases del repositorio de GitHub; no hay soporte documentado en vLLM, llama.cpp, Ollama ni TGI (no aplican a vision 3D).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto/entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| CluRender (este repo) | DGCNN autosupervisado | no disponible | 1024 puntos | 91.1-91.7 % ModelNet40 SVM | no disponible | Pesos `.pth` en HF |
| PointContrast | PointNet++/ResNet autosupervisado | no disponible | nubes de puntos | no disponible en esta ficha | no disponible | Pesos publicos |
| Point-BERT | Transformer autosupervisado | no disponible | nubes de puntos | no disponible en esta ficha | no disponible | Pesos publicos |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa numerica rigurosa con alternativas.

## Limitaciones y advertencias

- Modelo de vision 3D: no procesa texto ni imagenes 2D de forma nativa; no es un modelo generativo de lenguaje.
- Las puntuaciones publicadas no coinciden con las del articulo por diferencias en las renderizaciones de ShapeNetCore.
- La licencia no esta indicada, lo que impide confirmar el uso comercial; conviene contactar con el autor antes de usarlo en produccion.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por la comunidad ni mantenimiento.
- El encoder debe cargarse con las clases del repositorio de GitHub; no hay integracion con `transformers` ni pipeline de Hugging Face.
- Riesgo de sesgo hacia las categorias y geometrias de ShapeNetCore, con posible degradacion en escaneos reales o dominios distintos.
- No hay informacion sobre cuantizacion ni formatos optimizados para despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/RyanMei/clurender
- Codigo: https://github.com/gfmei/clurender
- Articulo (IJCV 2024): https://doi.org/10.1007/s11263-024-02027-5
