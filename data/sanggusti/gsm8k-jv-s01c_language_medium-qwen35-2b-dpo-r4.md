# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r4` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como artefacto de investigacion dentro de un estudio de ajuste de preferencias nativo sobre lenguas de bajos recursos, en concreto el javanes (`jv`). El modelo aborda la mejora del razonamiento aritmetico en javanes sobre el conjunto GSM8K traducido, sin degradar de forma apreciable el rendimiento en ingles.

El entrenamiento emplea LoRA (r=16, alpha=32, modulos lineales) sobre un conjunto de 325 pares de preferencia del dataset `sanggusti/gsm8k-jv-rft-pairs`, con 3 epocas, tasa de aprendizaje 5e-06 y longitud maxima de 3072 tokens. El resultado es un checkpoint pequeno (repo de 3,9 GB en safetensors) pensado para evaluacion academica y comparacion de metodos, no como modelo listo para produccion.

Su relevancia actual es metodologica: documenta una mejora medible en javanes (+3,79 puntos de exactitud numerica sobre el base) manteniendo e incluso mejorando ligeramente el ingles (+1,59 puntos), lo que resulta util para investigar transferencia entre idiomas en modelos multilingues pequenos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Qwen3.5 (etiqueta `qwen3_5_text`), ajuste LoRA sobre el base |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano) |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible como especificacion del checkpoint; el entrenamiento uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | javanes (`jv`) como idioma de entrenamiento; evaluado tambien en ingles (`en`) |
| Licencia | MIT (segun la model card) |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 de 2B parametros con arquitectura transformer y modulos de proyeccion tipicos de la serie (se observan `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y proyecciones `in_proj_*` asociadas a mecanismos de atencion/estado del modelo base). Sobre el base se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y modulos entrenables `all-linear`, que cubre las proyecciones de atencion, MLP y las proyecciones `in_proj_*`.

El ajuste es DPO con perdida sigmoide (`beta=0.1`), 3 epocas, batch efectivo de 16 (batch 4 con acumulacion de gradiente 4, batch por dispositivo 1), learning rate 5e-06 con scheduler coseno, warmup del 3 %, weight decay 0,0 y `max_grad_norm` 1,0. Se entrena sobre las entradas (`train_on_inputs=True`) con truncado `keep_end` y `max_length` de 3072. El dataset de preferencias tiene 325 filas (`sanggusti/gsm8k-jv-rft-pairs`, revision `0aacaf1a...`) con cobertura 0,325, generado a partir de GSM8K en javanes. La semilla es 44 y la configuracion de serie es `s01c_language_medium`.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de tipo GSM8K (problemas de palabras de nivel escolar) en javanes e ingles.
- Razonamiento paso a paso en el dominio de matematicas elementales, evaluado con el scorer `numeric_match_locale` a temperatura 0,0 y 2048 tokens maximos.
- Capacidad multilingue limitada: el entrenamiento se centra en javanes, con evaluacion de regresion en ingles.
- No consta soporte documentado de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido (etiquetas think) en la informacion disponible.
- Ajuste de preferencias orientado a mejorar la exactitud numerica final, no a estilo conversacional.

## Casos de uso

- Investigacion en ajuste de preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 44, configuracion `s01c_language_medium`) frente a otros metodos DPO o variantes de datos en javanes.
- Evaluacion de transferencia entre idiomas: permite medir si el ajuste en javanes degrada o mejora el rendimiento en ingles usando el split `sanggusti/gsm8k-en@7b1298ef` con el mismo scorer y condiciones.
- Generacion de datos sinteticos de razonamiento matematico en javanes: al estar entrenado sobre pares RFT de GSM8K en javanes, puede usarse para muestrear soluciones candidatas que luego se filtran por exactitud numerica.
- Benchmarking de tecnicas de cuantizacion y despliegue en modelos de 2B: al ser un checkpoint pequeno en safetensors, es util para probar pipelines de inferencia con vLLM, llama.cpp u Ollama y medir latencia y calidad tras cuantizar.
- Analisis de sesgos y errores en matematicas multilingues: su exactitud en javanes (0,2729) frente a ingles (0,8067) lo convierte en un caso de estudio claro de la brecha de rendimiento entre idiomas.
- Docencia y replicacion de experimentos: la model card documenta hiperparametros completos, revisiones de dataset y ledger de estudio, lo que facilita reproducir el entrenamiento en entornos academicos con una sola GPU.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split; delta en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8067 [0,784, 0,827] | 1319 | 0,7908 | +1,59 | `sanggusti/gsm8k-en@7b1298ef` |
| jv | Checkpoint DPO-sigmoide nativo | 0,2729 [0,250, 0,298] | 1319 | 0,2350 | +3,79 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada; el recuento de parametros del repo no esta confirmado y no se infiere del tamano de 3,9 GB. Como referencia cualitativa, un modelo de la familia Qwen3.5-2B en precision completa (fp16/bf16) suele requerir del orden de 4-5 GB de VRAM para pesos, mas memoria para KV cache segun contexto.
- GPU recomendadas: no disponible en la informacion proporcionada; el checkpoint esta pensado para ejecucion en `transformers` y no se documentan GPU especificas.
- Cabe en GPU de consumo: no confirmado; depende del tamano real de pesos y de la cuantizacion aplicada, datos no disponibles.
- Opciones de despliegue: `transformers` (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia estructural, el propio modelo base `Qwen/Qwen3.5-2B` actua como linea base en la evaluacion documentada (exactitud 0,7908 en ingles y 0,2350 en javanes), frente a 0,8067 y 0,2729 del checkpoint DPO. No hay datos de otros checkpoints de la misma serie (`s01c_language_medium`) ni de modelos de tamano comparable para establecer una tabla comparativa fiable.

## Limitaciones y advertencias

- Artefacto de investigacion: la model card lo declara explicitamente como tal y remite a los informes del estudio para el alcance; no esta pensado como modelo de produccion.
- Exactitud baja en javanes: 0,2729 sobre GSM8K traducido, frente a 0,8067 en ingles; la brecha entre idiomas es sustancial.
- Riesgo de alucinacion en razonamiento aritmetico: al ser un modelo de 2B ajustado sobre solo 325 pares de preferencia, la fiabilidad en problemas complejos es limitada.
- Cobertura de datos reducida: el dataset de entrenamiento tiene 325 filas con cobertura 0,325, lo que restringe la generalizacion.
- Licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar la compatibilidad con el modelo base `Qwen/Qwen3.5-2B` antes de uso comercial.
- Idiomas: solo se documenta javanes como idioma de entrenamiento y evaluacion en ingles; no hay garantias para otros idiomas.
- Sin documentacion de cuantizacion, tool calling ni despliegue en servidores de inferencia; cualquier uso en produccion requeriria validacion adicional.
- Fecha de creacion y actualizacion del repo (diciembre de 2026) y bajo numero de descargas (47) y likes (0): ecosistema de validacion practicamente inexistente.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r4
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`)
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `7b1298ef`)
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revision `2b92d78b`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
