# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7

## Resumen

`gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7` es un checkpoint experimental publicado por el usuario `sanggusti` en Hugging Face, resultado de un ajuste fino supervisado con LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Forma parte de un estudio interno denominado "native-preference-tuning" (configuración `s01c_language_medium`) orientado a evaluar tecnicas de ajuste en un idioma de bajos recursos: el javanes (`jv`).

El modelo se entrena con el metodo RFT-SFT (Rejection Fine-Tuning seguido de Supervised Fine-Tuning) sobre el dataset `sanggusti/gsm8k-jv-rft`, una version en javanes del conocido benchmark GSM8K de problemas matematicos de primaria. El objetivo declarado es medir la capacidad de adaptacion linguistica y de razonamiento numerico de un modelo pequeno (3B parametros) en javanes, con evaluacion mediante el scorer `numeric_match_locale` sobre el conjunto `sanggusti/gsm8k-jv`.

Su relevancia es acotada: se trata de un artefacto de investigacion con 195 descargas y cero likes, sin datos publicados de comparacion frente al modelo base. Resulta util como referencia para quien investigue fine-tuning de LoRA en idiomas de bajos recursos o quiera reproducir experimentos de ajuste de preferencias en modelos Llama 3.2 de 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), adaptado con LoRA |
| Parametros totales | No disponible (el modelo base es de 3B; el recuento del checkpoint no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Javanes (`jv`) como idioma de entrenamiento; el modelo base soporta multilingue, pero no se documenta el alcance |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parametros. Sobre el se aplica un ajuste LoRA con rango 16 (`lora_r: 16`), `lora_alpha: 32`, dropout 0,05 y modulos objetivo `gate_proj`, `o_proj`, `down_proj`, `v_proj`, `k_proj`, `up_proj` y `q_proj` (todas las capas lineales). El entrenamiento se realiza con `batch_size` 4, `learning_rate` 0,0002, scheduler coseno con `warmup_ratio` 0,03, `weight_decay` 0,0, `max_grad_norm` 1,0 y 3 epocas, con `train_on_inputs` activado.

El dataset de entrenamiento es `sanggusti/gsm8k-jv-rft` (revision `a3b0e16186670095c6ac4dccea555bd194ee2491`), con 395 filas y cobertura 0,395. El metodo se etiqueta como RFT-SFT (Rejection Fine-Tuning + SFT), es decir, se generan y filtran respuestas antes del ajuste supervisado. La semilla es 77. No se documenta el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO adicionales.

## Capacidades

- Generacion de texto conversacional en javanes, heredada del ajuste sobre Llama 3.2 3B Instruct.
- Razonamiento matematico basico orientado a problemas de tipo GSM8K (aritmetica de primaria), con evaluacion especifica mediante `numeric_match_locale`.
- Capacidad de seguir instrucciones y mantener formato conversacional, gracias al modelo base instruct.
- Soporte multilingue limitado al del modelo base; el ajuste se centra en javanes.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito (etiquetas think) en la informacion proporcionada.

## Casos de uso

- Investigacion en fine-tuning de idiomas de bajos recursos: sirve como punto de partida reproducible para comparar tecnicas RFT-SFT con LoRA en javanes sobre un modelo de 3B, usando los hiperparametros y la semilla documentados.
- Evaluacion de razonamiento aritmetico en javanes: permite medir la precision de un modelo pequeno en problemas GSM8K traducidos, con el scorer `numeric_match_locale` como metrica primaria.
- Linea base para estudios de preferencias nativas: al pertenecer a la serie `s01c_language_medium`, puede compararse con otras semillas o configuraciones del mismo estudio.
- Prototipado de tutores de matematicas en javanes: un modelo de 3B puede desplegarse en entornos con recursos limitados para asistir en problemas aritmeticos sencillos, siempre que se valide su precision (0,3374 en la evaluacion publicada).
- Experimentos academicos de adaptacion linguistica: util para analizar el impacto de LoRA en un idioma con pocos datos frente al modelo base original.
- Despliegue experimental con TGI o transformers: el tag `text-generation-inference` y `endpoints_compatible` permiten integrarlo en pipelines de inferencia estandar para pruebas controladas.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0,3374 [0,312; 0,363] (Wilson 95%) | 1319 | no disponible | no disponible | `sanggusti/gsm8k-jv@2b92d78b` |

El scorer empleado es `numeric_match_locale`, con temperatura de decodificacion 0,0 y maximo de 2048 tokens. No hay referencia del modelo base en la matriz de evaluacion ("No base reference available"), por lo que no se puede determinar la mejora atribuible al ajuste.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamano del repositorio es de 6,5 GB, lo que sugiere pesos en precision alta (probablemente bf16/fp16) del modelo de 3B; una estimacion orientativa para un modelo de 3B en bf16 seria del orden de 6-8 GB de VRAM, pero no esta confirmada por el autor.
- GPU recomendadas: no documentadas. Por tamano, un modelo de 3B cabe en GPUs consumer como RTX 3090, RTX 4090 o RTX 4080 en bf16, y en GPUs de datacenter como A100, H100 o L40S.
- Cabe en GPU consumer: previsiblemente si, en tarjetas con 8-12 GB o mas, aunque no hay confirmacion oficial.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`) y endpoints compatibles (`endpoints_compatible`). No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7 | 3B (base) + LoRA | No disponible | 0,3374 en `gsm8k-jv` (n=1319) | MIT | Hugging Face (195 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3B | No disponible en esta ficha | No disponible | Llama 3.2 Community License | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B (base) + LoRA | No disponible | No disponible | MIT (segun este checkpoint) | No disponible |

No se dispone de datos publicados de otros modelos comparables especificamente en javanes y GSM8K en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card indica "Research artifact; see the study reports for scope", por lo que no esta pensado para produccion.
- Precision baja: 0,3374 de exactitud en `gsm8k-jv` (intervalo Wilson 95%: 0,312-0,363), lo que implica que aproximadamente dos de cada tres problemas no se resuelven correctamente.
- Sin referencia del modelo base: no se puede verificar si el ajuste mejora o degrada el rendimiento original.
- Cobertura de datos limitada: solo 395 filas de entrenamiento con cobertura 0,395, lo que reduce la generalizacion.
- Alcance linguistico restringido: el ajuste se centra en javanes; el comportamiento en otros idiomas no esta documentado.
- Riesgo de alucinacion: inherente a modelos de 3B en tareas de razonamiento matematico, agravado por el bajo numero de datos de ajuste.
- Licencia MIT en el checkpoint, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia (Llama 3.2 Community License) cuyos terminos pueden aplicar al uso derivado; conviene revisarla antes de uso comercial.
- Sin datos de sesgos, contexto maximo efectivo ni cuantizaciones probadas.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r7
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
