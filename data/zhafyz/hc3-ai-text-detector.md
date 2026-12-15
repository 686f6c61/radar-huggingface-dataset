# zhafyz/hc3-ai-text-detector

## Resumen

`zhafyz/hc3-ai-text-detector` es un repositorio de ocho clasificadores binarios que discriminan entre respuestas escritas por humanos (etiqueta 0) y respuestas generadas por ChatGPT (etiqueta 1) en ingles. Lo desarrolla el usuario de Hugging Face `zhafyz` como proyecto final de la asignatura de Deep Learning de la Alexandria National University (equipo formado por Mohammed Tamer, Mahmoud Hazem Nadeem, Abdullah Abbas, Ali Alaa y Mohamed Shrief, diciembre de 2026).

El paquete agrupa cuatro familias de arquitectura: RNN y LSTM entrenadas desde cero (con embeddings de 96 dimensiones y una capa recurrente de 96 unidades) y modelos transformer basados en `google-bert/bert-base-uncased` y `FacebookAI/roberta-base` con una cabeza clasificadora profunda de 768-512-256-128-64-1. Todos se entrenaron sobre la particion en ingles del dataset HC3 (Hello-SimpleAI/HC3), con 47.730 textos y una division 70/10/20 estratificada por pregunta.

Su relevancia es acotada pero util: sirve como referencia reproducible de deteccion de texto generado por IA en ingles, con codigo de inferencia incluido (`hc3_lib.py`) y evaluacion honesta en un conjunto externo (introducciones de Wikipedia generadas por GPT) que expone la brecha entre precision en dominio y generalizacion real.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RNN, LSTM y transformers (BERT-base, RoBERTa-base) con cabeza clasificadora 768-512-256-128-64-1 |
| Parametros totales | No disponible de forma explicita; BERT-base y RoBERTa-base rondan 110-125 M parametros de encoder mas la cabeza; el repo pesa 0,2 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de BERT-base/RoBERTa-base, 512 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`best.pt`) mas `model.json`; `vocab.json` para RNN/LSTM y `tokenizer/` para BERT/RoBERTa |

## Arquitectura y entrenamiento

El repositorio contiene ocho variantes seleccionadas de 38 ejecuciones de entrenamiento. Las dos familias recurrentes usan embeddings entrenables de 96 dimensiones, una unica capa recurrente de 96 unidades (RNN o LSTM), dropout y una capa lineal de salida; el vocabulario se construye solo con la particion de entrenamiento. Las variantes transformer parten de `bert-base-uncased` y `roberta-base`, extraen el vector del primer token y aplican una cabeza profunda obligatoria de 768-512-256-128-64-1. En las versiones `frozen` el encoder se congela y solo se entrena la cabeza; en las versiones `fine-tuned-deep` se descongelan y ajustan los dos ultimos bloques del encoder (bloques 10 y 11) sobre texto crudo.

Cada variante se entrena con dos versiones del texto: `raw` (texto original) y `preprocessed` (minusculas, eliminacion de puntuacion y stop words, y lematizacion con NLTK). La funcion de perdida es entropia cruzada binaria con Adam, recorte de gradiente a 1.0 y seleccion del mejor epoch por exactitud de validacion unicamente. El umbral de decision es 0.5 sobre la probabilidad sigmoide. Los transformers almacenan solo los tensores entrenados (cabeza y, en los fine-tuned, bloques 10-11); el encoder preentrenado congelado se descarga automaticamente del Hub en la revision fijada en `model.json`, por lo que la primera llamada requiere conexion.

## Capacidades

- Clasificacion binaria de texto en ingles: humano (0) frente a generado por ChatGPT (1), con probabilidad sigmoide y umbral 0.5.
- Deteccion de texto generado por IA en respuestas de tipo pregunta-respuesta, dominio sobre el que se entrenaron los modelos.
- Inferencia por lotes sobre ficheros CSV mediante `evaluate_unseen.py` con `--models-dir`.
- Preprocesado integrado: la funcion `predict` carga pesos, vocabulario o tokenizer y aplica el preprocesado correspondiente (`raw` o `preprocessed`).
- Ocho variantes seleccionadas para comparar arquitecturas y regimenes de preprocesado sin reentrenar.
- No soporta generacion de texto, tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.

## Casos de uso

- Filtrado de contenido en foros y plataformas de preguntas y respuestas: clasificar respuestas sospechosas de ser generadas por ChatGPT en ingles con la variante `roberta-raw-fine-tuned-deep-2e-05`, que alcanza 99,93% de exactitud en el split de test de HC3, como senal preliminar para revision humana.
- Investigacion academica sobre deteccion de texto generado: usar el repositorio como linea base reproducible con division por pregunta y evaluacion en un conjunto externo (Wikipedia), adecuado para comparar nuevas tecnicas de deteccion.
- Auditoria de corpus de entrenamiento: puntuar lotes de textos en ingles mediante `evaluate_unseen.py` para estimar la proporcion de contenido generado por IA antes de usar un dataset en otros entrenamientos.
- Educacion y formacion en Deep Learning: el repositorio incluye codigo, logs, figuras y divisiones de datos (`evidence/`) que permiten reproducir el flujo completo de entrenamiento y seleccion de modelos.
- Analisis de estilo textual: comparar las salidas de las variantes `raw` y `preprocessed` para estudiar que senales (formato, puntuacion, espaciado) explotan los clasificadores; RoBERTa pierde 18-21 puntos cuando se elimina esa senal.
- Prototipado de moderacion asistida: integrar `predict` como una senal mas en un pipeline de revision, tratando la salida como estimacion estadistica y nunca como prueba de autoria.

