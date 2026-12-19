# sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8

## Resumen

`gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8` es un checkpoint de ajuste fino mediante LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario sanggusti dentro de un estudio de preference tuning en lenguas de bajos recursos. El objetivo es especializar el modelo en tareas de razonamiento aritmetico en javanes (`jv`), concretamente sobre el conjunto de datos `sanggusti/gsm8k-jv-rft`, una adaptacion al javanes del benchmark GSM8K.

El modelo emplea la arquitectura Llama 3.2 de 3.000 millones de parametros con adaptadores LoRA entrenados sobre todos los modulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). Se trata de un artefacto de investigacion orientado a evaluar tecnicas de RFT-SFT (rejection fine-tuning combinado con supervisado) en un idioma de bajos recursos, no de un modelo de produccion generalista.

Su relevancia radica en que documenta de forma reproducible (hiperparametros, revision de dataset, semilla, evaluacion con intervalos de Wilson) un experimento de ajuste en javanes sobre un modelo comercialmente permisivo (MIT en el adaptador, aunque el modelo base tiene su propia licencia), lo que facilita la replicabilidad en investigacion de NLP multilingue de bajos recursos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino mediante LoRA |
| Parametros totales | 3B en el modelo base; el adaptador LoRA se suma sobre el base (rango r=16, alpha=32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Llama-3.2-3B-Instruct) |
| Tipos de cuantizacion | No disponibles en la informacion proporcionada; el repo contiene pesos safetensors |
| Idiomas soportados | Javanes (`jv`) como idioma de entrenamiento; el base soporta multilingue segun Llama 3.2 |
| Licencia | MIT (adaptador); el modelo base `meta-llama/Llama-3.2-3B-Instruct` tiene su propia licencia |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parametros con atencion agrupada por consultas y contexto extenso (segun la documentacion del base). Sobre el se aplica un ajuste fino con LoRA de rango 16 y alpha 32, con dropout 0,05, sobre todos los modulos lineales del transformer. El entrenamiento se realizo con `train_on_inputs=True`, 3 epocas, tasa de aprendizaje 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, batch size 4, weight decay 0,0 y max_grad_norm 1,0, con semilla 88.

Los datos de entrenamiento son 395 filas del dataset `sanggusti/gsm8k-jv-rft` (revision `a3b0e16186670095c6ac4dccea555bd194ee2491`), una version en javanes del benchmark GSM8K destinada a razonamiento aritmetico de varios pasos. El metodo se etiqueta como RFT-SFT (rejection fine-tuning seguido de supervisado) dentro de un estudio de preference tuning nativo. No se documenta en la model card el numero total de tokens de entrenamiento ni la composicion completa del dataset, mas alla de las 395 filas citadas.

## Capacidades

- Generacion de texto en javanes (`jv`) y, por herencia del base, en otros idiomas.
- Razonamiento aritmetico de varios pasos sobre problemas estilo GSM8K traducidos al javanes.
- Conversacion multi-turno (heredada del modelo instruct base).
- Capacidad de seguir instrucciones (instruction following) del base Llama-3.2-3B-Instruct.
- No se documenta soporte explicito de tool calling, function calling ni agentes en la informacion disponible.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Investigacion en NLP de bajos recursos: permite reproducir y comparar tecnicas de RFT-SFT en javanes sobre un base pequeno (3B), con hiperparametros y semilla documentados, para estudiar el efecto del ajuste en un idioma con pocos datos.
- Evaluacion comparativa de metodos de preference tuning: el checkpoint forma parte de una serie (`s01c_language_medium`) con condiciones controladas, util para medir deltas frente a baselines en el mismo benchmark (`sanggusti/gsm8k-jv`).
- Prototipado de tutores aritmeticos en javanes: el modelo puede resolver problemas de matematicas escolares traducidos, util como base para experimentos de asistencia educativa en ese idioma.
- Generacion de datos sinteticos en javanes: al estar ajustado sobre GSM8K-jv, puede emplearse para producir soluciones paso a paso que sirvan como datos de entrenamiento para modelos mayores.
- Analisis de sesgos y transferencia linguistica: sirve para estudiar como un ajuste LoRA de bajo rango sobre un base multilingue afecta al rendimiento en un idioma de bajos recursos frente a otros.
- Banco de pruebas de infraestructura de inferencia: por su tamano (3B) y formato safetensors, es adecuado para validar pipelines de despliegue con transformers o TGI en entornos de investigacion.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| jv | native, contrast base | 0,3419 [0,317; 0,368] (Wilson 95 %) | 1319 | No disponible | No disponible | `sanggusti/gsm8k-jv@2b92d78b` |

El scorer empleado es `numeric_match_locale` (principal), con temperatura de decodificacion 0,0 y max tokens 2048. No se proporciona referencia del modelo base en la matriz de evaluacion, por lo que no se puede calcular el delta de mejora. No hay resultados publicados de MMLU, HumanEval, GSM8K en ingles u otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al partir de un modelo de 3B, la inferencia en fp16 requiere del orden de 6-8 GB de VRAM, y en cuantizacion de 4 bits del orden de 2-3 GB (estimacion orientativa, no confirmada en la informacion proporcionada).
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, cabria en GPUs consumer como RTX 3090/4090 en fp16 y en GPUs de datacenter (A100, H100) con holgura.
- Compatibilidad con GPU consumer: probable en RTX 3090/4090 y similares con >=8 GB de VRAM en fp16; no confirmado en la model card.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles (tag `endpoints_compatible`). No se mencionan llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en javanes | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8 | 3B (base) + LoRA | No disponible | 0,3419 en `gsm8k-jv` (n=1319) | MIT (adaptador) | Hugging Face, 162 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3B | Segun documentacion del base | No evaluado en `gsm8k-jv` en la informacion disponible | Licencia Llama 3.2 | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | 3B (base) + LoRA | No disponible | No disponibles en la informacion proporcionada | MIT (adaptador) | Hugging Face (mismo autor) |

No se dispone de datos de benchmarks de modelos comparables en javanes dentro de la informacion proporcionada, por lo que la comparativa cuantitativa no es posible.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como "research artifact" y remite a los informes del estudio para conocer su alcance; no esta pensado para uso en produccion.
- Riesgo de alucinacion: al ser un ajuste sobre un modelo de 3B con solo 395 filas de entrenamiento, la fiabilidad en problemas aritmeticos fuera de la distribucion de GSM8K-jv es limitada.
- Cobertura de datos reducida: el dataset de entrenamiento tiene 395 filas, lo que puede provocar sobreajuste y baja generalizacion a otros dominios en javanes.
- Evaluacion incompleta: no hay referencia del modelo base en la matriz de evaluacion, por lo que no se puede cuantificar la mejora atribuible al ajuste.
- Idiomas: el entrenamiento se limita a javanes (`jv`); el rendimiento en otros idiomas depende del base y no esta documentado.
- Licencia: el adaptador es MIT, pero el uso del modelo base `meta-llama/Llama-3.2-3B-Instruct` esta sujeto a la licencia de Llama 3.2, que impone condiciones adicionales para uso comercial.
- Formato: solo se distribuyen pesos safetensors; no hay versiones GGUF ni cuantizadas publicadas en la informacion disponible.
- Sin datos de sesgos documentados ni de evaluaciones de seguridad en la informacion proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-llama32-3b-sft-r8
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-jv
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
