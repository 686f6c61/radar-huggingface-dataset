# orseliyas/mooziq-lm

## Resumen

Mooziq LM es una familia de transformers de muy pequeno tamano desarrollados por Varun Lohade (usuario orseliyas en Hugging Face) que generan musica lo-fi en formato simbolico: acordes, melodias, lineas de bajo y planes de cancion. El modelo esta disenado para ejecutarse en tiempo real dentro de un navegador web con JavaScript plano, sin ONNX ni librerias de runtime, y alimenta la aplicacion Unlimited Lofi Music (lofi.varunlohade.com), una lista de reproduccion infinita generada en el dispositivo del usuario.

El repositorio agrupa varios checkpoints con funciones distintas: un planificador de canciones (planner, 114.802 parametros), un compositor de canciones (song-composer, 506.768 parametros) y modelos de barra como B483K (483.653 parametros) junto con dos estudiantes destilados cuantizados (S8-int8 de 4,84M y S4-int4 de 8,75M). La arquitectura es un transformer decoder-only con embeddings aprendidos de token, posicion y slot, bloques pre-LayerNorm, MLPs con GELU y cache KV.

Su relevancia radica en la demostracion de que modelos simbolicos de menos de un millon de parametros, combinados con decodificacion restringida por reglas musicales, pueden producir musica de fondo coherente en hardware consumer y en el navegador. La licencia MIT y la ausencia de dependencias de runtime lo hacen especialmente atractivo para experimentacion educativa y para integraciones web ligeras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con embeddings de token, posicion y slot, pre-LayerNorm, MLP con GELU y cache KV |
| Parametros totales | 114.802 (planner), 506.768 (song-composer), 483.653 (B483K), 4,84M (S8-int8), 8,75M (S4-int4) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 nativo; int8 con escalas por fila; int4 con escalas por grupo |
| Idiomas soportados | no disponible (modelo simbolico musical, no linguistico) |
| Licencia | MIT |
| Formato de pesos | `.bin` (fp16, int8 o int4) con JSON de layout y vocabulario; sin ONNX |

## Arquitectura y entrenamiento

Los modelos son transformers decoder-only con embeddings aprendidos de token, posicion y slot, bloques pre-LayerNorm, MLPs con activacion GELU y cache KV. Los pesos se almacenan en fp16 crudo o cuantizados a int8/int4 con escalas por fila o por grupo. El kernel de inferencia (`transformer.js`, unas 50 lineas) se ejecuta tanto en navegador como en Node, y `transformer_slot.js` gestiona los modelos con periodo de slot (planner y song-composer). La cuantizacion se carga mediante `qload.js` con dequantizacion a fp16 antes de ejecutar el mismo kernel.

Los datos de entrenamiento son exclusivamente simbolicos. Se emplearon 3.515 melodias de dominio publico del corpus music21 (obras clasicas y folk tradicionales, 43.463 compases) y 1.612 clips instrumentales mas 587 canciones completas generadas con ACE-Step 1.5 (modelo abierto con licencia MIT), transcritas a acordes y melodias con basic-pitch (Apache-2.0) y librosa (ISC), y separadas en stems con Demucs (MIT). No se incluyen salidas de modelos cerrados. Los estudiantes cuantizados se destilaron a partir de un ensemble de cinco modelos entrenados sobre los mismos datos. Algunos prompts de generacion mencionaban artistas conocidos como referencia de estilo, pero los modelos solo aprenden acordes y melodias transcritos de la salida de ACE-Step.

## Capacidades

- Generacion de musica simbolica lo-fi: acordes, melodias de ocho pasos, lineas de bajo y planes de cancion con secciones, duracion, energia, pistas activas y transiciones.
- Planificacion de estructura musical: el modelo planner define secciones y su energia; el song-composer genera compases condicionados al plan.
- Soporte de nueve estilos musicales en el compositor y el planificador; el modelo B483K cubre cuatro estilos (Jazz Hop, Steady, Flow, Folk).
- Inferencia en navegador y en Node con JavaScript plano, sin ONNX ni librerias de runtime.
- Cuantizacion int8 e int4 con escalas por fila o por grupo para reducir el tamano de los pesos.
- Compatibilidad con decodificacion restringida: el modelo esta pensado para operar con mascaras que limitan acordes a septimas diatonicas y notas de melodia a tonos del acorde o la novena.
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es un modelo puramente simbolico-musical.

## Casos de uso

