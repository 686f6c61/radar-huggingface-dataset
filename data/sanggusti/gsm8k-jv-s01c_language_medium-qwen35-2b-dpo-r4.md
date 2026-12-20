# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

`gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r4` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) publicado por el usuario `sanggusti` sobre el modelo base `Qwen/Qwen3.5-2B`. Forma parte de un estudio de ajuste fino nativo de preferencias sobre el idioma javanes (`jv`), orientado a lenguas de bajos recursos, y se ha entrenado con el conjunto de pares `sanggusti/gsm8k-jv-rft-pairs` (325 filas) para mejorar la resolucion de problemas aritmeticos de tipo GSM8K en javanes sin degradar el rendimiento en ingles.

El modelo se distribuye como adaptador LoRA (rango 16, alpha 32) en formato safetensors para la libreria `transformers`, con licencia MIT. Su relevancia practica es acotada: se trata de un artefacto de investigacion con 78 descargas y sin likes, cuyo interes principal es documentar el efecto del DPO sigmoide en un idioma de bajos recursos y servir de referencia reproducible (semilla 44, configuracion `s01c_language_medium`) dentro de una serie de experimentos.

Los resultados publicados muestran una mejora de +3,79 puntos de precision en javanes (de 0,2350 a 0,2729) y de +1,59 puntos en ingles (de 0,7908 a 0,8067), lo que indica que el ajuste no provoca una regresion apreciable en el idioma de alto recurso. El tamano del repositorio es de 3,9 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de `Qwen/Qwen3.5-2B` (tipo `qwen3_5_text`); ajuste fino mediante adaptador LoRA |
| Parametros totales | No disponible (el recuento del hub es sin verificar; no se infiere del tamano de pesos) |
| Parametros activos | No aplica (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | No disponible de forma explicita; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Javanes (`jv`) como idioma de entrenamiento; evaluacion tambien en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA para `transformers`) |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de ajuste | DPO con perdida sigmoide (`dpo_sigmoid`) |
| LoRA | r=16, alpha=32, dropout=0,05, modulos `all-linear` |
| Dataset de entrenamiento | `sanggusti/gsm8k-jv-rft-pairs` (325 filas, revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`) |
| Semilla | 44 |
| Tamano del repositorio | 3,9 GB |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen 3.5 con cabecera de generacion de texto (`qwen3_5_text`). Sobre ese base se aplica un adaptador LoRA con rango 16, alpha 32 y dropout 0,05 sobre todos los modulos lineales, incluyendo proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), proyecciones de mezcla (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`) y proyecciones del bloque feed-forward (`gate_proj`, `up_proj`, `down_proj`), lo que sugiere que el base incorpora componentes de atencion con proyecciones adicionales propias de la arquitectura Qwen 3.5.

El entrenamiento usa DPO con perdida sigmoide (`beta` = 0,1), 3 epocas, tasa de aprendizaje 5e-06 con planificador coseno (`scheduler_num_cycles` = 0,5), `warmup_ratio` = 0,03, `weight_decay` = 0,0, `max_grad_norm` = 1,0, batch por dispositivo de 1 con acumulacion de gradiente de 4 (batch efectivo de 4), `max_length` = 3072, truncado `keep_end` y `train_on_inputs` = True. El conjunto de pares de preferencia tiene 325 filas y procede de `sanggusti/gsm8k-jv-rft-pairs`, con cobertura documentada de 0,325. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset base.

## Capacidades

- Generacion de texto conversacional en javanes (`jv`) y en ingles (`en`), con etiquetas `conversational` en el hub.
- Resolucion de problemas aritmeticos de tipo GSM8K, evaluada con el scorer `numeric_match_locale` a temperatura 0,0 y maximo de 2048 tokens.
- Ajuste de preferencias orientado a respuestas mas alineadas en un idioma de bajos recursos, sin degradar el rendimiento en ingles.
- Capacidad multilingue limitada a los idiomas documentados (javanes e ingles); no hay evidencia de soporte para otras lenguas.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso explicito, vision, audio ni modo de pensamiento en la informacion disponible.
- Compatible con la infraestructura de `transformers` y con endpoints del hub (`endpoints_compatible`).