## Benchmarks y rendimiento

Resultados publicados en la model card. La clase positiva es IA, umbral 0.5. Los numeros de HC3 corresponden al split de test retenido (9.536 textos, division por pregunta). "Unseen" son 500 introducciones humanas y 500 generadas por GPT de Wikipedia (`aadityaubhat/GPT-wiki-intro`, version 2), nunca usadas en entrenamiento ni seleccion.

| Carpeta | Arquitectura | Texto | HC3 test acc. | HC3 test F1 | Unseen Wikipedia acc. / AUC |
|---|---|---|---|---|---|
| `rnn-raw-scratch-lr0.001-d0.1` | RNN desde cero | raw | 95,09% | 0,9506 | 56,6% / 0,635 |
| `rnn-preprocessed-scratch-lr0.001-d0.1` | RNN desde cero | preprocessed | 92,58% | 0,9238 | 56,7% / 0,659 |
| `lstm-raw-scratch-lr0.003-d0.3` | LSTM desde cero | raw | 97,28% | 0,9724 | 58,4% / 0,735 |
| `lstm-preprocessed-scratch-lr0.003-d0.3` | LSTM desde cero | preprocessed | 94,13% | 0,9400 | 57,3% / 0,662 |
| `bert-raw-fine-tuned-deep-5e-05` | BERT-base, ultimos 2 bloques + cabeza | raw | 99,63% | 0,9963 | 83,2% / 0,903 |
| `bert-preprocessed-frozen-deep-lr0.0003-d0.1` | BERT-base congelado + cabeza | preprocessed | 95,56% | 0,9560 | 66,5% / 0,725 |
| `roberta-raw-fine-tuned-deep-2e-05` | RoBERTa-base, ultimos 2 bloques + cabeza | raw | **99,93%** | **0,9993** | **87,0% / 0,936** |
| `roberta-preprocessed-frozen-deep-lr0.001-d0.3` | RoBERTa-base congelado + cabeza | preprocessed | 96,07% | 0,9603 | 64,9% / 0,727 |

El mejor modelo segun la model card es `roberta-raw-fine-tuned-deep-2e-05`. En el conjunto externo, BERT fine-tuned presenta un 7,6% de falsos positivos y RoBERTa un 17,6% al umbral 0.5.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Las variantes RNN/LSTM son muy ligeras (embeddings y capa recurrente de 96 unidades) y caben en CPU. Las variantes BERT-base y RoBERTa-base ocupan en torno a 0,4-0,5 GB en fp32 y menos en fp16, mas el encoder preentrenado descargado del Hub.
- GPU recomendadas: cualquier GPU consumer (GTX 1660, RTX 3060, RTX 4090) es suficiente para los transformers; las variantes recurrentes funcionan en CPU sin problema.
- Cabe en GPU consumer: si, en todas las variantes.
- Opciones de despliegue: inferencia directa con PyTorch y `transformers` mediante `hc3_lib.predict`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de este tamano). El repo se descarga con `snapshot_download` de `huggingface_hub` usando `allow_patterns` para bajar solo `hc3_lib.py` y la carpeta del modelo elegido.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado en la informacion disponible comparativas con otros detectores de texto generado por IA (por ejemplo, clasificadores entrenados sobre HC3 o RoBERTa fine-tuned para deteccion de ChatGPT). Los unicos puntos de comparacion internos son las ocho variantes del propio repositorio, resumidas en la tabla de benchmarks: RoBERTa fine-tuned sobre texto crudo lidera en HC3 (99,93% de exactitud) y en el conjunto externo (87,0% de exactitud, AUC 0,936), mientras que RNN y LSTM se quedan cerca del azar en datos no vistos (56-58%).

## Limitaciones y advertencias

- La exactitud muy alta en HC3 no se traslada a otros textos: en introducciones de Wikipedia generadas por un modelo GPT mas antiguo, la exactitud cae al 83-87% en los transformers fine-tuned y al 57-58% (cerca del azar) en RNN/LSTM.
- HC3 contiene atajos de formato (saltos de linea, espaciado antes de puntuacion); RoBERTa pierde 18-21 puntos cuando el texto se pasa a minusculas o se elimina la puntuacion.
- Entrenado solo con respuestas tempranas de ChatGPT y unicamente en ingles; no cubre generadores mas nuevos, texto editado o mixto, textos muy cortos ni otros idiomas.
- Falsos positivos: al umbral 0.5 en el conjunto no visto, el 7,6% de textos humanos se etiquetan como IA con BERT y el 17,6% con RoBERTa. La propia model card advierte de que una prediccion es una estimacion estadistica y no una prueba de autoria, y que no debe usarse para acusar a nadie.
- Licencia Apache 2.0: permite uso comercial, pero las limitaciones tecnicas anteriores hacen desaconsejable usarlo como unico criterio en produccion.
- La primera llamada requiere internet para descargar el encoder preentrenado congelado y, en los modelos `preprocessed`, NLTK para la lematizacion.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso o mantenimiento por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zhafyz/hc3-ai-text-detector
- Dataset HC3: https://huggingface.co/datasets/Hello-SimpleAI/HC3
- Dataset de evaluacion externa: https://huggingface.co/datasets/aadityaubhat/GPT-wiki-intro
- Modelo base BERT: https://huggingface.co/google-bert/bert-base-uncased
- Modelo base RoBERTa: https://huggingface.co/FacebookAI/roberta-base
