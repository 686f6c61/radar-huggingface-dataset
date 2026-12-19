# verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA

## Resumen

Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA es un adaptador LoRA de PEFT (r=16, alpha=32) que se aplica sobre el modelo base Nanbeige/Nanbeige4.3-3B, un transformer de 3.000 millones de parametros. Lo publica el usuario verycoololiver y su objetivo es transferir capacidades de razonamiento destiladas a partir de trazas de Claude Opus 4.6 y 4.7 Max a un modelo pequeno de codigo abierto, de modo que un modelo de 3B pueda producir cadenas de razonamiento mas fiables.

El adaptador se distribuye en formato safetensors (PEFT) y tambien existe una version convertida a GGUF (F16, 45,74 MiB) publicada por minicx para usarse con llama.cpp, ademas de GGUF ya fusionados con el modelo base en cuantizaciones IQ4_XS, Q4_K_M, Q5_K_M, Q6_K y Q8_0. La licencia es Apache 2.0 y los idiomas declarados son ingles y chino.

Su relevancia actual es doble: por un lado, permite estudiar la destilacion de razonamiento de un modelo propietario de gran escala a uno de 3B mediante un adaptador de bajo rango; por otro, el autor documenta una verificacion bit a bit de la conversion a GGUF y una evaluacion preliminar en GSM8K. El repo tiene 36 descargas y 1 like en el momento de la consulta, por lo que se trata de un artefacto de investigacion con validacion limitada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Nanbeige4.3-3B) con adaptador LoRA PEFT |
| Parametros totales | 3B en el modelo base (el adaptador contiene 23.969.792 valores en 308 tensores; el repo pesa 0,1 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 4096`) |
| Tipos de cuantizacion | GGUF: IQ4_XS, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (fusionados); adaptador LoRA en F16 GGUF (45,74 MiB) |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (PEFT LoRA, `adapter_model.safetensors`) y GGUF |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA de rango 16 y alpha 32 montado sobre el transformer Nanbeige4.3-3B. No se modifica la arquitectura del modelo base; el adaptador anade matrices de bajo rango en las capas del modelo para especializarlo en razonamiento. El adaptador tiene 23.969.792 valores distribuidos en 308 tensores.

El entrenamiento se realizo por destilacion a partir de tres datasets de trazas de razonamiento de Claude Opus: `lordx64/reasoning-distill-claude-opus-4-7-max`, `angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k` y `nohurry/Opus-4.6-Reasoning-3000x-filtered`. No se detalla el numero total de tokens de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. El autor indica que la destilacion procede de trazas verificadas de Opus 4.6 y 4.7 Max.

Como innovacion tecnica destacable, el autor documenta una verificacion de la conversion del adaptador a GGUF: los 308 tensores (23.969.792 valores) coinciden bit a bit con la conversion de minicx tras aplicar la permutacion de filas Q/K de llama.cpp y redondear a F16. Se incluye un script de verificacion (`tools/verify_gguf_lora.py`) que no requiere GPU ni los pesos del modelo base.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento en modo "think": el adaptador fomenta cadenas de razonamiento y el cierre de la etiqueta `</think>` (la evaluacion mide cuantas respuestas cierran esa etiqueta).
- Resolucion de problemas matematicos de tipo GSM8K (la evaluacion reportada usa una muestra de 20 preguntas).
- Destilacion de estilo de razonamiento de Claude Opus 4.6 y 4.7 Max.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni multimodalidad.
- No se documenta un modo de pensamiento configurable mas alla de las etiquetas think heredadas del entrenamiento.

## Casos de uso

- Investigacion sobre destilacion de razonamiento: el adaptador sirve para estudiar como se transfieren patrones de cadena de pensamiento de un modelo propietario grande a uno de 3B, comparando el modelo base con y sin adaptador en tareas de matematicas y logica.
- Evaluacion de cuantizaciones GGUF: los GGUF fusionados (IQ4_XS a Q8_0) permiten medir la degradacion de calidad del razonamiento segun la cuantizacion en un modelo de 3B, un caso practico para decidir el equilibrio tamano/calidad en despliegues locales.
- Despliegue local en CPU o GPU de gama baja: al ser un modelo de 3B con GGUF, puede ejecutarse con llama.cpp en equipos sin GPU dedicada o con GPU consumer, usando el adaptador F16 separado o los GGUF fusionados.
- Generacion de respuestas razonadas en chino e ingles: util para prototipos de asistentes conversacionales bilingues donde se necesita una cadena de razonamiento explicita antes de la respuesta final.
- Banco de pruebas para pipelines de PEFT: el adaptador y el script de verificacion permiten validar flujos de carga de LoRA, conversion a GGUF y comprobacion de integridad de pesos en entornos de CI sin GPU.
- Educacion y experimentacion con modelos pequenos: sirve para demostrar en un aula o taller como un LoRA de bajo rango (r=16) modifica el comportamiento de razonamiento de un modelo base de 3B con un coste de almacenamiento de 0,1 GB.

## Benchmarks y rendimiento

| Evaluacion | Modelo base | Con adaptador LoRA | Notas |
|---|---|---|---|
| GSM8K (muestra de 20 preguntas, exact match) | 14/20 (70%) | 16/20 (80%) | Muestra pequena, no es una ejecucion completa de GSM8K |
| Cierre de la etiqueta `</think>` (20 preguntas) | 13/20 | 14/20 | Medido sobre la misma muestra |
| Loss en held-out (81 filas) | 2,0170 | 1,4887 | Reduccion del 26,2% |

Los resultados proceden de `eval_results.json` del repositorio. El autor advierte explicitamente de que se trata de una comprobacion pequena y no de una evaluacion completa de GSM8K. No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de 3B, los GGUF fusionados en Q4_K_M ocupan del orden de 2 GB y en Q8_0 del orden de 3,5 GB; el adaptador LoRA anade unos 45,74 MiB en F16. Estas cifras son estimaciones basadas en el tamano del modelo, no datos publicados en la model card.
- GPU recomendadas: no se especifican en la informacion proporcionada. Por tamano, el modelo cabe en GPUs consumer como RTX 3060 12 GB, RTX 4070, RTX 4090 o superiores, y en GPUs de datacenter como A100 o H100.
- Cabe en GPU consumer: si, en la mayoria de GPUs con 6 GB o mas de VRAM usando cuantizaciones Q4 o Q5.
- Opciones de despliegue: llama.cpp (con `llama-cli` y `--lora` para el adaptador separado, o con los GGUF fusionados), PEFT y Transformers para el adaptador safetensors. No se documentan opciones para vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento documentado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA | 3B (base) + LoRA r=16 | No disponible | GSM8K 16/20 en muestra de 20; loss held-out 1,4887 | Apache 2.0 | Hugging Face (36 descargas, 1 like) |
| Nanbeige/Nanbeige4.3-3B (base) | 3B | No disponible | GSM8K 14/20 en la misma muestra; loss held-out 2,0170 | Apache 2.0 | Hugging Face |
| Modelos de razonamiento de 3B de la familia Qwen (Qwen2.5-3B) | 3B | No disponible en esta ficha | No disponible | Apache 2.0 (segun la familia) | Hugging Face |
| Llama-3.2-3B | 3B | No disponible en esta ficha | No disponible | Licencia comunitaria de Llama | Hugging Face |

La comparativa con Qwen2.5-3B y Llama-3.2-3B se incluye solo como referencia de categoria (modelos de 3B); no se dispone de datos de benchmarks de esos modelos en la informacion proporcionada, por lo que no se compara el rendimiento.

## Limitaciones y advertencias

- Evaluacion muy limitada: los resultados de GSM8K se basan en 20 preguntas y el loss en 81 filas; no hay benchmarks completos que respalden el rendimiento general.
- Riesgo de alucinacion: no se documenta ninguna mitigacion especifica; la destilacion de trazas de razonamiento no garantiza la veracidad de las cadenas generadas.
- Sesgos conocidos: no se documentan sesgos en la informacion proporcionada.
- Idiomas: solo se declaran ingles y chino; no hay soporte documentado para castellano ni otros idiomas.
- Contexto: la longitud de contexto del modelo base no se especifica; el ejemplo de llama.cpp usa 4096 tokens, lo que sugiere un contexto practico modesto.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base y los datasets de destilacion tienen sus propias condiciones que conviene revisar antes de produccion.
- Advertencia de uso del adaptador: no aplicar el adaptador LoRA sobre un GGUF ya fusionado, ya que se duplicaria el efecto; usar o bien el adaptador con el base original, o bien los GGUF fusionados.
- Verificacion de pesos: la comprobacion bit a bit valida los pesos del adaptador convertido, no la calidad de salida de una base cuantizada.
- Madurez del artefacto: 36 descargas y 1 like indican un modelo de investigacion sin validacion comunitaria amplia.

## Enlaces

- Repositorio del adaptador LoRA: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA
- Modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B
- GGUF fusionados: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-GGUF
- Adaptador GGUF F16 (minicx): https://huggingface.co/minicx/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-lora-GGUF
- GGUF oficial del modelo base: https://huggingface.co/Nanbeige/Nanbeige4.3-3B-GGUF
- Script de verificacion: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA/blob/main/tools/verify_gguf_lora.py
- Resultados de evaluacion: https://huggingface.co/verycoololiver/Nanbeige4.3-3B-Opus-4.7-Reasoning-Distill-LoRA/blob/main/eval_results.json
- Dataset de destilacion (Opus 4.7 Max): https://huggingface.co/datasets/lordx64/reasoning-distill-claude-opus-4-7-max
- Dataset de destilacion (Opus 4.6 y 4.7): https://huggingface.co/datasets/angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k
- Dataset de destilacion (Opus 4.6 filtrado): https://huggingface.co/datasets/nohurry/Opus-4.6-Reasoning-3000x-filtered
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentacion de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
