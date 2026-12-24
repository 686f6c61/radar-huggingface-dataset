# sanggusti/dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1

## Resumen

`dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1` es un checkpoint experimental de ajuste fino (LoRA, SFT-RFT) publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio sobre ajuste por preferencias nativas con configuracion de serie `s01a_language_medium`, entrenado en ingles y evaluado en la tarea GSM8K (razonamiento matematico de aritmetica de varios pasos).

El modelo es un adaptador LoRA fusionado/exportado en formato safetensors para `transformers` con arquitectura `qwen3_5_text`. Su relevancia es acotada: se trata de un checkpoint de desarrollo (pilot/smoke run) con fines de investigacion, sin pesos comparables a modelos de produccion y con datos de entrenamiento no registrados en el repositorio. Aun asi, reporta una exactitud de 0.7983 (intervalo de Wilson 95%: 0.776-0.819) sobre 1319 ejemplos de evaluacion GSM8K en ingles.

No se documenta longitud de contexto, numero de parametros activos ni composicion del dataset de entrenamiento en la informacion disponible, por lo que las especificaciones tecnicas se limitan a lo declarado en la model card y en los metadatos de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer, segun libreria `transformers`); detalles internos no disponibles |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado y no debe inferirse) |
| Parametros activos | No disponible (no se declara modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el repo contiene safetensors (no se ofrece GGUF) |
| Idiomas soportados | Ingles (`en`) declarado en la model card; los metadatos de Hugging Face no listan idiomas |
| Licencia | MIT |
| Formato de pesos | `safetensors` (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte del base `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con el metodo RFT-SFT (rejection fine-tuning seguido de supervised fine-tuning segun la nomenclatura del autor). Los hiperparametros del adaptador registrados son `lora_r = 16`, `lora_alpha = 32` y `lora_dropout = 0.05`, aplicados sobre un conjunto amplio de modulos objetivo que incluye `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y proyecciones especificas de la arquitectura Qwen (`in_proj_a`, `in_proj_b`, `in_proj_z`, `in_proj_qkv`).

No se registra informacion sobre volumen de datos de entrenamiento, composicion del dataset, numero de tokens vistos ni fases de RLHF o DPO adicionales. La model card remite a artefactos del repositorio de estudio (configuracion de serie `configs/series/s01a_language_medium.yaml`, revisiones de datos en `data/dataset_revisions.json`, exportaciones de evaluacion en `logs/...` y ledger en `docs/experiments.md` seccion 3), aunque el contenido de esos ficheros no se incluye en la informacion proporcionada. Se trata de un checkpoint de desarrollo correspondiente a un piloto o prueba de humo.

## Capacidades

- Generacion de texto conversacional en ingles con el formato `conversational` del que parte el modelo base Qwen/Qwen3.5-2B.
- Razonamiento aritmetico de varios pasos orientado a GSM8K, con evaluacion reportada mediante emparejamiento numerico (`numeric_match_locale`).
- Ajuste por preferencias y supervisado (SFT-RFT) enfocado a respuestas numericas correctas en tareas de matematicas escolares.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso generalizado fuera de la tarea GSM8K.
- Capacidades multilingues no documentadas: la model card declara unicamente `language: [en]`, aunque las etiquetas incluyen `indonesian-languages` como contexto de investigacion (sin eval en indonesio en este run).
- No se declara modo de pensamiento (thinking mode), vision ni audio. Si la arquitectura base Qwen3.5-2B incluye etiquetas think, el ajuste no documenta su comportamiento tras el fine-tuning.

## Casos de uso

- Evaluacion experimental de metodologias de ajuste por preferencias: el modelo sirve como artefacto de un estudio sobre RFT-SFT con LoRA, permitiendo reproducir y comparar la configuracion `s01a_language_medium` frente a otros checkpoints de la misma serie.
- Investigacion en razonamiento matematico de baja escala: su exactitud de 0.7983 en GSM8K (n=1319) lo hace util como referencia para estudiar el efecto de LoRA sobre modelos base de 2B parametros en tareas aritmeticas.
- Desarrollo de asistentes de apoyo educativo en ingles: el checkpoint puede integrarse en prototipos que resuelven problemas aritmeticos escolares paso a paso, aunque su caracter de checkpoint de desarrollo limita su uso en produccion.
- Banco de pruebas de pipelines de evaluacion: la propia model card documenta el scorer `numeric_match_locale` e intervalos de Wilson al 95%, por lo que el modelo funciona como caso de prueba para validar infraestructura de evaluacion de benchmarks.
- Estudio de dialectos y transferencia entre idiomas: las etiquetas `low-resource` e `indonesian-languages` indican que el autor investiga comportamiento en lenguas de bajos recursos; este checkpoint en ingles sirve como referencia base para futuros runs en indonesio.
- Generacion de datos sinteticos de razonamiento supervisado: en un pipeline de destilacion, este modelo puede generar trazas de solucion para filtrar y reentrenar modelos de mayor tamano, aunque con verificación previa de exactitud.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| `en` | dev eval (fuera de la matriz) | 0.7983 [0.776, 0.819] (Wilson 95%) | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@7b1298ef` |

El scorer utilizado es `numeric_match_locale` (primario). No se registra la estrategia de decodificacion empleada (`decoding not recorded`). No hay referencia base disponible: las evaluaciones de desarrollo quedan fuera de la matriz de comparacion, por lo que no puede calcularse el delta frente a Qwen/Qwen3.5-2B sin ajustar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros del repositorio no esta verificado y la informacion proporcionada prohibe inferir tamano de pesos o VRAM a partir de el. Como referencia orientativa (no confirmada), el modelo declara un base de 2B parametros, lo que situaria la inferencia en fp16 en torno a 4-6 GB, pero este dato no esta documentado en el repositorio.
- La model card no indica GPU recomendadas ni modelos concretos (A100, H100, RTX 4090, etc.).
- Capacidad en GPU de consumo: no disponible.
- Opciones de despliegue: el modelo se distribuye como `safetensors` con libreria `transformers`, por lo que es desplegable en vLLM, TGI o transformers directamente. No se incluye formato GGUF, por lo que llama.cpp u Ollama requeririan conversion previa a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K (en) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1` (este) | no disponible (base declarado: Qwen3.5-2B) | no disponible | 0.7983 [0.776, 0.819] (n=1319) | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | no disponible en la informacion | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Otros modelos de la serie `s01a_language_medium` | no disponible | no disponible | no disponible | MIT (segun misma licencia de serie) | Hugging Face |

No se dispone de datos suficientes para una comparativa rigurosa con alternativas de la misma categoria (modelos de 2B ajustados con LoRA para GSM8K): no hay especificaciones de parametros verificadas ni resultados de modelos de referencia en la informacion proporcionada. Comparativa completa: no disponible.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): los hiperparametros mas alla de la configuracion del adaptador no estan registrados en el repositorio, lo que impide reproducir el entrenamiento con exactitud.
- Datos de entrenamiento no registrados en el repo para este run: se desconoce la composicion del dataset, el volumen de tokens y la posible existencia de sesgos en los datos.
- No hay referencia base evaluada: no cuantifica cuanto del rendimiento GSM8K (0.7983) proviene del fine-tuning frente al modelo base Qwen/Qwen3.5-2B, lo que hace arriesgado interpretar el resultado como mejora.
- Sesgos: no documentados; al ser un fine-tuning de un base orientado a matematicas, el riesgo de sesgo en otras tareas es no disponible.
- Riesgo de alucinacion: elevado en aplicaciones fuera del dominio GSM8K, ya que no se ha evaluado su comportamiento en generacion abierta ni en hechos.
- Restricciones de contexto o idioma: solo se declara ingles (`en`); no hay evaluacion multilingue. La longitud de contexto no se documenta, por lo que no debe asumirse la del base sin verificación.
- Licencia MIT: permite uso comercial, pero el base Qwen/Qwen3.5-2B puede tener su propia licencia, que no se detalla en la informacion proporcionada y deberia consultarse antes de produccion.
- Checkpoint fusionado o adaptador: la model card describe un "Finetuned checkpoint" con LoRA, pero no aclara si el repositorio contiene los pesos del adaptador o del modelo fusionado; conviene inspeccionar los ficheros safetensors antes de integrarlo.
- No hay soporte verificado de tool calling ni de agentes, por lo que no es adecuado para pipelines que requieran function calling sin evaluacion previa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-rft-s01a-qwen35-2b-sft-r1
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `7b1298ef`)
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Repositorio de estudio del autor (referenciado en la model card como `configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md`): URL no disponible en la informacion proporcionada.
