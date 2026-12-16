# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r7

## Resumen

Checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) sobre el modelo base Qwen/Qwen3.5-2B, desarrollado por el autor sanggusti dentro de un estudio de preference tuning nativo para lenguas de bajos recursos. El entrenamiento se realiza en javanes (`jv`) usando el conjunto `sanggusti/gsm8k-jv-rft-pairs` (325 filas) con adaptadores LoRA (r=16, alpha=32) sobre todos los modulos lineales, y el objetivo es mejorar el razonamiento aritmetico en javanes sin degradar el rendimiento en ingles.

El modelo se distribuye como un artefacto de investigacion (research artifact) con licencia MIT y etiqueta `qwen3_5_text`, lo que indica que el backbone pertenece a la familia Qwen3.5 de 2B de parametros. Su relevancia actual radica en que documenta de forma reproducible (semilla 77, hiperparametros completos, revisiones de dataset fijadas) el efecto de DPO sobre un modelo pequeno multilingue en un idioma de bajos recursos, con evaluacion en dos condiciones: regresion en ingles y rendimiento nativo en javanes.

El checkpoint ocupa 3.9 GB en el repositorio, aunque ese tamano corresponde al conjunto de pesos y no permite inferir el numero exacto de parametros del modelo base. No se dispone de informacion sobre la arquitectura interna mas alla de la etiqueta `qwen3_5_text` y del uso de proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, compatibles con capas de atencion/estado de tipo lineal o hibrido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de la familia Qwen3.5 (etiqueta `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanes (`jv`) como idioma de entrenamiento; evaluacion tambien en ingles (`en`) |
| Licencia | MIT (segun la model card) |
| Formato de pesos | safetensors (libreria `transformers`) |
| Metodo de ajuste | DPO con perdida sigmoid, LoRA (r=16, alpha=32, dropout=0.05, all-linear) |
| Modelo base | Qwen/Qwen3.5-2B |
| Dataset de entrenamiento | sanggusti/gsm8k-jv-rft-pairs (325 filas, revision 0aacaf1a) |
| Semilla | 77 |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B y se ajusta mediante DPO (Direct Preference Optimization) con funcion de perdida sigmoid, no con RLHF clasico. El ajuste se aplica con LoRA sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`), con rango 16, alpha 32 y dropout 0.05. La presencia de proyecciones `in_proj_*` sugiere que el backbone incorpora capas de atencion lineal o de estado recurrente junto con atencion estandar, aunque la model card no lo detalla.

Los hiperparametros documentados son: batch size 4, acumulacion de gradientes 4, learning rate 5e-6 con scheduler coseno (0.5 ciclos, warmup 0.03), 3 epocas, `max_length` 3072 con truncamiento `keep_end`, `beta` 0.1, `max_grad_norm` 1.0, weight decay 0.0 y `train_on_inputs` activado. El conjunto de datos tiene 325 filas con cobertura 0.325 sobre el split de entrenamiento, lo que indica un entrenamiento parcial sobre el dataset completo de pares de preferencia. No se documenta el numero total de tokens vistos ni la composicion detallada del dataset mas alla de su origen GSM8K en javanes.

## Capacidades

- Generacion de texto y razonamiento aritmetico en javanes, orientado a problemas de tipo GSM8K (problemas verbales de matematicas de primaria).
- Razonamiento en ingles mantenido tras el ajuste: la evaluacion de regresion en ingles reporta 0.7998 de precision frente a 0.7908 del base (+0.91 puntos).
- Mejora en javanes: 0.2745 de precision frente a 0.2350 del base (+3.94 puntos) en el split de evaluacion nativo.
- Ajuste por preferencias (DPO sigmoid) para alinear respuestas con pares preferidos del dataset `gsm8k-jv-rft-pairs`.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think).
- Capacidades multilingues limitadas a los idiomas evaluados (jv, en); no hay informacion sobre otros idiomas.

## Casos de uso

