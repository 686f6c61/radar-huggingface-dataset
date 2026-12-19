# Satyajeeth/tina-tiny-lm

## Resumen

TINA 5.8M es un modelo de lenguaje causal en ingles de 5,84 millones de parametros, entrenado desde cero por The Quintessential Gate para la categoria de modelos por debajo de 100 millones de parametros del Tiny-ML Leaderboard. Se trata de un transformer decoder-only de tipo GPT con 6 capas, anchura 256, 8 cabezas de atencion y una ventana de contexto de 256 tokens, con tokenizador ByteLevel-BPE de vocabulario 4096 y embeddings atados (tied embeddings).

El modelo se entrena sobre WikiText-103-raw (aproximadamente 171 millones de tokens BPE) y sobre los splits de entrenamiento de ARC-Easy y ARC-Challenge, con el objetivo de exponer al modelo al formato de respuesta de preguntas de opcion multiple. Su relevancia radica en que sirve como referencia reproducible de entrenamiento a muy baja escala: el autor publica el protocolo de evaluacion canonico y los scripts de reproduccion, lo que permite comparar arquitecturas y recetas de entrenamiento en el regimen de pocos millones de parametros.

No esta pensado para uso en produccion ni para tareas generativas generales, sino como objeto de estudio para investigacion en eficiencia, scaling laws a pequena escala y evaluacion estandarizada de modelos diminutos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only tipo GPT (6 capas, anchura 256, 8 cabezas, bloque 256, embeddings atados) |
| Parametros totales | 5.839.360 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en FP32 para evaluacion; no se documentan variantes GGUF ni INT8) |
| Idiomas soportados | Ingles (en) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | PyTorch (libreria pytorch); no se indica safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 6 capas con anchura 256, 8 cabezas de atencion y tamano de bloque de 256 tokens. Utiliza un tokenizador ByteLevel-BPE con vocabulario de 4096 entradas y embeddings atados entre la capa de entrada y la de salida, lo que reduce el recuento total de parametros a 5.839.360. No se emplean mecanismos de atencion lineal, mezcla de expertos ni componentes de estado recurrente (SSM).

El preentrenamiento se realiza desde cero sobre el split de entrenamiento de WikiText-103-raw (aproximadamente 171 millones de tokens BPE) mas los splits de entrenamiento de ai2_arc (ARC-Easy y ARC-Challenge, en formato pregunta mas respuesta correcta) para familiarizar al modelo con el formato de respuesta. No se entrena sobre datos de validacion ni de test. El optimizador es AdamW con schedule coseno y se selecciona el mejor checkpoint por validacion. Todo el entrenamiento se ejecuta en una unica GPU Apple Silicon mediante el backend MPS. No se documenta uso de RLHF, DPO ni ningun tipo de ajuste por preferencias.

## Capacidades

- Generacion de texto en ingles en modo causal, con contexto maximo de 256 tokens.
- Modelado de lenguaje y calculo de perplejidad a nivel de byte sobre texto en ingles.
- Exposicion al formato de respuesta de preguntas de opcion multiple (ARC-Easy y ARC-Challenge), aunque con rendimiento limitado.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue: el modelo esta etiquetado unicamente como ingles.
- No se documentan capacidades especiales como modo de pensamiento, vision o audio.

## Casos de uso

- Investigacion en scaling laws a muy baja escala: el modelo permite reproducir curvas de perdida frente a parametros y tokens en el rango de 5 millones de parametros, gracias a que el autor publica el protocolo de evaluacion y el script de reproduccion.
- Evaluacion comparativa de arquitecturas diminutas: sirve como linea base en el Tiny-ML Leaderboard para contrastar recetas de entrenamiento (tokenizador, tied embeddings, schedule) con otros modelos por debajo de 100 millones de parametros.
- Docencia y formacion en entrenamiento de LLM: al ejecutarse en una sola GPU Apple Silicon y requerir solo unos 171 millones de tokens de entrenamiento, es adecuado para demostrar el ciclo completo de preentrenamiento, tokenizacion BPE y evaluacion con perplejidad.
- Pruebas de protocolos de evaluacion estandarizados: el archivo `evaluation-report.json` y el script `canonical_evaluate.py` permiten validar implementaciones de evaluacion BLiMP, ARC-Easy y perplejidad en WikiText-2 con revisiones de dataset fijadas.
- Experimentos de tokenizacion: con un vocabulario BPE de 4096 y embeddings atados, el modelo es un banco de pruebas controlado para medir el efecto del tamano de vocabulario en perplejidad por byte y en tareas sintacticas (BLiMP).
- Analisis de exposicion a formato de respuesta: al entrenarse con los splits de entrenamiento de ARC, permite estudiar hasta que punto la exposicion al formato de respuesta mejora el rendimiento en tareas de opcion multiple sin datos de validacion.

