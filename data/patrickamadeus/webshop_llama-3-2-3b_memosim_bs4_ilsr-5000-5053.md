# patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5000.5053

## Resumen

webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5000.5053 es un ajuste fino (fine-tune) completo del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El nombre indica que se trata de un checkpoint intermedio de un entrenamiento orientado a la tarea WebShop (agente de compra en entornos web simulados), con una configuracion de "MemoSim" y un tamano de batch de 4, dentro de un programa de investigacion sobre "experiencia imaginada" (imagined-experience). El checkpoint corresponde al paso 5.000 de un total de 5.053 pasos.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct: un transformer decoder-only de 3.212.749.824 parametros, con licencia Llama 3.2. No se trata de un modelo nuevo ni de un cambio arquitectonico, sino de una adaptacion de pesos para una tarea de agente concreta, por lo que su interes es principalmente de investigacion y reproducibilidad.

La relevancia es limitada para uso general: no hay pipeline declarado, cero descargas, cero likes y la model card es minima (solo indica el paso de entrenamiento, el nombre del run y que se incluyen las configuraciones exactas en `resume/`). Es un artefacto de experimento reproducible, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), basado en meta-llama/Llama-3.2-3B-Instruct |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base, no confirmada) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA) y las innovaciones propias de la familia Llama 3.2, sin modificaciones estructurales por parte del autor del fine-tune. El modelo parte de los pesos instruct ya alineados de Meta y se ajusta de forma completa (full fine-tune) sobre una tarea de agente.

Segun la model card, el entrenamiento corresponde al run `NR_RUN=srrwsmemoq`, brazo `MemoSim`, rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience, con un batch size de 4 y un schedule de 5.053 pasos; este checkpoint es el paso 5.000. El repositorio incluye la carpeta `resume/` con la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el experimento. No se detalla en la informacion proporcionada el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO adicionales sobre el modelo base.

## Capacidades

- Generacion de texto y razonamiento conversacional heredados de Llama 3.2 3B Instruct.
- Especializacion en la tarea WebShop: interaccion con un entorno de compra simulado (busqueda de productos, seleccion y compra) mediante acciones y observaciones.
- Soporte de instrucciones y formato de chat del modelo base (no confirmado tras el fine-tune).
- Tool calling / function calling: no confirmado en la informacion proporcionada; el modelo base lo soporta, pero el fine-tune puede haber alterado este comportamiento.
- Capacidades de agente multi-paso: si, orientadas a la tarea WebShop segun el nombre y el contexto del run.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode): no disponibles; el modelo base es solo texto.

## Casos de uso

- Investigacion en agentes de compra: reproducir el experimento del repositorio imagined-experience usando este checkpoint como referencia del paso 5.000 para comparar curvas de aprendizaje y politicas de agente.
- Evaluacion de fine-tunes intermedios: analizar como evoluciona el comportamiento de un agente WebShop entre checkpoints (paso 5.000 frente al checkpoint final de 5.053 pasos).
- Baseline para experimentos de "experiencia imaginada": usar los pesos como punto de partida en estudios sobre simulacion de memoria o experiencia en agentes, dado que el brazo se denomina MemoSim.
- Reproducibilidad de entrenamiento: combinado con `resume/`, permite reanudar o auditar el entrenamiento con la misma configuracion, hashes de dataset y commit.
- Prototipado de agentes de navegacion web en entornos simulados: el modelo puede generar acciones secuenciales sobre observaciones textuales de una tienda simulada.
- Docencia y practicas de ajuste fino: ejemplo real de full fine-tune de un modelo de 3B con licencia Llama 3.2 para cursos o talleres de agentes.
- No recomendado para atencion al cliente, generacion de codigo en produccion ni tareas generales sin evaluacion previa, dado que el fine-tune esta sesgado hacia una tarea concreta y no hay benchmarks publicados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 6,4 GB solo para pesos (3,21B parametros x 2 bytes), mas overhead de KV cache y activaciones; en la practica, 8-10 GB para contextos moderados.
- Cuantizacion a 8 bits: alrededor de 3,5-4 GB de pesos; a 4 bits: alrededor de 2 GB, aunque no se han publicado versiones GGUF oficiales de este checkpoint.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o evaluacion a gran escala; RTX 4090, RTX 3090, RTX 4080 o RTX 4070 Ti para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en fp16 y en tarjetas con 4-6 GB si se cuantiza (previa conversion, no publicada).
- Opciones de despliegue: transformers (carga directa en safetensors), vLLM, TGI, llama.cpp u Ollama tras conversion a GGUF; no hay artefactos de despliegue publicados por el autor.
- Latencia y throughput: no disponibles; al ser un modelo de 3B, se espera un throughput alto en GPU modernas, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5000.5053 | 3,21B | no disponible | Agente WebShop (fine-tune) | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128k (segun model card de Meta) | Instrucciones generales | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,09B | 32k (segun model card de Qwen) | Instrucciones generales, multilingue | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,82B | 128k (segun model card de Microsoft) | Instrucciones generales, razonamiento | MIT | Hugging Face |

La comparacion con los modelos generales es solo orientativa: este checkpoint esta especializado en una tarea de agente y no se han publicado evaluaciones que permitan comparar su rendimiento con esos modelos en tareas generales.

## Limitaciones y advertencias

- Modelo de investigacion con cero descargas y cero likes: no hay validacion comunitaria ni evidencia de calidad fuera del entorno de entrenamiento.
- Fine-tune completo sobre una tarea concreta (WebShop): puede degradar capacidades generales del modelo base, incluido el formato de chat y el tool calling.
- No hay benchmarks publicados ni evaluaciones independientes; no se puede afirmar su rendimiento en MMLU, HumanEval, GSM8K ni en tareas de agente estandar.
- Riesgo de alucinacion y de acciones erroneas en entornos reales: el modelo fue entrenado en un simulador, no en produccion.
- Sesgos: no documentados en la informacion proporcionada; hereda los sesgos del modelo base Llama 3.2, no evaluados en este checkpoint.
- Idiomas: no disponibles; el modelo base es multilingue, pero el fine-tune puede haber reducido el soporte a ingles.
- Licencia llama3.2: uso comercial permitido bajo los terminos de la Llama 3.2 Community License, con obligaciones de atribucion ("Built with Llama") y restricciones de la licencia de Meta; revisar el texto completo antes de desplegar.
- Checkpoint intermedio (paso 5.000 de 5.053): no es el modelo final del run; puede estar en una fase de entrenamiento no convergida.
- La model card no documenta datos de entrenamiento ni evaluacion; la reproducibilidad depende de la carpeta `resume/` del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_MemoSim_bs4_ILSR.5000.5053
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
