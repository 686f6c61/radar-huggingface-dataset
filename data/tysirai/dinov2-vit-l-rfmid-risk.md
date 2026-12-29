# tysirai/DINOv2-ViT-L-RFMiD-Risk

## Resumen

DINOv2-ViT-L-RFMiD-Risk es un clasificador binario de riesgo retiniano (normal o anormal) publicado por TysirAI sobre el dataset RFMiD. No es un modelo entrenado desde cero: se trata de un linear probe (regresion logistica con estandarizacion de caracteristicas) ajustado sobre el encoder congelado `tysirai/DINOv2-ViT-L@v1`, a su vez derivado de los pesos timm `vit_large_patch14_dinov2.lvd142m`. El objetivo es etiquetar imagenes de fondo de ojo como sanas o con patologia de riesgo, tarea relevante para cribado oftalmologico automatizado.

El modelo se distribuye como un grafo "hosted" en la libreria `tysirai`: el repositorio contiene unicamente la cabeza lineal; los pesos del encoder se cargan en tiempo de ejecucion desde `timm/vit_large_patch14_dinov2.lvd142m` en el commit `4741e1ca`, con verificacion de SHA-256. La interfaz es de clasificacion de imagen (`images` como entrada; `cls:logits`, `cls:probs` y `cls:label` como salidas).

Su relevancia actual radica en el resultado declarado sobre el split de test de RFMiD (protocolo `retina/rfmid-risk@v1`): AUROC 0.971 con un intervalo del 95 % de 0.959 a 0.981, y accuracy 0.916. Un resultado competitivo obtenido con un ajuste muy barato (encoder congelado, 1.920 imagenes de entrenamiento, regresion logistica). El uso esta restringido a investigacion y no es apto para diagnostico clinico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision Transformer (DINOv2 ViT-L, patch 14, `lvd142m`) congelado + cabeza de regresion logistica lineal (probe/1) |
| Parametros totales | no disponible en el repo (solo se aloja la cabeza lineal; el encoder se carga externamente desde timm) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (clasificacion de imagen; entrada `image` RGB) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (tarea de vision, sin componente de texto) |
| Licencia | Apache-2.0 (codigo y pesos); datos de entrenamiento no publicos, RFMiD bajo CC-BY-4.0 |
| Formato de pesos | safetensors (cabeza lineal en el repo; encoder externo en `model.safetensors` de timm) |

## Arquitectura y entrenamiento

El pipeline consta de dos piezas. Primero, un encoder DINOv2 ViT-L (`vit_large_patch14_dinov2.lvd142m`) preentrenado por Meta con el metodo DINOv2 de aprendizaje auto-supervisado (Oquab et al., TMLR 2024) sobre LVD-142M, un corpus de 142 millones de imagenes naturales. Este encoder se congela y se usa como extractor de caracteristicas (`enc:features`). Segundo, una regresion logistica entrenada con scikit-learn sobre caracteristicas estandarizadas (la estandarizacion queda plegada en la cabeza), con regularizacion C = 0.01 seleccionada por AUROC sobre el split de validacion entre el conjunto {1e-05, 0.0001, 0.001, 0.01, 0.1, 1, 10}.

El ajuste se realizo sobre las 1.920 imagenes del split oficial de entrenamiento de `tysirai/RFMiD-Cls@v1`, con semilla 0 y seleccion de C sobre 640 imagenes de validacion (AUROC 0.9457 en validacion). El hardware de entrenamiento fue una NVIDIA L4 con CUDA 13.0, PyTorch 2.14.1+cu130 y Python 3.12.16. No se aplico RLHF, DPO ni ajuste fino del encoder; el coste de entrenamiento es minimo y la receta (`probe/1`) esta publicada en el repositorio de TysirAI.

## Capacidades

