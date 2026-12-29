# occurra/Qwen4-35B-A3B-REAP192-int4-FP8

## Resumen

`occurra/Qwen4-35B-A3B-REAP192-int4-FP8` es una version modificada y cuantizada del modelo Mixture-of-Experts Qwen4-35B-A3B de Qwen, publicada por el usuario occurra el 26 de diciembre de 2026. El modelo aplica una reduccion de expertos enrutados (REAP) hasta dejar 192 expertos por capa MoE, con cuantizacion int4 para los expertos enrutados y FP8 para las proyecciones de atencion, los expertos compartidos y `lm_head`. El objetivo declarado es obtener un artefacto que vLLM pueda cargar directamente.

La relevancia de esta publicacion es practica: reduce el coste de memoria y de computo del modelo base manteniendo el formato `compressed-tensors`, compatible con el ecosistema vLLM. El repositorio ocupa 42,1 GB y acumula 63 descargas en sus primeros dias, sin likes ni documentacion tecnica detallada por parte del autor.

Se trata de un modelo derivado, no oficial, por lo que las cifras de rendimiento, la licencia efectiva y los idiomas soportados deben verificarse contra el modelo base `Qwen/Qwen4-35B-A3B`. La model card no proporciona datos de evaluacion ni detalles de entrenamiento adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) del tipo `qwen4_moe`, derivada de Qwen4-35B-A3B |
| Parametros totales | no disponible (el ID indica 35B, dato no verificado) |
| Parametros activos | no disponible (el ID indica A3B, dato no verificado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int4 en expertos enrutados; FP8 en proyecciones de atencion, expertos compartidos y `lm_head`; formato `compressed-tensors` |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (formato `compressed-tensors` para vLLM) |

## Arquitectura y entrenamiento

La arquitectura de partida es Qwen4-35B-A3B, un modelo MoE con expertos enrutados y expertos compartidos. Sobre esa base, el autor aplica REAP (reduccion de expertos) en cada capa MoE para dejar 192 expertos enrutados por capa, mediante el script `build_reap_model.py` del proyecto Occurra VMS. Las proyecciones de atencion, los expertos compartidos y la cabeza de salida `lm_head` se mantienen en FP8, mientras que los expertos enrutados se cuantizan a int4. El resultado se empaqueta en el formato `compressed-tensors` que vLLM reconoce para cargar pesos cuantizados.

No se documenta el dataset de entrenamiento, el numero de tokens ni si hubo fases de ajuste con RLHF o DPO. Tampoco se detalla el criterio de seleccion de los 192 expertos conservados (por ejemplo, relevancia de activacion o magnitud de pesos). Los commits de referencia del modelo base son `c93e56b88723044caa5fb44d752795e41f7a0cc8` para Qwen4-35B-A3B y `96ea0a8503cae69ab63ba4710bce595e50d2998e` para la variante FP8.

## Capacidades

- Generacion de texto y razonamiento heredados del modelo base Qwen4-35B-A3B; no se especifican capacidades concretas en la model card.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.
- Capacidades especiales (modo pensamiento, vision, audio): no disponible.

## Casos de uso

- Despliegue en vLLM: el autor construye el modelo explicitamente para que vLLM lo cargue con el formato `compressed-tensors`. Es el caso de uso principal y el unico documentado por el autor.
- Servicio de inferencia con requisitos de memoria reducidos: al combinar int4 en expertos enrutados con FP8 en el resto de pesos, el artefacto de 42,1 GB en disco puede encajar en GPUs de menor capacidad que las necesarias para el modelo base en precision completa, segun la configuracion de despliegue.
- Evaluacion comparativa de tecnicas de reduccion de expertos: sirve como punto de partida para medir el impacto de REAP a 192 expertos frente al modelo base Qwen4-35B-A3B en tareas propias del equipo.
- Prototipado interno de asistentes conversacionales: el modelo puede integrarse en entornos de desarrollo con vLLM como backend OpenAI-compatible, aunque la calidad frente al modelo base debe validarse.
- Investigacion sobre cuantizacion mixta int4/FP8: el modelo es un ejemplo real de combinacion de precisiones por tipo de tensor en una arquitectura MoE, util para estudiar tradoffs de memoria y precision.
- Base para ajuste fino ligero: los pesos en safetensors pueden servir de punto de partida para experimentos de adaptacion, siempre que la licencia del modelo base lo permita, dato que no se detalla en la ficha.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. El repositorio ocupa 42,1 GB en disco; el pico de VRAM en vLLM dependera del espacio de activaciones, del tamaño de lote y de la configuracion de offload.
- GPU recomendadas: no disponible. Por el tamaño del artefacto, se puede considerar hardware de datacenter (A100, H100) o GPUs consumer de gran capacidad, pero el autor no publica recomendaciones.
- Compatibilidad con GPU consumer: no verificada. El peso en disco de 42,1 GB supera la VRAM de la mayoria de GPUs consumer actuales, por lo que serian necesarios mecanismos de particionado o offload no documentados.
- Opciones de despliegue: vLLM es la unica opcion mencionada por el autor, en formato `compressed-tensors`. No se indica compatibilidad con llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros (segun ID) | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| occurra/Qwen4-35B-A3B-REAP192-int4-FP8 | 35B / 3B activos (no verificado) | no disponible | int4 + FP8 (`compressed-tensors`) | no disponible | Hugging Face, 63 descargas |
| Qwen/Qwen4-35B-A3B | 35B / 3B activos | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| Qwen/Qwen4-35B-A3B-FP8 | 35B / 3B activos | no disponible | FP8 | no disponible | Hugging Face (modelo base) |

Las diferencias cuantitativas de rendimiento entre esta variante REAP y los modelos base no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo derivado no oficial: la model card no documenta licencia, idiomas, benchmarks ni proceso de validacion.
- La cuantizacion int4 en expertos enrutados y la reduccion a 192 expertos pueden degradar la calidad frente a Qwen4-35B-A3B; no hay evaluacion publicada que cuantifique esa perdida.
- Riesgo de alucinacion: no evaluado para esta variante.
- Sesgos conocidos: no documentados.
- Restricciones de licencia para uso comercial: desconocidas; hay que remitirse a la licencia del modelo base Qwen/Qwen4-35B-A3B.
- La compatibilidad se limita, segun el autor, a vLLM con `compressed-tensors`; otros motores no estan probados.
- El número de descargas (63) y la ausencia de likes indican una adopcion muy baja, por lo que no hay evidencia comunitaria de estabilidad en produccion.
- El alcance del recuento de parametros del ID no esta verificado; no deben inferirse requisitos de VRAM exclusivamente a partir del nombre del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/occurra/Qwen4-35B-A3B-REAP192-int4-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante FP8 del modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Commits de referencia: `c93e56b88723044caa5fb44d752795e41f7a0cc8` (Qwen4-35B-A3B) y `96ea0a8503cae69ab63ba4710bce595e50d2998e` (Qwen4-35B-A3B-FP8)
- Proyecto Occurra VMS: no disponible (referencia textual del script `build_reap_model.py` en la model card, sin URL)
