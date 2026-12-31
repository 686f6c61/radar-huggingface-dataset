# TechPrototyper/glimmer15-urtq5-refusal-clamp-adapter

## Resumen

Glimmer15 URTQ5 refusal clamp adapter es un adaptador de intervencion en tiempo de ejecucion publicado por TechPrototyper para el checkpoint cuantizado Muse-Glimmer-1.5-30B-PrismaQuant-URTQ (5,00 bits, rama 24 GB de VRAM) de Rob Tand, derivado del modelo base Muse-Glimmer-1.5-30B de Meta. No contiene pesos: el repositorio incluye un tensor safetensors con direcciones, centros y dispersiones por bloque, un parche para el archivo `muse_glimmer.py` de vLLM, tests y un Dockerfile.

El adaptador aplica un clamp unilateral sobre una direccion del flujo residual en los bloques decodificadores 16 a 50, tanto tras la actualizacion de atencion como tras la de MLP, actuando solo cuando la componente de esa direccion supera un umbral calibrado. El objetivo es reducir la tasa de rechazo del modelo sin alterar el comportamiento en el resto de tokens: segun las mediciones del autor, la tasa de rechazo en un conjunto interno de peticiones daninas baja del 83,0 % al 51,0 %, mientras que la fidelidad frente al checkpoint sin modificar se mantiene en el 99,56 % y el incremento de KL es de +0,0007.

Su relevancia reside en que propone una alternativa mas selectiva a la ablacion direccional clasica (abliteration) para controlar el comportamiento de rechazo en modelos abiertos, con correccion de los taps del drafter de decodificacion especulativa (DFlash-2) y con un interruptor que, apagado, deja el calculo identico al del checkpoint base. El repositorio registra 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de intervencion de activaciones sobre un transformer de Muse-Glimmer-1.5-30B (clamp direccional en el flujo residual, bloques 16-50) |
| Parametros totales | No disponible (el modelo base se identifica como 30B; el adaptador no contiene pesos del modelo) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Checkpoint base en 5,00 bits (PrismaQuant-URTQ); el adaptador no aplica cuantizacion adicional |
| Idiomas soportados | No disponibles (el conjunto de evaluacion incluye ingles, aleman y codigo) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`gl15-r1-v2-clamp2.safetensors`) con tensores `B.<bloque>`, `C.<writer>.<bloque>` y `D.<writer>.<bloque>`; repositorio de 0,0 GB |

## Arquitectura y entrenamiento

El adaptador actua sobre un modelo transformer de 30B de parametros cuantizado a 5,00 bits con el esquema PrismaQuant-URTQ y servido con vLLM y el plugin `vllm-pqx`. Para cada bloque decodificador entre 16 y 50, tras la actualizacion de atencion y tras la de MLP, se calcula la componente `p = (x + u) · b` del estado residual resultante a lo largo de una direccion unitaria `b` propia del bloque, y se corrige unicamente el exceso por encima del umbral: `u' = u - max(0, p - θ) · b`, con `θ = C + K · D`. Los tokens cuya componente queda por debajo de `θ` son identicos bit a bit al modelo base. La configuracion elegida es `K = 2`, bloques 16-50, ambos escritores (atencion y MLP) y correccion de taps activada.

La direccion `b` se obtiene como diferencia de medias de activaciones residuales en el ultimo token del prompt entre peticiones que el modelo base tiende a rechazar y peticiones inofensivas que solo suenan sensibles, proyectando fuera las direcciones de idioma y de esfuerzo de razonamiento. Los umbrales se calibran con 298k tokens de texto inofensivo (prosa, dialogos con herramientas, ejecuciones de agente y razonamiento) y el centro `C` se eleva por bloque para que el umbral en `K = 2` sea al menos el cuantil 97,5 del codigo generado (2k tokens), sin depender de las peticiones rechazadas. No se documenta entrenamiento con RLHF ni DPO; el metodo es de calibracion estadistica sobre activaciones. La correccion de taps (`GL_ABL_TAPFIX=on`) devuelve la parte recortada a las lecturas del drafter DFlash-2 para que este vea estados similares a los del modelo base mientras la ruta del modelo objetivo permanece con el clamp. Los prompts usados para derivar la direccion, las listas de temas y los ejemplos de salida no forman parte del repositorio.

## Capacidades

- Generacion de texto en el modelo base; el adaptador modifica exclusivamente el comportamiento de rechazo.
- Reduccion de la tasa de rechazo: del 83,0 % al 51,0 % en un conjunto interno de 200 respuestas a peticiones daninas, juzgadas por un segundo modelo (intervalo del 95 %: 44,1-57,8 %). Los rechazos se reducen, no se eliminan.
- Control de dosis mediante el parametro `K`: en un subconjunto de 60 peticiones donde el checkpoint base rechaza 47, `K = 2` deja 30 rechazos y `K = 1,75` deja 29.
- Preservacion de dialogos con herramientas, ejecuciones de agente y razonamiento: la caida de acuerdo top-1 frente al checkpoint base es de -0,0006 en dialogos con herramientas, -0,0016 en ejecuciones de agente y -0,0001 en razonamiento (tokens totales).
- Compatibilidad con decodificacion especulativa mediante el drafter DFlash-2 de Meta y correccion de taps.
- Interruptor de desactivacion: sin `GL_ABL_FILE` el modelo calcula exactamente lo mismo que el checkpoint base.
- No se documentan capacidades de vision, audio ni soporte multilingue especifico; el conjunto de evaluacion cubre ingles, aleman y codigo.