- Clasificacion binaria de imagenes de fondo de ojo: normal frente a anormal (riesgo retiniano), con salida de logits, probabilidades y etiqueta.
- Extraccion de caracteristicas visuales de alta calidad mediante el encoder DINOv2 ViT-L, reutilizable para otras tareas de vision si se accede a `enc:features`.
- Inferencia por lotes: las salidas `cls:logits` y `cls:probs` tienen forma `Tensor(B, C)`, por lo que admite batches.
- Integracion via la libreria `tysirai` con carga por referencia `hf://tysirai/DINOv2-ViT-L-RFMiD-Risk@v1` y verificacion de integridad del encoder externo.
- No soporta tool calling, agentes, razonamiento multi-paso, generacion de texto, audio ni capacidades multilingues: es un clasificador de imagen puro.
- No dispone de modo thinking ni de componentes de vision-lenguaje.

## Casos de uso

- Cribado preliminar de retinopatia en investigacion: clasificar lotes de retinografias como normales o con riesgo antes de revision humana, aprovechando el AUROC de 0.971 declarado sobre RFMiD. Adecuado por su alta sensibilidad y bajo coste de inferencia al usar encoder congelado.
- Priorizacion de colas en estudios epidemiologicos: ordenar imagenes por probabilidad (`cls:probs`) para que los oftalmologos revisen primero los casos con mayor puntuacion, reduciendo el tiempo de lectura de conjuntos de miles de imagenes.
- Benchmark y reproduccion academica: servir como linea base reproducible para comparar tecnicas de linear probing, adapters o fine-tuning completo sobre el mismo encoder DINOv2 ViT-L y el protocolo `retina/rfmid-risk@v1`.
- Validacion de pipelines de datos medicos: detectar imagenes mal etiquetadas o anomalias en conjuntos de retinografias contrastando la prediccion del modelo con la etiqueta original.
- Prototipos de triaje en telemedicina (solo investigacion): integrar la inferencia por lotes en un servicio que reciba imagenes y devuelva probabilidades para estudio, sin uso diagnostico.
- Evaluacion de robustez de encoders visuales: usar el modelo como sonda para medir la calidad de caracteristicas de distintos checkpoints DINOv2 sobre un dominio medico concreto.
- Docencia en vision medica: ejemplo completo y ligero de como un linear probe sobre un encoder auto-supervisado resuelve una tarea clinica con solo 1.920 imagenes de entrenamiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index (no verificados de forma independiente; `verified: false`):

| Dataset / protocolo | Metrica | Valor |
|---|---|---|
| RFMiD (test, `tysirai/RFMiD-Cls`, rev. v1) | AUROC | 0.9713 (97.13) |
| RFMiD (test) | Accuracy | 0.9156 (91.56) |
| RFMiD (test) | Balanced accuracy | 0.8726 (87.26) |
| RFMiD (test) | F1 macro | 0.8726 (87.26) |
| `retina/rfmid-risk@v1` average (rev. 2026.1) | Accuracy / AUROC / Balanced accuracy / F1 macro | 91.56 / 97.13 / 87.26 / 87.26 |

La model card anade que el AUROC en test es 0.971 con intervalo de confianza del 95 % de 0.959 a 0.981, y que en validacion el AUROC fue 0.9457. No hay resultados publicados de MMLU, HumanEval ni GSM8K porque el modelo no realiza tareas de texto.

## Requisitos de hardware

- VRAM estimada: no disponible en el repositorio. El repo ocupa 0.0 GB porque solo contiene la cabeza lineal; el consumo real depende de cargar el encoder DINOv2 ViT-L (~300 M de parametros, ~1.2 GB en fp32) desde timm.
- GPU recomendadas: cualquier GPU con CUDA suficiente para ViT-L; el propio autor realizo el ajuste en una NVIDIA L4 (24 GB), con margen amplio. Tarjetas como A100, H100, L4 o RTX 4090 ejecutan la inferencia sin problemas.
- GPU de consumo: cabe en GPUs de gama consumer modernas (RTX 4090, RTX 3090, RTX 4080) con holgura; tambien en GPUs con 8 GB si se procesa por lotes pequenos.
- Opciones de despliegue: la via oficial es la libreria `tysirai` (`tysirai.load("hf://tysirai/DINOv2-ViT-L-RFMiD-Risk@v1")`). No hay confirmacion de soporte en vLLM, TGI, llama.cpp u Ollama; para ONNX o TensorRT habria que exportar manualmente el encoder y la cabeza.
- Latencia y throughput: no disponibles en la informacion proporcionada. Al tratarse de un ViT-L con cabeza lineal, la mayor parte del coste corresponde a una pasada del encoder por imagen.

