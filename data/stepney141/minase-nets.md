# stepney141/minase-nets

## Resumen

`stepney141/minase-nets` es un repositorio de redes neuronales de evaluacion para [minase](https://github.com/stepney141/minase), un motor de chu shogi (shogi de 12x12) escrito en Rust por el desarrollador stepney141. No se trata de un modelo de lenguaje ni de un modelo generativo: son pesos entrenados para evaluar posiciones de tablero dentro de un motor de busqueda alfa-beta o de Monte Carlo, en la tradicion de las redes NNUE (Efficiently Updatable Neural Networks) popularizadas por Stockfish y YaneuraOu.

El repositorio publica dos familias de redes: redes NNUE en dos formatos de arquitectura (`tatara` LayerStack con conjunto de caracteristicas A-type, y `Simple` con `HalfKP_vm`) y redes ONNX de estilo AlphaZero para busqueda PV-MCTS. Los nombres de fichero codifican metodo, arquitectura, reglas de entrenamiento, fecha y prefijo SHA-256, y el motor verifica el digest completo al cargarlas.

Su relevancia es de nicho pero concreta: el chu shogi tiene muy pocos motores y redes publicas de calidad, y este repositorio documenta de forma reproducible el entrenamiento, las mediciones STC (self-play testing) y la iteracion generacional de las redes, lo que lo convierte en una referencia util para quien desarrolle motores de variantes de shogi o investigue NNUE aplicado a juegos de tablero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red neuronal NNUE (Efficiently Updatable Neural Network) con feature transformer y capas ocultas; tambien redes ONNX de estilo AlphaZero para PV-MCTS |
| Parametros totales | No disponible como cifra unica; las arquitecturas publicadas se expresan como `<FT>x<L1>x<L2>`, por ejemplo `256x16x32` (A-type) y `256x32x32` (HalfKP_vm) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | No disponible; los pesos NNUE se distribuyen en formato `.nnue` propietario del ecosistema NNUE y las redes PV-MCTS en `.onnx` |
| Idiomas soportados | No aplica (no es un modelo de lenguaje) |
| Licencia | CC BY 4.0 (Creative Commons Attribution 4.0 International) |
| Formato de pesos | `.nnue` (pesos NNUE) y `.onnx` (pesos AlphaZero-style PV-MCTS) |

## Arquitectura y entrenamiento

Las redes NNUE siguen el esquema de doble perspectiva caracteristico de Stockfish y YaneuraOu: un feature transformer que procesa las caracteristicas de la posicion desde el punto de vista de cada bando y capas densas posteriores que combinan ambas perspectivas. El prefijo `sfnn_` indica el formato LayerStack de Stockfish, con productos por pares de las dos perspectivas, ReLU con recorte al cuadrado y una salida de tipo skip en la primera capa oculta; sin el prefijo, las dos perspectivas se concatenan como en `halfkp_256x2-32-32` de YaneuraOu. El sufijo `_psqt` indica que la arquitectura incluye `PSQT=1`.

El conjunto de caracteristicas de entrada se identifica por el nombre `Features=` en minusculas: `a` (A-type, que cubre todas las piezas del tablero, incluidos los reyes, sin condicionar por la casilla del rey) y `halfkpvm` (`HalfKP_vm`). Las dimensiones `<FT>x<L1>x<L2>` corresponden al ancho del feature transformer por perspectiva y al numero de salidas de la primera y segunda capa oculta; en las redes `sfnn_`, `<L1>` cuenta la salida skip.

El repositorio incluye registros de medicion enlazados en la model card: documentos de entrenamiento, pruebas STC (self-play testing) y comparativas entre generaciones de red y frente a la red entrenada con datos JCSA. Las redes publicadas en la tabla principal son dos A-type `sfnn_a_256x16x32_psqt`, una entrenada con datos `JCSA` y otra con datos y partidas `lishogi`. No se detallan en la informacion disponible el numero de tokens, el volumen de posiciones de entrenamiento ni si se empleo RLHF/DPO (conceptos que, por otra parte, no aplican a este dominio).

## Capacidades

- Evaluacion de posiciones de chu shogi para motores de busqueda alfa-beta mediante redes NNUE.
- Evaluacion de posiciones para busqueda PV-MCTS mediante redes ONNX de estilo AlphaZero (`--search mcts`).
- Carga dinamica de red en el motor mediante la opcion USI `EvalFile` (o `NnModel` para PV-MCTS), con verificacion del digest SHA-256 completo reportado en `info string network_sha256 <sha256>` antes de `readyok`.
- Compatibilidad con dos conjuntos de reglas de entrenamiento y partidas: `JCSA` y `lishogi`.
- Soporte de convenciones de nomenclatura de arquitectura compatibles con YaneuraOu (`Features=`, prefijo `sfnn_`, sufijo `_psqt`).
- No dispone de capacidades de generacion de texto, codigo, vision, audio, tool calling ni agentes: no es un modelo de lenguaje.

## Casos de uso

- Motor de chu shogi en produccion: integrar una de las redes A-type `sfnn_a_256x16x32_psqt` en `minase >= 3.0.1` mediante `setoption name EvalFile` para obtener una evaluacion de posicion entrenada especificamente para chu shogi, un dominio con escasez de redes publicas.
- Analisis de partidas de chu shogi: usar el motor con la red cargada para evaluar posiciones y generar anotaciones, aprovechando que la red reporta su SHA-256 para garantizar reproducibilidad de los analisis.
- Investigacion en NNUE para juegos de tablero: el repositorio documenta entrenamiento, mediciones STC y comparativas entre generaciones, lo que permite reproducir experimentos de iteracion generacional de redes en una variante de shogi.
- Desarrollo de motores de variantes de shogi: las convenciones de arquitectura (`Features=a`, `halfkpvm`, prefijo `sfnn_`, sufijo `_psqt`) sirven como referencia para implementar cargadores NNUE compatibles con YaneuraOu en motores propios.
- Evaluacion comparativa de metodos de busqueda: las redes ONNX de estilo AlphaZero permiten probar PV-MCTS (`--search mcts`) frente a la busqueda alfa-beta con NNUE sobre el mismo motor y las mismas posiciones.
- Verificacion de integridad en pipelines de descarga: el esquema de nombres con prefijo SHA-256 de 8 caracteres y el digest completo reportado por el motor facilitan la automatizacion de descargas y comprobaciones en entornos de CI.
- Reproduccion de versiones antiguas: las redes para `minase 3.0.0` (que leen el conjunto de caracteristicas como `P` en lugar de `a`) siguen disponibles en la revision `01ccc6f471e9696a37acfb3a2ac753c0add15a39`, util para mantener compatibilidad con despliegues antiguos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible en el sentido habitual (MMLU, HumanEval, GSM8K, etc.), ya que no es un modelo de lenguaje. La model card enlaza mediciones STC (self-play testing) y comparativas entre generaciones de red y frente a la red JCSA en el repositorio del motor, pero los valores numericos de esas mediciones no estan incluidos en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada. Las redes NNUE de este tipo (feature transformer de 256 por perspectiva y capas ocultas de 16 a 32 unidades) son muy pequenas y suelen ejecutarse en CPU; las redes ONNX PV-MCTS son igualmente ligeras, pero no se publican cifras concretas.
- GPU recomendadas: no disponible. El motor `minase` esta escrito en Rust y la evaluacion NNUE se ejecuta tipicamente en CPU; no se especifica soporte ni requisitos de GPU.
- Cabe en GPU consumer: no disponible como dato explicito; por el tamano de las arquitecturas descritas, la inferencia es viable en CPU sin GPU dedicada.
- Opciones de despliegue: el motor `minase` (Rust) con las opciones USI `EvalFile` y `NnModel`; no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `stepney141/minase-nets` | Redes NNUE y ONNX para chu shogi | Arquitecturas `256x16x32` y `256x32x32` (no es un unico modelo) | No aplica | Mediciones STC enlazadas, sin cifras en la informacion disponible | CC BY 4.0 | Hugging Face, revisiones historicas disponibles |
| Redes NNUE de YaneuraOu | Redes NNUE para shogi estandar | Convenciones `halfkp_256x2-32-32`, entre otras | No aplica | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Ecosistema YaneuraOu |
| Redes NNUE de Stockfish | Redes NNUE para ajedrez | Formato LayerStack (`sfnn_`) | No aplica | No disponible en la informacion proporcionada | No disponible en la informacion proporcionada | Ecosistema Stockfish |

La comparativa es cualitativa: el repositorio adopta convenciones de arquitectura de YaneuraOu y Stockfish, pero no se dispone de cifras de rendimiento comparativas en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, codigo ni respuestas; cualquier uso fuera de la evaluacion de posiciones de chu shogi en un motor compatible carece de sentido.
- Compatibilidad estricta de version: las redes A-type requieren `minase >= 3.0.1`; las redes para `minase 3.0.0` usaban el nombre `P` para el conjunto de caracteristicas y solo estan en una revision historica concreta.
- Dependencia del motor: los ficheros `.nnue` y `.onnx` no son utilizables de forma autonoma; necesitan `minase` (o un motor compatible con las mismas convenciones de arquitectura) para cargarse y ejecutarse.
- Riesgo de alucinacion: no aplica en el sentido de modelos generativos, pero si existe el riesgo de usar una red incompatible o corrupta; el motor mitiga esto reportando el SHA-256 completo, que debe verificarse antes de usar.
- Restricciones de licencia: CC BY 4.0 exige atribucion e indicacion de la licencia al compartir la red o derivados; la licencia del motor `minase` es independiente y se describe en su repositorio.
- Sesgos conocidos: no disponibles en la informacion proporcionada; en motores de juego, el sesgo depende de la distribucion de los datos de entrenamiento (`JCSA` frente a `lishogi`), que puede afectar al estilo de juego y a la cobertura de posiciones.
- Cobertura limitada del dominio: el repositorio solo cubre chu shogi; no hay redes para shogi estandar ni para otras variantes.
- Actividad y adopcion muy bajas: 0 descargas y 0 likes en el momento de la consulta, sin pipeline declarado, lo que implica ausencia de soporte comunitario y de validacion externa.
- Fechas de creacion y actualizacion en 2026 y referencias a versiones futuras del motor: los datos deben tratarse con cautela y verificarse contra el repositorio del motor.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/stepney141/minase-nets
- Revision historica con redes para `minase 3.0.0`: https://huggingface.co/stepney141/minase-nets/tree/01ccc6f471e9696a37acfb3a2ac753c0add15a39/nnue/p
- Motor `minase`: https://github.com/stepney141/minase
- Licencia del motor: https://github.com/stepney141/minase#license
- Medicion de entrenamiento (A-type, JCSA): https://github.com/stepney141/minase/blob/master/docs/measurements/nnue-tatara-framework-and-halfkp-vm/nnue-tatara-framework-and-halfkp-vm-training.md
- Medicion STC (A-type, JCSA): https://github.com/stepney141/minase/blob/master/docs/measurements/nnue-tatara-framework-and-halfkp-vm/nnue-tatara-framework-and-halfkp-vm-stc.md
- Medicion de entrenamiento (iteracion generacional, gen3): https://github.com/stepney141/minase/blob/master/docs/measurements/nnue-generation-iteration/nnue-generation-iteration-gen3-training.md
- Medicion STC frente a generacion 2: https://github.com/stepney141/minase/blob/master/docs/measurements/nnue-generation-iteration/nnue-generation-iteration-gen3-stc.md
- Medicion STC frente a la red JCSA: https://github.com/stepney141/minase/blob/master/docs/measurements/nnue-generation-iteration/nnue-generation-iteration-gen3-master-stc.md
- Licencia CC BY 4.0: https://creativecommons.org/licenses/by/4.0/