- Musica de fondo generativa en web: el modelo compone canciones lo-fi en aproximadamente 0,3 s y puede ejecutarse en el navegador del usuario, lo que permite playlists infinitas sin servidor ni coste de inferencia en la nube.
- Instalaciones artisticas interactivas: al correr en JavaScript plano y sin dependencias, se puede integrar en paginas web o kioscos que generen musica en funcion de la interaccion del visitante.
- Investigacion sobre modelos musicales simbolicos diminutos: el repositorio incluye kernel, formato de tokens y pipeline de entrenamiento, lo que facilita reproducir experimentos de destilacion y cuantizacion extrema.
- Docencia sobre decodificacion restringida: el modelo ilustra como las reglas musicales (septimas diatonicas, notas del acorde, bloqueo de semitonos) compensan la baja capacidad de un modelo de menos de un millon de parametros.
- Prototipado rapido de aplicaciones musicales: el par planner + song-composer permite generar estructuras de cancion completas con secciones y transiciones para validar ideas de producto sin infraestructura de GPU.
- Generacion de bandas sonoras para juegos o demos: la baja latencia y el tamano reducido (0,23 a 1,01 MB en fp16) permiten embeber el modelo en clientes ligeros o en entornos con recursos muy limitados.
- Experimentos de cuantizacion en produccion: los checkpoints S8-int8 y S4-int4 sirven como referencia para medir el impacto de la cuantizacion en la calidad musical simbolica frente a los modelos fp16.

## Benchmarks y rendimiento

| Modelo | Perdida en held-out (ACE) | Perdida en held-out (dominio publico) |
|---|---|---|
| B483K | 1,326 | 1,133 |
| S8-int8 | 1,304 | 1,038 |
| S4-int4 | 1,301 | 1,025 |

| Modelo | Perdida de validacion | Baseline unigrama |
|---|---|---|
| planner | 0,629 | 1,516 |
| song-composer | 1,832 | 2,544 |

- Paridad del kernel de navegador con una referencia numpy en float64: diferencia maxima de logits de 7e-7.
- Benchmarks historicos en navegador (B483K): una cancion completa tarda unos 0,3 s; 210 canciones (12,8 horas) se ejecutaron sin crecimiento de memoria; una ejecucion de 31 minutos en pestana oculta no produjo underruns de audio.
- No se han publicado resultados en benchmarks estandar de musica (MMLU, HumanEval, GSM8K no aplican a este dominio).

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 10 MB para todos los checkpoints en fp16 (1,01 MB el compositor, 0,23 MB el planner, 0,97 MB B483K); los estudiantes cuantizados ocupan 4,7 a 4,9 MB.
- GPU recomendadas: no requiere GPU; el modelo esta disenado para CPU y para el motor JavaScript de un navegador.
- Cabe en cualquier GPU consumer, en CPU de movil y en navegadores de escritorio y moviles modernos.
- Opciones de despliegue: `transformer.js` (navegador y Node), `transformer_slot.js` para modelos con slot y `qload.js` para checkpoints cuantizados. No hay soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 0,3 s por cancion completa en navegador; 12,8 horas de audio generadas en una sola sesion sin fugas de memoria; 31 minutos en pestana oculta sin underruns.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Ejecucion en navegador |
|---|---|---|---|---|---|
| Mooziq LM | 114.802 a 8,75M | no disponible | Simbolico (acordes, melodia, bajo) | MIT | Si, JavaScript plano |
| MusicGen (Meta) | 300M a 3.3B | no disponible | Audio neuronal | MIT (pesos con restricciones) | No |
| ACE-Step 1.5 | no disponible | no disponible | Audio neuronal | MIT | No |
| Magenta / MusicVAE | decenas de millones | no disponible | Simbolico | Apache-2.0 | Parcial |

Mooziq LM se distingue por su tamano extremadamente reducido y por ejecutarse sin runtime en el navegador, algo que MusicGen o ACE-Step no permiten. Frente a MusicVAE, el enfoque de Mooziq es mas ligero y esta orientado a produccion web en tiempo real, aunque con menor variedad musical y sin estudio de escucha publicado.

## Limitaciones y advertencias

- Modelos muy pequenos: en el producto en vivo, las reglas y la decodificacion restringida aportan gran parte de la calidad musical. Muestreados libremente, los resultados son notablemente mas toscos.
- Vocabulario limitado: septimas diatonicas, compas de 4/4, rejilla de corcheas, una melodia y una linea de bajo.
- Las melodias de entrenamiento son transcripciones automaticas de audio generado, por lo que contienen ruido.
- Los estilos mas recientes tienen pocos datos (aproximadamente 68 canciones por estilo).
- Las etiquetas de pista del planner para estilos sin bateria son ruidosas: a veces marca bateria, por lo que conviene enmascararla en decodificacion.
- No se ha realizado ningun estudio de escucha que valide la calidad percibida.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias sobre la originalidad musical de las salidas.
- No apto para tareas linguisticas, de codigo, vision ni agentes: es un modelo puramente simbolico-musical.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/orseliyas/mooziq-lm
- Demo: https://lofi.varunlohade.com
- Codigo, motor y pipeline de entrenamiento: https://github.com/varunlohade/mooziq-lm
- Documentacion de datos: https://github.com/varunlohade/mooziq-lm/blob/main/DATA.md
- Formatos de tokens cuantizados: `FORMAT-quantized.md` (en el repositorio)
- Formatos de modelos de cancion: `FORMAT-song-models.md` (en el repositorio)
- Corpus music21: no disponible como enlace en la informacion proporcionada
- ACE-Step 1.5: no disponible como enlace en la informacion proporcionada
- basic-pitch: no disponible como enlace en la informacion proporcionada
- librosa: no disponible como enlace en la informacion proporcionada
- Demucs: no disponible como enlace en la informacion proporcionada
