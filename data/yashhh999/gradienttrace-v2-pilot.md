# Yashhh999/gradientTrace-v2-pilot

## Resumen

gradientTrace-v2-pilot es un detector binario de texto generado por IA desarrollado por el usuario Yashhh999. Se construye sobre el modelo encoder `microsoft/deberta-v3-large` (434 millones de parametros) al que se anade una cabeza lineal de clasificacion. El modelo emite un logit por pasaje que, tras aplicar sigmoide, produce una puntuacion en el rango [0, 1] interpretable como porcentaje de probabilidad de que el texto haya sido generado por un modelo de lenguaje. Resuelve el problema de la deteccion de contenido sintetico en contextos de moderacion, verificacion editorial y control de integridad academica.

La innovacion principal es un sistema de fusion estilometrica: al logit del transformer se le suman 30 caracteristicas estilometricas para producir una puntuacion fusionada (`fused`) con un umbral operativo fijo de 0,88096 (88,10%). El repositorio incluye ademas una variante de reajuste consciente de la longitud (`fusions/stylo-len-v3`). El modelo se entreno con pares prompt-a-respuesta y particiones disjuntas por generador, lo que permite medir su generalizacion a modelos no vistos durante el entrenamiento.

Es relevante ahora porque la deteccion de texto IA afronta un problema de calibracion por registro y longitud: el autor documenta de forma inusualmente transparente donde falla el modelo (ensayos humanos, articulos largos, texto parafraseado), lo que lo convierte en una referencia util para evaluar el estado real de la deteccion automatica mas alla de las cifras de AUROC agregadas. La licencia MIT facilita su uso comercial, aunque las limitaciones documentadas restringen seriamente su aplicacion en produccion sin supervision humana.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large) + cabeza lineal de clasificacion + fusion estilometrica de 30 caracteristicas |
| Parametros totales | 434.013.185 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 512 tokens por ventana; textos mas largos se fragmentan en chunks y se aplica mean-pooling |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no especifica; el entrenamiento y la evaluacion se documentan en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers); fusions en directorios `fusions/stylo-ext` y `fusions/stylo-len-v3` |

## Arquitectura y entrenamiento

El nucleo es un encoder DeBERTa-v3-large preentrenado por Microsoft, afinado para clasificacion binaria de texto humano frente a texto generado por IA. Sobre el logit del transformer se aplica una fusion que combina ese logit con 30 caracteristicas estilometricas estaticas, produciendo la puntuacion desplegada (`fused`). El umbral operativo de la fusion es 0,88096. El modelo base se mantiene como linea base auditable (`detector`). El texto superior a 512 tokens se fragmenta y se promedia (`chunk=True` por defecto).

El entrenamiento utiliza pares prompt-respuesta con particiones disjuntas por generador, de modo que los modelos usados para generar texto de prueba no aparecen en el conjunto de entrenamiento. La evaluacion externa congelada consta de 1.600 filas: 400 pasajes humanos de noticias y 400 de resenas, cada uno emparejado con una respuesta de Qwen2.5-3B-Instruct (generador excluido del entrenamiento). La variante `stylo-len-v3` anade `log_words` como caracteristica (32 columnas estaticas) y agrupa en 5 folds por par de prompt, incorporando un banco de 300 ensayos al ajuste. No se documentan en la informacion disponible el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Clasificacion binaria de texto como generado por IA o humano, con salida de probabilidad calibrada en [0, 1].
- Puntuacion fusionada (`fused`) que combina el detector transformer con 30 caracteristicas estilometricas.
- Puntuacion del detector puro (`detector`) como linea base auditable e independiente de la fusion.
- Decision de flag (`flagged`) mediante comparacion con el umbral fijo 0,88096.
- Procesamiento de textos largos mediante fragmentacion en ventanas de 512 tokens y mean-pooling.
- Evaluacion por pares prompt identico (pairwise AUROC) para medir discriminacion entre texto humano y generado con el mismo prompt.
- Interfaz web local (servidor en Python, solo stdlib) para pegar un pasaje y leer el porcentaje fusionado frente al umbral.
- Integracion con text-embeddings-inference y endpoints compatibles segun los tags del repositorio.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento: es exclusivamente un clasificador de texto.

