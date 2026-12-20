# sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r2

## Resumen

`sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r2` es un checkpoint de ajuste fino (LoRA) sobre el modelo base Qwen/Qwen3.5-2B, publicado por el usuario sanggusti como parte de un estudio de ajuste fino con preferencias nativas ("native-preference-tuning") orientado a lenguas de bajos recursos. El objetivo concreto es mejorar el razonamiento aritmetico en javanes (codigo `jv`) evaluado sobre el conjunto GSM8K traducido a ese idioma, partiendo de un modelo base que ya rinde de forma aceptable en ingles pero muy deficientemente en javanes.

El modelo se entrena con la metodologia RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) mediante adaptadores LoRA de rango 16 sobre todas las capas lineales, usando el dataset `sanggusti/gsm8k-jv-rft` (395 filas) durante 3 epocas. Es un artefacto de investigacion, no un modelo listo para produccion, y su interes radica en documentar el compromiso entre mejora en el idioma objetivo (+4,47 puntos de exactitud en javanes) y olvido catastrofico en ingles (-2,05 puntos) en un modelo de 2B de parametros.

La relevancia actual es doble: por un lado, muestra una receta reproducible para adaptar modelos pequenos a idiomas de bajos recursos con recursos minimos; por otro, expone de forma transparente las metricas de regresion linguistica, algo poco habitual en checkpoints de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (modelo base Qwen/Qwen3.5-2B; el repo ocupa 3,9 GB) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; el autor no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Javanes (`jv`) como idioma de entrenamiento; el modelo base Qwen3.5-2B soporta multilingue, pero no se detalla la lista |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) |
| Metodo de ajuste | LoRA (r=16, alpha=32, dropout=0.05, all-linear) |
| Dataset de entrenamiento | `sanggusti/gsm8k-jv-rft` (395 filas, revision `a3b0e161...`) |
| Semilla | 22 |
| Epocas | 3 |
| Learning rate | 2e-4, cosine, warmup 0.03 |
| Batch size | 4 |

## Arquitectura y entrenamiento

