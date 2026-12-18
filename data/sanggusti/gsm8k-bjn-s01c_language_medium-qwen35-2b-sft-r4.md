# sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

`gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r4` es un adaptador LoRA publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B, entrenado mediante RFT-SFT (rejection fine-tuning seguido de supervisión) para resolver problemas aritméticos de tipo GSM8K en banjar (`bjn`), una lengua de Indonesia con muy pocos recursos. Forma parte de un estudio sobre ajuste por preferencias nativas (`s01c_language_medium`) y se publica como checkpoint de investigación, no como modelo de producción.

El objetivo concreto es mejorar la precisión en razonamiento matemático en banjar sin degradar en exceso el rendimiento en inglés. Según la evaluación del autor, el adaptador sube la precisión en banjar de 0,3450 a 0,4102 (+6,52 puntos) mientras que en inglés baja de 0,7908 a 0,7703 (−2,05 puntos), lo que documenta un compromiso explícito entre especialización lingüística y olvido catastrófico.

Es relevante porque ejemplifica una metodología reproducible de adaptación a lenguas de bajos recursos con presupuesto mínimo (529 filas de entrenamiento, LoRA de rango 16, 3 épocas) y porque publica sus métricas con intervalos de confianza Wilson al 95 %, algo poco habitual en adaptadores de investigación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5 text, según el campo `qwen3_5_text`; el adaptador LoRA se aplica sobre capas lineales) |
| Parametros totales | No disponible para el adaptador; el modelo base es Qwen/Qwen3.5-2B (tamaño nominal 2B, recuento sin verificar) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible (el repo contiene safetensors del adaptador; no se documentan GGUF ni cuantizaciones) |
| Idiomas soportados | Banjar (`bjn`) como idioma de entrenamiento; inglés evaluado como control de regresión |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA, librería transformers) |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA sobre Qwen/Qwen3.5-2B, no un modelo completo. La configuración LoRA usa rango 16, alpha 32, dropout 0,05 y módulos objetivo que cubren las proyecciones de atención y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) además de módulos específicos del bloque (`in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv`, `out_proj`), lo que sugiere que el bloque base incorpora componentes adicionales a la atención estándar. El entrenamiento se realizó con `train_on_inputs=True`, 3 épocas, batch size 4, learning rate 2e-4 con scheduler coseno, warmup ratio 0,03, weight decay 0,0 y max_grad_norm 1,0.

Los datos provienen del dataset `sanggusti/gsm8k-bjn-rft` en su revisión `790e4430`, con 529 filas y cobertura 0,529. El método se etiqueta como RFT-SFT: generación de respuestas candidatas, filtrado por corrección y ajuste supervisado posterior. La evaluación emplea el scorer `numeric_match_locale` con temperatura 0,0 y 2048 tokens máximos de decodificación, con intervalos de confianza Wilson al 95 % y comparación contra el modelo base fijado en el mismo split.

## Capacidades

- Generación de texto conversacional en banjar y en inglés, heredada del modelo base Qwen3.5-2B.
- Razonamiento aritmético de varios pasos orientado a problemas tipo GSM8K, con respuesta numérica final evaluable.
- Resolución de problemas matemáticos escolares en cadena de razonamiento, con decodificación determinista a temperatura 0,0.
- Capacidad multilingüe limitada: el entrenamiento se centra en `bjn` y la evaluación de regresión en inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido en la información disponible.
- El adaptador no añade capacidades nuevas más allá de las del modelo base; solo ajusta el comportamiento en el dominio y el idioma de entrenamiento.

## Casos de uso

