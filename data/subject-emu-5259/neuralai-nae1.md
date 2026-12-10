# Subject-Emu-5259/NeuralAI-Nae1

## Resumen

NeuralAI Nae1 (identificador de repositorio `Subject-Emu-5259/NeuralAI-Nae1`) es un modelo de lenguaje causal de tipo decoder, con arquitectura estilo Llama, desarrollado internamente por NeuralAI. Con 100.112.256 parametros totales, se posiciona en la categoria de modelos diminutos ("tiny-model"), pensado para inferencia local y despliegue ligero. El modelo se ha preentrenado desde cero sobre FineWeb, sin destilacion ni ajuste sobre una base ajena, y posteriormente se ha alineado mediante SFT con adaptadores LoRA para convertirlo en un asistente conversacional con soporte de herramientas.

La version actual del repositorio corresponde al checkpoint SFT v19 (step 4600), un parche centrado en el seguimiento de instrucciones de rol de sistema, construido sobre el checkpoint v17-final-merged. El modelo incorpora un template de chat propio con turnos `User:` / `NeuralAI:` y declara soporte de tool calling con las herramientas `search`, `fetch` y `read_file`. Su relevancia practica radica en que ofrece un asistente conversacional funcional en un envelope de parametros muy reducido, apto para ejecucion en CPU o GPU de consumo y para despliegue en entornos con recursos limitados.

La licencia es Apache 2.0, lo que permite uso comercial sin restricciones significativas, y los pesos se distribuyen en safetensors bf16 y GGUF (compatible con llama.cpp). El modelo esta etiquetado unicamente para ingles y su pipeline es text-generation.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder estilo Llama (causal LM) |
| Parametros totales | 100.112.256 (100,1 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repo incluye artefactos GGUF); bf16 en safetensors; otras cuantizaciones no disponibles |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16) y GGUF; 147 tensores, `lm_head` atado a los embeddings (no duplicado) |

## Arquitectura y entrenamiento

El modelo es un decoder causal de 100,1 M de parametros con arquitectura estilo Llama. El preentrenamiento se realizo de extremo a extremo sobre FineWeb (pretrain v3, step 100.000), sin destilacion ni fine-tuning sobre una base de terceros. Sobre esa base se aplico un proceso de SFT mediante LoRA de rango 32 sobre las capas de atencion y MLP, manteniendo congelados los pesos base y fusionando despues los adaptadores en un checkpoint estandar. El entrenamiento se ejecuto en una GPU Kaggle T4, con LR pico del adaptador de 1e-4 y schedule coseno, hasta 4.600 pasos (perdida final de SFT 1,3019).

El dataset de SFT de la version v19 consta de 18.400 filas: 12.000 filas de replay de la mezcla v17 (una epoca), 4.800 filas de rol de sistema (2.400 unicas, dos epocas) y 1.600 filas de parche v19 (800 unicas, dos epocas, 200 por cada categoria: `name_override`, `conditional`, `interest` y `computed_date`). Cada respuesta verificable esta validada de forma automatica. El template de chat se incluye en `tokenizer_config.json` y el prompt de generacion termina en `NeuralAI:` sin espacio final. No se documenta el uso de RLHF ni DPO.

## Capacidades

- Generacion de texto conversacional: saludos, identidad, small talk y conversaciones multi-turno.
- Seguimiento de instrucciones de rol de sistema (nombre, condicionales, intereses y fechas calculadas).
- Tool calling con tres herramientas declaradas: `search`, `fetch` y `read_file`.
- Recuperacion de informacion a partir de cuerpos de `fetch` y extraccion de navegacion.
- Recuperacion tras respuestas de acuse debiles (weak-ack recovery).
- Consulta de fecha y hora en vivo (hora, fecha y dia de la semana), con cobertura parcial.
- Capacidad de "segundo pensamiento" (correcciones y mantenimiento de posicion) y conciencia de estado, segun los informes de evaluacion.
- Multilingue: no, unicamente ingles.
- Vision y audio: no disponibles.

## Casos de uso

