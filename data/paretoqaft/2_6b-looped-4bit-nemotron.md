# ParetoQaft/2_6B-looped-4bit-nemotron

## Resumen

2_6B-looped-4bit-nemotron es una cuantizacion W4A16 del modelo ByteDance/Ouro-2.6B, publicada por el usuario ParetoQaft. Ouro-2.6B es un transformer con arquitectura de capas compartidas en bucle (looped transformer): dispone de 48 capas compartidas que se aplican cuatro veces en secuencia, de modo que el modelo ejecuta 192 pasos de capa efectivos con solo 2.667.974.657 parametros totales almacenados. Esta version reduce los pesos a int4 simetrico con tamano de grupo 128, empaquetados en formato AutoGPTQ, lo que deja el repositorio en 1,7 GB.

El interes de esta ficha no esta en el modelo base, sino en el procedimiento de cuantizacion: AutoRound 0.9.2 fue parcheado para tratar la arquitectura en bucle, calibrando cada bloque compartido de forma conjunta sobre sus entradas en las cuatro iteraciones del bucle (propagacion de entradas cuantizadas). Asi, un unico juego de pesos cuantizados sirve para todas las vueltas, algo que una calibracion capa a capa convencional no resolveria bien.

El resultado es una perdida de 1,4 puntos en GSM8k (85,1 % frente a 86,5 % en BF16 con 4 bucles) con un modelo de menos de 3.000 millones de parametros. Es una pieza util para quien quiera ejecutar Ouro en hardware modesto o experimentar con cuantizacion de arquitecturas no estandar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas compartidas en bucle (looped transformer), 48 capas compartidas x 4 iteraciones |
| Parametros totales | 2.667.974.657 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W4A16, int4 simetrico, group size 128, formato AutoGPTQ |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (empaquetado AutoGPTQ), requiere `trust_remote_code=True` |

## Arquitectura y entrenamiento

El modelo base, ByteDance/Ouro-2.6B, emplea un diseno de transformer recurrente: un conjunto de 48 capas compartidas que se recorren cuatro veces, de forma que la profundidad efectiva es de 192 bloques pero el numero de parametros unicos se mantiene en 2,67 mil millones. Esta comparticion de pesos reduce el coste de almacenamiento sin recortar drasticamente la capacidad de computo por token. El codigo de modelado de Ouro se incluye en el repositorio, de ahi la necesidad de `trust_remote_code=True`.

La cuantizacion se realizo con AutoRound 0.9.2 parcheado para la arquitectura en bucle. El parche hace que cada bloque compartido se calibre de forma conjunta sobre las entradas que recibe en las cuatro iteraciones, propagando entradas ya cuantizadas, de modo que el conjunto unico de pesos sirve para todos los bucles. La calibracion uso 512 muestras de 2048 tokens del dataset ParetoQaft/nemotron_calib, 1000 iteraciones, batch de 8, semilla 42, con `enable_alg_ext=True` y `enable_quanted_input=True`. No se detalla en la informacion disponible el proceso de entrenamiento original de Ouro-2.6B (tokens, composicion del dataset, RLHF o DPO).

## Capacidades

- Generacion de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento aritmetico de varios pasos: GSM8k con 3 ejemplos alcanza 85,1 % de exact match en la version cuantizada.
- Ejecucion de razonamiento iterativo gracias al bucle de capas compartidas, que reaplica el mismo bloque con representaciones refinadas.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Capacidades especiales (modo thinking, vision, audio): no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico en produccion con presupuesto de VRAM ajustado: con 1,7 GB de pesos en int4, el modelo puede resolver problemas de aritmetica de varios pasos (85,1 % en GSM8k) en una unica GPU de consumo, lo que permite desplegar un tutor o verificador de calculos sin infraestructura dedicada.
- Evaluacion de tecnicas de cuantizacion en arquitecturas no estandar: el bundle de reproduccion (parche de AutoRound, requisitos fijados, script de entrada y desquantizacion) permite replicar el experimento y comparar la calibracion conjunta por bucle frente a la calibracion capa a capa.
- Generacion de texto conversacional en local: al ser un modelo de 2,67 mil millones de parametros en 4 bits, encaja en portatiles con GPU de 6-8 GB para prototipos de chat y asistentes de texto.
- Investigacion sobre transformers recurrentes: sirve como punto de partida para estudiar como afecta la cuantizacion a las representaciones que se refinan a lo largo de las cuatro iteraciones del bucle.
- Servicio de inferencia de bajo coste: el tamano reducido permite multiples replicas por nodo en un servidor con varias GPU, util para tareas de clasificacion generativa o extraccion de datos a gran escala donde la latencia no es critica.
- Base para fine-tuning con QLoRA: los pesos int4 con group size 128 son compatibles con flujos de adaptacion de bajo rango, lo que permite especializar el modelo en un dominio concreto sin desquantizar a precision completa.