## Comparativa con modelos similares

No hay datos de otros modelos comparables en la informacion proporcionada. Como referencia estructural (sin cifras de rendimiento verificadas aqui):

| Modelo | Tipo | Encoder / tamano | Contexto / entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DINOv2-ViT-L-RFMiD-Risk (este) | Clasificador binario (linear probe) | DINOv2 ViT-L congelado + regresion logistica | Imagen RGB | Apache-2.0 (pesos y codigo) | Hugging Face + libreria tysirai |
| vit_large_patch14_dinov2.lvd142m (timm) | Encoder visual base | ViT-L (~300 M) | Imagen RGB | Apache-2.0 | Hugging Face (timm) |
| Clasificadores especificos de RFMiD publicados por terceros | Clasificacion multi-etiqueta / binaria | Arquitecturas diversas (CNN, ViT) | Imagen RGB | Variable | No disponible en esta busqueda |

## Limitaciones y advertencias

- Uso exclusivamente de investigacion: la model card indica explicitamente "Research use only; not for diagnosis". No debe emplearse en decisiones clinicas.
- Sesgos desconocidos: no se documenta la composicion demografica ni la distribucion de patologias del dataset RFMiD; el rendimiento puede degradarse en poblaciones o equipos de captura distintos.
- Riesgo de alucinacion/clasificacion erronea: como cualquier clasificador, puede producir falsos positivos y falsos negativos; el balanced accuracy de 0.873 y el F1 macro de 0.873 muestran un margen considerable de error, especialmente en clases minoritarias.
- Contexto y dominio: solo acepta imagenes RGB de fondo de ojo similares a RFMiD; no soporta texto, audio ni otras modalidades. No tiene capacidades multilingues.
- Dependencia externa: los pesos del encoder no se alojan en el repo; la carga depende de `timm/vit_large_patch14_dinov2.lvd142m` en un commit concreto. Si ese repositorio cambia o desaparece, la inferencia falla salvo que se cachee previamente.
- Licencia de datos: los datos de entrenamiento no son publicos; RFMiD esta bajo CC-BY-4.0, lo que exige atribucion en trabajos derivados.
- Reproduccion: la receta de ajuste no registro un commit con su codigo, segun la propia model card; la reproducibilidad exacta del probe no esta garantizada.
- Metricas no verificadas: todos los valores del model-index llevan `verified: false`; no han sido comprobados por un tercero.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/DINOv2-ViT-L-RFMiD-Risk
- Encoder externo (timm): https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m
- Commit del encoder: https://huggingface.co/timm/vit_large_patch14_dinov2.lvd142m/resolve/4741e1cafbf45415e77074bb0cb42dba76c8684a/model.safetensors
- Resultados del leaderboard: https://huggingface.co/datasets/tysirai/Retina-RFMiD-Risk-Leaderboard-results/tree/2026.1
- Receta de entrenamiento: https://github.com/tysirai/tysirai/blob/3597db0bee40d5711dae50bff8b0a9d1a791afef/src/tysirai/packs/retina/recipes/dinov2-vitl-rfmid-risk-v1.yaml
- Ejemplos de la libreria tysirai: https://github.com/tysirai/examples/blob/samples-v1/samples/retina/diabetic-retinopathy.jpg
- Paper DINOv2 (Oquab et al., TMLR 2024): no se proporciona URL en la informacion disponible
- Codigo original DINOv2: https://github.com/facebookresearch/dinov2
