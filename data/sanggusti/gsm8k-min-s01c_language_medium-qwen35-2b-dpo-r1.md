# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r1` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoid) derivado del modelo base `Qwen/Qwen3.5-2B`. Lo publica el usuario `sanggusti` como artefacto de investigacion dentro de un estudio de ajuste fino por preferencias nativo (configuracion de serie `s01c_language_medium`, semilla 11), orientado a mejorar el razonamiento aritmetico en el idioma minoritario `min` (minangkabau, Indonesia) sin degradar el rendimiento en ingles.

El entrenamiento se realiza con LoRA sobre modulos lineales del transformer y emplea como datos el conjunto `sanggusti/gsm8k-min-rft-pairs` (329 filas, cobertura 0,329). El resultado es un adaptador/checkpoint pequeno (repositorio de 3,9 GB) que eleva la precision en `min` de 0,2775 a 0,3146 (+3,71 puntos) manteniendo practicamente intacta la precision en ingles (0,7961 frente a 0,7908 del base).

Su relevancia es metodologica: documenta de forma reproducible hiperparametros, revisiones de dataset y evaluaciones con intervalos de Wilson, lo que permite auditar el efecto del DPO sobre un modelo de 2B en un escenario de bajos recursos linguisticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo `qwen3_5_text` (modelo base Qwen/Qwen3.5-2B) con adaptadores LoRA |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (max_length de entrenamiento: 3072 tokens) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | `min` (minangkabau) como idioma objetivo de entrenamiento; evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen 3.5 con modulo de texto (`qwen3_5_text`). Sobre el se aplica un ajuste LoRA con rango 16 y alpha 32, dropout 0,05 y modulos objetivo que cubren las proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) ademas de componentes de atencion lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que sugiere que el base incorpora mecanismos de atencion hibrida o lineal.

El metodo de alineacion es DPO con perdida `sigmoid` (beta 0,1), entrenado 3 epocas con learning rate 5e-6, scheduler coseno (0,5 ciclos), warmup ratio 0,03, batch efectivo de 16 (batch_size 4 con acumulacion de gradientes 4), `max_length` 3072, truncado `keep_end` y `train_on_inputs` activado. Los datos provienen de `sanggusti/gsm8k-min-rft-pairs` (329 pares de preferencia, revision fijada en la model card). No se documenta el numero de tokens de entrenamiento ni si hubo etapas previas de RLHF o SFT adicionales, mas alla de la referencia a un conjunto de pares RFT.

## Capacidades

- Generacion de texto conversacional en el idioma `min` y en ingles.
- Razonamiento aritmetico y resolucion de problemas tipo GSM8K (evaluado con scorer `numeric_match_locale`).
- Ajuste por preferencias para alinear respuestas en un idioma de bajos recursos.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al par `min`/ingles segun la evaluacion publicada.
- Capacidades especiales (vision, audio, modo de pensamiento): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en alineacion de bajos recursos: el checkpoint sirve como punto de comparacion reproducible para medir el efecto de DPO sigmoid sobre un modelo de 2B en un idioma minoritario, gracias a que la model card fija revisiones de dataset y semilla.
- Evaluacion de regresion multilingue: permite comprobar si el ajuste en `min` degrada el ingles, con datos concretos (0,7961 frente a 0,7908 del base sobre 1319 ejemplos).
- Educacion y tutoria aritmetica en minangkabau: el modelo puede resolver problemas de aritmetica elemental en `min`, aunque con precision limitada (31,46 %), por lo que es adecuado como base para experimentos docentes o prototipos, no para produccion.
- Generacion de pares de preferencia sinteticos: al estar entrenado con pares RFT, puede usarse para estudiar la calidad de respuestas preferidas frente a rechazadas en tareas de matematicas.
- Banco de pruebas para tecnicas de cuantizacion: un modelo de 2B con adaptadores LoRA es un candidato manejable para comparar GGUF, AWQ o GPTQ en entornos de investigacion.
- Prototipado de asistentes locales en Indonesia: puede integrarse en demos offline con `transformers` para validar flujos conversacionales antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Evaluacion con scorer `numeric_match_locale`, temperatura 0,0, max tokens 2048, intervalos de Wilson al 95 %, n = 1319 en ambos conjuntos.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,7961 [0,773; 0,817] | 1319 | 0,7908 | +0,53 |
| min | Checkpoint DPO-sigmoid nativo | 0,3146 [0,290; 0,340] | 1319 | 0,2775 | +3,71 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 3,9 GB en safetensors, por lo que en fp16 el modelo base de 2B mas adaptadores deberia caber en GPU consumer de 8 GB o superiores.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Cabe en GPU consumer: previsiblemente si (RTX 3060 12 GB, RTX 4070, RTX 4090), aunque no hay datos verificados.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles; vLLM, llama.cpp, Ollama o TGI no estan confirmados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Precision GSM8K `min` | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Qwen3.5-2B + DPO) | 2B (base) | No disponible | 0,3146 | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B | No disponible | 0,2775 | No disponible en esta ficha | Hugging Face |
| Alternativas de 2B en minangkabau | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance.
- Precision baja en `min` (31,46 %): no es adecuado para uso en produccion sin validacion adicional.
- Riesgo de alucinacion en razonamiento aritmetico, especialmente fuera del dominio GSM8K.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Cobertura limitada de idiomas: solo `min` e ingles evaluados; el resto de idiomas de Qwen3.5-2B no se ha medido tras el ajuste.
- Licencia MIT: permite uso comercial, pero el modelo base Qwen puede tener sus propias condiciones que conviene revisar.
- El recuento de parametros del repositorio no esta verificado; no debe inferirse tamano ni VRAM a partir de el.
- La evaluacion usa un unico scorer (`numeric_match_locale`) y una unica semilla (11), lo que limita la generalizacion de los deltas reportados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