## Benchmarks y rendimiento

Resultados publicados por el autor con el protocolo canonico de Glint (FP32, contexto 256, protocolo `glint-1.3-c3f99e2-256-byte-v1`):

| Metrica | Resultado |
|---|---:|
| Parametros | 5.839.360 |
| BLiMP (67 tareas) | 65,68 % |
| ARC-Easy (test, 2376) | 33,67 % |
| Perplejidad por byte en WikiText-2 | 2,5418 |
| Eficiencia en el leaderboard | 73,35 |
| Multiplicador de tamano | 1,136 |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos en MMLU, HumanEval, GSM8K ni otras tareas estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 100 MB en FP32 (5,84 millones de parametros a 4 bytes por parametro, unos 23 MB de pesos, mas activaciones y cache KV para contexto 256, que son despreciables).
- GPU recomendadas: cualquier GPU consumer o integrada es suficiente; el propio autor entrena y evalua en una GPU Apple Silicon con backend MPS.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, incluso iGPU) y en CPU.
- Opciones de despliegue: al publicarse como PyTorch puro con scripts `load_model.py` y `canonical_evaluate.py`, el despliegue natural es mediante PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y no se publican pesos en GGUF.
- Latencia y throughput: no disponibles en la informacion proporcionada. Por el tamano del modelo y el contexto de 256 tokens, la latencia esperada en CPU es de milisegundos por token, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. Como referencia estructural, los modelos de la misma categoria (por debajo de 100 millones de parametros) incluidos en el Tiny-ML Leaderboard serian los comparables naturales, pero no se han facilitado sus cifras.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| TINA 5.8M | 5.839.360 | 256 | CC-BY-4.0 | Hugging Face (Satyajeeth/tina-tiny-lm) |
| Alternativas del Tiny-ML Leaderboard | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Modelo extremadamente pequeno (5,84 M de parametros) y con contexto de solo 256 tokens: no es apto para generacion de texto coherente a escala de parrafo ni para tareas de razonamiento complejo.
- Entrenado unicamente en ingles; no hay soporte multilingue.
- Riesgo alto de alucinacion y de producir texto incoherente fuera de los dominios vistos (WikiText y formato ARC).
- El rendimiento en ARC-Easy (33,67 %) esta muy por debajo de un modelo util para responder preguntas; la exposicion al formato de respuesta no implica capacidad de razonamiento.
- Sesgos conocidos: no se documentan analisis de sesgo; al entrenarse sobre WikiText-103 y ARC, hereda los sesgos de esos corpus.
- Licencia CC-BY-4.0: permite uso comercial con atribucion, pero al ser un modelo de investigacion sin garantias, no se recomienda su uso en produccion.
- No se publican pesos en formatos optimizados (GGUF, safetensors) ni integraciones con motores de inferencia habituales, lo que limita su despliegue fuera de PyTorch.
- El repositorio figura con 0 descargas y 0 likes en el momento de la consulta, y un tamano de repo de 0,0 GB, lo que sugiere que los pesos podrian no estar subidos o ser de muy baja relevancia; conviene verificar la disponibilidad real de los archivos antes de usarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Satyajeeth/tina-tiny-lm
- The Quintessential Gate: https://thequintessentialgate.vercel.app
- Tiny-ML Leaderboard: https://huggingface.co/spaces/Glint-Research/Tiny-ML-Leaderboard
- Dataset WikiText: https://huggingface.co/datasets/Salesforce/wikitext
- Dataset ai2_arc: https://huggingface.co/datasets/allenai/ai2_arc
