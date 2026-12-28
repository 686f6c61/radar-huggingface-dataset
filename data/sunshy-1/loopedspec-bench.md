# sunshy-1/LoopedSpec-Bench

## Resumen

LoopedSpec-Bench es un repositorio de benchmark y artefactos de investigación publicado por el usuario sunshy-1 el 25 de diciembre de 2026, orientado a evaluar decodificación especulativa (speculative decoding) sobre modelos de arquitectura "looped transformer". El repositorio principal agrupa cabezales de borrador (draft models) entrenados para tres modelos objetivo: ByteDance/Ouro-1.4B, ByteDance/Ouro-2.6B y thinkingmachines/Inkling-2-Mini.

La propuesta técnica es doble: por un lado, cabezales DFlash y DSpark (y un tercer método, LoopAhead, solo para Inkling-2-Mini) que predicen tokens futuros para acelerar la decodificación autorregresiva; por otro, un arnés de evaluación que mide speedup frente a decodificación autorregresiva y longitud media de aceptación, tanto en peticiones individuales como con continuous batching. El trabajo se acompaña de un artículo titulado "The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers".

Es relevante ahora porque los transformadores con bucles de iteración (Ouro, Inkling) rompen supuestos habituales de la decodificación especulativa: la profundidad efectiva de cómputo no es fija y el borrador debe modelar la dinámica iterativa del objetivo. El repositorio pesa 3,4 GB y se distribuye en formato safetensors/PyTorch, con los pesos de cada borrador en repositorios separados.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Looped transformers (modelos objetivo Ouro e Inkling) con cabezales de borrador para decodificación especulativa |
| Parametros totales | No disponible para los borradores; los objetivos son de 1,4B (Ouro-1.4B), 2,6B (Ouro-2.6B) e Inkling-2-Mini (tamaño no disponible) |
| Parametros activos | No disponible (no se indica que los objetivos sean MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors/PyTorch; no se publican GGUF ni cuantizaciones) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors / PyTorch |

## Arquitectura y entrenamiento

El repositorio no describe la arquitectura interna del borrador ni del objetivo más allá de etiquetarlo como "looped transformer". Los modelos objetivo son ByteDance/Ouro-1.4B y Ouro-2.6B (de la familia Ouro, de ByteDance) y thinkingmachines/Inkling-2-Mini. Los métodos de borrador son DFlash (disponible para los tres objetivos), DSpark (disponible para Ouro-1.4B y Ouro-2.6B) y LoopAhead (solo para Inkling-2-Mini). La nota de la model card indica que DDTree reutiliza los pesos de DFlash para el mismo objetivo, lo que sugiere que el pipeline de evaluación incluye decodificación especulativa en árbol además de la variante lineal.

No se publican datos sobre número de tokens de entrenamiento, composición del dataset, ni si hubo RLHF, DPO o supervisión específica. Tampoco se describe la función de pérdida de los borradores ni el esquema de entrenamiento. La única información reproducible disponible es el arnés de evaluación: el script `code/run.sh` acepta `--models`, `--tasks` (por ejemplo `GSM8K`) y `--methods` (por ejemplo `DFlash`), y reporta dos métricas: speedup frente a decodificación autorregresiva y longitud media de aceptación, en dos regímenes (single request y continuous batching).

## Capacidades

- Decodificación especulativa: cabezales borrador para Ouro-1.4B, Ouro-2.6B e Inkling-2-Mini con tres métodos (DFlash, DSpark, LoopAhead) y decodificación en árbol (DDTree) usando los mismos pesos de DFlash.
- Evaluación reproducible: pipeline en Python que mide speedup y longitud media de aceptación en peticiones individuales y con continuous batching.
- Evaluación por tareas: el arnés está diseñado para tareas como GSM8K mediante el argumento `--tasks`.
- Especialización en arquitecturas iterativas: los métodos están pensados para el caso de looped transformers, donde la profundidad de cómputo es variable.
- No disponible: capacidades lingüísticas propias del borrador (no es un modelo generativo autónomo, hereda las del objetivo), tool calling, uso como agente, visión, audio, modos de razonamiento extendido o multilingüismo documentado.

## Casos de uso

