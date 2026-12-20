# timek/park-slot-seer-lora

## Resumen

park-slot-seer-lora es un conjunto de adaptadores LoRA publicados por el usuario timek (en el contexto del repositorio park-slot-seer de likun758) para el modelo multimodal Qwen/Qwen3-VL-2B-Instruct. El objetivo es especializar un modelo de vision-lenguaje de 2.000 millones de parametros en la tarea de deteccion y seleccion de plazas de aparcamiento ("parking slot"), es decir, identificar en una imagen la plaza libre o objetivo y devolver la caja delimitadora correspondiente.

El repositorio contiene los adaptadores de cinco etapas de entrenamiento consecutivas: SFT solo sobre el modelo de lenguaje, SFT con el codificador visual descongelado, una version con etiquetas de entrenamiento depuradas, y dos variantes de ajuste por preferencias (DPO y KTO) entrenadas sobre casos dificiles. Todos los adaptadores se entrenaron con LLaMA-Factory 0.9.4 con rango 16 y alpha 32, y la licencia es Apache 2.0.

Su relevancia es practica: demuestra un flujo completo de especializacion de un VLM pequeno (2B) para una tarea de vision aplicada, con metricas de precision reportadas por etapa (de 74,8 % a 89,2 % de acierto en la caja mas grande) y con los logs de entrenamiento incluidos. Es un caso de estudio util para quien quiera replicar un pipeline SFT + DPO/KTO sobre Qwen3-VL.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA (rango 16, alpha 32) sobre Qwen/Qwen3-VL-2B-Instruct (transformer multimodal vision-lenguaje) |
| Parametros totales | No disponible para el adaptador; el modelo base Qwen3-VL-2B-Instruct tiene 2.000 millones de parametros |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (depende del modelo base) |
| Tipos de cuantizacion | No disponible (los adaptadores se distribuyen en safetensors; la cuantizacion depende del despliegue del modelo base) |
| Idiomas soportados | No disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptadores LoRA); tamano del repo 0,5 GB |

## Arquitectura y entrenamiento

El modelo no es un modelo completo, sino un conjunto de adaptadores LoRA de bajo rango (r=16, alpha=32) montados sobre Qwen3-VL-2B-Instruct, un VLM de 2B con codificador visual y modelo de lenguaje. El entrenamiento se realizo con LLaMA-Factory 0.9.4 en cinco etapas documentadas en carpetas separadas:

- `lm/`: LoRA SFT con solo el modelo de lenguaje entrenado. Precision de caja mas grande: 74,8 %.
- `enable_vit/`: igual que la anterior pero con el codificador visual (ViT) descongelado. Precision: 88,8 %.
- `enable_vit_correct/`: igual que `enable_vit/` pero con etiquetas de entrenamiento depuradas. Precision: 88,4 %.
- `dpo/`: DPO sobre casos dificiles, partiendo del modelo `enable_vit_correct` fusionado. Precision: 89,2 %.
- `kto/`: KTO sobre casos dificiles, partiendo del mismo modelo fusionado. Precision: 89,2 %.

Los adaptadores DPO y KTO se entrenaron con 567 pares de preferencia (de los cuales 427 estan en `train_dpo.json` sobre las imagenes originales de entrenamiento). El autor indica que las etapas 2 a 4 no son significativamente distintas entre si en el conjunto de prueba. Se incluyen los logs de entrenamiento (`trainer_log.jsonl`, `training_loss.png`) en cada carpeta. El salto principal de rendimiento se produce al descongelar el codificador visual (+14 puntos), lo que sugiere que la tarea depende fuertemente de la representacion visual fina de las plazas.

## Capacidades

- Deteccion de plazas de aparcamiento en imagenes: localizacion de la caja delimitadora de la plaza objetivo o libre.
- Razonamiento visual-lenguaje heredado del modelo base Qwen3-VL-2B-Instruct.
- Generacion de texto y respuesta a instrucciones en el dominio de la tarea (parking).
- Capacidad multimodal (imagen + texto) gracias al codificador visual del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada (depende del modelo base, no documentado aqui).
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.
- Modo de razonamiento explicito (etiquetas think): no disponible en la informacion proporcionada.

## Casos de uso

