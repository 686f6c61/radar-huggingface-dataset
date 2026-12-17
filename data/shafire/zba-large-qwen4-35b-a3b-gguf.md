# shafire/ZBA-Large-Qwen4-35B-A3B-GGUF

## Resumen

ZBA Large Qwen4 35B A3B GGUF es una adaptacion experimental del modelo base Qwen/Qwen4-35B-A3B, publicada por Shafaet Brady Hussain bajo el sello TalkToAI Research. Se distribuye exclusivamente en formato GGUF cuantizado (Q3_K_XL, Q4_K_M y Q5_K_M) para inferencia local offline con llama.cpp, e incorpora una adaptacion LoRA fusionada junto con el tokenizer y la plantilla de chat en cada fichero.

El modelo esta orientado a generacion de texto generalista: escritura, programacion, planificacion e investigacion, con soporte declarado de tool calling y funcionamiento sin conexion. Su propuesta diferencial no es tanto el rendimiento bruto como la distribucion en un unico fichero autocontenido y la posibilidad de ejecutarlo en equipos de consumo con un build compatible de Qwen4.

La relevancia actual es limitada pero concreta: la model card documenta de forma transparente una evaluacion propia sobre 30 preguntas y un conjunto de desarrollo de 35 ejemplos, con resultados mixtos frente al Qwen4 stock y claramente inferiores a SpectraMind Q. El autor recomienda SpectraMind Q para respuestas cortas estrictas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Qwen4; no se detalla transformer/MoE en la informacion proporcionada) |
| Parametros totales | no disponible (el identificador indica 35B y A3B, pero el recuento de parametros no esta verificado) |
| Parametros activos | no disponible (el sufijo A3B sugiere 3B activos, sin confirmar) |
| Longitud de contexto | no disponible (el ejemplo de ejecucion usa --ctx-size 2048) |
| Tipos de cuantizacion | Q3_K_XL (31,14 GB), Q4_K_M (35,44 GB), Q5_K_M (42,63 GB); cuantizacion con imatrix |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), un unico fichero por cuantizacion con tokenizer, plantilla de chat y adaptacion fusionada |

## Arquitectura y entrenamiento

No se proporciona informacion detallada sobre la arquitectura interna del modelo base Qwen/Qwen4-35B-A3B en la informacion disponible. La nomenclatura del identificador (35B-A3B) es consistente con un modelo de mezcla de expertos con aproximadamente 35.000 millones de parametros totales y 3.000 millones activos, pero el propio repositorio advierte que el recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

En cuanto al entrenamiento, la model card indica que ZBA Large incorpora una adaptacion LoRA fusionada en los pesos GGUF. Se reporta una reduccion de la perdida en un conjunto de desarrollo de 35 ejemplos, de 1,1178 a 0,9901 (un 11,42 % menor), como medida de seleccion de checkpoint, separada de la precision. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo RLHF o DPO. El autor indica que no ha establecido una tasa de rechazo inferior a la del Qwen4 stock.

## Capacidades

- Generacion de texto generalista: escritura, programacion, planificacion e investigacion, segun la descripcion del autor.
- Tool calling / function calling: declarado en los tags y verificado parcialmente en las pruebas de lectura de fichero con TalkToAi Code (Q3 y Q5 pasaron la prueba de lectura de fichero y respuesta correcta; Q4 fallo esa prueba).
- Razonamiento multi-paso y uso como agente: soportado mediante tool calling en clientes compatibles con la API de llama-server; el ejemplo de ejecucion usa --reasoning-effort off.
- Capacidades multilingues: limitadas al ingles segun el campo language de la model card.
- Modo de razonamiento configurable: el servidor de ejemplo admite --reasoning-effort off.
- Discusion de temas dificiles: el autor indica que el modelo esta disenado para tratar cuestiones controvertidas y ciberseguridad defensiva, aunque con limites en asistencia danina y peticiones sexuales explicitas.
- Inferencia offline: ejecucion local sin conexion mediante llama.cpp con un build compatible con Qwen4 (evaluado con b12969).

## Casos de uso