- Investigación en adaptación de lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para experimentos de LoRA sobre banjar con datasets de menos de 600 ejemplos, gracias a que el autor publica hiperparámetros, revisión de dataset y semilla.
- Evaluación de olvido catastrófico: el par de métricas banjar/inglés permite medir el coste de especializar un modelo de 2B en una lengua minoritaria, útil en estudios comparativos de métodos de ajuste.
- Generación de tutores aritméticos en banjar: el modelo puede responder problemas de matemáticas escolares en cadena de razonamiento, con la salvedad de que la precisión observada es del 41 % y requiere verificación.
- Filtrado previo en pipelines de datos: puede usarse para puntuar o prefiltrar soluciones candidatas a problemas GSM8K en banjar antes de un paso de verificación simbólica.
- Prototipado de asistentes conversacionales para comunidades banjar: con 2B parámetros y cuantización adecuada puede desplegarse en hardware modesto para demos internas, no para atención al cliente en producción.
- Línea base para comparativas de métodos RFT frente a SFT puro: el checkpoint documenta delta frente al base con intervalos Wilson, lo que facilita usarlo como referencia en nuevos experimentos.
- Estudio de transferencia entre instancias del dataset: la evaluación sobre `gsm8k-bjn-pro1` (+7,35 puntos) permite analizar la robustez del ajuste ante re-instanciaciones del conjunto de datos.

## Benchmarks y rendimiento

Evaluación del autor con scorer `numeric_match_locale`, temperatura 0,0, 2048 tokens máximos, intervalos Wilson al 95 %, n = 1319 en todos los casos.

| Eval | Condición | Precisión | Base | Delta | Dataset |
|---|---|---|---|---|---|
| bjn | nativo (idioma de train y eval coinciden) | 0,4102 [0,384; 0,437] | 0,3450 | +6,52 | `sanggusti/gsm8k-bjn@87328ed9` |
| bjn (pro1) | nativo sobre re-instanciación pro1 | 0,3897 [0,364; 0,416] | 0,3161 | +7,35 | `sanggusti/gsm8k-bjn-pro1@7133d325` |
| en | regresión en inglés (control de olvido) | 0,7703 [0,747; 0,792] | 0,7908 | −2,05 | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; el repo del adaptador ocupa 3,9 GB, pero el tamaño de los pesos del adaptador no se documenta y el modelo base debe cargarse aparte.
- GPU recomendadas: no disponible. Al tratarse de un adaptador sobre un modelo base de 2B, la inferencia depende de la precisión y del backend elegidos para el base.
- Cabe en GPU de consumo: no confirmado; el tamaño del modelo base (2B) sugiere que sí en GPUs con suficiente VRAM, pero no hay datos verificados en la ficha.
- Opciones de despliegue: transformers (librería declarada). No se documentan vLLM, llama.cpp, Ollama ni TGI para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precisión bjn (GSM8K) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (LoRA sobre Qwen3.5-2B) | Base 2B + LoRA r=16 | No disponible | 0,4102 | MIT | Hugging Face, 70 descargas |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,3450 | No disponible en la información | Hugging Face |
| Otros adaptadores de la serie s01c_language_medium | No disponible | No disponible | No disponible | MIT (según este checkpoint) | No disponible |

No se dispone de datos de modelos comparables de otras familias en la información proporcionada.

## Limitaciones y advertencias

- El idioma de entrenamiento `bjn` es provisional: el autor indica que la identificación de idioma (LID) queda por debajo del umbral de 0,90 y que el idioma está en `pool_exclude`, por lo que la calidad de los datos en banjar no está garantizada.
- Precisión absoluta moderada: 0,4102 en banjar implica que aproximadamente seis de cada diez problemas se responden mal; no es apto para uso educativo o financiero sin verificación.
- Olvido en inglés: la regresión de −2,05 puntos en GSM8K en inglés muestra que el ajuste degrada capacidades previas del modelo base.
- Riesgo de alucinación en razonamiento matemático: el scorer solo comprueba la coincidencia numérica final, no la validez del razonamiento intermedio.
- Licencia MIT en el adaptador, pero el uso comercial está condicionado por la licencia del modelo base Qwen/Qwen3.5-2B, que no se detalla en la información disponible.
- Checkpoint de investigación: 70 descargas, 0 likes, sin documentación de contexto, cuantizaciones ni backend de despliegue; no se recomienda su uso en producción.
- No se documentan sesgos específicos más allá de los heredados del modelo base y de los datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-bjn-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-rft
- Dataset de evaluación banjar: https://huggingface.co/datasets/sanggusti/gsm8k-bjn
- Dataset de evaluación banjar pro1: https://huggingface.co/datasets/sanggusti/gsm8k-bjn-pro1
- Dataset de evaluación inglés: https://huggingface.co/datasets/sanggusti/gsm8k-en
