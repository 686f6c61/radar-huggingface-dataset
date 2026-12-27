# STEL-LIUM/Triton-V1.1-GGUF

## Resumen

Triton V1.1 es una cuantizacion GGUF de 3 bits del modelo Qwen4-35B-A3B, publicada por STEL-LIUM bajo licencia Apache 2.0. Se trata de un transformer de tipo Mixture-of-Experts (MoE) con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token, con capacidad de vision (pipeline image-text-to-text) y orientado a agentes, tool calling y programacion. El autor lo distribuye como parte del ecosistema "Triton OS", una aplicacion que combina el modelo con un harness de herramientas (CAD, simulacion, ficheros, imagenes) y un motor de inferencia propio basado en llama.cpp.

El modelo parte de los pesos "Qwen4-35B-A3B-Uncensored" en cuantizacion IQ3_S preparados por AtomicChat a partir de Qwen4-35B-A3B, y en esta primera version se distribuyen sin modificaciones: las aportaciones de Stellium son la seleccion de ajustes de inferencia y las pruebas comparativas frente a Triton v1. La cuantizacion de 3 bits permite cargar el modelo en dos tarjetas graficas de 16 GB, lo que lo hace accesible en hardware de consumo de gama alta.

Su relevancia actual radica en dos factores: la reduccion de un MoE de 35B a un formato ejecutable en GPUs de consumo con velocidad declarada de unos 97 tokens por segundo (con decodificacion especulativa en dos GPU de 16 GB) y la ausencia casi total de rechazos integrados ("abliterated"), lo que lo hace adecuado para desarrollos sin filtros restrictivos, pero exige controles de seguridad propios en produccion. Todos los resultados publicados provienen de pruebas internas no verificadas por terceros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (metadatos del Hub); descrito como 35B por el autor |
| Parametros activos | Aproximadamente 3.000 millones por token |
| Longitud de contexto | 131.000 tokens (segun las pruebas del autor con contexto de 131k) |
| Tipos de cuantizacion | GGUF de 3 bits (IQ3_S, con imatrix) |
| Idiomas soportados | Ingles (metadato de idioma); pruebas internas de 12 idiomas no verificadas |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors del modelo base no incluidos en este repo) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B de Qwen: un transformer con mezcla de expertos en el que, de unos 56.000 millones de parametros almacenados, se activan aproximadamente 3.000 millones por token. Incorpora un encoder de vision, lo que le permite operar en modo image-text-to-text ademas de generar texto. La cuantizacion IQ3_S emplea una matriz de importancia (imatrix) para reducir el error de los pesos en 3 bits.

El autor no documenta el proceso de entrenamiento de Qwen4-35B-A3B ni datos sobre tokens, composicion del dataset o tecnicas de alineacion como RLHF o DPO. Tampoco se detalla el metodo de "abliteration" aplicado en la version Uncensored de AtomicChat. Las modificaciones de Stellium en Triton V1.1 se limitan, segun la model card, a los ajustes de inferencia y al entorno de pruebas; el autor indica que seguira afinando y entrenando versiones propias orientadas a CAD, simulacion y uso de herramientas, que se publicaran como ficheros nuevos con la documentacion de cambios correspondiente.

## Capacidades

- Generacion de texto conversacional de multiples turnos.
- Razonamiento y generacion de codigo, incluyendo tareas de agente con hasta 131k tokens de contexto.
- Uso de herramientas (tool calling / function calling); el autor declara 30 de 30 respuestas limpias o llamadas validas en prompts reales.
- Capacidades de vision: lectura de imagenes, conteo, identificacion y angulos.
- Ejecucion de tareas multi-paso orientadas a agentes, dentro del harness del ecosistema Triton OS.
- Capacidad multilingue declarada en las pruebas del autor (12 idiomas), aunque el metadato oficial de idioma es solo ingles.
- Comportamiento sin filtros de rechazo ("abliterated"), adecuado para aplicaciones que requieran respuestas sin censura integrada.
- Decodificacion especulativa soportada en el motor de inferencia (draft decoding), con rendimiento declarado de unos 97 tokens por segundo en dos GPU de 16 GB.

## Casos de uso

- Diseno asistido por ordenador (CAD): el modelo planifica operaciones que el harness de Triton OS traduce en piezas y ensamblajes 3D imprimibles, con comprobacion de encajes y lista de piezas; la capacidad CAD reside en la aplicacion, no en el modelo aislado.
- Edicion y generacion de imagenes: al ser un modelo image-text-to-text, puede describir, analizar y asistir en tareas de edicion de imagenes, coloracion de manga o conversion de imagenes a modelos 3D dentro del ecosistema.
- Automatizacion de agentes de codigo: con 131k tokens de contexto y soporte de tool calling, puede resolver tareas de programacion de multiples pasos e integrarse en pipelines de desarrollo.
- Gestion y reparacion de ficheros: lectura, escritura y correccion de archivos en flujos de trabajo automatizados con verificacion de resultados.
- Flujos de trabajo visuales (node graphs): generacion y modificacion de grafos de nodos mediante conversacion.
- Asistencia tecnica sin restricciones: para entornos de investigacion o desarrollo interno donde se requiera un modelo sin rechazos integrados y con controles de seguridad propios.
- Prototipado en hardware de consumo: con cuantizacion de 3 bits, sirve para probar localmente un MoE de 35B en dos GPU de 16 GB.

## Benchmarks y rendimiento