## Casos de uso

- Investigacion sobre ajuste de preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible (semilla 44, configuracion `s01c_language_medium`) para medir el efecto del DPO sigmoide frente al modelo base en javanes y en ingles.
- Evaluacion de regresion multilingue: permite comprobar si un ajuste en javanes degrada el rendimiento en ingles; los datos publicados muestran una mejora de +1,59 puntos en ingles, lo que lo hace util como referencia en estudios de interferencia entre idiomas.
- Razonamiento aritmetico escolar en javanes: adecuado para prototipos de tutoria o generacion de explicaciones de problemas de matematicas de primaria en javanes, aunque con una precision absoluta baja (0,2729) que exige validacion humana.
- Generacion de datos sinteticos de entrenamiento: puede emplearse para producir pares de respuesta en javanes que alimenten pipelines de ajuste supervisado o de RLHF en fases posteriores.
- Banco de pruebas de tecnicas de cuantizacion y despliegue: al ser un adaptador LoRA sobre un base de 2B, permite validar pipelines de fusion de adaptadores, cuantizacion y servidores de inferencia en un entorno de bajo coste.
- Analisis de sesgos y calidad linguistica en javanes: util para estudios academicos sobre cobertura, fluidez y correccion numerica de modelos pequenos en idiomas con pocos recursos.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura de decodificacion 0,0, maximo de 2048 tokens e intervalos de confianza de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado sobre el mismo split.

| Evaluacion | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8067 [0,784; 0,827] | 1319 | 0,7908 | +1,59 |
| jv | Checkpoint DPO sigmoide nativo | 0,2729 [0,250; 0,298] | 1319 | 0,2350 | +3,79 |

Datos de evaluacion: `sanggusti/gsm8k-en@7b1298ef` y `sanggusti/gsm8k-jv@2b92d78b`. No se han publicado resultados de MMLU, HumanEval, GSM8K estandar ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El repositorio ocupa 3,9 GB en safetensors, por lo que el adaptador mas el base de 2B en precision de 16 bits requiere del orden de 4-6 GB de VRAM, aunque esta cifra es una estimacion orientativa y no un dato publicado.
- GPU recomendadas: no disponible. Por el tamano del base (2B), el modelo cabe en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090; tambien en A100, H100 o L4 para despliegues en servidor.
- Cabe en GPU de consumo: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion de 8 bits y con 6 GB o mas en 4 bits, segun estimacion no verificada.
- Opciones de despliegue: `transformers` (libreria declarada), compatible con endpoints del hub; no se documentan recetas para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r4` | Base 2B + LoRA r=16 | `max_length` de entrenamiento 3072 | GSM8K jv 0,2729; GSM8K en 0,8067 | MIT | Hugging Face (78 descargas) |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | GSM8K jv 0,2350; GSM8K en 0,7908 | No disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 2B + LoRA | No disponible | No disponible | MIT (segun la serie) | No disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la propia serie de experimentos.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo califica como `Research artifact` y remite a los informes del estudio para conocer su alcance; no esta pensado para produccion.
- Precision absoluta baja en javanes (0,2729), lo que implica una tasa de error elevada en tareas aritmeticas y un riesgo alto de respuestas incorrectas sin validacion.
- Riesgo de alulcinacion no cuantificado: no se han publicado evaluaciones de fidelidad, calibracion ni tasas de alucinacion.
- Sesgos conocidos: no disponible; no se documenta analisis de sesgos en la model card.
- Cobertura linguistica restringida a javanes e ingles; no hay evidencia de generalizacion a otros idiomas.
- Contexto limitado a `max_length` de 3072 tokens durante el entrenamiento; el contexto efectivo de inferencia del base no se detalla.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse antes de redistribuir o desplegar en produccion.
- Al ser un adaptador LoRA, requiere cargar el modelo base y aplicar el adaptador; no es un checkpoint autonomo listo para servidores que no soporten LoRA.
- El recuento de parametros del hub no esta verificado y no debe usarse para dimensionar despliegues.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs
- Dataset de evaluacion en javanes: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
