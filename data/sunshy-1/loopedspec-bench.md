# sunshy-1/LoopedSpec-Bench

## Resumen

LoopedSpec-Bench es un repositorio de Hugging Face publicado por el usuario sunshy-1 que agrupa cinco modelos borrador (draft) entrenados para decodificacion especulativa sobre transformers con bucles (looped transformers). Los borradores se emparejan con tres modelos objetivo: ByteDance/Ouro-1.4B, ByteDance/Ouro-2.6B y thinkingmachines/Inkling-2-Mini. Forma parte del trabajo titulado "The Generalist Edge: Revisiting Speculative Decoding for Looped Transformers", cuyo codigo de entrenamiento y evaluacion esta disponible en GitHub y soporta tanto peticiones individuales como continuous batching.

El paquete no es un modelo generativo autonomo, sino un conjunto de checkpoints auxiliares (variantes DFlash y DSpark, mas DDTree que reutiliza el borrador DFlash) pensados para acelerar la inferencia de los modelos objetivo reduciendo el coste por token mediante decodificacion especulativa. El repositorio ocupa 3,4 GB en total y cada carpeta de checkpoint contiene un `config.json` y un `model.safetensors`.

Su relevancia actual radica en que la decodificacion especulativa aplicada a arquitecturas con bucles de iteracion es poco explorada, y estos borradores proporcionan una base reproducible para medir speedup y longitud media de aceptacion con tareas como GSM8K.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Borradores de decodificacion especulativa (DFlash, DSpark, DDTree) emparejados con modelos objetivo de tipo looped transformer |
| Parametros totales | No disponible por checkpoint (repositorio conjunto de 3,4 GB); los modelos objetivo van de 1,4B a 2,6B |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible |
| Formato de pesos | safetensors (con `config.json` por checkpoint); framework PyTorch |

## Arquitectura y entrenamiento

Los checkpoints son modelos borrador entrenados especificamente para la decodificacion especulativa de modelos objetivo con arquitectura de transformador en bucle. El repositorio incluye las variantes DFlash (una por cada objetivo: Ouro-1.4B, Ouro-2.6B e Inkling-2-Mini) y DSpark (disponible para Ouro-1.4B y Ouro-2.6B), ademas del metodo DDTree, que reutiliza el borrador DFlash del mismo objetivo. El codigo asociado en GitHub cubre entrenamiento y evaluacion tanto en modo de una sola peticion como con continuous batching.

El material disponible no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. Tampoco se especifica la innovacion tecnica concreta mas alla de la aplicacion de decodificacion especulativa a transformadores con bucles y la existencia de tres familias de borradores (DFlash, DSpark y DDTree).

## Capacidades

- Generacion de texto dependiente del modelo objetivo al que se empareja el borrador (no se describe una capacidad generativa propia).
- Aceleracion de inferencia mediante decodificacion especulativa sobre modelos objetivo concretos.
- Soporte de reutilizacion del borrador DFlash para el metodo DDTree.
- Evaluacion de speedup sobre decodificacion autorregresiva y de longitud media de aceptacion.
- Compatibilidad con peticiones individuales y con continuous batching segun el codigo publicado.
- No se documentan capacidades de tool calling, agentes, vision, audio ni un modo de razonamiento especifico.

## Casos de uso

- Aceleracion de inferencia de Ouro-1.4B en entornos de produccion: usar los borradores DFlash o DSpark para reducir el coste por token frente a la decodificacion autorregresiva del modelo objetivo.
- Aceleracion de inferencia de Ouro-2.6B: emplear las variantes DFlash o DSpark para el modelo base mas grande y medir speedup sobre el mismo conjunto de tareas.
- Evaluacion comparativa de metodos de borrador: ejecutar DFlash, DSpark y DDTree sobre los mismos prompts y comparar longitud media de aceptacion y speedup.
- Servidores de inferencia con batching: aprovechar el soporte de continuous batching del codigo para evaluar la aceleracion en escenarios multiusuario.
- Investigacion reproducible: reproducir los resultados del trabajo "The Generalist Edge" descargando los checkpoints en `code/models/` y ejecutando `code/run.sh` con tareas como GSM8K.
- Integracion en pipelines de investigacion sobre transformers con bucles: validar el comportamiento de la decodificacion especulativa en arquitecturas de iteracion antes de disenar nuevos borradores.
- Analisis de la aceptacion especulativa: inspeccionar la longitud media de aceptacion por tarea para diagnosticar la calidad de cada borrador emparejado.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible; el autor indica que el benchmark reporta speedup sobre decodificacion autorregresiva y longitud media de aceptacion, pero no se incluyen cifras en el README.