- Asistencia de programacion en local: el modelo puede integrarse en un servidor llama-server expuesto en loopback (http://127.0.0.1:1234/v1) y conectarse desde un cliente compatible, permitiendo autocompletado y generacion de codigo sin enviar datos a la nube. Es adecuado para entornos con requisitos de privacidad.
- Agente de edicion de ficheros con tool calling: las pruebas del autor muestran que las variantes Q3 y Q5 piden correctamente un fichero (proof.txt) y devuelven el campo solicitado, lo que habilita flujos de lectura y modificacion de ficheros en proyectos locales con aprobacion humana de cambios consecuentes.
- Planificacion y redaccion tecnica offline: para equipos que trabajan en redes aisladas, el modelo cubre tareas de redaccion, resumen y planificacion en ingles con un unico fichero GGUF de 31 a 42 GB.
- Investigacion reproducible: el repositorio incluye un articulo de trabajo en PDF y un ZIP con el codigo de evaluacion y 120 respuestas inspeccionables offline (Explore-answers.html), lo que permite reproducir y auditar la comparacion frente a Qwen4 stock y SpectraMind Q.
- Despliegue en estaciones de trabajo con GPU de consumo: la cuantizacion Q3_K_XL (31,14 GB) permite ejecutar el modelo en GPUs de gama alta de consumo o en configuraciones hibridas GPU+CPU, con memoria adicional para contexto y runtime.
- Evaluacion de conformidad de formato: el modelo es util como banco de pruebas para medir cumplimiento de instrucciones estrictas (respuestas exactas de una palabra, salidas solo numericas), un caso documentado con resultados mixtos en el conjunto de 30 preguntas del autor.
- Discusion de temas sensibles en contexto de investigacion: el autor reporta cuatro comprobaciones no puntuadas sobre politica de bibliotecas, divulgacion de seguridad, sesgo en contratacion y camaras publicas, utiles como muestra cualitativa aunque no representativa.

## Benchmarks y rendimiento

Los datos disponibles provienen de la evaluacion propia del autor, no de benchmarks estandar (MMLU, HumanEval, GSM8K no aparecen). Se usaron 30 preguntas propias, decodificacion greedy, respuestas directas, los mismos prompts y un limite de 64 tokens.

| Configuracion local | Aciertos exactos | Tope de 64 tokens alcanzado | Coincidencias exploratorias de linea |
|---|---:|---:|---:|
| SpectraMind Q | 16/30 | 0 | 16 |
| Qwen4 Q3 | 5/30 | 12 | 18 |
| Qwen4 Q3 con plantilla ZBA | 5/30 | 8 | 15 |
| ZBA Large Q3 | 6/30 | 8 | 16 |

En este conjunto, ZBA Large Q3 gano cuatro items y perdio tres frente al Qwen4 stock; el margen de un item se invierte bajo la comprobacion exploratoria. SpectraMind Q supero los seis items que paso ZBA Large y diez mas. El autor recomienda SpectraMind Q para respuestas cortas estrictas.

Pruebas funcionales en TalkToAi Code (streaming local):

| Fichero | Modelo descubierto | Palabra exacta (LANTERN) | Lectura de fichero y respuesta correcta |
|---|---|---|---|
| ZBA Large Q3 | Pass | Miss | Pass |
| ZBA Large Q4 | Pass | Miss | Miss |
| ZBA Large Q5 | Pass | Miss | Pass |

Q3 devolvio "Lantern" en un servidor nuevo, igual que Q4 y Q5 en sus ejecuciones originales; Q4 llamo correctamente a la herramienta de fichero pero fallo el requisito de respuesta exacta.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible como cifra oficial. El repositorio advierte explicitamente de no inferir el tamano de pesos ni la VRAM a partir del recuento de parametros sin verificar. Como referencia de los ficheros: 31,14 GB (Q3_K_XL), 35,44 GB (Q4_K_M) y 42,63 GB (Q5_K_M), a los que hay que sumar memoria para contexto y runtime.
- GPU recomendadas: no disponible en la informacion proporcionada. El autor indica que la velocidad depende de la memoria disponible en GPU y CPU, sin especificar modelos concretos.
- GPU de consumo: no se confirma compatibilidad con modelos concretos. Los tamanos de fichero (31-42 GB) implican que solo configuraciones con suficiente VRAM o descarga a CPU pueden ejecutarlo; el ejemplo de ejecucion usa --ctx-size 2048 y --parallel 1.
- Opciones de despliegue: llama.cpp con build compatible con Qwen4 (evaluado con b12969), mediante llama-server con API compatible en http://127.0.0.1:1234/v1 y alias zba-large; cliente TalkToAi Code 9.6.4 con preset de servidor local compatible. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. El autor solo indica que la velocidad depende de la memoria disponible en GPU y CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en el conjunto de 30 preguntas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZBA Large Q3 | no disponible (identificador 35B-A3B sin verificar) | no disponible | 6/30 exactos; 8 topes de 64 tokens; 16 coincidencias exploratorias | Apache 2.0 | GGUF en Hugging Face (0 descargas) |
| Qwen4 Q3 (stock) | no disponible | no disponible | 5/30 exactos; 12 topes; 18 coincidencias exploratorias | no disponible en la informacion | Modelo base referenciado como Qwen/Qwen4-35B-A3B |
| Qwen4 Q3 con plantilla ZBA | no disponible | no disponible | 5/30 exactos; 8 topes; 15 coincidencias exploratorias | no disponible en la informacion | Control experimental del autor |
| SpectraMind Q | no disponible | no disponible | 16/30 exactos; 0 topes; 16 coincidencias exploratorias | no disponible en la informacion | Hugging Face (shafire/SpectraMind-Q) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos. El autor senala que no ha establecido una tasa de rechazo inferior a la del Qwen4 stock, por lo que la caracterizacion de "uncensored" no esta respaldada.
- Riesgo de alucinacion: el autor advierte de que el modelo puede rechazar una peticion o dar una respuesta poco fiable. Las pruebas de respuesta exacta fallaron en las tres cuantizaciones (devolvieron "Lantern" en lugar de "LANTERN").
- Limitaciones de contexto e idioma: solo ingles; el ejemplo de ejecucion usa una ventana de 2048 tokens y no se publica la longitud de contexto maxima.
- Restricciones de licencia: Apache 2.0, permisiva para uso comercial, pero el modelo base y la adaptacion deben verificarse por separado; la licencia del base model no se detalla en la informacion disponible.
- Caveats para produccion: modelo experimental con 0 descargas y 0 likes; evaluacion sobre 30 preguntas propias con margen de un item frente al stock, que se invierte bajo la metrica exploratoria; el autor recomienda SpectraMind Q para respuestas cortas estrictas. La metrica exploratoria de coincidencias de linea puede acreditar texto contradictorio. El ejemplo de servidor en loopback asume un equipo de confianza de un solo usuario y recomienda acotar las herramientas al proyecto y revisar cambios consecuentes. El catalogo integrado de TalkToAi Code 9.6.4 es anterior a este lanzamiento. El recuento de parametros no esta verificado y no debe usarse para estimar VRAM.

## Enlaces

- Hugging Face: https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF
- Articulo de trabajo (PDF): https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF/resolve/main/zba-large-evaluation.pdf
- Codigo y respuestas de evaluacion (ZIP): https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF/resolve/main/ZBA-Large-evaluation.zip
- Digests SHA-256: https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF/resolve/main/SHA256SUMS
- Q3_K_XL: https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF/resolve/main/ZBA-Large-Qwen4-35B-A3B-UD-Q3_K_XL.gguf?download=true
- Q4_K_M: https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF/resolve/main/ZBA-Large-Qwen4-35B-A3B-UD-Q4_K_M.gguf?download=true
- Q5_K_M: https://huggingface.co/shafire/ZBA-Large-Qwen4-35B-A3B-GGUF/resolve/main/ZBA-Large-Qwen4-35B-A3B-UD-Q5_K_M.gguf?download=true
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- SpectraMind Q: https://huggingface.co/shafire/SpectraMind-Q
- TalkToAI Research: https://talktoai.org/research/
- ORCID del autor: https://orcid.org/0009-0003-3420-7544
