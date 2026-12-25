# tahadhiab/llama-3.2-3b-dpo-ultrafeedback-qlora

## Resumen

`tahadhiab/llama-3.2-3b-dpo-ultrafeedback-qlora` es un adaptador LoRA (PEFT) entrenado con DPO sobre el modelo base `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`, que a su vez deriva de Meta Llama 3.2 3B Instruct. Lo publica Taha Mohammed Mohammed Saleh Dhiab como proyecto capstone de alineacion por preferencias, utilizando el dataset `HuggingFaceH4/ultrafeedback_binarized`.

El adaptador aplica QLoRA (cuantizacion en 4 bits del modelo base congelado y LoRA con rango 16) y optimizacion DPO con `beta=0.2`, learning rate `5e-6` y programacion coseno. Se entrenó en una unica GPU Tesla T4 de Kaggle con Unsloth y TRL (`ref_model=None`), con un presupuesto final de 1.000 pares de entrenamiento, 200 de validacion disjunta y 200 de test retenido.

Su relevancia es principalmente practica y formativa: muestra un flujo completo de alineacion DPO con presupuesto de computo muy reducido (37 minutos de entrenamiento y 10,42 GiB de VRAM maxima), documentando metricas de validacion y test antes y despues del ajuste. El repositorio pesa 0,1 GB y contiene solo los ficheros del adaptador y material de analisis, no los pesos completos del modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct) con adaptador LoRA acoplado mediante PEFT |
| Parametros totales | No disponible como cifra explicita; el adaptador LoRA pesa 92,8 MB en safetensors y el modelo base es Llama 3.2 3B |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la ficha; el entrenamiento uso `max_length=1024` y `max_prompt_length=512` |
| Tipos de cuantizacion | Base cargado en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors. No se documentan otros formatos (GGUF, AWQ, GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.2 (licencia comunitaria de Meta) |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) sobre base cuantizada en 4 bits |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 con `lora_alpha=16` y semilla `random_state=3407`, entrenado con QLoRA sobre `unsloth/Llama-3.2-3B-Instruct-bnb-4bit`. El entrenamiento emplea DPO (Direct Preference Optimization) con TRL configurado con `ref_model=None`, `beta=0.2`, `lr=5e-6`, planificador coseno, `adamw_8bit`, batch efectivo de 8, `max_prompt_length=512`, `max_length=1024` y una epoca. Se probaron tres presupuestos de entrenamiento anidados (250, 500 y 1.000 pares), mas una variante bonus con DPO + RPO (`alpha=0.5`).

El dataset es `HuggingFaceH4/ultrafeedback_binarized`, con particiones estrictas sin fuga: 1.000 pares de entrenamiento (con subpresupuestos de 250 y 500), 200 de validacion disjunta y 200 de test retenido. En validacion, el presupuesto de 1.000 pares obtuvo la mejor exactitud de recompensa (64,00%) y un margen positivo de +0,0420, con una perdida de validacion de 0,6742. La variante DPO + RPO logro una perdida ligeramente menor (0,6735) pero una exactitud de recompensa algo inferior (63,50%).

## Capacidades

- Generacion de texto conversational y conversacional basada en Llama 3.2 3B Instruct.
- Alineacion de preferencias mediante DPO: favorece respuestas elegidas frente a rechazadas segun UltraFeedback.
- Razonamiento y respuesta a instrucciones generales heredados del modelo base.
- Plantilla de chat incluida (`chat_template.jinja`) para formato conversacional.
- Capacidad de ejecutarse como adaptador PEFT sobre la base cuantizada en 4 bits, con bajo consumo de VRAM.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento explicito en la informacion disponible.

## Casos de uso

- Investigacion y docencia en alineacion DPO: sirve como ejemplo reproducible de un pipeline completo Unsloth + TRL + PEFT con particiones sin fuga y metricas antes/despues.
- Prototipado rapido en hardware de consumo: el adaptador se carga sobre una base en 4 bits y puede ejecutarse en GPUs con 10-12 GiB de VRAM, como una T4, para experimentar con ajuste de preferencias.
- Comparacion de estrategias de alineacion: permite contrastar DPO puro frente a DPO + RPO con presupuestos de datos distintos (250, 500 y 1.000 pares).
- Evaluacion de tecnicas QLoRA: util para estudiar el impacto de LoRA de rango 16 y cuantizacion 4 bits en la calidad de las respuestas.
- Generacion de texto conversacional en ingles en entornos de bajo presupuesto: chatbot basico o asistente interno que no requiera ventanas de contexto largas.
- Base para experimentos de investigacion sobre recompensas implicitas: el repositorio incluye `metrics.json` y `Report.md` para analizar margenes de recompensa y perdidas DPO.
- Punto de partida para ajustes adicionales: el adaptador puede servir como inicializacion para nuevos ciclos de DPO o SFT en dominios concretos.

## Benchmarks y rendimiento

Los datos disponibles son metricas de validacion y test del propio adaptador, no benchmarks estandar (MMLU, HumanEval, GSM8K).

Validacion (200 ejemplos, aislados del test):