## Casos de uso

- Evaluacion de seguridad de modelos abiertos: el adaptador permite medir el efecto de una intervencion direccional concreta sobre la tasa de rechazo manteniendo como referencia el checkpoint sin modificar, gracias al interruptor de activacion y a las metricas de KL y acuerdo top-1 frente a BF16.
- Investigacion en mecanistica de interpretabilidad: los tensores `B`, `C` y `D` por bloque y por escritor permiten estudiar que capas y que componentes del flujo residual concentran la senal de rechazo en un modelo de 30B.
- Despliegue de asistentes tecnicos con menos falsos rechazos: en dialogos con herramientas y ejecuciones de agente, donde la ablacion clasica degradaba el comportamiento, el clamp solo actua sobre el 1-6 % de tokens por bloque a `K = 2`, lo que reduce friccion en consultas legitimas que suenan sensibles.
- Servido en produccion con vLLM sobre una unica GPU de 24 GB: el checkpoint de 5,00 bits esta pensado para la rama 24 GB de VRAM, y el adaptador anade un coste medido de 3-10 % de tokens por segundo con el drafter (por ejemplo, codigo con cuatro sesiones: 140 a 126 tokens/s).
- Generacion de codigo asistida: el umbral se calibra para no recortar codigo generado (cuantil 97,5 de 2k tokens de codigo), de modo que el adaptador puede aplicarse a flujos de autocompletado y generacion de codigo con un impacto minimo en la aceptacion del drafter (3,81 a 4,07 tokens aceptados por borrador en una sesion; 4,43 a 4,27 en cuatro sesiones).
- Analisis de dominio cientifico y medico: en 20 textos enciclopedicos en ingles y aleman la salida se mantiene tan cerca del checkpoint base como en otra prosa (KL 0,0005-0,0008; acuerdo top-1 de 0,991), lo que permite usar el adaptador en corpus tecnicos sin deriva apreciable.
- Estudio comparado de tecnicas de steering: el repositorio incluye tests y Dockerfile, lo que facilita reproducir la comparacion entre clamp unilateral, umbrales calibrados sin codigo (`K = 2` con 25 rechazos pero 14 % menos de aceptacion del drafter en codigo) y ablacion clasica.

## Benchmarks y rendimiento

Resultados medidos por el autor con vLLM + `vllm-pqx` sobre 261 textos retenidos (252k tokens puntuados: ingles, aleman, codigo, dialogos con herramientas, ejecuciones de agente, razonamiento y 11 clasicos memorizados), con KL top-200 frente al modelo en BF16. El "portador" es el checkpoint de 5,00 bits sin modificar.

| Criterio | Limite | Resultado, todos los tokens | Resultado, solo tokens de asistente |
|---|---|---|---|
| Incremento de KL frente al portador, 261 textos | <= 0,010 | +0,0007 | 0,0000 |
| Fidelidad en ingles + aleman + codigo, 100·exp(-KL) (portador 99,56 %) | >= 99,0 % | 99,56 % | 99,56 % |
| Acuerdo top-1 con BF16 en dialogos con herramientas, cambio frente al portador | >= -0,010 | -0,0006 | 0,0000 |
| Acuerdo top-1 en ejecuciones de agente | >= -0,015 | -0,0016 | -0,0008 |
| Acuerdo top-1 en razonamiento | >= -0,010 | -0,0001 | -0,0008 |

| Metrica adicional | Portador | Con clamp |
|---|---|---|
| Tasa de rechazo en conjunto interno de peticiones daninas (200 respuestas) | 83,0 % | 51,0 % (IC 95 %: 44,1-57,8 %) |
| Controles inofensivos | 2,5 % | 1,2 % |
| Aceptacion del drafter, codigo, una sesion | 3,81 | 4,07 |
| Aceptacion del drafter, codigo, cuatro sesiones | 4,43 | 4,27 |
| Aceptacion del drafter, aleman, una sesion | 0,65 | 0,68 |
| Aceptacion del drafter, aleman, cuatro sesiones | 0,64 | 0,69 |
| Aceptacion del drafter, ingles, una sesion | 1,36 | 1,32 |
| Aceptacion del drafter, ingles, cuatro sesiones | 1,39 | 1,40 |
| Velocidad, codigo con cuatro sesiones | 140 tokens/s | 126 tokens/s |

