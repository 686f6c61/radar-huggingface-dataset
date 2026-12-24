# sanggusti/dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1

## Resumen

`dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1` es un adaptador LoRA de ajuste por preferencias (DPO con funcion sigmoide, segun el nombre del run) entrenado sobre el modelo base Qwen/Qwen3.5-2B y publicado por el usuario sanggusti. Forma parte de un estudio de "native-preference-tuning" (configuracion `s01a_language_medium`) orientado a lenguas de bajos recursos, en concreto el idioma `min` (minangkabau, familia de lenguas indonesias), con objetivo declarado de investigacion y evaluacion en aritmetica escolar (GSM8K).

El checkpoint es de desarrollo ("dev checkpoint, pilot/smoke run"): el repositorio no registra los datos de entrenamiento ni los hiperparametros mas alla de la configuracion del adaptador. La evaluacion publicada usa el scorer `numeric_match_locale` con intervalos de Wilson al 95 % y muestra una precision de 0,2828 en `min` y 0,7877 en `en` sobre el split de desarrollo (n = 1319 por idioma), sin referencia del modelo base.

Su relevancia es metodologica: sirve como ejemplo reproducible de ajuste por preferencias con LoRA sobre un modelo de ~2B para un idioma de bajos recursos, con licencia MIT y artefactos en safetensors compatibles con el ecosistema transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de decodificacion (tipo `qwen3_5_text`) con adaptador LoRA (r=16, alpha=32, dropout=0.05) |
| Parametros totales | No disponible (el recuento del repositorio es sin verificar; no debe inferirse el tamano de pesos ni la VRAM a partir de el) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan versiones GGUF ni cuantizadas) |
| Idiomas soportados | `min` (entrenamiento) y herencia del modelo base; lista oficial de idiomas no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers); tamano del repo 3,9 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre `Qwen/Qwen3.5-2B`. Los modulos objetivo del adaptador son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` y las proyecciones `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, lo que indica que el ajuste cubre tanto las capas de atencion como las proyecciones de un bloque lineal o de estado recurrente del modelo base. El rango es 16, con `lora_alpha` 32 y `lora_dropout` 0,05.

El procedimiento de entrenamiento se etiqueta como DPO con funcion sigmoide (`dpo-sigmoid`), dentro de la serie `s01a_language_medium` y del run `r1`. Los datos de entrenamiento no estan registrados en el repositorio ("Training data not recorded in the repo for this run"), y no se documentan el numero de tokens, la composicion del dataset, el uso de RLHF adicional ni detalles de decodificacion especulativa o atencion lineal. El autor lo describe explicitamente como ejecucion piloto o de humo.

## Capacidades

- Generacion de texto conversacional en el idioma `min`, heredando las capacidades generales de Qwen/Qwen3.5-2B.
- Razonamiento aritmetico de problemas textuales (GSM8K) segun la evaluacion publicada.
- Capacidad multilingue parcial: precision elevada en ingles (0,7877) y baja en `min` (0,2828) en el split de desarrollo evaluado.
- Comportamiento conversacional (etiqueta `conversational` en el repositorio).
- No se documentan soporte de tool calling, uso de agentes, vision, audio ni modo de razonamiento explicito; no disponible.
- Compatible con endpoints de inferencia (etiqueta `endpoints_compatible`).

## Casos de uso

- Investigacion en ajuste por preferencias para lenguas de bajos recursos: punto de partida reproducible para comparar DPO sigmoide con otras variantes (IPO, KTO) sobre el mismo modelo base y el mismo idioma `min`.
- Evaluacion de metodologias de alineamiento: el repositorio incluye pins de revisiones de datos y exportaciones de evaluacion, utiles para replicar el protocolo con scorer `numeric_match_locale` e intervalos de Wilson.
- Generacion de respuestas en minangkabau en entornos de investigacion linguistica: util para generar candidatos y analizar errores frente a un modelo base sin adaptar.
- Analisis de transferencia entre idiomas: comparar el rendimiento en `en` frente a `min` permite medir cuanto se degrada la tarea aritmetica al aplicar un ajuste por preferencias multilingue.
- Servicios de inferencia ligeros en prototipos: al estar marcado como `endpoints_compatible` y con licencia MIT, puede desplegarse en pruebas internas mediante el stack de transformers sin coste de licencia.
- Generacion de datos sinteticos de bajo riesgo para tareas escolares sencillas en indonesio: util como filtro o generador de candidatos en un pipeline de anotacion posterior.

## Benchmarks y rendimiento

Evaluacion publicada en la model card con scorer `numeric_match_locale` (acierto numerico exacto por localizacion) e intervalos de Wilson al 95 %:

| Eval | Idioma | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| dev eval (fuera de la matriz) | `min` | 0,2828 [0,259; 0,308] | 1319 | ? | ? |
| dev eval (fuera de la matriz) | `en` | 0,7877 [0,765; 0,809] | 1319 | ? | ? |

No hay referencia del modelo base publicado ("Base: ?"), por lo que no puede atribuirse mejora ni degradacion al adaptador. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K en sus variantes estandar) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo base tiene 2B parametros por su nombre y el repo ocupa 3,9 GB en safetensors, pero el autor advierte de que el recuento de parametros del repositorio no esta verificado y no debe usarse para inferir VRAM.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU consumer: no disponible; no se especifican requisitos de VRAM ni precision de carga (fp16, bf16, 8 bits).
- Opciones de despliegue: transformers (biblioteca declarada), con compatibilidad de endpoints; no se documentan vLLM, llama.cpp, Ollama ni TGI, ni existencia de versiones cuantizadas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Base | Tipo | Contexto | Rendimiento publicado | Licencia |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1` | Qwen/Qwen3.5-2B | LoRA DPO sigmoide | No disponible | `min` 0,2828; `en` 0,7877 (n=1319) | MIT |
| Qwen/Qwen3.5-2B (modelo base) | - | Modelo completo | No disponible | No evaluado en esta ficha | No disponible |
| Otros runs de la serie `s01a_language_medium` | Qwen/Qwen3.5-2B | LoRA preferencias | No disponible | No disponible | No disponible |

No se dispone de datos de modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de desarrollo (piloto/smoke run): no apto para produccion sin evaluacion adicional.
- Datos de entrenamiento no registrados en el repositorio, lo que impide auditar la composicion del dataset y sus posibles sesgos.
- Brecha de rendimiento muy grande entre idiomas: 0,2828 en `min` frente a 0,7877 en `en`; el ajuste no alcanza paridad para el idioma de bajos recursos.
- Ausencia de referencia del modelo base: no se puede afirmar que el adaptador mejore al modelo original.
- Riesgo de alucinacion no cuantificado: el scorer numerico mide coincidencia exacta, no fidelidad del razonamiento intermedio.
- Sin longitud de contexto documentada ni cuantizaciones publicadas: despliegue en entornos con memoria limitada no verificable.
- Licencia MIT permite uso comercial, pero el modelo base y los datos subyacentes pueden tener condiciones propias que deben revisarse antes de explotarlo en produccion.
- Idiomas: la model card declara solo `min`; la lista completa de idiomas soportados no esta disponible.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-sigmoid-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluacion `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Conjunto de evaluacion `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en
