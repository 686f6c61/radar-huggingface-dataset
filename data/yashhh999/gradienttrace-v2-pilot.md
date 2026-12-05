# Yashhh999/gradientTrace-v2-pilot

## Resumen

gradientTrace v2-pilot es un detector binario de texto generado por IA publicado por el usuario Yashhh999. Se construye sobre el encoder `microsoft/deberta-v3-large` (434 millones de parametros) al que se anade una cabeza lineal de clasificacion, y se distribuye junto con una capa de fusion estilometrica que combina el logit del transformer con 30 caracteristicas estilometricas para producir una puntuacion final. El modelo esta disenado para clasificar pasajes cortos (tipicamente entre 40 y 130 palabras) como humanos o generados por maquina.

El interes tecnico del proyecto reside en su honestidad documental: la model card publica mediciones de calibracion por registro, advierte explicitamente de que el detector responde al registro estilistico y no a la autoria real, y limita la emision de veredictos a textos de hasta 200 palabras. Incluye ademas un banco de evaluacion externo congelado de 1.600 filas con el generador excluido del entrenamiento, lo que permite auditar el comportamiento fuera de distribucion.

La relevancia actual es doble: por un lado, ofrece una alternativa auditable a los detectores comerciales opacos; por otro, documenta con cifras los fallos conocidos de esta familia de modelos (falsos positivos masivos en ensayos humanos, sensibilidad a la longitud) en lugar de ocultarlos. La licencia MIT facilita su inspeccion y reutilizacion, aunque el tamano del repositorio (152,8 GB) y la presencia de checkpoints intermedios complican su descarga selectiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder (DeBERTa-v3-large) con cabeza lineal de clasificacion binaria y fusion estilometrica de 30 caracteristicas |
| Parametros totales | 434.013.185 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens por fragmento; textos mas largos se trocean y se promedian (chunk=True) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (la model card no declara idiomas; los datos de evaluacion son en ingles) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers); fusiones en `fusions/stylo-ext/` y `fusions/stylo-len-v3/` |

## Arquitectura y entrenamiento

El nucleo es DeBERTa-v3-large, un encoder transformer con atencion desacoplada y embeddings de posicion relativos, afinado para clasificacion binaria de pasajes. Sobre el logit del encoder se aplica una fusion que anade 30 caracteristicas estilometricas y produce la puntuacion desplegada (`fused`); el detector puro se conserva como linea base auditable (`detector`). El umbral operativo de la fusion es 0,88096 (88,10 %), y la comparacion `fused >= 0,88096` define la marca `flagged`.

El entrenamiento se realizo en una Tesla T4 en fp16 con batch efectivo de 32, sobre pares prompt-texto humano/modelo con divisiones disjuntas por generador (el generador de evaluacion, Qwen2.5-3B-Instruct, queda fuera del entrenamiento). La version publicada corresponde a la ejecucion de 50.000 ejemplos; existe una ejecucion mas larga conservada en `last-checkpoint/` solo como referencia. Se incluyen `config.json`, `data_manifest.json` y `eval_report.json` con las particiones reservadas. No se documenta en la informacion disponible el uso de RLHF, DPO ni el volumen total de tokens de entrenamiento.

## Capacidades

- Clasificacion binaria de texto: emite una puntuacion en [0, 1] por pasaje que, multiplicada por 100, se interpreta como porcentaje de probabilidad de generacion por IA.
- Puntuacion fusionada (`fused`) que combina el logit del transformer con 30 caracteristicas estilometricas, y puntuacion del detector puro (`detector`) como referencia.
- Decision con umbral fijo: `flagged` cuando `fused >= 0,88096`.
- Procesamiento de textos largos mediante troceo a 512 tokens y mean-pooling de los fragmentos.
- Interfaz web local incluida en el repositorio (`python web/server.py`, solo biblioteca estandar) que muestra el porcentaje fusionado frente al umbral.
- Variante de reajuste sensible a la longitud (`fusions/stylo-len-v3`) con 32 columnas estaticas y validacion cruzada agrupada de 5 pliegues por par de prompts.
- No soporta tool calling, function calling, razonamiento multi-paso, agentes, vision ni audio: es exclusivamente un clasificador de texto.

## Casos de uso

- Auditoria de contenidos editoriales: puntuar pasajes de 40 a 130 palabras antes de su publicacion para senalar posibles textos generados, usando el umbral desplegado y revisando manualmente los casos marcados.
- Investigacion sobre deteccion de IA: el banco externo congelado de 1.600 filas y los informes de calibracion permiten reproducir experimentos y comparar variantes de fusion con metricas documentadas.
- Triaje en plataformas educativas: usar la puntuacion como evidencia preliminar en textos cortos, nunca como base unica de decisiones de integridad academica, dado el 58,7 % de falsos positivos medido en ensayos humanos.
- Monitorizacion de foros y resenas: el modelo alcanza AUROC 0,9498 en resenas y 0,9491 en noticias cortas, adecuado para senalar candidatos en flujos de moderacion con revision humana posterior.
- Evaluacion de generadores: comparar la tasa de deteccion frente a distintos modelos (Qwen2.5-3B, Mistral-7B-Instruct, Qwen2.5-7B) para estimar la dificultad de deteccion de cada familia y escala.
- Despliegue en endpoints de clasificacion: compatible con text-embeddings-inference y endpoints, permite exponer el detector como servicio HTTP interno para pipelines de analisis de contenido.
- Docencia e investigacion sobre sesgos: los informes de longitud y registro sirven como material de estudio sobre los modos de fallo de los detectores de texto.