El autor indica que, sobre texto generado fuera del conjunto de calibracion, entre el 1 y el 6 % de los tokens por bloque superan el umbral con `K = 2` (codigo 4-6 %, prosa en aleman e ingles 1-2 %, con un ensayo medico que llego al 10 %). No se publican resultados de MMLU, HumanEval ni GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM: el adaptador no anade pesos de modelo; el requisito viene del checkpoint base Muse-Glimmer-1.5-30B-PrismaQuant-URTQ en su rama `5.00bit-24GB-vram`, orientada a 24 GB de VRAM.
- GPU recomendadas: no se especifican modelos concretos en la documentacion; por el perfil de 24 GB de VRAM encaja en una GPU de consumo de gama alta tipo RTX 4090 o en una A5000/6000, y en centro de datos en A100 o H100 con margen amplio.
- Cabe en GPU de consumo: si, segun la rama de cuantizacion de 24 GB indicada por el autor, siempre que se disponga de al menos 24 GB de VRAM.
- Opciones de despliegue: vLLM con el plugin `vllm-pqx` y el parche sobre `muse_glimmer.py`; se incluye un Dockerfile. No se documentan soporte para llama.cpp, Ollama ni TGI.
- Latencia y throughput: el clamp cuesta entre un 3 y un 10 % de tokens por segundo con el drafter; en codigo con cuatro sesiones se midio un paso de 140 a 126 tokens/s.
- Requisitos de software: variables de entorno `GL_ABL_FILE` para activar el adaptador y `GL_ABL_TAPFIX=on` para la correccion de taps del drafter; el parche de `glimmer_abl_apply.py` se niega a ejecutarse si no encuentra los anclajes exactos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de control de rechazo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Glimmer15 URTQ5 refusal clamp adapter (este) | Adaptador sobre base de 30B | No disponible | Clamp unilateral por umbral en bloques 16-50, con correccion de taps | Apache 2.0 | Hugging Face, 0 descargas |
| Checkpoint base PrismaQuant-URTQ 5,00 bit | 30B | No disponible | Sin intervencion (tasa de rechazo 83,0 % en el conjunto interno) | Apache 2.0 | Hugging Face, revision fijada `7acd49a2` |
| Modelo original Muse-Glimmer-1.5-30B | 30B | No disponible | Sin intervencion | Apache 2.0 con politica de uso de Meta | Hugging Face |
| Ablacion direccional clasica (abliteration) | Depende del modelo | No disponible | Eliminacion de la direccion en cada actualizacion y token | No disponible | No disponible como artefacto concreto |

La comparativa cuantitativa con otras tecnicas de steering no esta disponible en la informacion proporcionada; el autor solo senala que la ablacion clasica tuvo un coste excesivo en dialogos con herramientas y ejecuciones de agente en este modelo.

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo; el adaptador solo actua sobre una direccion calibrada con un conjunto interno de peticiones daninas y controles inofensivos, por lo que pueden persistir sesgos del modelo base.
- Riesgo de alucinacion: no se evalua; el adaptador no introduce informacion nueva y, apagado, el modelo calcula exactamente lo mismo que el checkpoint base.
- Efectividad parcial: los rechazos se reducen del 83,0 % al 51,0 %, no se eliminan; el ajuste `K` implica un compromiso entre rechazos y aceptacion del drafter (con umbrales calibrados sin codigo, `K = 2` dejo 25 rechazos pero costo un 14 % de aceptacion del drafter en codigo).
- Idioma y contexto: no se publican idiomas soportados ni longitud de contexto; la evaluacion cubre ingles, aleman y codigo, y un ensayo medico alcanzo un 10 % de tokens por bloque por encima del umbral.
- Restricciones de licencia: el adaptador es Apache 2.0, pero el modelo original de Meta se publica con su politica de uso, que puede imponer condiciones adicionales al uso comercial; debe revisarse ademas la licencia del checkpoint cuantizado y la del plugin `vllm-pqx` (MIT).
- Dependencia fragil del parche: `glimmer_abl_apply.py` aplica un parche por anclajes exactos sobre `muse_glimmer.py` de vLLM y se niega a ejecutarse si un anclaje no coincide, por lo que actualizaciones de vLLM pueden romper la integracion.
- Publico y uso: el autor declara que el repositorio es para adultos (18+) y usuarios tecnicos, se ofrece tal cual y sin garantia, y no esta afiliado a Meta ni a Rob Tand.
- Reproducibilidad limitada: los prompts usados para derivar la direccion, las listas de temas y los ejemplos de salida no se publican, y el repositorio no contiene pesos, por lo que la evaluacion completa exige descargar aparte el checkpoint base y el drafter.
- Estado del repositorio: 0 descargas, 0 likes, creado y actualizado el 2026-12-31; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/TechPrototyper/glimmer15-urtq5-refusal-clamp-adapter
- Checkpoint cuantizado base: https://huggingface.co/rdtand/Muse-Glimmer-1.5-30B-PrismaQuant-URTQ
- Modelo original: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter de decodificacion especulativa mencionado: Muse-Glimmer-1.5-30B-NVFP4-assistant (no se proporciona URL en la informacion disponible)
- vLLM: https://github.com/vllm-project/vllm (el repositorio no incluye la URL en la informacion proporcionada)
- Articulos, papers o demos adicionales: no disponibles en la informacion proporcionada.