El checkpoint es un adaptador LoRA sobre Qwen/Qwen3.5-2B, un modelo de la familia Qwen3.5 con tag de arquitectura `qwen3_5_text`. El ajuste se realiza con LoRA de rango 16 y alpha 32 sobre todos los modulos lineales del transformer (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`), lo que indica que el modelo base incorpora algun tipo de atencion lineal o hibrida con proyecciones de estado, aunque la model card no detalla la arquitectura interna.

El entrenamiento se enmarca en un estudio de "native-preference-tuning" con la configuracion `s01b_language_medium`. El metodo es RFT-SFT: primero se genera un conjunto de respuestas filtradas por recompensa (Rejection Fine-Tuning) sobre GSM8K en javanes, y despues se ajusta con SFT supervisado sobre esas respuestas. Se usan 395 filas del dataset `sanggusti/gsm8k-jv-rft`, 3 epocas, batch size 4, learning rate 2e-4 con scheduler coseno y warmup del 3 %, `train_on_inputs=True`. No se menciona RLHF, DPO ni decodificacion especulativa.

## Capacidades

- Generacion de texto conversacional en javanes y, por herencia del modelo base, en otros idiomas.
- Razonamiento aritmetico y resolucion de problemas de matematicas de nivel escolar (GSM8K) en javanes, con una mejora medible respecto al base.
- Capacidad de seguir instrucciones en formato conversacional (tag `conversational`).
- No se documenta soporte explicito de tool calling, function calling, agentes o razonamiento multi-paso mas alla del propio razonamiento aritmetico.
- No se documentan capacidades de vision, audio ni modo "thinking".
- Capacidades multilingues: el modelo base es multilingue, pero el ajuste se ha realizado solo en javanes y no se evalua el resto de idiomas salvo el ingles como control de olvido.

## Casos de uso

- Investigacion sobre ajuste fino en lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar tecnicas de RFT-SFT con LoRA en javanes, comparando deltas frente al modelo base con intervalos de confianza Wilson.
- Evaluacion de olvido catastrofico: permite medir cuanto se degrada el rendimiento en ingles (-2,05 puntos en GSM8K-en) al especializar un modelo de 2B en otro idioma, util para disenar estrategias de mitigacion (replay de datos, regularizacion).
- Prototipado de tutoria matematica en javanes: para generar explicaciones paso a paso de problemas aritmeticos escolares en un contexto educativo de bajos recursos, siempre con revision humana por la tasa de acierto del 28 %.
- Generacion de datos sinteticos en javanes: el modelo puede usarse para producir candidatos de soluciones que luego se filtran por exactitud numerica, alimentando iteraciones posteriores de RFT.
- Baseline para comparativas de metodos: sirve como referencia en estudios que comparen SFT puro, DPO, ORPO u otras variantes de preferencia sobre el mismo base Qwen3.5-2B.
- Despliegue en entornos con recursos limitados: al ser un adaptador sobre un modelo de 2B, puede ejecutarse en GPU de consumo para experimentos de investigacion, aunque no se recomienda en produccion por su alcance de investigacion.
- Analisis de calibracion linguistica: util para estudiar como un modelo pequeno distribuye su capacidad entre idiomas cuando se ajusta con datos escasos (395 filas).

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale`, temperatura 0.0, max tokens 2048, intervalos Wilson al 95 %. El delta es la diferencia en puntos de exactitud frente al modelo base evaluado en el mismo split.

| Eval | Condicion | Exactitud | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles (control de olvido) | 0,7703 [0,747; 0,792] | 1319 | 0,7908 | -2,05 |
| jv | Nativo (idioma de entrenamiento y evaluacion coinciden) | 0,2798 [0,256; 0,305] | 1319 | 0,2350 | +4,47 |
| jv (pro1) | Nativo sobre la reinstanciacion pro1 | 0,2631 [0,240; 0,288] | 1319 | 0,2085 | +5,46 |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa, un modelo de 2B en fp16 requiere del orden de 4-5 GB de VRAM para pesos, mas KV cache; en cuantizacion de 4 bits podria bajar a 1,5-2 GB, aunque el autor no publica variantes cuantizadas.
- GPU recomendadas: no especificadas por el autor. Por tamano, cabria en RTX 3060 12 GB, RTX 4070, RTX 4090, A100, H100; en GPU de 8 GB requeriria cuantizacion.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 6-8 GB o mas en fp16, y en 4 GB con cuantizacion (no confirmado por el autor).
- Opciones de despliegue: transformers (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, aunque al ser safetensors compatible con transformers deberia poder cargarse con vLLM/TGI sin cuantizacion GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K jv | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r2 | ~2B (base Qwen3.5-2B) | No disponible | 0,2798 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | ~2B | No disponible | 0,2350 | No disponible en la informacion | Hugging Face |
| Otros checkpoints del estudio s01b | ~2B | No disponible | No disponible | MIT | No disponible en la informacion |

No se dispone de datos suficientes para comparar con alternativas de otros autores (por ejemplo, modelos ajustados a javanes de la familia Llama o Gemma) porque la informacion proporcionada no incluye sus resultados en GSM8K-jv.

## Limitaciones y advertencias

- Artefacto de investigacion: el propio autor lo etiqueta como "research artifact" y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion.
- Exactitud baja en javanes: 0,2798 sobre GSM8K-jv, es decir, mas del 70 % de los problemas se resuelven incorrectamente; no es fiable como tutor o solucionador autonomo.
- Olvido catastrofico en ingles: pierde 2,05 puntos en GSM8K-en respecto al base, lo que indica que el ajuste degrada capacidades previas.
- Sesgo de idioma: entrenado solo con 395 filas en javanes; el comportamiento en otros idiomas distintos del ingles no esta evaluado.
- Riesgo de alucinacion: no se documenta evaluacion de alucinacion ni de fidelidad; en tareas aritmeticas el riesgo de razonamientos plausibles pero incorrectos es alto dado el bajo acierto.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen3.5-2B puede tener su propia licencia que condicione el uso; debe verificarse antes de explotarlo.
- Dependencia del tokenizador y del modelo base: es un adaptador LoRA, por lo que requiere cargar Qwen/Qwen3.5-2B y aplicar el adaptador; no es un modelo autonomo.
- Sin cuantizaciones oficiales ni benchmarks adicionales (MMLU, HumanEval, etc.), lo que limita la evaluacion de su calidad general.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01b_language_medium-qwen35-2b-sft-r2
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en javanes (pro1): https://huggingface.co/datasets/sanggusti/gsm8k-jv-pro1
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
