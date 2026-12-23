# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r4` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio de preference tuning nativo para lenguas de bajos recursos. El objetivo concreto es mejorar el rendimiento en tareas aritmeticas (formato GSM8K) en banjar (bjn), una lengua regional de Indonesia, sin degradar el rendimiento en ingles.

El modelo se distribuye como adaptador LoRA fusionado o checkpoint derivado en formato safetensors para la libreria transformers, con etiqueta de pipeline text-generation y licencia MIT. El repositorio ocupa 3,9 GB y acumula 101 descargas en el momento de la consulta.

Su relevancia es metodologica: documenta de forma reproducible un pipeline de DPO sobre un modelo de 2B con datos de pares generados por rejection fine-tuning (RFT), con evaluacion dual en bjn e ingles y datos de ablacion de hiperparametros, lo que lo convierte en una referencia util para investigacion en adaptacion a idiomas de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) con adaptador LoRA entrenado sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible como spec del checkpoint; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (solo se distribuyen pesos safetensors; no se listan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; ingles (`en`) evaluado para regresion. La model card declara `language: [bjn]` |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5 orientado a generacion de texto. Sobre el se aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y modulos lineales completos (`all-linear`), incluyendo proyecciones de atencion y MLP, ademas de modulos especificos de la arquitectura Qwen3.5 como `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj`, lo que sugiere mecanismos de atencion con proyecciones separadas de tipo gated o lineal.

El ajuste se realiza con DPO de perdida sigmoide (`loss_types: ['sigmoid']`), beta 0,1, learning rate 5e-6, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, weight decay 0,0, `max_grad_norm` 1,0, 3 epocas, batch efectivo de 16 (batch 4 x acumulacion 4) y `max_length` 3072 con truncacion `keep_end` y `train_on_inputs: True`. El conjunto de datos es `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368...`), con 422 filas y cobertura 0,422, generado mediante rejection fine-tuning sobre pares de preferencia. La semilla es 44. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en banjar (`bjn`) y, por herencia del modelo base, en otros idiomas.
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K, con mejora medida de +3,87 puntos en bjn y +1,14 en ingles respecto al base.
- Generacion de cadenas de razonamiento paso a paso (el formato GSM8K implica soluciones con pasos intermedios).
- Capacidad multilingue heredada de Qwen3.5-2B, aunque la evaluacion documentada se limita a bjn e ingles.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Investigacion en adaptacion a idiomas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar DPO sigmoide frente a otras perdidas (IPO, KTO) en banjar, gracias a la documentacion completa de hiperparametros y semilla.
- Evaluacion de regresion multilingue: permite medir cuanto degrada o mejora el ajuste en bjn el rendimiento en ingles, util para disenar pipelines de preference tuning que no sacrifiquen el idioma mayoritario.
- Generacion de soluciones aritmeticas en banjar para herramientas educativas: el modelo puede resolver problemas de matematicas escolares en bjn con precision del 38,36 % en el split evaluado, adecuado para prototipos de tutoria con revision humana.
- Benchmarking de tecnicas de alineacion: al estar evaluado con `numeric_match_locale` a temperatura 0,0 y max 2048 tokens, sirve como referencia en estudios comparativos de metodos de preferencia sobre modelos de 2B.
- Base para destilacion o ensemble en lenguas regionales de Indonesia: el checkpoint puede combinarse con otros adaptadores del mismo estudio (distintas semillas o configuraciones) para analizar varianza de entrenamiento.
- Prototipado de asistentes conversacionales en banjar: con 3072 tokens de contexto de entrenamiento y formato conversacional, es util para validar respuestas multi-turno en entornos de investigacion antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0,0, max tokens 2048, intervalos de Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta en puntos de accuracy.

| Eval | Condicion | Accuracy | n | Base | Delta | Datos de eval |
|---|---|---|---|---|---|---|
| bjn | Checkpoint DPO-sigmoid nativo | 0,3836 [0,358; 0,410] | 1319 | 0,3450 | +3,87 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | Regresion en ingles, checkpoint DPO | 0,8021 [0,780; 0,823] | 1319 | 0,7908 | +1,14 | `sanggusti/gsm8k-en@675872dd` |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repo ocupa 3,9 GB en safetensors, pero el recuento de parametros no esta verificado y no se debe inferir el tamano de pesos a partir de el.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del repo (3,9 GB), es plausible que quepa en GPUs consumer de 8-12 GB en precision reducida, pero esto no esta confirmado por el autor.
- Cabe en GPU consumer: no confirmado.
- Opciones de despliegue: transformers (libreria declarada), endpoints compatibles segun el tag `endpoints_compatible`. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r4` | No disponible (base Qwen3.5-2B) | 3072 tokens de entrenamiento | bjn 0,3836; en 0,8021 (numeric_match_locale) | MIT | Hugging Face, safetensors |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | bjn 0,3450; en 0,7908 en los mismos splits | No disponible en la informacion | Hugging Face |
| Otros adaptadores del estudio s01c_language_medium | No disponible | 3072 tokens de entrenamiento | No disponible | MIT (presumible por serie) | Hugging Face |

No se dispone de datos de benchmarks de terceros (MMLU, HumanEval, GSM8K estandar) para establecer comparativas adicionales.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica `pool_exclude` y un score LID por debajo del umbral de 0,90, por lo que la calidad de los datos en banjar no esta plenamente validada.
- El accuracy en bjn es del 38,36 %, lo que implica una tasa de error superior al 60 % en el split evaluado; no es adecuado para uso en produccion sin supervision humana.
- Riesgo de alucinacion inherente a modelos de 2B en tareas aritmeticas y de razonamiento; no se documentan mitigaciones especificas.
- La evaluacion se limita a bjn e ingles; no hay datos sobre otros idiomas, sesgos demograficos ni robustez frente a prompts adversarios.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B puede tener sus propias condiciones que deben verificarse antes de redistribuir o desplegar comercialmente.
- El recuento de parametros no esta verificado y el tamano del repo (3,9 GB) no debe usarse para inferir requisitos de VRAM.
- No se documentan capacidades de tool calling, agentes ni vision; no asumir su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-dpo-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado papers, blogs ni demos adicionales en la informacion proporcionada.
