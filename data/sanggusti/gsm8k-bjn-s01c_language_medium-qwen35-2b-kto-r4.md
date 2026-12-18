# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r4

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r4` es un checkpoint de ajuste fino por preferencias (KTO, Kahneman-Tversky Optimization) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el usuario sanggusti dentro de un estudio de preference tuning nativo para lenguas de bajos recursos. El objetivo es mejorar el rendimiento en razonamiento aritmetico (GSM8K) en banjar (bjn), una lengua de Indonesia con escasa representacion en corpus de entrenamiento.

El modelo se entrena con LoRA (r=16, alpha=32, modulos all-linear) sobre 422 pares de preferencia del dataset `sanggusti/gsm8k-bjn-rft-pairs`, con 3 epocas, learning rate 5e-06 y longitud maxima de 3072 tokens. La evaluacion reportada muestra una mejora de +6,52 puntos de exactitud numerica en banjar (0,3450 a 0,4102) y +1,52 puntos en ingles (0,7908 a 0,8059) respecto al base, lo que sugiere que el ajuste no degrada el rendimiento en ingles.

Es relevante como ejemplo reproducible de preference tuning de bajo coste para lenguas de bajos recursos, con licencia MIT y pesos en safetensors compatibles con transformers. No obstante, la propia model card advierte de que el idioma de entrenamiento `bjn` es provisional (LID por debajo del umbral 0,90), por lo que los resultados deben interpretarse como preliminares.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, adaptador LoRA sobre Qwen/Qwen3.5-2B) |
| Parametros totales | No disponible (el recuento del Hub no esta verificado; no se infiere tamano de pesos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (max_length de entrenamiento: 3072) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Banjar (bjn) como idioma de entrenamiento; ingles (en) evaluado como regresion |
| Licencia | MIT |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Tamano del repo | 3,9 GB |
| Metodo de ajuste | KTO (preference tuning) con LoRA |
| Dataset de entrenamiento | sanggusti/gsm8k-bjn-rft-pairs (422 filas, revision ef600368) |
| Modelo base | Qwen/Qwen3.5-2B |
| Semilla | 44 |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 de arquitectura transformer, y aplica un adaptador LoRA con rango 16, alpha 32, dropout 0,05 y modulos objetivo all-linear (k_proj, o_proj, q_proj, v_proj, gate_proj, up_proj, down_proj, out_proj y las proyecciones in_proj_* del bloque de atencion). El ajuste se realiza con KTO, una variante de optimizacion por preferencias que no requiere pares comparativos explicitos, usando beta 0,1 como parametro de regularizacion.

El entrenamiento emplea 422 filas del dataset `sanggusti/gsm8k-bjn-rft-pairs` (revision ef600368cdfda4fadea303c982d21a5baa44e185), con batch size 4, gradient accumulation 2, 3 epocas, learning rate 5e-06 con scheduler coseno (num_cycles 0,5, warmup_ratio 0,03) y weight_decay 0,0. La longitud maxima de secuencia es 3072 tokens y se entrena sobre las entradas (train_on_inputs=True). No se mencionan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en el dominio de problemas aritmeticos de tipo GSM8K.
- Razonamiento matematico de varios pasos orientado a la resolucion de problemas verbales.
- Capacidad multilingue limitada: el ajuste se centra en banjar (bjn) y se evalua tambien en ingles (en).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada (el modelo base Qwen3.5-2B podria tenerlo, pero no se documenta en esta ficha).
- Modo de pensamiento (thinking): no disponible en la informacion proporcionada.
- Vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Evaluacion de preference tuning en lenguas de bajos recursos: el checkpoint sirve como referencia reproducible para medir el impacto de KTO con LoRA sobre un modelo base de 2B en banjar, comparando exactitud numerica antes y despues del ajuste.
- Investigacion academica sobre alineacion multilingue: util para estudiar transferencia positiva hacia ingles (+1,52 puntos en GSM8K-en) al ajustar solo en banjar, un fenomeno relevante en la literatura de cross-lingual alignment.
- Generacion de soluciones aritmeticas en banjar: el modelo puede resolver problemas verbales de GSM8K en banjar con una exactitud reportada del 41,02 % (intervalo de Wilson 95 %: 0,384-0,437), util como linea base en tareas educativas locales.
- Experimentos de ablacion de hiperparametros: la configuracion documentada (beta 0,1, lr 5e-06, r=16, 3 epocas) permite reproducir y comparar variantes del estudio s01c_language_medium.
- Prototipado de asistentes educativos en Indonesia: el modelo puede integrarse en demos de resolucion de problemas matematicos en banjar, siempre que se asuma la tasa de acierto del 41 % y se valide con revision humana.
- Base para futuros ajustes: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede servir como punto de partida para ajustes adicionales en otras lenguas de Indonesia o para SFT posterior.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale` (principal), decoding temperature 0,0 y max tokens 2048. Intervalos de Wilson al 95 %. La referencia base es el modelo Qwen/Qwen3.5-2B evaluado en el mismo split; delta es la diferencia en puntos de exactitud.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| bjn | Checkpoint KTO nativo | 0,4102 [0,384; 0,437] | 1319 | 0,3450 | +6,52 | sanggusti/gsm8k-bjn@87328ed9 |
| en | Regresion en ingles, checkpoint KTO | 0,8059 [0,784; 0,826] | 1319 | 0,7908 | +1,52 | sanggusti/gsm8k-en@7b1298ef |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada (el recuento de parametros del Hub no esta verificado y no se infiere el tamano de pesos).
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible en la informacion proporcionada.
- Opciones de despliegue: la libreria declarada es transformers; no se documentan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos en la informacion proporcionada. El unico punto de referencia documentado es el modelo base Qwen/Qwen3.5-2B, frente al cual el checkpoint mejora +6,52 puntos en banjar y +1,52 puntos en ingles en GSM8K.

| Modelo | Parametros | Contexto | GSM8K bjn | GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Este checkpoint (KTO sobre Qwen3.5-2B) | No disponible | No disponible | 0,4102 | 0,8059 | MIT | Hugging Face (sanggusti) |
| Qwen/Qwen3.5-2B (base) | No disponible | No disponible | 0,3450 | 0,7908 | No disponible en la informacion | Hugging Face (Qwen) |

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: la model card indica que el LID (language identification) esta por debajo del umbral 0,90 y que el idioma queda en `pool_exclude`.
- La exactitud en banjar es del 41,02 %, insuficiente para uso autonomo en produccion sin revision humana.
- Riesgo de alucinacion en problemas aritmeticos: el scorer es `numeric_match_locale`, por lo que solo se mide la coincidencia numerica final, no la correccion del razonamiento intermedio.
- El modelo se entrena solo con 422 filas, lo que limita la generalizacion fuera del dominio GSM8K.
- No se documentan sesgos conocidos, pero al ser un ajuste sobre un modelo base de 2B, hereda los sesgos del base y del corpus en banjar, que no se detalla.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado.
- No se documentan capacidades de tool calling, agentes ni vision; no asumirlas en produccion.
- El recuento de parametros del Hub no esta verificado; no debe usarse para estimar VRAM ni tamano de pesos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-kto-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft-pairs
- Dataset de evaluacion en banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