## Benchmarks y rendimiento

| Benchmark | Este modelo (W4A16, 4 bucles) | BF16, 4 bucles |
|---|---|---|
| GSM8k, 3-shot, 1319 preguntas (exact match) | 85,1 % | 86,5 % |

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7 GB solo para pesos en int4; con cache KV, activaciones y overhead del runtime, el consumo realista parte de unos 3-4 GB para contextos cortos.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM; A100, H100 o L40S para despliegues con concurrencia alta.
- GPU de consumo: si, cabe en RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090; tambien en tarjetas de 8 GB con contextos moderados.
- Opciones de despliegue: el formato es AutoGPTQ, por lo que encaja con GPTQModel, AutoGPTQ y vLLM (siempre que soporte el codigo custom de Ouro). La conversion a GGUF para llama.cpp u Ollama no esta documentada en la informacion disponible y requeriria verificar el soporte de la arquitectura en bucle.
- Latencia y throughput: no disponibles en la informacion proporcionada. Como referencia estructural, el bucle de 4 iteraciones implica cuatro pasadas por los 48 bloques compartidos, de modo que el coste de computo por token se aproxima al de un modelo denso de profundidad equivalente, no al de un modelo de 2,6 mil millones de parametros convencional.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ParetoQaft/2_6B-looped-4bit-nemotron | 2,67 B (48 capas x 4 bucles), int4 | no disponible | 85,1 % (3-shot) | no disponible | Hugging Face, 58 descargas |
| ByteDance/Ouro-2.6B (BF16) | 2,67 B (48 capas x 4 bucles) | no disponible | 86,5 % (3-shot) | no disponible | Hugging Face |
| Alternativas densas de ~3 B en 4 bits | ~3 B | variable | no disponible | variable | no disponible |

La comparacion con modelos densos de tamano similar no puede completarse con datos verificados en la informacion disponible; las cifras de GSM8k de terceros no se incluyen para no introducir numeros no confirmados.

## Limitaciones y advertencias

- La licencia no esta declarada en la informacion disponible; antes de un uso comercial hay que consultar la licencia del modelo base ByteDance/Ouro-2.6B y la del repositorio de cuantizacion.
- La cuantizacion int4 introduce una degradacion medible: 1,4 puntos de exact match en GSM8k respecto a BF16. En tareas mas sensibles a la precision numerica la perdida podria ser mayor y no esta documentada.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo de modelado incluido en el repositorio; conviene auditar ese codigo antes de desplegarlo en entornos de produccion.
- No hay informacion sobre sesgos, idiomas soportados ni riesgos de alucinacion especificos de este modelo; al ser una cuantizacion de Ouro-2.6B, hereda las limitaciones del modelo base, que no se detallan aqui.
- El soporte de la arquitectura en bucle en herramientas de inferencia es limitado: vLLM, llama.cpp u Ollama pueden no reconocer el modelo sin adaptaciones, y la conversion a GGUF no esta documentada.
- El repositorio tiene muy poca traccion (58 descargas, 0 likes) y fue creado en noviembre de 2026; no hay validacion comunitaria independiente de los resultados reportados.
- El contexto maximo no esta indicado, lo que impide planificar despliegues con ventanas largas sin consultar la configuracion del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ParetoQaft/2_6B-looped-4bit-nemotron
- Modelo base: https://huggingface.co/ByteDance/Ouro-2.6B
- Dataset de calibracion: https://huggingface.co/datasets/ParetoQaft/nemotron_calib
- Bundle de reproduccion (parche de AutoRound, script de entrada, desquantizacion): https://huggingface.co/ParetoQaft/looped-autoround-ouro
