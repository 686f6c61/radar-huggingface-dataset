# patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.3000.5297

## Resumen

webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.3000.5297 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio codifica el experimento: se trata de un entrenamiento sobre WebShop (entorno de compra simulada en el que un agente debe navegar por un catalogo y completar pedidos), con una variante de memoria denominada "SRmemo", batch size 4 y paso 1, dentro de un esquema de aprendizaje por refuerzo o imitacion identificado como "ILSR". El checkpoint corresponde al paso 3.000 de una programacion total de 5.297 pasos.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parametros reales segun los pesos en safetensors, y se distribuye unicamente como pesos (el estado del optimizador permanece en la maquina de entrenamiento). La carpeta `resume/` del repositorio contiene la configuracion exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite reproducir el experimento.

Su relevancia es acotada y muy especifica: no es un modelo de proposito general, sino un artefacto de investigacion para estudiar el comportamiento de agentes LLM en entornos de compra y la influencia de mecanismos de memoria en el aprendizaje por refuerzo. Para desarrolladores interesados en agentes web, RL con LLM o reproducibilidad de experimentos, el repositorio aporta trazabilidad poco habitual, aunque carece de model card descriptiva, benchmarks y documentacion de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B Instruct, fine-tune) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada de Llama 3.2 3B Instruct, no confirmada en el repo) |
| Tipos de cuantizacion | no disponible (solo pesos safetensors en el repo) |
| Idiomas soportados | no disponible (heredados del modelo base, no declarados) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Llama 3.2 3B Instruct, un transformer decoder-only denso con atencion por grupos (GQA), RoPE y normalizacion RMSNorm, ajustado por instrucciones en origen. Sobre esa base, el autor aplica un fine-tune adicional orientado a la tarea WebShop, un entorno de comercio electronico simulado donde el agente debe interpretar una instruccion de compra, buscar productos y completar la transaccion mediante acciones discretas.

El nombre del experimento indica la configuracion: run `srrwsmemo_s1`, rama `repro/srreal` del repositorio github.com/patrickamadeus/imagined-experience, arm "SRmemo" (presumiblemente un mecanismo de memoria de estado o de resumen), batch size 4 y paso 1. El entrenamiento completo consta de 5.297 pasos y este checkpoint recoge el paso 3.000. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset, ni si se empleo RLHF, DPO o aprendizaje por imitacion; la sigla ILSR sugiere un esquema de aprendizaje por imitacion con refuerzo, pero no se confirma en la model card.

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del modelo base Llama 3.2 3B Instruct.
- Ejecucion de tareas de agente en el entorno WebShop: interpretar una instruccion de compra, seleccionar acciones de busqueda y navegacion, y completar pedidos.
- Razonamiento multi-paso en entornos con estado (el agente mantiene un historial de acciones y observaciones).
- Capacidad de memoria contextual segun la variante "SRmemo" del experimento, cuyo funcionamiento exacto no se documenta en la informacion disponible.
- Soporte de tool calling y function calling: no confirmado en este checkpoint; se heredaria del modelo base, pero no hay evidencia en el repo.
- Capacidades multilingues: no declaradas; dependen del modelo base.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Investigacion en agentes web: usar el checkpoint como linea base o punto de comparacion en experimentos de navegacion y compra simulada sobre WebShop, aprovechando que el repo incluye configuracion y hashes del dataset para reproducir el entrenamiento.
- Estudio de mecanismos de memoria en RL: comparar la variante SRmemo con otras variantes del mismo autor (por ejemplo, sin memoria) para medir el efecto de la memoria en la tasa de exito de la tarea.
- Reproducibilidad de experimentos: reanudar el entrenamiento desde el paso 3.000 usando la carpeta `resume/`, que contiene la configuracion exacta, los hashes del dataset y el commit de git.
- Evaluacion de fine-tuning sobre modelos pequenos: analizar como un modelo de 3B parametros se adapta a una tarea de agente estructurada, como referencia para decidir si merece la pena escalar a modelos mayores.
- Docencia y formacion: ilustrar un pipeline completo de RL/imitacion con LLM en un entorno controlado y de bajo coste computacional, dado el tamano reducido del modelo.
- Desarrollo de agentes de compra en produccion: no recomendado directamente por la falta de evaluacion y documentacion, pero util como prototipo para validar prompts y esquemas de acciones antes de entrenar un modelo mayor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, unos 8-10 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB; en 4 bits, alrededor de 2,5-3 GB (aunque el repo no incluye versiones cuantizadas, pueden generarse a partir de los safetensors).
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para entrenamiento e inferencia a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) sobradas para inferencia en fp16.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 12 GB o superiores, especialmente con cuantizacion.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama para inferencia; el formato safetensors requiere conversion a GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.3000.5297 | 3,6 B | no disponible | llama3.2 | Hugging Face (0 descargas) |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (segun model card oficial) | llama3.2 | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct | 3,1 B | 32 K (ampliable) | Apache 2.0 | Hugging Face |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | MIT | Hugging Face |

La comparativa se limita a parametros y licencia: no hay benchmarks publicados de este checkpoint que permitan comparar rendimiento en WebShop ni en tareas generales. Frente a los modelos base, la diferencia principal es el ajuste especifico a la tarea de agente y la trazabilidad del experimento, no una mejora demostrada en capacidades generales.

## Limitaciones y advertencias

- Modelo de investigacion sin model card descriptiva: no hay documentacion de uso, prompts recomendados ni formato de entrada/salida.
- Sin benchmarks publicados: no se puede afirmar que supere al modelo base en ninguna tarea.
- Especializado en WebShop: el fine-tune puede degradar capacidades generales del modelo base fuera de ese dominio.
- Sesgos: no documentados; hereda los del modelo base Llama 3.2 3B Instruct, incluidos sesgos de genero, raza y idioma.
- Riesgo de alucinacion: alto en tareas abiertas, como en cualquier modelo de 3B parametros; en WebShop el riesgo se manifiesta como acciones invalidas o busquedas sin resultado.
- Idiomas: no declarados; el entrenamiento en WebShop es presumiblemente en ingles, lo que puede reducir el rendimiento en castellano.
- Licencia llama3.2: permite uso comercial con restricciones (politica de uso aceptable, obligacion de atribucion "Built with Llama", limite de 700 millones de usuarios mensuales para licenciatarios no exclusivos); conviene revisar los terminos antes de producción.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de validacion por parte de la comunidad.
- El checkpoint es intermedio (paso 3.000 de 5.297): no representa el estado final del entrenamiento y puede estar infraentrenado respecto a la configuracion completa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemo_bs4-s1_ILSR.3000.5297
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento (referenciado en la model card): https://github.com/patrickamadeus/imagined-experience
- Entorno WebShop (referencia de la tarea, no enlazado en el repo): no disponible en la informacion proporcionada.