- Investigacion en preference tuning para lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 77, hiperparametros y revisiones fijadas) para estudiar el efecto de DPO sigmoid sobre un modelo de 2B en javanes.
- Evaluacion de regresion multilingue: util para medir cuanto degrada o mejora un ajuste en javanes el rendimiento en ingles, con datos de referencia del base (0.7908 en `gsm8k-en`).
- Generacion de soluciones aritmeticas en javanes: el modelo puede resolver problemas verbales de matematicas escolares en javanes, con una precision del 27,45 % en el split evaluado, adecuada para prototipos de tutoria educativa.
- Base para ajustes posteriores: al ser un checkpoint LoRA-DPO sobre Qwen3.5-2B, puede servir como inicializacion para experimentos adicionales de SFT o DPO en javanes u otras lenguas austronesias.
- Analisis de alineacion por preferencias: el par de checkpoints (base y DPO) permite estudiar el desplazamiento de la distribucion de respuestas antes y despues del ajuste con perdida sigmoid frente a otras variantes de DPO.
- Prototipos de bajo coste en entornos con GPU consumer: al tratarse de un modelo de 2B, es viable ejecutarlo en una unica GPU de gama media para pruebas de concepto de razonamiento matematico en javanes.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0.0, max tokens 2048 e intervalos de confianza Wilson al 95 %. La referencia base es el modelo base fijado evaluado en el mismo split; delta es la diferencia en puntos de precision.

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0.7998 [0.777, 0.821] | 1319 | 0.7908 | +0.91 | sanggusti/gsm8k-en@7b1298ef |
| jv | Checkpoint DPO-sigmoid nativo | 0.2745 [0.251, 0.299] | 1319 | 0.2350 | +3.94 | sanggusti/gsm8k-jv@2b92d78b |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia general para un modelo de 2B en precision bf16, se situa en torno a 4-5 GB de VRAM, y en cuantizacion de 4 bits alrededor de 2 GB, pero estos valores no estan confirmados en la model card.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano (2B), deberia caber en GPU consumer como RTX 3060 12 GB, RTX 4070 o RTX 4090, pero no hay datos oficiales que lo confirmen.
- Opciones de despliegue: la libreria declarada es `transformers`; no se mencionan vLLM, llama.cpp, Ollama ni TGI. El formato safetensors permite cargarlo con `transformers` y, previsiblemente, con vLLM, aunque no esta documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r7 | No disponible (base Qwen3.5-2B) | No disponible | jv: 0.2745; en: 0.7998 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (segun nombre) | No disponible | jv: 0.2350; en: 0.7908 | No disponible | Hugging Face |
| Otros modelos de 2B para javanes | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre modelos comparables adicionales en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion (research artifact): la propia model card remite a los informes del estudio para conocer su alcance y no esta pensado como modelo de produccion.
- Precision baja en javanes (0.2745): el rendimiento absoluto en el benchmark nativo es limitado, aunque mejora al base en 3.94 puntos.
- Datos de entrenamiento reducidos: solo 325 filas con cobertura 0.325, lo que limita la generalizacion y aumenta el riesgo de sobreajuste al split.
- Riesgo de alucinacion: como modelo de generacion de texto de 2B ajustado con DPO sobre un dataset pequeno, puede producir razonamientos plausibles pero incorrectos, especialmente fuera del dominio GSM8K.
- Sesgos conocidos: no se documentan sesgos especificos, pero al entrenarse en javanes e ingles no hay garantia de comportamiento adecuado en otros idiomas.
- Restricciones de licencia: la model card declara MIT, aunque la informacion de Hugging Face indica "licencia no disponible"; conviene verificar la licencia efectiva antes de uso comercial.
- Caveat de produccion: no hay documentacion sobre cuantizacion, despliegue en servidores de inferencia ni latencias, por lo que requiere validacion propia antes de integrarlo en un sistema.
- La longitud de contexto efectiva no esta documentada; el `max_length` de 3072 corresponde al entrenamiento y no garantiza el contexto soportado en inferencia.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r7
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
