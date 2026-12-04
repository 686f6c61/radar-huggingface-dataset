# RailCall/RailCall-System-Card

## Resumen

RailCall es un sistema compuesto de enrutamiento de modelos (no un modelo de pesos unicos) publicado por el autor RailCall bajo el identificador `RailCall/RailCall-System-Card`. Se presenta como una arquitectura multi-modelo que combina enrutamiento entre "blueprints" verificados, slices de modelos especialistas y doce divisiones de verificacion deterministas, con el objetivo declarado de reducir costes de inferencia (hasta un 90% segun el autor) manteniendo la calidad de salida. El repositorio en Hugging Face es una system card, no un checkpoint de pesos: no contiene safetensors, GGUF ni ningun artefacto de modelo descargable.

La propuesta tecnica se apoya en tres ideas: enrutamiento rapido (menos de 10 ms declarados) hacia rutas preconstruidas que alcanzan una tasa de exito verificada del 100/100, uso de recortes de modelos especialistas en lugar de un unico modelo grande, y verificacion determinista en 12 divisiones que actua como capa de control de calidad. Ademas, el sistema emite recibos criptograficos Ed25519 como prueba de ejecucion, un mecanismo orientado a trazabilidad y auditoria.

La relevancia actual del proyecto es acotada y debe interpretarse con cautela: la ficha no documenta parametros, contexto, datos de entrenamiento ni arquitectura de red de ningun modelo subyacente, y los benchmarks publicados son mediciones internas del propio autor sobre Apple Silicon, sin comparacion con modelos de referencia de terceros. Es un artefacto de evaluacion de un sistema de orquestacion, no un modelo fundacional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema compuesto de enrutamiento multi-modelo (mixture-of-experts a nivel de sistema, segun los tags del autor); no se especifica la arquitectura de cada modelo subyacente |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en) |
| Licencia | other (no se detalla el texto de la licencia) |
| Formato de pesos | no disponible (el repositorio contiene una system card, no pesos) |

## Arquitectura y entrenamiento

El autor describe RailCall como un sistema compuesto y orientado a verificacion. El enrutador selecciona entre blueprints preconstruidos y verificados (declara 100/100) en menos de 10 ms, y delega la ejecucion en slices de modelos especialistas. Sobre esa salida actua una capa de 12 divisiones de verificacion deterministas que comprueban la respuesta antes de entregarla. El sistema emite recibos Ed25519 por ejecucion, lo que permite auditar la cadena de decision de forma criptografica.

No hay informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset, ni sobre procesos de RLHF, DPO o ajuste fino. Los tags incluyen "mixture-of-experts", pero no se especifica si se refiere a una arquitectura MoE real en alguno de los modelos subyacentes o a la agregacion de especialistas a nivel de sistema. Tampoco se detalla que modelos base componen los slices ni sus tamanos.

## Capacidades

- Enrutamiento de consultas hacia rutas preconstruidas verificadas con latencia declarada inferior a 10 ms.
- Verificacion determinista en 12 divisiones antes de devolver la salida.
- Emision de recibos criptograficos Ed25519 para trazabilidad de cada ejecucion.
- Reduccion declarada de tokens de boilerplate (-67,3%) frente a un monolito de modelo unico.
- Control de deriva (drift): el autor reporta 0 violaciones frente a 12 en el monolito.
- Operacion local en Apple Silicon con coste declarado de 0,00 USD.
- Soporte de ingles unicamente; no se documentan capacidades multilingues.
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision ni audio.

## Casos de uso

- Evaluacion de arquitecturas de enrutamiento: util como referencia para estudiar como un sistema compuesto con verificacion puede reducir coste frente a un monolito, usando el dataset `non-drift-eval-100` del autor para reproducir el protocolo.
- Prototipado de pipelines con control de calidad determinista: la capa de 12 divisiones de verificacion puede servir de patron para insertar validacion previa a la entrega en aplicaciones de generacion de texto.
- Auditoria y trazabilidad: los recibos Ed25519 permiten registrar de forma verificable que ruta y que verificacion produjo cada respuesta, util en entornos con requisitos de compliance.
- Desarrollo local en Apple Silicon: el autor declara ejecucion a coste cero en hardware de escritorio, lo que lo hace adecuado para pruebas offline sin dependencia de API.
- Investigacion sobre reduccion de boilerplate: el -67,3% de tokens de relleno reportado es un punto de partida para estudiar tecnicas de compresion de prompts en sistemas orquestados.
- Comparacion de estrategias de enrutamiento: sirve como linea base para medir latencia de routing y tasa de exito determinista en experimentos academicos.

