# tianhanxu/zipp-commercial

## Resumen
ZIPP-Commercial es un checkpoint del modulo de refinamiento ZIPP (ZIPP: Fast and Pixel-Precise Refinement of 3D Reconstructions), desarrollado por Tianhan Xu y Tatsuya Harada. No es un modelo autonomo de reconstruccion 3D: refina la salida de un modelo feed-forward de Structure-from-Motion (SfM) hasta precision de pixel y devuelve camaras y nubes de puntos dispersas. Se publica como variante con licencia MIT para uso comercial, pensada para emparejarse con backends feed-forward que tambien permitan uso comercial, como VGGT-1B-Commercial de Meta.

El problema que resuelve es la falta de precision geometrica de los modelos feed-forward de reconstruccion 3D: partiendo de la prediccion inicial de VGGT-1B-Commercial, ZIPP eleva el AUC de pose en ETH3D (AUC@1, modo `--hr`) del 5,6 % al 77,3 %, y en Texture-Poor SfM (AUC@3) del 3,5 % al 66,6 %. El checkpoint se inicializa con los pesos VGG19-BN de torchvision y se entrena sobre BlendedMVS, Hypersim y TartanAir V2.

Es relevante ahora porque cierra una brecha habitual en pipelines de fotogrametria y reconstruccion 3D: obtener poses de camara precisas y puntos dispersos con un modelo rapido (feed-forward) en lugar de un pipeline SfM clasico con bundle adjustment iterativo, y con una ruta de licencias compatible con producto comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de refinamiento sobre backbone VGG19-BN (torchvision), acoplada a un backend feed-forward de SfM (VGGT-1B) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entrada de imagenes; numero maximo de vistas no disponible) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no aplica (entrada visual, sin salida de texto) |
| Licencia | MIT (el checkpoint); VGGT-1B-Commercial tiene licencia propia |
| Formato de pesos | `.pt` (PyTorch) para ZIPP-Commercial; `.safetensors` para el backend VGGT-1B-Commercial |

## Arquitectura y entrenamiento
ZIPP actua como etapa de refinamiento sobre la prediccion de un modelo feed-forward de reconstruccion 3D. El checkpoint se inicializa con los pesos VGG19-BN de torchvision, lo que implica un backbone convolucional tipo VGG usado como extractor de caracteristicas para guiar el refinamiento de poses y puntos. La salida del sistema completo son matrices de camara y una nube de puntos dispersa con precision de pixel. El backend feed-forward es seleccionable por linea de comandos (`--ff-backend vggt-1b`), y el checkpoint de ZIPP se carga con `--ff-ckpt`; si no se especifica, se descarga la version no comercial de VGGT-1B.

El entrenamiento se realizo sobre tres conjuntos de datos: BlendedMVS (CC BY 4.0), Hypersim (CC BY-SA 3.0) y TartanAir V2 (CC BY 4.0). La model card no detalla el numero de tokens, el numero de iteraciones, la composicion exacta del dataset ni si se emplearon tecnicas de RLHF/DPO (no aplicables a este tipo de modelo). Tampoco se documenta en la informacion disponible el numero de parametros del checkpoint ni innovaciones tecnicas adicionales mas alla del propio esquema de refinamiento. El repositorio en Hugging Face ocupa 0,0 GB, por lo que el peso exacto del archivo `zipp_commercial.pt` no esta disponible.

## Capacidades
- Reconstruccion 3D feed-forward refinada: recibe un conjunto de imagenes y devuelve poses de camara y nube de puntos dispersa.
- Estimacion de pose de camara (camera pose estimation) con precision de pixel.
- Refinamiento tipo bundle adjustment implicito, sin optimizacion iterativa explicita por parte del usuario.
- Structure-from-motion (SfM) a partir de vistas multiples, incluyendo escenas con poca textura (evaluado en Texture-Poor SfM).
- Integracion con backend feed-forward VGGT-1B (seleccionable mediante `--ff-backend vggt-1b`).
- Salida consumible por pipelines de fotogrametria (camaras + puntos dispersos como entrada de etapas posteriores de densificacion o mallas).
- No dispone de generacion de texto, tool calling, capacidades de agente, razonamiento multi-paso ni vision-lenguaje.
- No dispone de soporte multilingue (no hay salida textual).

## Casos de uso
- Fotogrametria de producto en e-commerce: a partir de 20-50 fotos de un objeto, el pipeline VGGT-1B-Commercial + ZIPP-Commercial estima poses precisas y puntos dispersos que alimentan una etapa de densificacion (por ejemplo, COLMAP o Gaussian Splatting). La mejora de AUC de pose en ETH3D (77,3 % frente a 5,6 %) permite reducir el numero de imagenes necesarias y evitar fallos de registro.
- Escaneo rapido con movil para AR: el usuario captura un video y el pipeline obtiene poses de camara fiables para colocar contenido aumentado sobre la escena; el modo `--hr` y la precision de pixel reducen el desalineamiento visible.
- Reconstruccion de escenas con poca textura (interiores, paredes lisas, maquetas): la evaluacion en Texture-Poor SfM (66,6 % AUC@3) lo hace adecuado para escenas donde los metodos clasicos basados en caracteristicas sufren.
- Preliminar a entrenamiento de NeRF o 3D Gaussian Splatting: ZIPP-Clommercial suministra poses y puntos dispersos iniciales; la calidad de las poses es determinante para evitar artefactos en la reconstruccion densa.
- Automatizacion de captura en inspeccion industrial: la precision de pixel en camaras permite medir desplazamientos o deformaciones de una pieza a lo largo de varias pasadas, usando las poses como sistema de referencia.
- Pipelines de investigacion o producto que exigen trazabilidad de licencias comerciales: al ser MIT y estar disenado para emparejarse con VGGT-1B-Commercial, permite desplegar reconstruccion 3D en produccion sin dependencias no comerciales.
- Generacion de activos 3D para simulacion o robotica: la salida de camaras y puntos dispersos constituye la base geometrica de escenas sinteticas o mapas de ocupacion; la velocidad del esquema feed-forward reduce el coste frente a SfM clasico.