## Benchmarks y rendimiento

Banco externo congelado (1.600 filas; 400 noticias y 400 resenas humanas emparejadas con Qwen2.5-3B-Instruct, generador excluido del entrenamiento):

| Particion | n_h / n_ai | AUROC | TPR@cut | FPR@cut |
|---|---|---|---|---|
| news | 400 / 400 | 0,9491 | 84,00 % | 1,50 % |
| reviews | 400 / 400 | 0,9498 | 32,00 % | 0,50 % |
| pooled | 800 / 800 | 0,9421 | 58,00 % | 1,00 % |

Otras mediciones reportadas:

| Metrica | Valor |
|---|---|
| AUROC por pares del mismo prompt (400 pares) | 0,9600 (90,60 % correctos) |
| TPR@1 % agrupado, autocalibrado | 0,5850 local / 0,5863 en rerun de Kaggle del 2026-12-03 |
| TPR@1 % del detector puro por generador | Qwen2.5-3B 0,5887; Mistral-7B-Instruct 0,8267; Qwen2.5-7B 0,7000 |
| Falsos positivos en ensayos humanos (150 ensayos, umbral 0,88096) | 88 de 150 (58,7 %); 59-62 % en dos bancos independientes |
| TPR@1 % del detector puro en ensayos | 0,5533 (fusion: 0,4067) |
| Noticias de 581 palabras (articulos humanos completos) | 3,3 % marcados al umbral desplegado |
| Prefijos de 343 palabras de los mismos articulos | 13,3 % marcados |
| Refit `stylo-len-v3` a su corte del 1 % (0,9647) | 0,0 % falsos positivos en ensayos y en 150 articulos humanos de 158-799 palabras; captura 74,5 % de noticias IA y 4,7 % de IA a longitud de articulo |

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,9 GB para los pesos (434 millones de parametros), mas overhead de activaciones y del tokenizador; en la practica cabe en cualquier GPU con 2 GB o mas.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es suficiente; para lotes grandes o servicio concurrente, A100 o H100 aportan margen de sobra.
- Cabe en GPU consumer: si, incluidas GTX 1660 y superiores; tambien puede ejecutarse en CPU con latencia aceptable para clasificacion por pasajes.
- Opciones de despliegue: transformers (referencia), text-embeddings-inference, endpoints compatibles; la libreria `gradienttrace.hybrid.HybridScorer` gestiona la fusion y el troceo.
- Latencia y throughput: no disponibles en la informacion proporcionada; el entrenamiento se realizo en una Tesla T4 en fp16 con batch efectivo de 32, lo que da una idea del orden de magnitud del coste de inferencia por lote.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gradientTrace v2-pilot | 434 M | 512 tokens por fragmento | Detector binario con fusion estilometrica | MIT | Hugging Face |
| Detector basado en DeBERTa-v3-large sin fusion | 434 M | 512 tokens | Clasificador puro | segun variante | no disponible |
| Detectores comerciales (tipo GPTZero, Originality.ai) | no disponible | no disponible | Propietario, sin auditoria | propietario | API de pago |

No se dispone de datos publicados de benchmarks de alternativas comparables en la informacion proporcionada; la comparacion cuantitativa con otros detectores queda como no disponible.

## Limitaciones y advertencias

- El detector responde al registro estilistico, no a la autoria: un parrafo llano de 27 palabras generado por un modelo puntuo 8,33 % (no marcado) y otro de 171 palabras un 0,09 %, mientras que un texto formulaico tipo "In today's fast-paced world..." puntuo 99,19 % (marcado).
- Los ensayos humanos son el registro de fallo: al umbral desplegado se marcan 88 de 150 ensayos humanos genuinos (58,7 %), y el reajuste por longitud no lo corrige; es un desajuste de registro, no un problema de umbral.
- Los textos a longitud de articulo no son estables en longitud: se marca el 3,3 % de articulos humanos completos de 581 palabras y el 13,3 % de prefijos de 343 palabras; la interfaz web devuelve `flag_reliable: false` y no emite veredicto por encima de 200 palabras (`CALIBRATED_MAX_WORDS`).
- El texto parafraseado o humanizado es el modo de fallo duro conocido.
- La particion de resenas tiene la fuente vista (las resenas humanas de RAID son de Yelp), por lo que no constituye una estimacion entre dominios.
- Un unico generador no es representativo: la TPR@1 % del detector puro varia 24 puntos entre familias y escalas (Qwen2.5-3B 0,5887 frente a Mistral-7B-Instruct 0,8267).
- No debe usarse como base unica para decisiones de integridad academica o moderacion.
- Las puntuaciones son evidencia, no prueba.
- El repositorio ocupa 152,8 GB por la presencia de checkpoints intermedios; conviene descargar solo los archivos necesarios.
- La model card no declara idiomas soportados ni datos de sesgo; la evaluacion disponible es en ingles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Yashhh999/gradientTrace-v2-pilot
- Repositorio del proyecto: https://github.com/Yashhh999/gradientTrace
- Modelo base: https://huggingface.co/microsoft/deberta-v3-large
- Informe del banco externo: `external_gate_v1_report_v2-pilot-stylo-ext.json` en el repositorio de GitHub
- Fusion por defecto: `fusions/stylo-ext/` dentro del repositorio del modelo
- Reajuste por longitud: `fusions/stylo-len-v3/` dentro del repositorio del modelo
- Configuracion y manifiesto de datos: `config.json` y `data_manifest.json` en el repositorio del modelo
- Particiones reservadas: `eval_report.json` en el repositorio del modelo
