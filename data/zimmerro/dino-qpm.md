# zimmerro/DINO-QPM

## Resumen
DINO-QPM es un adaptador de interpretabilidad ligero que se monta sobre un backbone DINOv2 ViT-B/14 con registros congelado (facebook/dinov2-with-registers-base). Lo desarrolla zimmerro y se publica bajo licencia Apache-2.0. Resuelve el problema de la clasificacion de imagenes de grano fino con explicabilidad global: cada clase queda justificada por cinco caracteristicas concretas que pueden localizarse en la imagen, en lugar de depender de mapas de calor posteriores al hecho.

El modelo es un ViT base (aproximadamente 86 M de parametros en el backbone, congelado) al que se anade un modulo MLP que proyecta cada embedding de parche a 512 caracteristicas, un pooling promedio y una capa QPM binaria y dispersa que selecciona 50 caracteristicas y asigna 5 a cada clase. Los checkpoints publicados ocupan unos 44 MB por adaptador y el repositorio completo 1,2 GB, incluyendo una copia de los pesos de DINOv2.

Es relevante porque la explicabilidad no se obtiene a posteriori: la seleccion de caracteristicas forma parte de la arquitectura. Acompanan al modelo dos articulos (arXiv:2604.07166 y arXiv:2612.18322, con publicacion en CVPR Workshops 2026) y un repositorio de codigo publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer ViT-B/14 con registros (DINOv2) congelado, adaptador MLP a 512 caracteristicas, pooling promedio y capa QPM binaria dispersa |
| Parametros totales | No disponible de forma desglosada; backbone ViT-B/14 de unos 86 M mas adaptador (~44 MB por checkpoint) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision; entrada por parches de 14x14) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de imagen; sin etiquetas de idioma) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (y config.yaml); backbone en .pth de PyTorch |

## Arquitectura y entrenamiento
DINO-QPM parte de un ViT-B/14 con cuatro tokens de registro (DINOv2), congelado durante todo el entrenamiento. Sobre el se situa un MLP que mapea cada embedding de parche a 512 caracteristicas; tras un promedio, una capa QPM (QPM layer) binaria y dispersa selecciona 50 caracteristicas y asigna cinco a cada clase. Esta estructura garantiza que las predicciones sean interpretables a nivel global: las cinco caracteristicas por clase son directamente inspeccionables y localizables en la imagen.

El entrenamiento tiene dos fases. Primero una fase densa (512 caracteristicas, todas usadas por cada clase) de 10 epocas con tamano de lote 32, AdamW sin planificador, tasa de aprendizaje 1e-3, decaimiento de pesos 7e-4, dropout final de 0,2 y lambda de diversidad 0,5. Despues una fase de ajuste fino de 25 epocas con tamano de lote 16, tasa de aprendizaje 5e-3, decaimiento 8e-4, dropout 0, lambda de diversidad 1 y regularizacion L1 (5 sobre mapas de caracteristicas, 1 sobre el vector de caracteristicas). Se entrenaron 5 semillas por dataset y, segun la model card, estos checkpoints son reproducciones: la agenda se acorto respecto al articulo (10 y 25 epocas frente a 40 y 50) y el lote de ajuste fino se redujo de 32 a 16.

## Capacidades
- Clasificacion de imagenes de grano fino: 200 clases en CUB-200-2011 y 196 en Stanford Cars.
- Explicabilidad global nativa: cinco caracteristicas seleccionadas por clase, localizables en la imagen.
- Interpretabilidad cuantificable: plausibilidad, SID@5 (suficiencia e independencia), independencia de clase, contrastividad y diversidad.
- Inferencia por linea de comandos y por API Python via `dino_qpm.hub.load_pretrained`.
- Capacidad de evaluacion integrada en el repositorio (`main.py evaluate` y `main.py inference`).
- No se declaran capacidades de vision generativa, deteccion, segmentacion densa, tool calling, agentes ni modo de razonamiento.

## Casos de uso
- Clasificacion de especies de aves en catalogos ornitologicos: el modelo distingue entre 200 clases de CUB-200-2011 y aporta cinco caracteristicas por especie que un biologo puede revisar visualmente para validar la prediccion.
- Reconocimiento de modelos de vehiculo en flotas o seguros: con 196 clases de Stanford Cars y una precision top-1 del 93,7 %, es util para triaje automatico de imagenes de vehiculos donde la trazabilidad de la decision importa.
- Auditoria de sistemas de vision en entornos regulados: la seleccion de caracteristicas hace que la explicacion sea parte del modelo, no un post-procesado opcional, lo que simplifica la documentacion de decisiones.
- Investigacion en explicabilidad (XAI): sirve como linea base reproducible para comparar metricas como SID@5, plausibilidad o contrastividad frente a metodos basados en mapas de calor.
- Desarrollo de adaptadores para dominios propios: al congelar DINOv2 y entrenar solo el adaptador, el coste de reentrenamiento para un dataset nuevo de grano fino es bajo.
- Control de calidad en industria con taxonomias cerradas: clasificacion de piezas o productos en categorias definidas, con atributos explicables que pueden conectarse a criterios de inspeccion.
- Prototipado academico: los checkpoints incluyen configuracion y sumas SHA256 por dataset, lo que facilita reproducir experimentos y comprobar integridad de los ficheros.

