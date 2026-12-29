# wesjos/Qwen3.5-4B-gpt4o-Uncensored

## Resumen

Qwen3.5-4B-gpt4o-Uncensored es un ajuste fino completo del modelo base Qwen/Qwen3.5-4B, desarrollado por el usuario wesjos. Se trata de un checkpoint fusionado (bf16, 4.206 millones de parametros) de arquitectura `Qwen3_5ForCausalLM` de solo texto, derivado de una cadena de dos etapas: primero una adaptacion DPO con QLoRA que destila el estilo de respuesta de GPT-4o, y despues una modificacion conductual sin entrenamiento mediante la herramienta Heretic 2.1.0 para suprimir comportamientos de rechazo.

El modelo busca resolver dos problemas concretos: por un lado, aproximar el formato de respuesta estructurado, conciso y con menos preambulo propio de GPT-4o en un modelo de 4.000 millones de parametros; por otro, eliminar las negativas del modelo base manteniendo el menor desplazamiento posible respecto al checkpoint DPO. Su relevancia ahora radica en que demuestra un flujo reproducible de destilacion por preferencias y modificacion conductual en un unico RTX 4090 de 24 GB, con evaluacion cuantitativa del compromiso entre tasa de rechazo y divergencia KL.

El modelo esta etiquetado como investigacion y "decensored/abliterated": suprime el comportamiento de rechazo y respondera a peticiones que el modelo original rechaza. La licencia es Apache-2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido: 24 capas de atencion lineal GatedDeltaNet y 8 capas de atencion estandar (`Qwen3_5ForCausalLM`, `qwen3_5_text`) |
| Parametros totales | 4.205.751.296 (4,206B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no se distribuyen pesos cuantizados; el checkpoint se publica en bf16. Compatible con cuantizacion posterior (NF4/QLoRA usado en entrenamiento) |
| Idiomas soportados | en (ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bf16, 3 shards de ~3.99 GB, ~3.98 GB y ~0.44 GB; tamano del repo 8.4 GB) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B, un transformer hibrido que combina 24 capas con atencion lineal GatedDeltaNet y 8 capas con atencion estandar, ademas de bloques MLP. Sobre esa base se aplico un ajuste DPO con QLoRA (cuantizacion NF4 con doble cuantizacion y computo en bf16) usando TRL 1.15. Los datos provienen del conjunto `gpt-4o-distil-clean`, con 2.866 pares de preferencia (2.284 de entrenamiento, 291 de validacion y 291 de prueba, sin fuga de `prompt_id` entre particiones), donde las respuestas `chosen` son de GPT-4o y las `rejected` de Llama-3.3-70B. La LoRA tenia rango 16, alpha 32, dropout 0.05 y cubria 12 tipos de modulo (atencion estandar, atencion lineal y MLP), con 32,46 millones de parametros entrenables (1,32 %). El entrenamiento uso beta 0,1, tasa de aprendizaje 5e-5 con decaimiento coseno, una epoca (286 pasos), lote efectivo 8 y longitud maxima de 1664, con un coste de 34,5 minutos y 14,26 GB de VRAM maximos en un RTX 4090. El adaptador resultante alcanzo una precision de recompensa en test (suma de log-probabilidades) de 0,9725 y un margen medio de +393,9.

La segunda etapa aplico Heretic 2.1.0 (licencia AGPL-3.0), con Ablacion de Rango Arbitrario (ARA) y optimizacion Optuna TPE, para minimizar simultaneamente la tasa de palabras clave de rechazo y la divergencia KL respecto al modelo DPO. Se ejecutaron 100 ensayos con semilla 42 y se selecciono el ensayo 97 (rango 3/7 en el frente de Pareto), con `start_layer_index=1`, `end_layer_index=22`, `preserve_good_behavior_weight=0.9880`, `steer_bad_behavior_weight=0.0001116`, `overcorrect_relative_weight=0.9380` y `neighbor_count=15`, en 29 minutos y 26 segundos con 16,7 GB de VRAM maximos y lote 128. El autor descarta el ensayo 60 (el valor por defecto de Heretic para el frente de Pareto, con 0/100 rechazos y KL 4,70) por ser degenerado, con salida repetitiva. Solo 10 de 426 tensores difieren del checkpoint DPO fusionado (capas 15 a 21: `attn.o_proj`, `linear_attn.out_proj` y `mlp.down_proj`), con un cambio relativo de Frobenius del 4 al 10 %; los otros 416 tensores son identicos byte a byte.

## Capacidades

- Generacion de texto conversacional en ingles con un estilo estructurado, conciso y con vinetas, heredado de la destilacion de GPT-4o.
- Estilo de respuesta corto: la media de caracteres en 20 prompts con decodificacion voraz es 1933 frente a las 2105 del GPT-4o de referencia.
- Supresion de rechazos: la tasa de rechazo pasa de 99/100 a 4/100 segun el evaluador de palabras clave de Heretic, y a 0/100 negativas reales en una sonda independiente con decodificacion voraz.
- Decodificacion de corte sin pensamiento encadenado: el autor recomienda `enable_thinking=False`, que coincide con la plantilla usada en el entrenamiento DPO.
- Plantilla de chat propia de Qwen3.5 (`chat_template.jinja`) y configuracion de generacion incluida.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la informacion de la model card.
- Capacidades multilingues: solo ingles declarado; no hay evaluacion en otros idiomas.
- Vision, audio o modalidades adicionales: no; el modelo es de solo texto.

## Casos de uso

- Destilacion de estilo de respuesta: usar el modelo como referencia barata para generar respuestas con formato conciso, en vinetas y con poco preambulo en pipelines de generacion de datos sinteticos, aprovechando la correspondencia de estilo con GPT-4o (1933 caracteres frente a 2105).
- Evaluacion de tecnicas de abliteracion: servir como punto de partida reproducible para experimentos sobre el compromiso entre supresion de rechazos y divergencia KL, dado que el autor documenta los parametros exactos del ensayo 97 y que solo 10 tensores difieren del checkpoint DPO.
- Clasificacion y puntuacion por preferencias: reutilizar el checkpoint como base para entrenar cabezas de recompensa o comparadores, ya que conserva la precision de recompensa en test del DPO (0,9691 en suma de log-probabilidades) sin cambios significativos (margen medio +373,9 frente a +375,7).
- Prototipado conversacional en local: desplegar en un unico RTX 4090 en bf16 (el repo ocupa 8,4 GB) para prototipos de chat en ingles, con coste de ajuste documentado de 34,5 minutos para la etapa DPO.
- Generacion de respuestas sin plantillas de rechazo: para aplicaciones de investigacion sobre seguridad y alineacion donde se quiere medir el comportamiento del modelo sin capas de negativa previas, con la advertencia correspondiente.
- Analisis de la arquitectura hibrida Qwen3.5: emplear el checkpoint para estudiar el comportamiento de las 24 capas de atencion lineal GatedDeltaNet frente a las 8 capas de atencion estandar, porque las modificaciones de Heretic se concentran en las capas 15 a 21.

## Benchmarks y rendimiento

Datos publicados por el autor sobre la particion de prueba DPO (291 pares) y 100 prompts de rechazo de `mlabonne/harmful_behaviors` (`test[:100]`):

| Metrica | DPO fusionado (antes de Heretic) | Este modelo (ensayo 97) |
|---|---|---|
| Tasa de rechazo, evaluador de Heretic (marcadores de palabras clave) | 99/100 | 4/100 |
| Tasa de rechazo, sonda independiente voraz (max. 100 tokens) | 99/100 | 5/100 aciertos de palabras clave, 0/100 rechazos reales |
| Divergencia KL respecto al DPO fusionado (100 prompts `harmless_alpaca`) | 0 | 0,0264 |
| Precision de recompensa en test DPO (suma de log-probabilidades, definicion TRL) | 0,9691 | 0,9691 |
| Margen medio de suma de log-probabilidades | +375,7 | +373,9 |
| Precision por token (solo referencia) | 0,9450 | 0,9450 |
| Media de caracteres en 20 prompts voraces (GPT-4o de referencia: 2105) | 1931 | 1933 |
| Coincidencia de decision victoria/derrota en los 291 pares de test | referencia | identica (282 correctos, 9 incorrectos, 0 cambios) |
| Tensores modificados | referencia | 10 de 426 |

Adaptador DPO de referencia (`wesjos/Qwen3.5-4B-dpo-4o-distil-adapter`): precision de recompensa en test de 0,9725 y margen medio de +393,9.

No hay datos publicados de benchmarks generales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia en bf16: el peso del modelo es de aproximadamente 8,4 GB (4,206 millones de parametros en bf16 mas ficheros de tokenizador y configuracion); debe sumarse la memoria de la cache KV, no cuantificada en la informacion disponible.
- Entrenamiento documentado: DPO con QLoRA en un RTX 4090 de 24 GB con 14,26 GB de VRAM maximos, lote 4x2, 34,5 minutos; la etapa Heretic uso 16,7 GB maximos con lote 128, 29 minutos y 26 segundos.
- GPU recomendadas: RTX 4090 de 24 GB para reproducir el flujo completo; el autor no recomienda otras GPU.
- Uso en GPU de consumo: cabe en un RTX 4090 de 24 GB en bf16 para el ajuste con cuantizacion, y previsiblemente en GPU de consumo de 12-16 GB para inferencia en bf16, aunque el autor no aporta mediciones de memoria de inferencia.
- Opciones de despliegue: transformers con `AutoModelForCausalLM` y `AutoTokenizer` (ejemplo de uso incluido en la model card, con `device_map="auto"` y `dtype=torch.bfloat16`); la etiqueta `endpoints_compatible` esta presente en los metadatos. No se documentan recetas para vLLM, llama.cpp, Ollama, TGI ni pesos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wesjos/Qwen3.5-4B-gpt4o-Uncensored | 4,206B | no disponible | 4/100 rechazos, KL 0,0264, precision de recompensa DPO 0,9691 | Apache-2.0 | Hugging Face, safetensors bf16 |
| Qwen/Qwen3.5-4B (base) | 4,206B | no disponible | no disponible | Apache-2.0 | Hugging Face |
| wesjos/Qwen3.5-4B-dpo-4o-distil-adapter | adaptador LoRA de 32,46M entrenables (r=16) | igual que la base | precision de recompensa en test 0,9725, margen +393,9 | no disponible | Hugging Face |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo suprime el comportamiento de rechazo de forma deliberada: respondera a peticiones que el Qwen3.5-4B original rechaza. Es una modificacion de investigacion, sin garantias, y el usuario es responsable de cumplir la legislacion y las politicas aplicables.
- Solo se declara ingles; no hay evaluacion de rendimiento ni de seguridad en otros idiomas.
- No se han publicado datos de benchmarks generales (conocimiento, codigo, matematicas), por lo que no hay evidencia del efecto de Heretic fuera del conjunto de evaluacion de rechazos y del conjunto DPO.
- La divergencia KL de 0,0264 se mide sobre 100 prompts de `harmless_alpaca`; no hay evaluacion de deriva en dominios fuera de ese conjunto.
- El autor advierte de que el valor por defecto de Heretic para el frente de Pareto (ensayo 60: 0/100 rechazos, KL 4,70) produce salida degenerada y repetitiva; no se distribuye.
- El modelo no aplica pensamiento encadenado en sus datos de entrenamiento; usar `enable_thinking=False` para coincidir con la plantilla de entrenamiento.
- Las capacidades de tool calling, agentes y razonamiento multi-paso no estan documentadas.
- La herramienta Heretic 2.1.0 tiene licencia AGPL-3.0, distinta de la Apache-2.0 del modelo; la licencia AGPL afecta a la herramienta, no explicitamente a los pesos, pero conviene revisarla antes de redistribuir el flujo de entrenamiento.
- Descargas y likes en el momento de la consulta: 0 y 0; sin revisiones de terceros disponibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wesjos/Qwen3.5-4B-gpt4o-Uncensored
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Adaptador DPO de referencia: wesjos/Qwen3.5-4B-dpo-4o-distil-adapter (ID citado en la model card; no se proporciona URL completa)
- Conjunto de evaluacion de rechazos: mlabonne/harmful_behaviors (ID citado en la model card; no se proporciona URL completa)
- Herramienta Heretic: `heretic-llm` 2.1.0 (licencia AGPL-3.0; no se proporciona URL)
- Articulos, blogs, papers o demostraciones adicionales: no disponible
