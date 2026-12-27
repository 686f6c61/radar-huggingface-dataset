# uroojakmal/trackF-gated-attention

## Resumen

Track F es un proyecto academico del curso AIXXX Generative AI (GIK Institute) que agrupa dos artefactos publicados bajo el ID `uroojakmal/trackF-gated-attention`: un adaptador LoRA de rango 16 entrenado sobre Qwen2.5-1.5B y tres checkpoints GPT de 51 millones de parametros con distintos esquemas de gating en la atencion. El objetivo declarado es estudiar el efecto del mecanismo de gated attention en un transformer pequeno y evaluar la transferencia de trazas de razonamiento de un modelo destilado de DeepSeek-R1 sobre GSM8K.

El adaptador LoRA incrementa la precision estricta sobre la etiqueta de respuesta final en el conjunto de test de GSM8K (150 problemas reservados) del 24,7 % al 58,0 %, mientras que la precision de "ultimo numero" pasa del 62,0 % al 58,0 %, diferencia no significativa. En paralelo, los tres GPT de 51M se entrenan desde cero sobre WikiText-103 durante 150M tokens con y sin compuerta en la atencion, observandose una perdida de validacion de 3,573 sin gate, 3,541 con gate por cabeza y 3,532 con gate elemento a elemento, ademas de caidas de la atencion al primer token de 2,1x a 0,7x el nivel uniforme.

El repositorio ocupa 0,4 GB y contiene pesos en formato safetensors. Es material de investigacion educativa, sin pipeline declarado, sin licencia especificada y sin metricas de benchmarks publicadas aparte de las cifras descritas en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | dos componentes: adaptador LoRA sobre Qwen2.5-1.5B y GPTs densos de 51M con gated attention (sin gate, gate por cabeza, gate elemento a elemento) |
| Parametros totales | 18.464.768 parametros entrenables en `lora_r16/`; 51M en cada checkpoint `gpt_*.pt` |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del GPT en bf16) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA); `.pt` en bf16 (checkpoints GPT) |

## Arquitectura y entrenamiento

El componente LoRA aplica adaptadores de rango 16, alpha 32 y dropout 0,05 sobre las proyecciones q, k, v, o, gate, up y down de Qwen2.5-1.5B, con 18.464.768 parametros entrenables. Se entreno durante 3 epocas sobre 600 trazas GSM8K procedentes de un conjunto de destilacion de DeepSeek-R1, filtradas para conservar solo aquellas cuya respuesta final coincide con la respuesta dorada de GSM8K. La evaluacion se realiza sobre 150 problemas de test reservados de GSM8K.

Los tres GPT de 51M se entrenaron desde cero sobre WikiText-103 durante 150M tokens, con arquitectura identica salvo por el esquema de compuerta en la atencion: sin gate, gate por cabeza (headwise) y gate elemento a elemento (elementwise). Los resultados reportados son perdida de validacion de 3,573, 3,541 y 3,532 respectivamente, y nivel de atencion al primer token de 2,1x, 0,7x y 0,7x respecto al nivel uniforme. Cada configuracion se entreno con una sola semilla. El codigo de arquitectura y entrenamiento reside en `trackF/train_gpt_gate.py` del repositorio del proyecto.

## Capacidades

- Generacion de texto en el GPT de 51M, limitada al dominio de WikiText-103 y a una ventana de contexto no especificada.
- Razonamiento matematico de nivel escolar en el adaptador LoRA, evaluado sobre GSM8K con trazas de estilo DeepSeek-R1.
- Seguimiento de trazas de razonamiento (estilo cadena de pensamiento destilada) en el adaptador LoRA.
- Aplicacion de gated attention sobre las proyecciones de atencion y MLP en Qwen2.5-1.5B (proyecciones q, k, v, o, gate, up, down).
- No se declara soporte de tool calling, function calling, agentes, vision ni audio.
- Capacidades multilingues: no disponibles (idiomas no declarados).

## Casos de uso

- Investigacion academica sobre gated attention: comparar los tres GPT de 51M (sin gate, headwise, elementwise) con las mismas condiciones de entrenamiento y una sola semilla para analizar el efecto de la compuerta sobre la perdida de validacion y el patron de atencion al primer token.
- Estudio de destilacion de trazas de razonamiento: reproducir el pipeline de filtrado de 600 trazas GSM8K derivadas de DeepSeek-R1 y entrenar el adaptador LoRA sobre Qwen2.5-1.5B para analizar la mejora en precision estricta de respuesta final (24,7 % a 58,0 %).
- Evaluacion comparativa de metricas de exactitud: usar el adaptador para contrastar la metrica "strict answer-tag" frente a "last-number accuracy" sobre el test de GSM8K, donde la card reporta 62,0 % a 58,0 % (sin significancia estadistica).
- Reproduccion de experimentos de bajo coste: el GPT de 51M y los pesos bf16 del adaptador (repo de 0,4 GB) permiten ejecutar experimentos en una unica GPU de consumo para docencia y validacion de hipotesis.
- Analisis de calibracion de atencion: medir la proporcion de atencion dedicada al primer token (2,1x, 0,7x y 0,7x del nivel uniforme) para estudiar el fenomeno de "attention sink" en modelos pequenos.
- Trabajo de tesis o portafolio: base verificable de resultados (perdida de validacion, precision en GSM8K) con codigo disponible en un repositorio acompanante, util para reproducir y extender con multiples semillas.

