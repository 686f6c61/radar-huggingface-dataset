# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r1

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r1` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti dentro de un estudio denominado "native-preference-tuning" (configuración `s01c_language_medium`, semilla 11). El objetivo es mejorar el rendimiento en razonamiento aritmético escolar (GSM8K) en lengua banjar (`bjn`), un idioma indonesio de bajos recursos, mediante adaptadores LoRA entrenados sobre pares de preferencia generados con el dataset `sanggusti/gsm8k-bjn-rft-pairs`.

El modelo es relevante como caso de estudio de ajuste fino de preferencias en idiomas de bajos recursos: el checkpoint reporta una mejora de +8,72 puntos de precisión en `bjn` (de 0,3450 a 0,4321) sin degradar el inglés (de 0,7908 a 0,8067), lo que sugiere que el ajuste no provoca olvido catastrófico en la tarea evaluada. Se distribuye como adaptador LoRA en formato safetensors bajo licencia MIT, con un tamaño de repositorio de 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`), con adaptadores LoRA entrenados sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | No disponible (el entrenamiento uso `max_length` de 3072 tokens) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el adaptador LoRA es compatible con cuantizacion del modelo base, pero no se documenta) |
| Idiomas soportados | `bjn` (banjar) como idioma de entrenamiento; el modelo base Qwen3.5-2B soporta multilingue, aunque no se detalla la lista |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA, libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer de la familia Qwen3.5 con modulo de texto (`qwen3_5_text`). Sobre el se aplico un ajuste fino con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32`, `lora_dropout=0.05` y modulos lineales completos (`all-linear`), incluyendo proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones de estado `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a`, lo que indica que el modelo base incorpora componentes de atencion lineal o hibrida.

El entrenamiento uso KTO (`loss_type=kto`) con `beta=0.1`, learning rate 5e-6, scheduler coseno con `warmup_ratio=0.03`, `weight_decay=0.0`, `max_grad_norm=1.0`, batch efectivo de 8 (batch 4 x acumulacion 2), 3 epocas y `max_length=3072`. El dataset de preferencia `sanggusti/gsm8k-bjn-rft-pairs` (revision `ef600368...`) contiene 422 filas, con cobertura 0,422. Se entreno sobre las entradas (`train_on_inputs=True`). No se documenta el numero total de tokens de entrenamiento ni si hubo etapas previas de SFT o RLHF.

## Capacidades

- Generacion de texto conversacional en el idioma banjar (`bjn`) y en ingles, heredadas del modelo base Qwen3.5-2B.
- Razonamiento aritmetico escolar (problemas tipo GSM8K) con evaluacion especifica mediante el scorer `numeric_match_locale`.
- Ajuste por preferencias orientado a mejorar la calidad de las respuestas en `bjn` sin degradar el ingles.
- Capacidades multilingues del modelo base Qwen3.5-2B (no se detalla la lista completa de idiomas).
- Compatibilidad con la pipeline `text-generation` de transformers y con endpoints compatibles (`endpoints_compatible`).
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Investigacion en ajuste fino de preferencias para idiomas de bajos recursos: el checkpoint sirve como referencia reproducible (semilla 11, hiperparametros completos) para estudiar KTO en banjar y comparar con otras semillas o configuraciones del mismo estudio.
- Evaluacion comparativa de modelos multilingues en tareas aritmeticas: permite medir la brecha de rendimiento entre `bjn` (0,4321) e ingles (0,8067) sobre el mismo split GSM8K y cuantificar el efecto del ajuste.
- Generacion de respuestas educativas en banjar: el modelo puede producir soluciones paso a paso a problemas aritmeticos escolares en `bjn`, util en materiales didacticos para comunidades hablantes de banjar.
- Base para experimentos de destilacion o continuacion del ajuste: al ser un adaptador LoRA sobre Qwen3.5-2B, se puede combinar con otros adaptadores o continuar el entrenamiento con nuevos pares de preferencia.
- Analisis de olvido catastrofico: el checkpoint documenta que la precision en ingles no solo no cae sino que sube (+1,59), lo que lo convierte en un caso de estudio para medir transferencia positiva entre idiomas.
- Prototipado de asistentes conversacionales de bajo coste en banjar: con 2B parametros y licencia MIT, es viable desplegarlo en entornos con recursos limitados para pruebas de concepto, siempre que se acepte la precision moderada en `bjn`.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale` (principal), temperatura de decodificacion 0,0, max tokens 2048, intervalos Wilson al 95%. La referencia base es Qwen/Qwen3.5-2B evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | checkpoint KTO nativo | 0,4321 [0,406; 0,459] | 1319 | 0,3450 | +8,72 | `sanggusti/gsm8k-bjn@87328ed9` |
| en | regresion en ingles, checkpoint KTO | 0,8067 [0,784; 0,827] | 1319 | 0,7908 | +1,59 | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El modelo base es de 2B parametros y el adaptador LoRA anade un sobrecoste minimo; en cuantizacion de 4 bits el modelo base suele caber en 4-6 GB de VRAM, pero este dato no esta confirmado en la informacion proporcionada.
- GPU recomendadas: no disponible. Por tamano del modelo base (2B), cabria en GPUs de consumo como RTX 3060/4060/4090 en cuantizacion reducida, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente si, segun el tamano del modelo base, aunque no se documenta.
- Opciones de despliegue: transformers (libreria declarada), pipeline `text-generation`, endpoints compatibles. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r1 | Base 2B + LoRA (total no verificado) | No disponible (entrenado con max_length 3072) | GSM8K bjn 0,4321; en 0,8067 | MIT | Hugging Face (63 descargas) |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | GSM8K bjn 0,3450; en 0,7908 | No disponible en esta ficha | Hugging Face |
| Otros checkpoints del estudio s01c_language_medium | Base 2B + LoRA | No disponible | No disponible | MIT (segun el patron del estudio) | No disponible |

No se dispone de datos de otros modelos comparables de la misma categoria (ajuste de preferencias en banjar sobre modelos de 2B) en la informacion proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: el autor indica que la identificacion de idioma (LID) esta por debajo del umbral de 0,90 y que la lengua esta marcada como `pool_exclude`.
- Precision moderada en banjar: 0,4321 sobre GSM8K, lejos del 0,8067 en ingles; no es adecuado para aplicaciones que exijan alta fiabilidad aritmetica en `bjn`.
- Riesgo de alucinacion: como modelo de 2B ajustado con preferencias, puede generar razonamientos plausibles pero incorrectos; la evaluacion usa coincidencia numerica, no verificacion paso a paso.
- Limitaciones de contexto: no se documenta la longitud de contexto efectiva del modelo base; el entrenamiento se limito a 3072 tokens.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- Checkpoint de investigacion: solo 63 descargas y 0 likes; no hay evidencia de validacion en produccion ni de mantenimiento.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse el tamano de pesos ni la VRAM a partir del tamano del repo (3,9 GB).
- No se documenta soporte de tool calling, agentes, vision ni modo de razonamiento extendido; no asumir estas capacidades en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de preferencia: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion bjn: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en: https://huggingface.co/datasets/sanggusti/gsm8k-en
