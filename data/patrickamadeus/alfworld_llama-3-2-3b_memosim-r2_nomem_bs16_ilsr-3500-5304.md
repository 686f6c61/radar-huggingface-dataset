# patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.3500.5304

## Resumen

Este repositorio contiene un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus. El nombre del modelo indica que se ha entrenado sobre la tarea ALFWorld, un entorno de referencia para agentes que deben resolver tareas del hogar mediante instrucciones en lenguaje natural, y que forma parte de una campana de entrenamiento con simulacion de memoria (MemoSim) en su segunda ronda (r2), sin memoria (nomem), con tamano de batch 16 y bajo la variante de entrenamiento ILSR. El checkpoint corresponde al paso 3.500 de un total de 5.304 pasos planificados.

Se trata de un artefacto de investigacion, no de un modelo de proposito general: no incluye model card descriptiva, no declara pipeline de uso, no especifica idiomas soportados y registra cero descargas y cero likes en el momento de la consulta. Su interes es acotado: sirve para reproducir o continuar experimentos de ajuste fino sobre Llama 3.2 3B Instruct en tareas de agentes embodied y planificacion secuencial.

Arquitectonicamente hereda todas las caracteristicas del modelo base: transformer decoder-only de 3.606.752.256 parametros, contexto nativo de 128.000 tokens y licencia Llama 3.2. El repositorio ocupa 7,2 GB en formato safetensors e incluye unicamente los pesos, sin el estado del optimizador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en precision original) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama-3.2-3B-Instruct, un transformer decoder-only con atencion por grupos (GQA por sus siglas en ingles) y tokenizador BPE de 128.256 entradas. El ajuste fino se ha realizado sobre ALFWorld, un benchmark de agentes textuales en el que el modelo recibe descripciones de habitaciones y debe emitir comandos (ir a, coger, examinar, calentar, etc.) para completar objetivos del hogar. El sufijo del nombre sugiere un entrenamiento con simulacion de memoria en segunda ronda y sin memoria persistente, con batch de 16 y un esquema denominado ILSR.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros como la tasa de aprendizaje o el tipo de precision. El checkpoint publicado corresponde al paso 3.500 de una programacion de 5.304 pasos, por lo que es un modelo intermedio y no el resultado final de la campana. Solo se incluyen los pesos; el estado del optimizador no esta disponible, lo que limita la reanudacion exacta del entrenamiento.

## Capacidades

- Generacion de texto y razonamiento en el dominio de tareas del hogar de ALFWorld.
- Planificacion secuencial de acciones con comandos estructurados (navegacion, manipulacion de objetos, transformaciones como calentar o enfriar).
- Razonamiento multi-paso orientado a agentes, heredado del ajuste sobre trayectorias de ALFWorld.
- Capacidad de instruccion conversacional basica, heredada de Llama 3.2 3B Instruct.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles; el ajuste se ha realizado presumiblemente en ingles.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion en agentes embodied textuales: el modelo sirve como punto de partida o linea base para experimentos de planificacion en ALFWorld, comparando variantes de memoria y esquemas de entrenamiento.
- Reproduccion de experimentos: al conocerse el paso exacto (3.500) y el esquema de entrenamiento, permite replicar curvas de aprendizaje y evaluar el efecto del checkpoint intermedio frente al final.
- Generacion de trayectorias sinteticas: puede emplearse para producir secuencias de acciones en entornos de hogar que alimenten otros pipelines de entrenamiento por imitacion.
- Evaluacion de robustez de agentes: util para estudiar como un modelo de 3B se degrada en tareas largas y que tipo de errores comete en la manipulacion de objetos.
- Prototipado de asistentes de domotica: con cautela, puede adaptarse a interfaces de comandos para electrodomesticos, aunque su dominio es limitado y requiere validacion.
- Benchmarking de infraestructura de inferencia: su tamano (3,6B) lo hace adecuado para medir throughput y latencia en GPUs de consumo con distintas cuantizaciones.
- Fine-tuning posterior: sirve como inicializacion para tareas de agentes mas especificas, dado que ya ha visto trayectorias de ALFWorld.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contextos cortos.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5 GB.
- GPU recomendadas: A100 40 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en FP16 y en tarjetas con 6 GB o mas en cuantizacion de 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate. Al no incluirse pesos GGUF en el repo, la conversion a llama.cpp debe realizarse manualmente.
- Latencia y throughput: no disponibles; dependeran del hardware y de la cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_MemoSim-r2 (este) | 3,6B | no disponible (base: 128k) | Agentes ALFWorld | llama3.2 | Hugging Face, 0 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128.000 tokens | Proposito general | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1B | 32.768 tokens (128k en variantes) | Proposito general y codigo | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8B | 128.000 tokens | Proposito general y razonamiento | MIT | Hugging Face |

La comparativa es orientativa: este checkpoint esta especializado en un unico benchmark y no compite en capacidades generales con los modelos de la tabla.

## Limitaciones y advertencias

- Modelo de investigacion sin model card: no se documentan datos de entrenamiento, hiperparametros ni evaluacion, lo que impide valorar su calidad de forma rigurosa.
- Checkpoint intermedio: corresponde al paso 3.500 de 5.304, por lo que no representa el resultado final de la campana.
- Dominio muy restringido: entrenado para ALFWorld; su comportamiento fuera de ese entorno puede degradarse notablemente.
- Riesgo de alucinacion: alto en tareas abiertas, ya que el ajuste fino sobre trayectorias de agente puede reforzar patrones de accion no validos fuera del entorno.
- Sesgos: no documentados; hereda los sesgos de Llama 3.2 3B Instruct, sin que se hayan aplicado mitigaciones adicionales conocidas.
- Idiomas: no declarados; se presume entrenamiento en ingles y no se garantiza un rendimiento aceptable en castellano.
- Licencia llama3.2: el uso comercial esta sujeto a los terminos de la licencia de Meta, que incluyen restricciones y obligaciones de atribucion; conviene revisarla antes de cualquier despliegue.
- Sin estado del optimizador: no es posible reanudar el entrenamiento de forma exacta desde este checkpoint.
- Cero descargas y cero likes: no hay evidencia de uso o validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_MemoSim-r2_nomem_bs16_ILSR.3500.5304
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- ALFWorld (paper y repositorio de referencia): no disponible en la informacion proporcionada
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
