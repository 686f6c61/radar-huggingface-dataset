# XformAI-india/SmolLM2-360M-xrt

## Resumen

SmolLM2-360M-xrt es un conjunto de pesos cuantizados del modelo HuggingFaceTB/SmolLM2-360M-Instruct, empaquetados en el formato propietario `.xrt` para el runtime de XformAI. Lo publica el usuario XformAI-india en Hugging Face bajo licencia Apache 2.0, manteniendo los pesos originales del modelo base y limitandose a adaptar el formato de almacenamiento para su motor de inferencia. No se trata de un modelo nuevo ni de un fine-tuning: la model card indica explicitamente que cada anchura (q16, q8, q6, q5, q4, q3) se genera directamente desde el checkpoint original, no desde otro paquete.

El interes practico esta en el despliegue en dispositivos moviles con CPU. El autor reporta velocidades de decodificacion medidas en un telefono con SoC MediaTek Dimensity 1200, con valores de 21 a 72 tokens por segundo en funcion de la cuantizacion y del modo de ejecucion (linea de comandos con 4 hilos frente a la aplicacion). El paquete mas pequeno, q3, ocupa 188 MB, lo que permite integrar un modelo de lenguaje de 360 millones de parametros en aplicaciones Android sin depender de GPU ni de conectividad.