- Aceleración de inferencia en producción para modelos Ouro: integrar el borrador DFlash o DSpark delante de Ouro-1.4B u Ouro-2.6B en el servidor de inferencia para reducir la latencia por token, evaluando antes el speedup en la carga real. Es adecuado porque los pesos están publicados para ambos objetivos.
- Investigación sobre decodificación especulativa en arquitecturas con bucles: reproducir las cifras del artículo "The Generalist Edge" con el arnés incluido, comparando DFlash, DSpark y LoopAhead sobre GSM8K y midiendo la longitud media de aceptación.
- Evaluación de servidores con continuous batching: usar el arnés para medir el speedup en régimen de lote continuo, que es el caso realista de un motor tipo vLLM, frente al régimen de petición única.
- Desarrollo de nuevos cabezales de borrador: los scripts de entrenamiento del repositorio de GitHub permiten reentrenar sobre Ouro-1.4B, Ouro-2.6B o Inkling-2-Mini y comparar contra los DFlash y DSpark publicados.
- Selección de método de spec decoding para Inkling-2-Mini: el repositorio ofrece DFlash y LoopAhead para el mismo objetivo, lo que permite medir cuál acepta más tokens por paso antes de elegir uno en despliegue.
- Reproducción de resultados académicos: usar los commits concretos de los modelos base referenciados en la model card para fijar versiones exactas en un experimento reproducible.
- Prototipado de decodificación en árbol: aplicar DDTree con los pesos de DFlash sobre el objetivo correspondiente para explorar configuraciones de árbol sin entrenar un borrador nuevo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card describe qué métricas reporta el arnés (speedup sobre decodificación autorregresiva y longitud media de aceptación, en petición única y con continuous batching) y cita la tarea GSM8K como ejemplo, pero no incluye cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra publicada. Como referencia de partida, los objetivos son de 1,4B y 2,6B parámetros; la huella debe incluir el modelo objetivo, el borrador y la caché KV, que depende del contexto (longitud de contexto no disponible).
- GPU recomendadas: no disponibles en la documentación. Los tamaños objetivo permiten en teoría ejecución en GPU de consumo con VRAM suficiente, pero no hay datos publicados de configuraciones probadas.
- Cabida en GPU de consumo: no confirmado; el repositorio ocupa 3,4 GB repartidos entre los distintos borradores, que se descargan por separado.
- Opciones de despliegue: el repositorio proporciona un arnés de evaluación en PyTorch (GitHub sunshy-1/LoopedSpec-Bench) con descarga vía `hf download`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el arnés está pensado precisamente para medirlos (speedup y longitud media de aceptación) en el hardware del usuario.

## Comparativa con modelos similares

No disponible: no hay cifras publicadas en la documentación para comparar con otros borradores de decodificación especulativa (por ejemplo, variantes EAGLE, Medusa o borradores desplegados con motores de inferencia) ni se ofrecen resultados de speedup que permitan un contraste numérico.

## Limitaciones y advertencias

- Licencia no disponible: no se declara licencia para el repositorio LoopedSpec-Bench. Antes de cualquier uso comercial hay que consultar la licencia de los modelos base (ByteDance/Ouro-1.4B, ByteDance/Ouro-2.6B y thinkingmachines/Inkling-2-Mini) y obtener autorización del autor.
- Modelo de investigación con nula tracción: 0 descargas y 0 likes en el momento de la consulta y creado dos días antes; no hay evidencia de uso en producción ni de mantenimiento continuado.
- Los borradores no son modelos generativos independientes: dependen de un objetivo concreto y de su versión exacta (la model card fija commits de los modelos base); cambiar de versión del objetivo puede invalidar el borrador.
- Cobertura desigual de métodos: LoopAhead solo existe para Inkling-2-Mini y DSpark no está para el mismo objetivo, de modo que la comparación entre los tres métodos no es completa.
- Ausencia de documentación técnica: no se detallan datos de entrenamiento, cuantizaciones disponibles ni requisitos de hardware, lo que dificulta estimar el coste de despliegue.
- Riesgo de alucinación y sesgos: no evaluables para el borrador en sí; en decodificación especulativa, las discrepancias con el objetivo se corrigen y el texto final lo produce el modelo objetivo, cuyas limitaciones aplican (sesgos, idiomas, seguridad).
- Longitud de contexto e idiomas no disponibles: no se puede planificar el coste de caché KV ni confirmar cobertura de castellano.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/sunshy-1/LoopedSpec-Bench
- Archivos y versiones: https://huggingface.co/sunshy-1/LoopedSpec-Bench/tree/main
- Colección con los seis borradores: https://huggingface.co/collections/sunshy-1/loopedspec-bench
- Código de entrenamiento y evaluación: https://github.com/sunshy-1/LoopedSpec-Bench
- Ouro-1.4B-DFlash: https://huggingface.co/sunshy-1/Ouro-1.4B-DFlash
- Ouro-1.4B-DSpark: https://huggingface.co/sunshy-1/Ouro-1.4B-DSpark
- Ouro-2.6B-DFlash: https://huggingface.co/sunshy-1/Ouro-2.6B-DFlash
- Ouro-2.6B-DSpark: https://huggingface.co/sunshy-1/Ouro-2.6B-DSpark
- Inkling-2-Mini-DFlash: https://huggingface.co/sunshy-1/Inkling-2-Mini-DFlash
- Inkling-2-Mini-LoopAhead: https://huggingface.co/sunshy-1/Inkling-2-Mini-LoopAhead
- Modelo base ByteDance/Ouro-1.4B: https://huggingface.co/ByteDance/Ouro-1.4B/tree/574fa66cb8bf5abdc979642d01cf2b79b16bfab1
- Modelo base ByteDance/Ouro-2.6B: https://huggingface.co/ByteDance/Ouro-2.6B/tree/1ed04250da1a9936042725d302e81c8fa2ab5abd
- Modelo base thinkingmachines/Inkling-2-Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/ed40e7da625f594fc9c4990f5f66be24873c22d7