## Benchmarks y rendimiento
Datos declarados por el autor en el model-index y la model card (no verificados por terceros). Precision top-1 en test (%), media mas/menos desviacion estandar sobre 5 semillas:

| Modelo | CUB-200-2011 | Stanford Cars |
|---|---|---|
| DINO-QPM (fine-tuned), publicado | 88,4 ± 0,3 | 93,7 ± 0,1 |
| DINO-QPM (fine-tuned), articulo | 88,3 ± 0,3 | 94,0 ± 0,2 |
| Modelo denso, publicado | 80,7 ± 0,3 | 91,7 ± 0,2 |
| Modelo denso, articulo | 78,1 ± 0,3 | 92,9 ± 0,1 |

Metricas de interpretabilidad de los modelos ajustados, en %, medias sobre 5 semillas:

| Modelo | Plausibilidad CUB | SID@5 CUB | SID@5 Cars | Indep. clase CUB | Indep. clase Cars | Contrast. CUB | Contrast. Cars |
|---|---|---|---|---|---|---|---|
| DINO-QPM, publicado | 97,1 ± 0,2 | 92,0 ± 0,3 | 94,0 ± 0,1 | 93,9 ± 0,1 | 93,7 ± 0,1 | 99,8 ± 0,0 | 99,8 ± 0,0 |
| DINO-QPM, articulo | 95,0 ± 0,6 | 90,1 ± 0,0 | 91,7 ± 0,2 | 93,7 ± 0,1 | 93,7 ± 0,1 | 100,0 ± 0,0 | 100,0 ± 0,0 |

## Requisitos de hardware
- VRAM estimada: no disponible de forma explicita. El adaptador ocupa ~44 MB y el backbone ViT-B/14 con registros ronda los 86 M de parametros; la inferencia cabe holgadamente en cualquier GPU consumer con 4-6 GB de VRAM.
- GPU recomendadas: por confirmar con pruebas propias; para inferencia, una RTX 3060 o superior es suficiente; para entrenamiento del adaptador a lote 16-32, una RTX 4090 o una A100 acortan los tiempos.
- Cabe en GPU consumer: si, al tratarse de un ViT-B/14 con backbone congelado.
- Opciones de despliegue: el codigo oficial del repositorio (linea de comandos `main.py` y API Python); no se declaran integraciones con vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la informacion publicada.

## Comparativa con modelos similares

| Modelo | Backbone / parametros | Dataset y precision | Contexto de explicabilidad | Licencia |
|---|---|---|---|---|
| DINO-QPM | ViT-B/14 con registros congelado + adaptador (~44 MB) | CUB 88,4 / Cars 93,7 (top-1, 5 semillas) | 5 caracteristicas por clase, seleccion QPM binaria | Apache-2.0 |
| DINOv2 ViT-B/14 lineal (base) | ViT-B/14 con registros | No disponible en la informacion | Sin explicabilidad nativa | Apache-2.0 |
| Prototipos o ProtoPNet | CNNs tipo ResNet | No disponible en la informacion | Alto (prototipos por clase) | No disponible |
| CLIP (zero-shot) | ViT-B/32 o L/14 | No disponible en la informacion | Ninguna | MIT/Apache en partes |

## Limitaciones y advertencias
- Los checkpoints son reproducciones con agenda acortada: 10 epocas densas y 25 de ajuste fino (frente a 40 y 50 del articulo) y lote 16 (frente a 32).
- El articulo evaluo la configuracion principal sobre 15 semillas por un error, mientras que estos checkpoints usan 5.
- Las metricas del model-index figuran como `verified: false`: son declaraciones del autor, sin auditoria externa.
- El modelo esta entrenado y evaluado solo en CUB-200-2011 y Stanford Cars; no hay evidencia de generalizacion a otros dominios fuera de esos conjuntos.
- No se publican resultados en otros benchmarks ni comparativas con terceros.
- Al ser un clasificador cerrado, no responde a consultas abiertas ni genera texto; cualquier uso fuera de las 200 o 196 clases de los datasets dara predicciones espurias.
- La model card no detalla sesgos ni tasas de alucinacion; al tratarse de un clasificador, el riesgo principal es la confianza mal calibrada en clases no representadas.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda revisar las condiciones de los datasets originales (CUB-200-2011 y Stanford Cars) si se redistribuyen datos.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/zimmerro/DINO-QPM
- Articulo CVPR Workshops 2026: https://openaccess.thecvf.com/content/CVPR2026W/XAI4CV/html/Zimmermann_DINO-QPM_Adapting_Visual_Foundation_Models_for_Globally_Interpretable_Image_Classification_CVPRW_2026_paper.html
- Preprint arXiv:2604.07166: https://arxiv.org/abs/2604.07166
- Codigo: https://github.com/RobertZimm/DINO-QPM
- Archivo Zenodo: https://doi.org/10.5281/zenodo.24194857
- DINOv2 (facebookresearch): https://github.com/facebookresearch/dinov2
- Pesos del backbone: https://dl.fbaipublicfiles.com/dinov2/dinov2_vitb14/dinov2_vitb14_reg4_pretrain.pth
