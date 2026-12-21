# olehmell/telegram-manipulation-xlmr-base

## Resumen

`olehmell/telegram-manipulation-xlmr-base` es un clasificador multi-etiqueta basado en XLM-RoBERTa Base (278 millones de parametros) que puntua publicaciones de Telegram en ucraniano y ruso frente a ocho tecnicas de manipulacion: `emotives`, `fud`, `spin`, `cliche`, `whataboutism`, `euphoria`, `generalization` y `appeal_to_people`. Lo publica el autor olehmell (Melnychuk) como parte del estudio *Cross-Corpus Transfer and Source Performance Retention in Detecting Telegram Manipulation Techniques* (2026).

El modelo parte de `FacebookAI/xlm-roberta-base` afinado sobre el corpus de tecnicas de manipulacion de UNLP 2025 y se reentrena a continuacion con 1.231 publicaciones ucranianas de Telegram del conjunto `X3llGA/ua-telegram-manipulation-dataset`. La salida son logits por etiqueta a los que se aplica sigmoide y un umbral fijo de 0,6.

Su relevancia es metodologica mas que de rendimiento: documenta de forma reproducible (hash SHA-256 de los pesos, semilla 42, una A100 40 GB) un caso de adaptacion de dominio con resultados modestos (macro-F1 de 0,27 sobre las cinco tecnicas con al menos diez positivos en test), y advierte explicitamente de que no debe usarse para moderacion automatica ni para juzgar publicaciones individuales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder XLM-RoBERTa Base con cabeza de clasificacion multi-etiqueta |
| Parametros totales | 278.049.800 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors en fp32/fp16 segun el repo; no se documentan variantes GGUF o cuantizadas) |
| Idiomas soportados | ucraniano (uk), ruso (ru) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`model.safetensors`, SHA-256 `07e670e8511162a469bf7c541a27e953fa289fc2aed039a7211dba85590f5495`) |

## Arquitectura y entrenamiento

Arquitectura encoder-only tipo RoBERTa multilingue (XLM-RoBERTa Base) con una cabeza de clasificacion de ocho etiquetas independientes. El entrenamiento se hizo en dos fases: primero un ajuste fino sobre el corpus de tecnicas de manipulacion de UNLP 2025 (`olehmell/xlm-roberta-posts-manipulation-classifier`, revision `025d7062…`) y despues un entrenamiento continuado sobre 1.231 publicaciones de Telegram del conjunto `X3llGA/ua-telegram-manipulation-dataset` (revision fijada `3482adbf…`).

Las etiquetas corresponden al acuerdo entre dos anotadores humanos. Se entrenaron 3 epocas con perdida BCE enmascarada ponderada, semilla 42, en una A100 de 40 GB con torch 2.14.1 (cu130) y transformers 5.19.0; se selecciono la epoca 2 sobre 411 publicaciones de desarrollo midiendo macro-F1 de Telegram. El autor indica que los pesos se reentrenaron desde cero en una segunda maquina y salieron identicos bit a bit. La entrada esperada es texto normalizado en NFC con espacios colapsados y truncado a 512 tokens.

## Capacidades

- Clasificacion multi-etiqueta de texto en ucraniano y ruso con ocho categorias de tecnica retorica de manipulacion.
- Salida de probabilidades independientes por etiqueta (sigmoide sobre logits), apta para umbral fijo de 0,6.
- Procesamiento de publicaciones cortas de redes sociales (Telegram) hasta 512 tokens.
- No dispone de generacion de texto, razonamiento, codigo, matematicas, vision, audio, tool calling ni modo de pensamiento: es exclusivamente un clasificador.
- No incorpora capacidades de agente ni de razonamiento multi-paso.

## Casos de uso

- Investigacion academica sobre propaganda y manipulacion en redes: el modelo permite medir la prevalencia agregada de tecnicas retoricas en corpus grandes de Telegram, siempre que los recuentos se corrijan con la precision y exhaustividad medidas.
- Analisis comparativo de transferencia entre dominios: sirve como brazo XLM-RoBERTa Base de un estudio que compara adaptacion desde el corpus UNLP 2025 al dominio Telegram.
- Construccion de conjuntos de datos etiquetados de forma debil: las puntuaciones pueden usarse como senal preliminar para priorizar publicaciones que revisaran anotadores humanos.
- Monitorizacion de campanas de desinformacion a nivel de corpus: agregando puntuaciones por canal o periodo se pueden detectar cambios en el uso de tecnicas como `fud` (F1 0,43) o `appeal_to_people` (F1 0,39), las mejor cubiertas.
- Reproduccion de experimentos: al publicarse el hash de los pesos y los hiperparametros, permite replicar exactamente los resultados del articulo en entornos con GPU de 40 GB o superiores.
- Filtrado previo en pipelines de analisis de opinion publica: combinado con otros clasificadores y con revision humana, puede reducir el volumen de textos que llegan a la fase de anotacion cualitativa.
- Linea base para modelos mejorados: sirve como referencia para evaluar clasificadores posteriores de manipulacion en ucraniano y ruso.