## Benchmarks y rendimiento
Pose AUC (%) partiendo de VGGT-1B-Commercial; los valores se extraen directamente de la model card:

| Conjunto / metrica | VGGT-1B-Commercial | + ZIPP (no comercial) | + ZIPP-Commercial |
|---|---|---|---|
| ETH3D, AUC@1 (`--hr`) | 5,6 | 77,4 | 77,3 |
| Texture-Poor SfM, AUC@3 | 3,5 | 68,4 | 66,6 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. No hay datos de latencia ni de throughput en la model card.

## Requisitos de hardware
- VRAM estimada: no disponible en la model card. El sistema completo combina VGGT-1B-Commercial (modelo de ~1B de parametros, segun su nombre) con el refinador ZIPP; el requisito de memoria es, por tanto, dominado por el backend feed-forward y por el numero de imagenes procesadas a la vez.
- GPU recomendadas: no disponibles de forma explicita. Por el tamano del backend (1B) son razonables GPUs de datacenter (A100, H100) para lotes grandes de imagenes, y GPUs de gama alta de consumo (RTX 4090, RTX 3090) para lotes pequenos; no hay medidas publicadas por el autor.
- GPU de consumo: no se documenta si cabe en tarjetas de 8-12 GB; dependeria de la cuantizacion del backend, que no esta soportada de forma documentada en el checkpoint `.pt`.
- Despliegue: la model card solo documenta ejecucion via el repositorio de codigo (`zipp images/ -o out/ --ckpt checkpoints/zipp_commercial.pt --ff-backend vggt-1b --ff-ckpt checkpoints/vggt-1b-commercial/model.safetensors`), con descarga de pesos mediante `hf download`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Licencia | Comercial | Refinamiento de pose |
|---|---|---|---|---|---|
| ZIPP-Commercial + VGGT-1B-Commercial | Refinador SfM + backend feed-forward | 1B en el backend (aprox., por el nombre); refinador no disponible | MIT (ZIPP) + licencia propia (VGGT-1B-Commercial) | Si | Si, con AUC@1 de 77,3 % en ETH3D |
| ZIPP + VGGT-1B (no comercial) | Igual que la anterior | Igual | No comercial | No | Si, 77,4 % AUC@1 en ETH3D |
| VGGT-1B-Commercial sin refinamiento | Modelo feed-forward de SfM | 1B (aprox., por el nombre) | Propia | Si | No; AUC@1 de 5,6 % en ETH3D |
| COLMAP + bundle adjustment clasico | Pipeline SfM iterativo | no aplica | BSD (COLMAP) | Si | Si, mediante optimizacion iterativa (sin datos comparativos en la informacion disponible) |

La comparativa con COLMAP se incluye solo como referencia de categoria; no hay numeros comparativos publicados en la informacion disponible. La unica comparacion con datos es ZIPP-Commercial frente a ZIPP no comercial y frente a VGGT-1B-Commercial sin refinar, con la tabla de AUC indicada arriba.

## Limitaciones y advertencias
- No es un modelo autonomo: requiere un backend feed-forward compatible y pesos adicionales. Sin `--ff-ckpt` se descarga la version no comercial de VGGT-1B, lo que invalida la ruta comercial.
- La licencia MIT cubre solo el checkpoint de ZIPP-Commercial. El uso comercial completo depende de la licencia de VGGT-1B-Commercial, que es independiente y requiere solicitar acceso.
- Los datos de entrenamiento incluyen Hypersim, con licencia CC BY-SA 3.0; el autor remite a `THIRD_PARTY.md` para las obligaciones sobre modelos y datos de terceros.
- Rendimiento ligeramente inferior en la variante comercial frente a la no comercial: 77,3 frente a 77,4 en ETH3D y 66,6 frente a 68,4 en Texture-Poor SfM.
- No hay datos publicados sobre sesgos, alucinacion geometrica, dominios de fallo fuera de ETH3D y Texture-Poor SfM, ni sobre comportamiento con escenas dinamicas, reflexivos o con muy pocas vistas.
- No se documentan requisitos de hardware, latencia ni consumo de memoria; la planificacion de produccion debe hacerse midiendo en el entorno objetivo.
- El repositorio en Hugging Face ocupa 0,0 GB y tiene 0 descargas y 0 likes en el momento de la consulta; el paquete de pesos debe descargarse y validarse antes de usarlo en produccion.
- No tiene capacidades de texto, agentes ni tool calling; cualquier integracion conversacional debe hacerse con otro modelo.
- La referencia al articulo (arXiv 2612.33552) es la unica fuente tecnica del metodo; no se ha verificado en esta ficha el contenido del paper.

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/tianhanxu/zipp-commercial
- Backend comercial VGGT-1B-Commercial: https://huggingface.co/facebook/VGGT-1B-Commercial
- Licencia de VGGT-1B-Commercial: https://huggingface.co/facebook/VGGT-1B-Commercial/blob/main/LICENSE
- Checkpoint ZIPP no comercial (mencionado en la comparativa): https://huggingface.co/tianhanxu/zipp
- Paper: https://arxiv.org/abs/2612.33552
- Codigo: https://github.com/xth430/zipp
- Pagina del proyecto: https://xth430.github.io/zipp/
- Lista de modelos y datos de terceros: https://github.com/xth430/zipp/blob/main/THIRD_PARTY.md