- Gestion de aparcamientos en tiempo real: integrar el adaptador sobre Qwen3-VL-2B para procesar frames de camaras y devolver la caja de la plaza libre u objetivo, con precision reportada del 89,2 % en la metrica de caja mas grande.
- Asistencia a la conduccion (parking assist): usar el modelo para identificar plazas disponibles en la vista de camara trasera o de entorno y sugerir la maniobra al conductor.
- Automatizacion de garajes y parkings publicos: analizar imagenes de camaras fijas para monitorizar ocupacion y detectar plazas libres sin desplegar un VLM grande.
- Investigacion en especializacion de VLMs: replicar el pipeline SFT + DPO/KTO con LLaMA-Factory sobre Qwen3-VL-2B usando los logs y adaptadores publicados como referencia.
- Prototipado en hardware modesto: al partir de un modelo de 2B y adaptadores LoRA de bajo rango, es viable ejecutarlo en GPU de consumo para pruebas de concepto de vision aplicada.
- Evaluacion de tecnicas de alineacion por preferencias: comparar DPO y KTO sobre el mismo conjunto de 567 pares de preferencia en una tarea de vision concreta.
- Generacion de datasets de deteccion: usar el modelo como etiquetador asistido para pre-anotar plazas de aparcamiento en imagenes nuevas antes de la revision humana.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (precision de caja mas grande, `test_correct`):

| Etapa | Modelo base | Precision (%) |
|---|---|---|
| `lm/` (SFT solo LM) | Qwen3-VL-2B-Instruct | 74,8 |
| `enable_vit/` (ViT descongelado) | Qwen3-VL-2B-Instruct | 88,8 |
| `enable_vit_correct/` (etiquetas depuradas) | Qwen3-VL-2B-Instruct | 88,4 |
| `dpo/` (DPO sobre casos dificiles) | `enable_vit_correct` fusionado | 89,2 |
| `kto/` (KTO sobre casos dificiles) | `enable_vit_correct` fusionado | 89,2 |

El autor senala que las etapas 2 a 4 no presentan diferencias significativas entre si en el conjunto de prueba. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un modelo base de 2B en precision bf16, el peso ronda los 4 GB, y en cuantizacion 4 bits puede bajar a ~1,5-2 GB (estimacion orientativa, no confirmada en la informacion).
- GPU recomendadas: no especificadas por el autor. Por tamano del modelo base, cabria en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter como A100 o H100 para mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en GPUs con 8 GB o mas en cuantizacion, aunque no hay datos confirmados en la model card.
- Opciones de despliegue: el autor documenta la fusion de adaptadores con `bash sft/export.sh <stage>` y `bash dpo/export.sh dpo|kto` desde el repositorio de codigo; para servirlo se usaria el stack habitual del modelo base (vLLM, TGI, llama.cpp/Ollama si hay soporte del modelo base en esos motores). No se documentan opciones concretas de despliegue en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia estructural, el modelo base Qwen3-VL-2B-Instruct es el punto de partida; los adaptadores aqui publicados solo son comparables con otras especializaciones LoRA sobre el mismo base o con modelos de deteccion de plazas basados en detectores clasicos (YOLO, etc.), para los que no hay datos en la informacion proporcionada.

| Modelo | Parametros | Contexto | Precision en tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| park-slot-seer-lora (este) | LoRA sobre base 2B | No disponible | 89,2 % (caja mas grande) | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen3-VL-2B-Instruct (base) | 2B | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de deteccion de plazas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Modelo muy especializado: los adaptadores estan entrenados para la tarea concreta de seleccion de plaza de aparcamiento; su uso fuera de ese dominio degradara el comportamiento del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validacion externa de la comunidad.
- El autor indica que las etapas 2 a 4 no son significativamente distintas entre si en el conjunto de prueba, por lo que las mejoras de DPO/KTO sobre SFT con ViT descongelado son marginales en la metrica reportada.
- No hay informacion sobre sesgos, idiomas soportados ni comportamiento en condiciones de iluminacion, oclusion o camaras no vistas.
- Riesgo de alucinacion de cajas delimitadoras en imagenes fuera de distribucion: no documentado, pero inherente a los VLM en tareas de grounding.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo base Qwen3-VL-2B-Instruct antes de produccion (no disponible en la informacion proporcionada).
- Los adaptadores DPO y KTO requieren fusionar primero `enable_vit_correct`; intentar cargarlos sobre otro checkpoint puede dar resultados incorrectos.
- No se documentan requisitos de hardware ni latencias, por lo que el despliegue en produccion requiere medicion propia.

## Enlaces

- Hugging Face: https://huggingface.co/timek/park-slot-seer-lora
- Repositorio de codigo del proyecto: https://github.com/likun758/park-slot-seer
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