## Benchmarks y rendimiento

| Modelo / configuracion | Metrica | Resultado |
|---|---|---|
| Qwen2.5-1.5B base | Precision estricta en etiqueta de respuesta (150 problemas GSM8K test) | 24,7 % |
| Qwen2.5-1.5B + LoRA r16 | Precision estricta en etiqueta de respuesta (150 problemas GSM8K test) | 58,0 % |
| Qwen2.5-1.5B base | Precision de ultimo numero (150 problemas GSM8K test) | 62,0 % |
| Qwen2.5-1.5B + LoRA r16 | Precision de ultimo numero (150 problemas GSM8K test) | 58,0 % (diferencia no significativa) |
| GPT 51M sin gate | Perdida de validacion (WikiText-103, 150M tokens) | 3,573 |
| GPT 51M gate por cabeza | Perdida de validacion (WikiText-103, 150M tokens) | 3,541 |
| GPT 51M gate elemento a elemento | Perdida de validacion (WikiText-103, 150M tokens) | 3,532 |
| GPT 51M sin gate | Atencion al primer token (relativa a uniforme) | 2,1x |
| GPT 51M gate por cabeza | Atencion al primer token (relativa a uniforme) | 0,7x |
| GPT 51M gate elemento a elemento | Atencion al primer token (relativa a uniforme) | 0,7x |

No se han publicado resultados de MMLU, HumanEval u otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- El adaptador LoRA se aplica sobre Qwen2.5-1.5B; una vez fusionado, el modelo en bf16 ronda los 3 GB de pesos, por lo que cabe con holgura en GPU de consumo con 8 GB de VRAM (RTX 3060 en adelante).
- Los GPT de 51M en bf16 ocupan aproximadamente 100 MB de pesos, por lo que caben en practicamente cualquier GPU moderna o incluso en CPU.
- El repositorio completo ocupa 0,4 GB, de modo que la descarga y el almacenamiento son triviales.
- Opciones de despliegue: al ser pesos safetensors de LoRA y `.pt` de GPT, el despliegue estandar para el adaptador es el de la libreria `peft` con Qwen2.5-1.5B como base; para los GPT basta cargar el `.pt` con el codigo de `trackF/train_gpt_gate.py`. No se documentan recetas para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Track F LoRA r16 (sobre Qwen2.5-1.5B) | 18,46M entrenables | no disponible | 58,0 % precision estricta y 58,0 % ultimo numero en GSM8K test (150) | no disponible | Hugging Face (uroojakmal/trackF-gated-attention) |
| Track F GPT 51M (gate elementwise) | 51M | no disponible | Perdida de validacion 3,532 en WikiText-103 | no disponible | misma repo |
| Qwen2.5-1.5B (modelo base) | 1,5B | no disponible en la informacion aportada | 24,7 % precision estricta y 62,0 % ultimo numero en el mismo test | no disponible en esta ficha | Hugging Face (referencia) |
| Alternativas de gated attention en GPT pequenos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Los resultados se basan en una sola semilla por configuracion y en un test reducido (150 problemas de GSM8K), por lo que la significancia estadistica es limitada; la propia model card indica que la diferencia de precision de ultimo numero no es significativa.
- El adaptador se entrena sobre solo 600 trazas filtradas por coincidencia con la respuesta dorada, lo que puede introducir sesgo hacia respuestas exactas y sobreajuste al dominio GSM8K.
- Los GPT de 51M solo se entrenan sobre WikiText-103; su uso fuera de ese dominio o como sistemas generativos practicos no esta documentado.
- No hay informacion disponible sobre sesgos conocidos ni sobre riesgo de alucinacion; el repo es de curso academico y no declara filtros de seguridad.
- No se declara licencia, lo que impide asumir permisos de uso comercial; cualquier despliegue debe consultar al autor.
- No se declaran idiomas soportados, longitud de contexto ni pipeline; los pesos safetensors y `.pt` requieren cargar el codigo del proyecto para su correcto uso (el adaptador LoRA no es autocontenido sin el modelo base Qwen2.5-1.5B).
- No hay datos publicados de latencia, throughput ni recetas de despliegue servidas (vLLM, TGI, etc.), lo que limita su uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/uroojakmal/trackF-gated-attention
- Repositorio del proyecto (codigo de arquitectura y entrenamiento): referenciado en la model card como "the project repository", archivo `trackF/train_gpt_gate.py`; no se proporciona URL directa en la informacion disponible.
- No se proporcionan enlaces adicionales (papers, blogs, demos) en la informacion disponible.