La relevancia es acotada: el modelo base SmolLM2-360M-Instruct es conocido y esta bien documentado, pero este repositorio concreto no aporta informacion sobre el dataset de entrenamiento, la composicion linguistica ni evaluaciones estandar. Su valor esta en la tabla de fidelidad frente al modelo publicado (porcentaje de coincidencia en el siguiente token) y en las cifras de rendimiento en hardware movil, datos que si proporciona el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de SmolLM2-360M-Instruct; no detallada en la model card) |
| Parametros totales | 360 millones (modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | q16, q8, q6, q5, q4, q3 en formato `.xrt` |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.xrt` (runtime propietario de XformAI); no se ofrecen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

La arquitectura corresponde al modelo base SmolLM2-360M-Instruct, un transformer decoder-only de 360 millones de parametros desarrollado por Hugging Face. La model card de este repositorio no describe la arquitectura interna, el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos detalles pertenecen a la documentacion del modelo original y no se reproducen aqui.

La innovacion tecnica del paquete es el formato `.xrt` y el proceso de cuantizacion por anchuras. El autor publica una tabla de fidelidad que mide el porcentaje de veces que el paquete genera el mismo siguiente token que el modelo publicado: 100 % en q16, 97,3 % en q8, 92,0 % en q6, 90,7 % en q5, 80,0 % en q4 y 72,0 % en q3. Esta metrica es una comparacion de distribucion de siguiente token, no una evaluacion de calidad de tarea. El autor advierte que en q4 las explicaciones son menos exactas que en las anchuras mayores y que en q3 se vuelven confusas.

## Capacidades

- Generacion de texto conversacional, heredada de SmolLM2-360M-Instruct.
- Respuesta a preguntas factuales simples: la model card verifica aciertos en "Capital of France?" y "12 plus 30?" en todas las anchuras.
- Razonamiento aritmetico basico y explicaciones breves, con degradacion visible en q4 y q3.
- Ejecucion en CPU de telefonos moviles mediante el runtime XformAI, en linea de comandos y embebido en aplicacion.
- Seleccion de anchura segun presupuesto de memoria y tolerancia a la perdida de fidelidad (de 725 MB en q16 a 188 MB en q3).
- Soporte de tool calling, agentes, vision, audio o modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversacional offline en aplicaciones Android: con el paquete q5 (273 MB) o q6 (318 MB) se obtiene una fidelidad del 90-92 % respecto al modelo publicado y 55-66 tokens por segundo en un Dimensity 1200, suficiente para respuestas conversacionales sin conexion.
- Clasificacion y etiquetado de texto en el dispositivo: usar q8 (364 MB, 97,3 % de fidelidad) para tareas donde la coincidencia con el modelo original importa mas que el tamano, por ejemplo moderacion de comentarios o enrutado de intenciones en una app.
- Respuestas factuales de dominio acotado: el modelo acierta preguntas simples verificadas por el autor; encaja en FAQ o ayuda contextual donde las respuestas estan restringidas a un conjunto conocido.
- Prototipado rapido en movil: q3 (188 MB) permite validar una integracion completa en un telefono de gama media antes de decidir la anchura definitiva, asumiendo que las explicaciones seran menos precisas.
- Demostraciones y pruebas de concepto en ferias o entornos sin red: el paquete q16 (725 MB) reproduce el modelo publicado al 100 % en siguiente token y sirve como referencia de comportamiento en el dispositivo.
- Generacion de texto corto en herramientas de accesibilidad: autocompletado de frases o resumen de una linea con latencia de 55-72 tokens por segundo, sin salir del telefono.

## Benchmarks y rendimiento

La model card no incluye MMLU, HumanEval, GSM8K ni evaluaciones estandar. Los unicos datos publicados son la fidelidad de siguiente token y la velocidad en un Dimensity 1200 (CPU).

| Paquete | Tamano | Fidelidad de siguiente token | Linea de comandos (tok/s, 4 hilos) | En aplicacion (tok/s) |
|---|---|---|---|---|
| q16 | 725 MB | 100 % | 29 | 21 |
| q8 | 364 MB | 97,3 % | 66 | 55-56 |
| q6 | 318 MB | 92,0 % | 66 | 55 |
| q5 | 273 MB | 90,7 % | 66 | 55-56 |
| q4 | 228 MB | 80,0 % | 72 | 61 |
| q3 | 188 MB | 72,0 % | 71 | 60-62 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- Memoria: entre 188 MB (q3) y 725 MB (q16) de pesos; el consumo real de RAM depende del runtime XformAI y no se detalla.
- CPU de referencia: MediaTek Dimensity 1200, con 4 hilos en linea de comandos; el autor no reporta pruebas en otros SoC.
- GPU: no se menciona soporte de GPU ni aceleracion por NPU; las cifras publicadas son de CPU.
- Cabe en cualquier telefono movil moderno, incluso con el paquete q16; no requiere GPU de escritorio ni consumer.
- Despliegue: exclusivamente mediante el runtime XformAI (`.xrt`). No hay pesos en safetensors, GGUF ni formatos compatibles con vLLM, llama.cpp, Ollama o TGI en este repositorio.
- Latencia y throughput: 21-72 tokens por segundo segun anchura y modo, medidos en el dispositivo citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| SmolLM2-360M-xrt (este) | 360 M | no disponible | `.xrt` | Apache 2.0 | Cuantizacion para runtime XformAI; fidelidad y velocidad medidas en movil |
| HuggingFaceTB/SmolLM2-360M-Instruct | 360 M | no disponible en esta ficha | safetensors | Apache 2.0 | Modelo base original; referencia de comportamiento y punto de partida del paquete |
| Alternativas de 360 M en GGUF para llama.cpp | 360 M aprox. | no disponible | GGUF | segun modelo | Ecosistema de despliegue mas amplio, pero sin las metricas de fidelidad publicadas por este autor |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio no documenta sesgos, idiomas soportados ni evaluaciones de seguridad; hay que remitirse a la model card de SmolLM2-360M-Instruct.
- Riesgo de alucinacion propio de un modelo de 360 millones de parametros, agravado en q4 y q3, donde el autor reconoce explicaciones menos exactas o confusas.
- La fidelidad del 72 % en q3 implica que casi un tercio de los siguientes tokens difieren del modelo publicado; no es adecuado para tareas sensibles a la precision.
- La licencia Apache 2.0 cubre los pesos del modelo base, pero el formato `.xrt` y el runtime XformAI son propietarios; el uso en produccion depende de la disponibilidad y condiciones de dicho runtime.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado en noviembre de 2026; no hay evidencia de uso en produccion ni de mantenimiento continuado.
- Las mediciones de rendimiento provienen de un unico dispositivo (Dimensity 1200) y no son extrapolables a otros SoC sin verificar.
- No se ofrece pipeline declarado en Hugging Face ni pesos en formatos estandar, lo que limita la portabilidad a otros ecosistemas.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/XformAI-india/SmolLM2-360M-xrt
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