## Benchmarks y rendimiento

Los unicos datos disponibles son los publicados por el autor en la system card, medidos en local sobre Apple Silicon y comparando el sistema RailCall con un monolito de modelo unico no identificado:

| Metrica | Monolito de modelo unico | RailCall | Delta |
|---|---:|---:|---:|
| Tasa de exito determinista (6/6) | 50,0% | 100,0% | +50,0 pp |
| Puntuacion media Oracle | 65,0 / 100 | 100,0 / 100 | +35,0 pts |
| Aceleracion media por tarea | 1,00x | 11,62x | 11,62x |
| Violaciones de deriva | 12 | 0 | -12 |
| Tokens de boilerplate | 7.875 | 2.578 | -67,3% |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Las cifras anteriores son mediciones internas del autor, sin protocolo detallado ni comparacion con modelos de referencia de terceros.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (no se especifican los modelos subycentes ni sus tamanos).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el autor declara ejecucion en Apple Silicon (Mac) a coste cero; no se documenta soporte para GPU NVIDIA o AMD.
- Opciones de despliegue: el autor ofrece una aplicacion de escritorio (Mac, Windows, Linux) y un espacio interactivo en Hugging Face; no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: se declara un enrutamiento inferior a 10 ms y una aceleracion media de 11,62x por tarea frente al monolito, sin detallar el hardware exacto ni el tamano de las tareas.

## Comparativa con modelos similares

| Sistema | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RailCall | Sistema de enrutamiento multi-modelo | no disponible | no disponible | other | System card en HF; app de escritorio |
| Monolito de modelo unico (referencia del autor) | Modelo unico | no disponible | no disponible | no disponible | no disponible |
| Modelos fundacionales abiertos (p. ej. familias Llama, Mistral, Qwen) | Modelo unico | publicos | publicos | licencias abiertas | pesos descargables |

No se dispone de datos suficientes para una comparativa cuantitativa con alternativas concretas. El propio autor solo compara contra un monolito no identificado y no aporta resultados en benchmarks estandar, por lo que la comparacion con modelos fundacionales de la misma categoria no es posible con la informacion disponible.

## Limitaciones y advertencias

- El repositorio es una system card, no un modelo: no contiene pesos, tokenizador ni configuracion de inferencia; no puede descargarse ni ejecutarse como modelo.
- Los benchmarks son mediciones internas del autor, sin protocolo detallado, sin semilla ni hardware especificado, y sin comparacion con modelos de referencia de terceros.
- Solo se declara soporte de ingles; no hay evidencia de capacidades multilingues.
- La licencia es "other" sin texto publicado, lo que impide determinar si se permite uso comercial, modificacion o redistribucion.
- No se documentan sesgos, tasas de alucinacion ni evaluaciones de seguridad.
- El sistema depende de slices de modelos especialistas no identificados, por lo que su comportamiento real y sus requisitos de hardware no pueden verificarse de forma independiente.
- La fecha de creacion del repositorio (2026-12-04) y la ausencia de descargas o likes sugieren un proyecto sin adopcion externa verificable.
- No se documenta soporte de tool calling, agentes, vision ni audio, pese a que el autor describe el sistema como "frontier-grade".

## Enlaces

- Hugging Face (system card): https://huggingface.co/RailCall/RailCall-System-Card
- Espacio interactivo: https://huggingface.co/spaces/RailCall/railcall
- Workspace de produccion: https://railcall.ai?src=hf_model_card
- Descarga de escritorio: https://railcall.ai/downloads/chat?src=hf_model_card
- Dataset de evaluacion: https://huggingface.co/datasets/RailCall/non-drift-eval-100