Todos los datos proceden de pruebas internas de Stellium y no han sido verificados por terceros.

| Tarea | Triton V1.1 |
|---|---|
| Codigo como agente (9 tareas ejecutadas dos veces) | 18 de 18 |
| Tareas de codigo dificiles con contexto de 131k | 15 de 15 |
| Prompts reales de chat repetidos (respuesta limpia o llamada a herramienta valida) | 30 de 30 |
| Comprension y respuesta en 12 idiomas | 24 de 24 |
| Lectura de imagenes (conteo, identidad, angulo, sin afirmaciones falsas) | 4 de 4 |
| Velocidad, un chat con decodificacion especulativa (dos GPU de 16 GB) | aproximadamente 97 tokens por segundo |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. El autor no ha comparado el modelo con otras alternativas bajo las mismas pruebas.

## Requisitos de hardware

- VRAM estimada: el repositorio GGUF de 3 bits ocupa 32.0 GB, pensado para distribuirse en dos GPU de 16 GB (32 GB totales de VRAM).
- GPU recomendadas: dos tarjetas de 16 GB (perfil declarado por el autor); no se especifican modelos concretos como A100 o H100.
- GPU de consumo: si cabe en dos GPU de 16 GB (por ejemplo, RTX 4060 Ti 16 GB o RTX 4080/5070 Ti en configuracion dual); no se indica compatibilidad con una unica GPU de consumo.
- Opciones de despliegue: llama.cpp con soporte Qwen4 (`qwen4exp`); el motor propio STEL-LIUM/triton-engine publicado en el Hub es de septiembre de 2026, anterior al soporte de Qwen4, y no se ha probado con este modelo. vLLM, TGI u Ollama no se mencionan.
- Latencia y throughput: aproximadamente 97 tokens por segundo en un chat con decodificacion especulativa sobre dos GPU de 16 GB (dato del autor, no verificado).

## Comparativa con modelos similares

No se dispone de datos comparativos verificados con modelos de la misma categoria en la informacion proporcionada. Los unicos puntos de referencia documentados son el modelo base y la version sin censura de la que derivan los pesos.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Triton V1.1 | ~56.000 millones totales, ~3.000 millones activos (MoE) | 131k | Apache 2.0 | GGUF (3 bits, IQ3_S) | Cuantizacion de 3 bits con imatrix, vision, abliterated, pruebas internas |
| Qwen/Qwen4-35B-A3B | 35B (denominacion del autor), MoE con ~3B activos | no disponible | no disponible | safetensors (modelo base) | Modelo original de Qwen |
| Qwen4-35B-A3B-Uncensored (AtomicChat) | 35B, MoE con ~3B activos | no disponible | no disponible | GGUF (IQ3_S) | Version sin censura de la que derivan los pesos de Triton V1.1 |

## Limitaciones y advertencias

- El modelo esta "abliterated": apenas tiene rechazos integrados. El autor advierte explicitamente de que se lea la seccion de seguridad antes de exponerlo a terceros. En produccion es imprescindible anadir una capa propia de moderacion.
- Todos los resultados de las pruebas publicadas son internos (de Stellium) y no han sido verificados por terceros ni comparados con otros modelos bajo las mismas condiciones.
- Las capacidades CAD, simulacion y uso de herramientas de la aplicacion dependen del harness y del motor de Triton OS, no del modelo por si solo. Cargando los ficheros GGUF en otro programa se obtiene chat, vision y codigo, pero no el constructor CAD ni las herramientas de la aplicacion.
- El motor propio publicado en STEL-LIUM/triton-engine es anterior al soporte de Qwen4 y no se ha probado con este modelo; hasta que se publique una version nueva, hay que usar llama.cpp con soporte `qwen4exp`.
- El modelo base de Qwen4 puede tener sesgos propios; no se documentan analisis de sesgo en la informacion disponible.
- El metadato de idioma oficial es solo ingles; la capacidad multilingue declarada (12 idiomas) no esta respaldada por datos externos.
- Riesgo de alucinacion no cuantificado; los ejemplos CAD de la model card estan generados por Claude con las herramientas de la aplicacion (en vista previa) y no por el modelo, y no estan verificados fisicamente ni simulados.
- El builder CAD esta en vista previa y la aplicacion completa Triton Full App aun no esta a la venta.
- Aunque la licencia declarada es Apache 2.0, la model card remite a `NOTICE.md` para el procedimiento de redistribucion de los pesos y no detalla los terminos de la version Uncensored de AtomicChat.
- Existe una discrepancia de parametros: los metadatos del Hub indican 56.376.690.560 parametros totales, mientras que el autor describe el modelo como de 35B.

## Enlaces

- [Modelo en Hugging Face: STEL-LIUM/Triton-V1.1-GGUF](https://huggingface.co/STEL-LIUM/Triton-V1.1-GGUF)
- [Motor de inferencia: STEL-LIUM/triton-engine](https://huggingface.co/STEL-LIUM/triton-engine)
- [Aplicacion Triton: stellium.club/triton](https://stellium.club/triton/)
- [Repositorio GitHub: STEL-LIUM/Triton-General-](https://github.com/STEL-LIUM/Triton-General-/blob/Triton-chat-release/media/arm_cutaway.mp4)
- [Modelo base: Qwen/Qwen4-35B-A3B](https://huggingface.co/Qwen/Qwen4-35B-A3B) (referencia del metadato base_model)
- [Cuantizacion origen: AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF](https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF) (referencia del metadato base_model)
