# SENTYMENTINEL/AIONS-Bielik-11B-v3.2-NeuralSocket-GGUF

## Resumen
AIONS-Bielik-11B-v3.2-NeuralSocket-GGUF es una cuantizacion en formato GGUF publicada por el usuario SENTYMENTINEL sobre el modelo base speakleash/Bielik-11B-v3.2-Instruct, un modelo instructivo de 11.168.796.672 parametros (aproximadamente 11,17 mil millones) desarrollado originalmente por SpeakLeash y el consorcio Spichlerz. El modelo base esta orientado a tareas conversacionales e instrucciones en polaco e ingles, y esta distribucion concreta se presenta como el componente linguistico de un arnes propietario denominado AIONS + Terminator, escrito en Rust, que anade un modulo de consulta de hechos en RAM ("AIONS-Engram") y un vector de direccionamiento de voz.

La aportacion de esta ficha no es un nuevo entrenamiento, sino un empaquetado GGUF con metadatos y utilidades externas (arnes en Rust, sandbox de herramientas, sidebar de navegador Page Assist) pensadas para ejecutar el modelo en local con un consumo de VRAM reducido para el modulo de recuperacion de hechos. El repositorio ocupa 6,7 GB y acumula 387 descargas en el momento de la consulta, sin likes.

Es relevante para desarrolladores que trabajen con modelos polacos de tamano medio en entornos de inferencia local y que quieran evaluar la propuesta de arnes de SENTYMENTINEL, aunque conviene separar claramente lo que es el modelo (Bielik-11B-v3.2-Instruct, Apache-2.0) de las capas de tooling que el autor anade encima.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Bielik-11B-v3.2-Instruct; detalles internos no disponibles en la informacion proporcionada) |
| Parametros totales | 11.168.796.672 (aproximadamente 11,17 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (el repositorio incluye pesos en formato GGUF; no se detallan los niveles Q4_K_M, Q5_K_M, Q8_0, etc. en la informacion disponible) |
| Idiomas soportados | pl (polaco), en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf); el modelo base original se distribuye en safetensors |
| Tamano del repositorio | 6,7 GB |
| Modelo base | speakleash/Bielik-11B-v3.2-Instruct |
| Fecha de creacion | 2026-12-09 |
| Fecha de actualizacion | 2026-12-10 |

## Arquitectura y entrenamiento
La arquitectura subyacente es la del modelo Bielik-11B-v3.2-Instruct de SpeakLeash, un transformer decoder-only de aproximadamente 11,17 mil millones de parametros entrenado principalmente sobre corpus en polaco e ingles. La model card de esta distribucion no detalla el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO; esos datos corresponden al modelo base y no se reproducen aqui. La innovacion declarada por el autor de esta ficha no esta en el entrenamiento, sino en el empaquetado: un "Neural Socket Cortex Transplant" que, segun la model card, desacopla el cortex de razonamiento pesado (etiquetas think) del cortex linguistico y de ejecucion de herramientas nativo de Bielik, mediante un flag `--cortex-b2-upstream` en el arnes `aions-terminator`.

Sobre esa base se anaden dos componentes externos al modelo: un modulo `AIONS-Engram` de consulta de hechos verificados en RAM con latencias declaradas de 19 a 52 microsegundos y sin consumo de VRAM, y un vector de direccionamiento de voz (`aions-omni-voice-steering-v1.gguf`, 186 KB) pensado para flujos de voz full-duplex de baja latencia. Tambien se menciona un sandbox de herramientas aislado en Rust que se activa con `--local-tools-only`. No se especifican en la informacion disponible detalles sobre atencion lineal, decodificacion especulativa ni otras optimizaciones internas del transformer.

## Capacidades
- Generacion de texto conversacional e instrucciones en polaco e ingles, heredadas del modelo base Bielik-11B-v3.2-Instruct.
- Razonamiento con etiquetas think, segun la model card del arnes (el cortex de razonamiento se separa del linguistico).
- Ejecucion de herramientas en un sandbox aislado en Rust mediante el flag `--local-tools-only` del arnes `aions-terminator`.
- Consulta de hechos tecnicos bilingues verificados a traves del modulo `AIONS-Engram`, con latencias declaradas de 19 a 52 microsegundos y sin consumo de VRAM.
- Flujos de voz full-duplex de baja latencia mediante el vector de direccionamiento de voz incluido.
- Integracion con la sidebar de navegador Page Assist a traves del endpoint local `127.0.0.1:4097`.
- Capacidades multilingues limitadas a polaco e ingles segun los metadatos del repositorio.
- No se declaran capacidades de vision, audio nativo ni otras modalidades en la informacion disponible.