- Asistente conversacional local: el modelo puede gestionar dialogos multi-turno basicos en ingles y ejecutarse en CPU o GPU de consumo gracias a su tamano de 100 M de parametros, lo que lo hace adecuado para prototipos y demos sin infraestructura dedicada.
- Agente de herramientas ligero: con tool calling sobre `search`, `fetch` y `read_file`, puede integrarse en flujos de recuperacion de informacion y lectura de ficheros en entornos controlados de bajo coste.
- Extraccion de informacion de paginas: las trazas de navegacion y extraccion del dataset de SFT lo orientan a tareas de parseo de contenido recuperado via `fetch`.
- Chatbot de atencion al cliente de alcance limitado: para dominios acotados en ingles, con respuestas verificables y controladas, y con la capa determinista de fechas cubriendo las consultas temporales.
- Componente de un pipeline de agentes: como primer eslabon de bajo coste para clasificacion de intencion, generacion de llamadas a herramientas y resumen de resultados antes de escalar a un modelo mayor.
- Educacion y experimentacion: su licencia Apache 2.0 y su tamano permiten usarlo como base para investigacion en alineacion, SFT con LoRA y evaluacion de gates de calidad en modelos pequenos.
- Despliegue en edge: la disponibilidad de GGUF permite ejecutarlo con llama.cpp en dispositivos con recursos muy limitados.

## Benchmarks y rendimiento

Los unicos datos publicados son los del gate interno del autor (no comparables con benchmarks estandar como MMLU o HumanEval):

| Metrica | SFT v19 |
|---|---|
| Golden-40 tool-use gate | 35,5/40 (88,8 %) — llamadas 40/40, respuestas fundamentadas 31/40; por debajo del umbral de 36,0 |
| Fluency guardrail (PPL, set de 50 docs) | 50,68 (umbral ≤52); v17: 50,49 en el mismo set |
| System-role gate | 6/6 |
| Regression | 7/24 (umbral ≥2/24) |
| Live datetime | 3/4 |
| Second thought | 4/6 |
| Awareness | 7/8 |
| Guardrail | 6/6 |
| Memory12 | 8/12 |
| Livetools | 3/6 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bf16, aproximadamente 0,2 GB de pesos (100,1 M parametros); en cuantizaciones GGUF de 4 bits, por debajo de 0,1 GB. El overhead de contexto es minimo.
- GPU recomendadas: cualquier GPU moderna, incluida una T4 (usada para el entrenamiento) o inferiores; el modelo cabe holgadamente en GPUs de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU con al menos 1 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (artefactos GGUF incluidos), servidores compatibles con endpoints, y el propio stack de serving de NeuralAI (Fabric con nodos Mac y VM; Render `nae1-inference` como fallback).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| NeuralAI Nae1 | 100,1 M | no disponible | Apache 2.0 | Asistente con tool calling, solo ingles, pesos safetensors y GGUF |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | No se dispone de datos de modelos comparables en la informacion proporcionada |

## Limitaciones y advertencias

- El gate principal de tool-use (35,5/40) no alcanza el umbral interno de 36,0; el autor lo desplego igualmente para corregir el rol de sistema.
- El calculo de "manana" a partir de la fecha en vivo es incorrecto en el modelo crudo; en produccion se cubre con una capa determinista de fechas basada en Python.
- Regresion conversacional de 7/24 y resultados parciales en second thought (4/6) y livetools (3/6).
- Solo soporta ingles; no hay capacidades multilingues.
- Riesgo de alucinacion inherente a un modelo de 100 M de parametros; las respuestas fundamentadas en tool-use fueron 31/40.
- La longitud de contexto no esta documentada, lo que limita la planificacion de despliegues con ventanas largas.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre el rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Subject-Emu-5259/NeuralAI-Nae1
- Banner del modelo: https://huggingface.co/Subject-Emu-5259/NeuralAI-Nae1/resolve/main/neuralai-nae1-banner.png
- Informes de evaluacion (dentro del repo): `evals/eval_sftv19final_step4600_golden40.json`, `evals/eval_sftv19final_step4600_systemrole.json`, `evals/eval_sftv19final_step4600_regression24.json`, `evals/eval_sftv19final_step4600_datetime.json`, `evals/eval_sftv19final_step4600_secondthought6.json`, `evals/eval_sftv19final_step4600_awareness8.json`, `evals/eval_sftv19final_step4600_guardrail6.json`, `evals/eval_sftv19final_step4600_memory12.json`, `evals/eval_sftv19final_step4600_livetools6.json`
- Pesos: `sft_v19_lora_step4600_bf16/` (safetensors bf16, config y tokenizer con chat template)
