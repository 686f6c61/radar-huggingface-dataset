# sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r1

## Resumen

`sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r1` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado de `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti` como parte de un estudio de ajuste fino con preferencias nativas en entornos de bajos recursos. El entrenamiento se centra en el idioma indonesio (`id`) y utiliza el conjunto de datos `sanggusti/gsm8k-id-rft-pairs` (388 filas, revision fijada), orientado a problemas aritmeticos de tipo GSM8K.

El objetivo declarado es mejorar el rendimiento en razonamiento matematico en indonesio sin degradar el rendimiento en ingles: segun la evaluacion del autor, el checkpoint sube +2,58 puntos en `gsm8k-id` (0,6876 frente a 0,6619 del modelo base) y +0,83 puntos en `gsm8k-en` (0,7991 frente a 0,7908). Se trata de un artefacto de investigacion con licencia MIT, disenado para reproducibilidad y experimentacion, no como un modelo de produccion pulido.

La relevancia actual radica en que documenta una receta completa y trazable (hiperparametros, revisiones de datos, intervalos de confianza de Wilson) para aplicar DPO con LoRA sobre un modelo de 2B en un idioma de bajos recursos, un escenario poco cubierto en la literatura abierta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3.5, tag `qwen3_5_text`) con adaptadores LoRA fusionados o aplicados sobre el modelo base |
| Parametros totales | No disponible (el modelo base es `Qwen/Qwen3.5-2B`; el recuento de parametros del checkpoint no esta verificado) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible en la model card; el entrenamiento uso `max_length` de 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | Indonesio (`id`) como idioma objetivo de entrenamiento; el modelo base Qwen3.5-2B soporta multilingue, pero no se detalla la lista |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |
| Tamano del repositorio | 3,9 GB |
| Metodo de ajuste | DPO con perdida sigmoide (`dpo_sigmoid`), LoRA con `r=16`, `alpha=32`, `dropout=0.05`, modulos lineales |
| Dataset de entrenamiento | `sanggusti/gsm8k-id-rft-pairs` (revision `8452b953...`, 388 filas, cobertura 0,388) |
| Semilla | 11 |
| Descargas / likes | 88 descargas, 0 likes |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de lenguaje causal de la familia Qwen3.5 con arquitectura transformer decoder-only. Sobre el se aplica un ajuste fino supervisado por preferencias mediante DPO con funcion de perdida sigmoide, usando adaptadores LoRA de rango 16 y alpha 32 sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, y proyecciones especificas de la arquitectura como `in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` y `out_proj`).

Los hiperparametros documentados son: `learning_rate` 5e-6, `beta` 0,1, `batch_size` 4 con `per_device_batch_size` 1 y `gradient_accumulation_steps` 4, 3 epocas, planificador coseno con `warmup_ratio` 0,03 y `scheduler_num_cycles` 0,5, `max_grad_norm` 1,0, `weight_decay` 0,0, `max_length` 3072 con `truncation_mode` `keep_end` y `train_on_inputs` activado. El conjunto de datos de preferencias tiene solo 388 filas, lo que indica un ajuste muy ligero orientado a un dominio concreto (problemas aritmeticos en indonesio).

No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal; el interes del trabajo esta en la trazabilidad experimental (revisiones fijadas de datos, intervalos de confianza de Wilson y evaluacion dual en ingles e indonesio).

## Capacidades

- Generacion de texto conversacional en indonesio e ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento aritmetico y resolucion de problemas de tipo GSM8K, con mejora medida en indonesio (+2,58 puntos) y en ingles (+0,83 puntos) respecto al base.
- Formato conversacional (`conversational` en los tags), compatible con plantillas de chat de la familia Qwen.
- Compatible con `endpoints_compatible`, es decir, desplegable en la infraestructura de Inference Endpoints de Hugging Face.
- No se documenta soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Evaluacion de tecnicas de DPO en idiomas de bajos recursos: el checkpoint sirve como referencia reproducible para comparar perdidas sigmoides frente a otras variantes de DPO sobre un modelo de 2B, gracias a los hiperparametros y revisiones de datos publicados.
- Investigacion sobre regresion multilingue: permite medir el compromiso entre mejora en indonesio y posible degradacion en ingles usando los splits `gsm8k-id` y `gsm8k-en` documentados.
- Generacion de respuestas matematicas en indonesio para tutoria educativa: el modelo puede resolver problemas aritmeticos de nivel escolar en indonesio con una precision del 68,76 % en el split evaluado, adecuado para prototipos de asistencia educativa.
- Punto de partida para ajustes adicionales: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, puede fusionarse o combinarse con otros adaptadores en pipelines de investigacion.
- Banco de pruebas de despliegue ligero: con 3,9 GB de repositorio y un modelo base de 2B, es viable ejecutarlo en GPU de consumo para experimentos de inferencia local con `transformers`.
- Analisis de calibracion y robustez: los intervalos de Wilson publicados permiten estudiar la varianza de la evaluacion con `numeric_match_locale` a temperatura 0,0 y `max_tokens` 2048.