## Casos de uso
- Asistente conversacional en polaco para atencion al cliente: el modelo base esta entrenado especificamente para polaco, por lo que puede gestionar conversaciones multi-turno en ese idioma con calidad superior a la de modelos genericos multilingues de tamano similar.
- Ejecucion local en estaciones de trabajo sin GPU dedicada: al ser una cuantizacion GGUF de 6,7 GB, puede desplegarse con llama.cpp u Ollama en equipos con CPU y RAM suficiente, lo que facilita prototipos y demos sin infraestructura cloud.
- Generacion de codigo y automatizacion de tareas con herramientas: el sandbox aislado en Rust permite ejecutar llamadas a herramientas en local con aislamiento, adecuado para pipelines internos donde no se quiere exponer el entorno.
- Recuperacion de hechos tecnicos bilingues: el modulo `AIONS-Engram` inyecta hechos verificados desde `aions-starter.aeng` sin consumir VRAM, util para asistentes de documentacion tecnica que necesitan respuestas factuales rapidas.
- Flujos de voz interactiva de baja latencia: el vector de direccionamiento de voz de 186 KB permite integrar el modelo en asistentes de voz full-duplex donde la latencia de respuesta es critica.
- Integracion en navegador mediante Page Assist: la sidebar integrada en el arnes permite usar el modelo como asistente de navegacion en local a traves de `127.0.0.1:4097`, util para equipos que quieren un asistente privado sin enviar datos a la nube.
- Evaluacion comparativa de arneses de inferencia: el repositorio de benchmarks publico del autor (`aions-cortex-benchmarks`) permite reproducir y verificar el comportamiento del modelo dentro del arnes frente a otras configuraciones.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a un repositorio de benchmarks del autor (`github.com/Marcin-Szul/aions-cortex-benchmarks`), pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni otras metricas en la informacion proporcionada.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio GGUF ocupa 6,7 GB, por lo que una cuantizacion de 4 bits de un modelo de 11,17 B suele requerir del orden de 7 a 9 GB de VRAM o RAM, aunque el nivel exacto de cuantizacion no se detalla.
- El modulo `AIONS-Engram` se declara con consumo cero de VRAM (consulta en RAM, 19-52 microsegundos).
- GPU recomendadas: no especificadas en la informacion disponible; por tamano, cabria esperar GPUs consumer con 8-12 GB de VRAM (RTX 3060 12 GB, RTX 4070, RTX 4080) y GPUs de datacenter (A100, H100) para mayor throughput, pero el autor no publica recomendaciones.
- Despliegue: el arnes propietario `aions-terminator` (Rust) es la via principal segun la model card; al ser GGUF, tambien es compatible con llama.cpp, Ollama y otros runners GGUF, aunque no se confirma compatibilidad oficial con vLLM o TGI (vLLM y TGI no consumen GGUF de forma nativa en todas sus versiones).
- Latencia y throughput: no disponibles. Solo se declaran latencias del modulo Engram (19-52 microsegundos) y del vector de voz (186 KB), no del modelo completo.
- Requiere el binario AIONS Companion (v0.2.0-beta.1 en `.deb`, `.rpm` o `.exe`) para el flujo integrado con Page Assist.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| AIONS-Bielik-11B-v3.2-NeuralSocket-GGUF (esta ficha) | 11,17 B | no disponible | pl, en | Apache-2.0 | GGUF |
| speakleash/Bielik-11B-v3.2-Instruct (modelo base) | 11,17 B | no disponible | pl, en | Apache-2.0 | safetensors |
| Bielik-11B-v2.x (versiones anteriores de SpeakLeash) | aproximadamente 11 B | no disponible | pl, en | Apache-2.0 | safetensors / GGUF |
| Modelos multilingues genericos de ~11 B (por ejemplo, variantes Llama o Mistral de tamano similar) | 7-13 B | variable | multilingue | variable | safetensors / GGUF |

La comparativa se limita a la familia Bielik porque la informacion proporcionada no incluye datos de rendimiento que permitan contrastar con alternativas de otros fabricantes. El modelo base y esta cuantizacion comparten parametros y licencia; la diferencia practica esta en el formato GGUF y en las capas de tooling del arnes AIONS.

## Limitaciones y advertencias
- El modelo esta entrenado principalmente para polaco e ingles; el rendimiento en castellano no esta garantizado y probablemente sea inferior al de modelos multilingues especificos.
- No se han publicado benchmarks en la informacion disponible, por lo que no es posible verificar el rendimiento real frente a alternativas.
- La model card describe componentes propietarios del arnes (`aions-terminator`, `AIONS-Engram`, `aions-omni-voice-steering-v1.gguf`) cuyos binarios y flujos no forman parte del repositorio de Hugging Face; su disponibilidad, mantenimiento y licencia deben verificarse por separado.
- El arnes se distribuye como software beta (v0.2.0-beta.1 del Companion y v0.5.0 del release de GitHub), lo que implica riesgo de cambios incompatibles y menor soporte.
- Riesgo de alucinacion inherente a los modelos de lenguaje de esta escala; el modulo Engram mitiga parcialmente la recuperacion de hechos, pero no garantiza correccion en generacion libre.
- Aunque la licencia del modelo es Apache-2.0, las herramientas del arnes pueden tener condiciones distintas; conviene revisar la licencia de cada componente antes de uso comercial.
- No se detalla la longitud de contexto soportada, lo que impide planificar casos de uso con documentos largos.
- El autor del repositorio es un usuario individual (SENTYMENTINEL), no el equipo original de SpeakLeash; la trazabilidad y el soporte de esta cuantizacion concreta son limitados.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/SENTYMENTINEL/AIONS-Bielik-11B-v3.2-NeuralSocket-GGUF
- Modelo base: https://huggingface.co/speakleash/Bielik-11B-v3.2-Instruct
- Descarga de AIONS Companion: https://aions.lore-arc.org/#download
- Release de GitHub del arnes (v0.5.0): https://github.com/Marcin-Szul/aions-terminator-office/releases/tag/v0.5.0
- Repositorio de verificacion y benchmarks: https://github.com/Marcin-Szul/aions-cortex-benchmarks