| Metrica | Valor |
|---|---|
| Speedup sobre decodificacion autorregresiva | No disponible |
| Longitud media de aceptacion | No disponible |
| GSM8K u otras tareas | No disponible (solo se cita como ejemplo de ejecucion) |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el repositorio conjunto ocupa 3,4 GB, de modo que cada checkpoint individual es sustancialmente menor.
- GPU recomendadas: no disponibles; la evaluacion requiere disponer del modelo objetivo (Ouro-1.4B, Ouro-2.6B o Inkling-2-Mini) ademas del borrador.
- Compatibilidad con GPU de consumo: no confirmada por el autor; queda condicionada al tamano del modelo objetivo emparejado.
- Opciones de despliegue: el codigo de GitHub del proyecto; no se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LoopedSpec-Bench (este repositorio) | Borradores DFlash/DSpark/DDTree | No disponible (repo de 3,4 GB) | No disponible | No disponible | Hugging Face (sunshy-1/LoopedSpec-Bench) |
| ByteDance/Ouro-1.4B | Modelo objetivo de tipo looped transformer | 1,4B | No disponible | No disponible | Hugging Face (revision fijada) |
| ByteDance/Ouro-2.6B | Modelo objetivo de tipo looped transformer | 2,6B | No disponible | No disponible | Hugging Face (revision fijada) |
| thinkingmachines/Inkling-2-Mini | Modelo objetivo | No disponible | No disponible | No disponible | Hugging Face (revision fijada) |

No se dispone de datos sobre borradores competidores en la informacion proporcionada.

## Limitaciones y advertencias

- Los checkpoints son borradores dependientes de una revision concreta del modelo objetivo; el README indica que cada borrador esta emparejado con una revision especifica, por lo que cambiar la revision del objetivo invalida el emparejamiento.
- No se proporciona licencia, lo que impide confirmar el uso comercial sin contactar con el autor.
- No se documentan idiomas soportados ni longitud de contexto; dependen del modelo objetivo y no estan verificados aqui.
- El repositorio reportado tiene 0 descargas y 0 likes, sin evidencia publica de validacion por terceros.
- No se publican metricas de speedup ni de longitud media de aceptacion, por lo que el beneficio real no puede evaluarse con los datos disponibles.
- El metodo DSpark no esta disponible para el objetivo Inkling-2-Mini, y DDTree solo se apoya en el borrador DFlash.
- Riesgo de alucinacion y sesgos: no disponible por tratarse de un componente de aceleracion ligado a un modelo base cuya informacion no se incluye.
- Los checkpoints no son modelos autonomos: requieren el modelo objetivo y el codigo del repositorio para su uso.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sunshy-1/LoopedSpec-Bench
- Codigo de entrenamiento y evaluacion: https://github.com/sunshy-1/LoopedSpec-Bench
- Catalogo de modelos del proyecto: https://github.com/sunshy-1/LoopedSpec-Bench/blob/main/code/assets.json
- Requisitos del proyecto: https://github.com/sunshy-1/LoopedSpec-Bench#requirement
- Modelo base Ouro-1.4B (revision fijada): https://huggingface.co/ByteDance/Ouro-1.4B/tree/574fa66cb8bf5abdc979642d01cf2b79b16bfab1
- Modelo base Ouro-2.6B (revision fijada): https://huggingface.co/ByteDance/Ouro-2.6B/tree/1ed04250da1a9936042725d302e81c8fa2ab5abd
- Modelo base Inkling-2-Mini (revision fijada): https://huggingface.co/thinkingmachines/Inkling-2-Mini/tree/ed40e7da625f594fc9c4990f5f66be24873c22d7