## Benchmarks y rendimiento

Evaluacion del autor con el scorer `numeric_match_locale`, decodificacion a temperatura 0,0, `max_tokens` 2048 e intervalos de confianza de Wilson al 95 %:

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,7991 [0,777; 0,820] | 1319 | 0,7908 | +0,83 |
| id | Checkpoint DPO-sigmoide nativo | 0,6876 [0,662; 0,712] | 1319 | 0,6619 | +2,58 |

Datos de evaluacion: `sanggusti/gsm8k-en@7b1298ef` y `sanggusti/gsm8k-id@4123fdb5`. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un modelo base de 2B en precision bf16 requiere del orden de 4-5 GB de VRAM para pesos, mas memoria para el contexto (hasta 3072 tokens durante el entrenamiento); en cuantizacion de 8 bits o 4 bits el requisito baja, pero no se documentan variantes cuantizadas.
- GPU recomendadas: no se especifican. Por tamano del modelo base (2B), cabria en GPU de consumo como RTX 3060 12 GB, RTX 4070 o RTX 4090 en bf16, y en GPUs de datacenter como A100 o H100 sin problemas.
- Cabe en GPU de consumo: si, previsiblemente, al tratarse de un modelo de 2B; no hay confirmacion en la model card.
- Opciones de despliegue: `transformers` (libreria declarada) y endpoints compatibles de Hugging Face. No se documenta soporte verificado de vLLM, llama.cpp, Ollama o TGI, ni existen pesos GGUF publicados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r1` | Base 2B (checkpoint no verificado) | No disponible (entrenado con 3072) | id: 0,6876; en: 0,7991 | MIT | Hugging Face |
| `Qwen/Qwen3.5-2B` (base) | 2B | No disponible | id: 0,6619; en: 0,7908 | No disponible en la informacion proporcionada | Hugging Face |
| Otros checkpoints DPO de la misma serie `s01c_language_medium` | Base 2B | No disponible | No disponible | MIT (segun el patron de la serie) | No disponible |

No se dispone de datos de benchmarks de modelos comparables de terceros en la informacion proporcionada; la unica comparacion documentada es frente al modelo base.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope"; no esta pensado como modelo de produccion.
- Tamano de datos muy reducido: solo 388 filas de preferencias, lo que limita la generalizacion fuera del dominio GSM8K en indonesio.
- Riesgo de alucinacion: inherente a un modelo de 2B ajustado con DPO sobre datos aritmeticos; no se han evaluado tasas de alucinacion.
- Cobertura linguistica limitada: el entrenamiento se centra en indonesio; el rendimiento en otros idiomas distintos del ingles no esta medido.
- Posible regresion en tareas fuera de dominio: el ajuste por preferencias puede degradar capacidades generales del base no evaluadas en la model card.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse antes de redistribuir o usar comercialmente.
- Sin cuantizaciones publicadas: no hay GGUF ni formatos optimizados para inferencia en CPU o GPU de baja VRAM.
- Recuento de parametros no verificado: la plataforma advierte que el alcance del recuento de parametros no esta verificado; no debe inferirse VRAM a partir de el.
- Fecha de creacion inusual (2026-12-10) segun los metadatos: conviene verificar la procedencia y reproducibilidad del artefacto antes de confiar en el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-id-s01c_language_medium-qwen35-2b-dpo-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-id-rft-pairs
- Dataset de evaluacion (indonesio): https://huggingface.co/datasets/sanggusti/gsm8k-id
- Dataset de evaluacion (ingles): https://huggingface.co/datasets/sanggusti/gsm8k-en