## Casos de uso

- Moderacion de contenido en plataformas: clasificar pasajes cortos (40-130 palabras) enviados por usuarios para marcar posible contenido sintetico, usando la puntuacion fusionada y el umbral 0,88096 como senal de revision, no como decision automatica.
- Verificacion editorial de resenas y noticias breves: el modelo alcanza AUROC 0,9498 en resenas y 0,9491 en noticias en la puerta externa congelada, lo que permite priorizar la revision humana de los pasajes marcados en lugar de revisar todo el volumen.
- Deteccion de texto generado por modelos pequenos y medianos en pipelines de publicacion: con Qwen2.5-3B-Instruct como generador de referencia, el TPR al umbral es del 84% en noticias con un FPR del 1,5%, adecuado para un filtro de primera pasada.
- Investigacion sobre deteccion de texto IA: el repositorio incluye la puerta externa congelada, los informes JSON y dos variantes de fusion, lo que permite reproducir y comparar el comportamiento del detector frente a alternativas en condiciones controladas.
- Auditoria de integridad academica con cautela: el modelo puede usarse como evidencia complementaria en ensayos cortos, pero la model card documenta que marca el 58,7% de ensayos humanos genuinos al umbral desplegado, por lo que solo es apto como senal adicional dentro de un proceso con revision humana obligatoria.
- Analisis de corpus y estudios de procedencia textual: puntuar lotes de documentos para estimar la proporcion de texto sintetico en un corpus, aceptando que los textos de mas de 200 palabras no reciben veredicto fiable y que el texto parafraseado es un fallo conocido.
- Integracion en herramientas de escritura o plataformas educativas como aviso al usuario: mostrar el porcentaje fusionado frente al umbral con la advertencia explicita de que la puntuacion es evidencia, no prueba, y que no se emite veredicto por encima de 200 palabras.

## Benchmarks y rendimiento

Puerta externa congelada (1.600 filas; 400 humanos y 400 generados por Qwen2.5-3B-Instruct por slice; generador excluido del entrenamiento):

| Slice | n_h / n_ai | AUROC | TPR@cut | FPR@cut |
|---|---|---|---|---|
| Noticias | 400 / 400 | 0,9491 | 84,00% | 1,50% |
| Resenas | 400 / 400 | 0,9498 | 32,00% | 0,50% |
| Agregado | 800 / 800 | 0,9421 | 58,00% | 1,00% |

AUROC por pares sobre los 400 pares con el mismo prompt: 0,9600 (90,60% correctos). El TPR@1% agregado autoc alibrado es 0,5850 en local y 0,5863 en la reejecucion en Kaggle del 2026-12-03, con AUROC identico.

Rendimiento del detector puro por familia de generador (TPR@1% agregado sin fusion): Qwen2.5-3B 0,5887; Mistral-7B-Instruct 0,8267; Qwen2.5-7B 0,7000.

Comportamiento por registro y longitud:

| Condicion | Resultado |
|---|---|
| Ensayos humanos de estudiantes al umbral 0,88096 | 88 de 150 marcados (58,7%); 59-62% en dos bancos independientes |
| Fusion frente a detector puro en ensayos, al 1% propio | TPR 0,4067 frente a 0,5533 del detector puro |
| Noticias largas (581 palabras) al umbral | 3,3% de articulos humanos completos marcados; 13,3% en prefijos de 343 palabras |
| Mistral-7B-Instruct-v0.3 (no visto) frente a 150 articulos CNN/DailyMail | AUROC crudo 1,0000, TPR@1% 1,0000; fusion desplegada captura 99,3% con 3,3% FPR humano (por chunks) |
| `stylo-len-v3` al 1% propio (0,9647) | 0,0% FPR en ensayos humanos y 0,0% en 150 articulos humanos (158-799 palabras); captura 74,5% de noticias IA y 4,7% de IA a longitud de articulo |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo tiene 434 millones de parametros; en fp32 ocupa aproximadamente 1,7 GB de pesos, en fp16 unos 0,9 GB y en int8 unos 0,45 GB. La VRAM total depende del framework y del tamano de lote; con transformers y lotes pequenos es viable con 2-4 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; para lotes grandes o despliegue en servidor, A100 o H100 aportan margen pero no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con 4 GB o mas, e incluso en CPU para volumentes moderados.
- Opciones de despliegue: transformers (libreria nativa), text-embeddings-inference (segun los tags), endpoints compatibles; llama.cpp u Ollama requeririan conversion a GGUF, no documentada en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada. El procesamiento de textos largos se realiza por fragmentos de 512 tokens con mean-pooling, lo que anade coste proporcional a la longitud.
- El repositorio ocupa 152,8 GB, muy por encima del tamano de los pesos, lo que sugiere la presencia de artefactos adicionales (fusions, informes, posibles checkpoints); conviene revisar los archivos antes de descargar el repo completo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gradientTrace-v2-pilot | 434 M | 512 tokens por ventana | Detector binario con fusion estilometrica | MIT | Hugging Face (pilot y release canonico) |
| Detector puro (linea base del mismo repo) | 434 M | 512 tokens | DeBERTa-v3-large + cabeza lineal | MIT | Incluido en el mismo repositorio |
| Alternativas comerciales de deteccion (GPTZero, Originality.ai) | no disponible | no disponible | Propietario, no auditable | Propietaria | SaaS |
| Detectores academicos tipo RoBERTa-base afinados | ~125 M | 512 tokens | Clasificador encoder | Variable | Hugging Face |

No se dispone en la informacion proporcionada de resultados de benchmarks de terceros comparables en las mismas condiciones (misma puerta externa, mismo generador, mismo umbral), por lo que la comparacion cuantitativa con alternativas queda como no disponible. La ventaja diferencial documentada es la transparencia: la model card publica las condiciones exactas de evaluacion, los fallos por registro y las dos variantes de fusion con sus trade-offs medidos.

## Limitaciones y advertencias

- Las puntuaciones son evidencia, no prueba: no deben usarse como base unica para decisiones de integridad academica o moderacion.
- El texto corto o inusualmente plano se lee como humano aunque lo haya escrito un modelo: un parrafo llano de 27 palabras puntuo 8,33% fusionado y uno de 171 palabras 0,09%, mientras que un parrafo formulaico tipo "In today's fast-paced world..." puntuo 99,19%.
- Los ensayos y el texto a longitud de articulo estan fuera de calibracion: no se emite veredicto por encima de 200 palabras (`CALIBRATED_MAX_WORDS`).
- En ensayos humanos la fusion marca el 58,7% al umbral desplegado y es peor que el detector puro al 1% propio (0,4067 frente a 0,5533 TPR): es un desajuste de registro, no un umbral ajustable.
- El texto parafraseado o humanizado es el modo de fallo duro conocido.
- El slice de resenas es de fuente vista (las resenas humanas de RAID son de Yelp), por lo que no es una estimacion entre dominios.
- Un solo generador no es representativo: el TPR@1% crudo varia de 0,5887 (Qwen2.5-3B) a 0,8267 (Mistral-7B-Instruct), una dispersion de 24 puntos por familia y escala; hay que citar la familia y el tamano medidos.
- La fusion `stylo-len-v3` elimina los falsos positivos en texto largo pero reduce drasticamente la deteccion de IA a longitud de articulo (4,7%); no es una mejora con FPR emparejado y `stylo-ext` sigue siendo el valor por defecto.
- El repositorio ocupa 152,8 GB, desproporcionado respecto a los 434 M de parametros; verificar el contenido antes de descargarlo.
- No hay informacion sobre sesgos demograficos, linguisticos o de dominio mas alla de los registros evaluados; los idiomas soportados no estan declarados.

## Enlaces

- Modelo en Hugging Face (pilot): https://huggingface.co/Yashhh999/gradientTrace-v2-pilot
- Release canonico: https://huggingface.co/Yashhh999/gradientTrace
- Repositorio GitHub (interfaz web y codigo): https://github.com/Yashhh999/gradientTrace
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