| Variante | Pasos | VRAM pico (GiB) | Perdida val. | Exactitud recompensa val. | Margen val. |
|---|---:|---:|---:|---:|---:|
| DPO 250 | 32 | 11,42 | 0,6900 | 58,00% | +0,0064 |
| DPO 500 | 63 | 9,90 | 0,6850 | 62,00% | +0,0170 |
| DPO 1.000 (ganador) | 125 | 10,42 | 0,6742 | 64,00% | +0,0420 |
| DPO + RPO (1.000) | 125 | 10,93 | 0,6735 | 63,50% | +0,0438 |

Test retenido (200 ejemplos, sin fuga):

| Metrica | Antes (referencia) | Despues (DPO) | Delta |
|---|---:|---:|---:|
| Exactitud de preferencia bruta | 103/200 (51,5%) | 103/200 (51,5%) | 0,0 pp |
| Exactitud de preferencia normalizada por longitud | 115/200 (57,5%) | 115/200 (57,5%) | 0,0 pp |
| Exactitud de recompensa implicita | 100/200 (50,0%, empate) | 123/200 (61,5%) | +11,5 pp |
| Margen medio de log-probabilidad bruto | -7,2433 | -7,0361 | +0,2072 |
| Margen medio de recompensa implicita | 0,0000 | +0,0414 | +0,0414 |
| Perdida DPO media en test | 0,6931 | 0,6752 | -0,0179 |
| Parada EOS limpia (`test_20`) | 6/20 (30,0%) | 6/20 (30,0%) | 0,0 pp |
| Longitud media generada (`test_20`) | 236,10 tokens | 236,10 tokens | 0,00 tokens |

## Requisitos de hardware

- VRAM estimada para inferencia: el entrenamiento uso entre 9,90 y 11,42 GiB con base en 4 bits y batch efectivo 8. Para inferencia con la base en 4 bits y el adaptador LoRA, se espera un consumo inferior a 10 GiB.
- GPU recomendadas: Tesla T4 (16 GB) validada en el propio entrenamiento; RTX 3090, RTX 4090, A100 o H100 con margen amplio.
- Cabe en GPU de consumo: si, en tarjetas con al menos 10-12 GB de VRAM como RTX 3060 12 GB, RTX 3080, RTX 4070 o superiores, siempre que se use la base cuantizada en 4 bits.
- Opciones de despliegue: PEFT con Transformers, Unsloth (`FastLanguageModel`) y bitsandbytes para 4 bits. No se documenta soporte GGUF ni llama.cpp en el repositorio.
- Latencia y throughput: no disponibles como cifras medidas; el entrenamiento completo de 125 pasos requirio 37,37 minutos en T4.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (`llama-3.2-3b-dpo-ultrafeedback-qlora`) | LoRA sobre Llama 3.2 3B | No disponible (entrenado a 1024) | DPO sobre UltraFeedback binarizado | Llama 3.2 | Hugging Face (0 descargas, 0 likes) |
| Llama 3.2 3B Instruct (base) | 3 B | No disponible | SFT + alineacion oficial de Meta | Llama 3.2 | Hugging Face y Meta |
| Adaptadores DPO publicos sobre modelos 3B | Variable | Variable | DPO sobre datasets de preferencias | Variable | Hugging Face |
| Zephyr 7B beta | 7 B | No disponible | DPO sobre UltraFeedback no binarizado | Apache 2.0 / MIT | Hugging Face |

La comparativa con modelos de la misma tarea indica que este adaptador es un ejercicio academico de bajo presupuesto; Zephyr beta es una referencia conocida de alineacion DPO a mayor escala, aunque de mayor tamano. No se dispone de datos de benchmarks estandar para comparar directamente.

## Limitaciones y advertencias

- Las ganancias medidas son modestas: la exactitud de preferencia bruta en test no cambia (51,5% antes y despues), y la mejora se concentra en la exactitud de recompensa implicita (+11,5 pp).
- La parada EOS limpia es baja (6/20, 30%), lo que sugiere riesgo de generaciones truncadas o sin cierre limpio.
- El modelo solo esta documentado en ingles; no hay evidencia de rendimiento multilingue.
- Riesgo de alucinacion heredado del modelo base Llama 3.2 3B, con capacidad limitada para tareas complejas de razonamiento.
- Licencia Llama 3.2 con restricciones de uso comunitario; revisar los terminos antes de uso comercial.
- El repositorio contiene un adaptador, no un modelo completo; requiere descargar la base `unsloth/Llama-3.2-3B-Instruct-bnb-4bit` y cargarlo con PEFT.
- Proyecto con 0 descargas y 0 likes; no hay evidencia de validacion por terceros ni de uso en produccion.
- La longitud de contexto efectiva del adaptador no se especifica mas alla de los 1024 tokens usados en entrenamiento.
- No se documentan medidas de seguridad, filtros de contenido ni evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/tahadhiab/llama-3.2-3b-dpo-ultrafeedback-qlora
- Notebook de Kaggle: https://www.kaggle.com/code/tahadhiab/dpo-preference-alignment-capstone
- GitHub del autor: https://github.com/tahadeab-ai
- LinkedIn del autor: https://www.linkedin.com/in/taha-dhiab
- Dataset: https://huggingface.co/datasets/HuggingFaceH4/ultrafeedback_binarized
- Modelo base: https://huggingface.co/unsloth/Llama-3.2-3B-Instruct-bnb-4bit