## Benchmarks y rendimiento

Evaluacion sobre 410 publicaciones de Telegram retenidas, con umbral 0,6 (resultados tras adaptacion al dominio Telegram, no zero-shot desde UNLP):

| Tecnica | Positivos en test | F1 |
|---|---:|---:|
| emotives | 20 | 0,18 |
| fud | 28 | 0,43 |
| spin | 16 | 0,05 |
| cliche | 11 | 0,31 |
| appeal_to_people | 14 | 0,39 |
| whataboutism | 1 | no estimable |
| euphoria | 4 | no estimable |
| generalization | 2 | no estimable |

Macro-F1 sobre las cinco tecnicas con al menos diez positivos: 0,27. Sobre las ocho tecnicas: 0,30, aunque tres de ellas tienen entre 1 y 4 positivos en test y sus F1 no son estables. El autor senala que el modelo es debil en `spin` y `emotives`.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1 GB en fp32 (278 M de parametros) mas el overhead de activaciones; en fp16 o bf16 baja a unos 0,6 GB.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente (RTX 3060, RTX 4060, RTX 4090). En servidor, A100 40 GB fue la GPU usada para el entrenamiento; para inferencia basta una T4 o L4.
- Cabe en GPU consumer y tambien en CPU para procesamiento por lotes de corpus medianos.
- Opciones de despliegue: `transformers` (referencia del autor), Text Embeddings Inference (el repo esta marcado como `text-embeddings-inference` y `endpoints_compatible`), y despliegue gestionado en Hugging Face Endpoints.
- Latencia y throughput estimados: no disponible en la informacion proporcionada. Al ser un encoder de 278 M de parametros con entradas de hasta 512 tokens, se espera un throughput alto por lotes en GPU, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Notas |
|---|---|---|---|---|---|
| olehmell/telegram-manipulation-xlmr-base | 278 M | 512 | Clasificacion multi-etiqueta de manipulacion en Telegram (uk/ru) | Apache 2.0 | Macro-F1 0,27 en cinco tecnicas con >=10 positivos |
| olehmell/xlm-roberta-posts-manipulation-classifier | no disponible | no disponible | Clasificacion de manipulacion en corpus UNLP 2025 | no disponible | Modelo fuente del ajuste fino previo |
| FacebookAI/xlm-roberta-base | 278 M | 512 | Encoder multilingue de proposito general | MIT | Modelo base sin cabeza de clasificacion; requiere ajuste fino |
| Modelos de deteccion de propaganda en redes sociales (p. ej. clasificadores sobre mBERT o XLM-R) | variable | 512 | Clasificacion binaria o multi-etiqueta | variable | No se dispone de resultados comparables en la informacion proporcionada |

No hay en la informacion disponible una comparativa directa con otros clasificadores de manipulacion en Telegram con la misma taxonomia de ocho etiquetas.

## Limitaciones y advertencias

- Uso previsto exclusivamente de investigacion, principalmente para medicion agregada sobre muchos textos. No debe usarse para juzgar una publicacion o un autor individual ni para moderacion automatica de contenido.
- Entrenado con publicaciones de Telegram en ucraniano de 2026. El texto en ruso y otros periodos quedan fuera de la distribucion de entrenamiento y su precision no esta validada.
- Precision baja en todas las tecnicas: con umbral 0,6 hay muchos falsos positivos, de modo que el recuento de publicaciones marcadas sobrestima la prevalencia real salvo que se corrija con la precision y exhaustividad medidas.
- El rendimiento es debil en `spin` (F1 0,05) y `emotives` (F1 0,18); tres etiquetas tienen tan pocos positivos en test que su F1 no es fiable.
- Las etiquetas son juicios de anotadores sobre tecnica retorica, no veredictos factuales sobre el contenido.
- Contexto limitado a 512 tokens; publicaciones mas largas se truncan.
- Riesgo de sesgo derivado del dominio concreto (Telegram ucraniano 2026) y de la anotacion humana de dos anotadores sin datos de acuerdo interanotador publicados en la informacion disponible.
- Licencia Apache 2.0 permite uso comercial, pero las advertencias del autor desaconsejan aplicaciones de moderacion o evaluacion individual en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/olehmell/telegram-manipulation-xlmr-base
- Modelo base: https://huggingface.co/FacebookAI/xlm-roberta-base
- Modelo previo del autor: https://huggingface.co/olehmell/xlm-roberta-posts-manipulation-classifier
- Conjunto de datos de Telegram: https://huggingface.co/datasets/X3llGA/ua-telegram-manipulation-dataset
- Estudio de referencia: *Cross-Corpus Transfer and Source Performance Retention in Detecting Telegram Manipulation Techniques* (Melnychuk, 2026); no se proporciona URL en la informacion disponible.
