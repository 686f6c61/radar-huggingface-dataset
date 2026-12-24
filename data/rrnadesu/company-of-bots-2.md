# rrnadesu/company-of-bots-2

## Resumen

Company of Bots 2 es un conjunto de pesos de redes neuronales entrenadas con aprendizaje por refuerzo para jugar al juego de estrategia en tiempo real Company of Heroes 2 (`RelicCoH2.exe`). Lo desarrolla el usuario de Hugging Face rrnadesu y se distribuye con licencia MIT. El repositorio no contiene un modelo de lenguaje generico, sino los pesos de un agente de control de juego que actua directamente sobre el motor real a traves de un enganche con la API C de Lua 5.1 embebida en el juego, y que recibe observaciones limpias de guerra (FOW-Clean), sin pixeles de pantalla ni lectura de memoria.

La arquitectura principal, denominada `U1V2`, es un Dual-Brain CfC LNN-MoE (red neuronal liquida con tiempo continuo, mezcla de expertos y dos cerebros) con 24 cabezas de tactica condicional y un total de 102.377 parametros. Se acompana de un modulo multimodal nativo en chino, `MJA4`, sin `nn.Embedding` y de flujo continuo full-duplex. El repositorio incluye pesos para las facciones sovietica y alemana oriental, verificados con un `MANIFEST.json` de resumenes SHA-256.

Su relevancia es de nicho pero singular: es un ejemplo poco comun de agente RL acoplado al motor real de un juego comercial, con observacion estructurada interpretable (52 dimensiones macro, 48 de microgestion, 20x16 de puntos objetivo y 184 de tactica condicional) y salida de acciones nativas SCAR. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano declarado del repo es de 0,0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dual-Brain CfC LNN-MoE (red liquida de tiempo continuo con mezcla de expertos) + 24 cabezas de tactica condicional; modulo multimodal `MJA4` con flujo full-duplex |
| Parametros totales | 102.377 (modelo `U1V2`); no disponible para el modulo `MJA4` |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (funciona por frames del motor, sin ventana de contexto textual) |
| Tipos de cuantizacion | no disponible (pesos en ficheros `.bin` propietarios y `inference.pt` de PyTorch) |
| Idiomas soportados | no disponible en metadatos; el modulo `MJA4` se describe como de chino nativo sin vocabulario |
| Licencia | MIT |
| Formato de pesos | `.bin` propio (best/soviet_v2_champion.bin, german_v2_r258_aligned.bin, german_v2_r177_peak.bin, german_v1_showcase.bin), `.mja` (best/unified_duplex.mja) y `.pt` (native_multimodal/inference.pt); `MANIFEST.json` con SHA-256 |

## Arquitectura y entrenamiento

El modelo `U1V2` combina dos cerebros CfC (closed-form continuous-time) con una mezcla de expertos y cabezas condicionales. Las observaciones se construyen dentro del propio motor: el protocolo `R1` entrega 52 dimensiones macro mas un estado oculto CfC de 64 dimensiones, 48 dimensiones de microgestion con un estado oculto de 44 dimensiones por escuadron, una rejilla de puntos objetivo de 20x16 y 184 dimensiones de tactica condicional que incluyen comparativas duras de fuego por arma, 15 clases de daño critico de vehiculos, progreso de recarga de proyectiles, lineas de tiro directo y saldos en vivo de puntos de mando y recursos.

La salida son acciones nativas en el lenguaje SCAR: indices `0..18` de produccion y tecnologia, 3 puertas de gestion economica (reponer personal, ahorrar recursos, mejorar), una mascara de 12 bits de microgestion, asignacion de hasta 20 puntos legales del mapa y 24 cabezas de tactica condicional (marcha atras de vehiculos, evasion de supresion, cobertura verde, sacos de arena, recoger equipamiento, reparacion completa de zapadores, refuerzo de movilizados, habilidades de comandante sovietico 5575 y aleman 6117, 4 tipos de minas y cargas explosivas, bombardeos de artilleria, cambio inmediato de orden al detectar enemigo, remate de blindajes dañados con marcha atras conjunta).

El modulo `MJA4` se presenta como un modulo multimodal nativo full-duplex en chino, sin `nn.Embedding` y con inferencia C11 en flujo continuo (en el repo, `best/unified_duplex.mja` y `native_multimodal/inference.pt`). El entrenamiento se basa en aprendizaje por refuerzo; no se documentan en la informacion proporcionada el numero de tokens, la composicion del dataset, ni si se emplearon RLHF o DPO. Tampoco se detalla el algoritmo de RL (PPO, SAC u otro).

## Capacidades

- Control de una partida de Company of Heroes 2 en el motor real mediante un enganche con Lua 5.1, no por simulacion.
- Observacion estrictamente sujeta a la niebla de guerra (FOW-Clean): sin pixeles de pantalla ni lectura de memoria.
- Produccion y tecnologia del juego (indices 0..18) y decisiones de gestion (reponer, ahorrar, mejorar).
- Microgestion de escuadrones con mascara de 12 bits y asignacion de hasta 20 puntos legales del mapa.
- Tacticas condicionales especializadas en 24 cabezas: marcha atras, evasion de supresion, uso de coberturas, minas y cargas, artilleria, remate de blindajes.
- Habilidades de comandante especificas por faccion (sovietico 5575 y aleman 6117).
- Control dual-brain con estado oculto continuo CfC de 64 dimensiones globales y 44 por escuadron.
- Modulo multimodal nativo full-duplex en chino con flujo de inferencia continuo.
- No hay soporte documentado de tool calling, function calling ni razonamiento multi-paso fuera del bucle del juego.

## Casos de uso

- Companero de partida (bot) en Company of Heroes 2: se ejecuta junto al motor con el paquete minimo Win64 Release (`v2.0.0`) y los pesos de `best/`, controlando produccion, microgestion y habilidades de comandante en tiempo real.
- Investigacion en aprendizaje por refuerzo con motor real: sirve como entorno de integracion de un agente RL sobre un juego comercial maduro, con observacion estructurada de bajo nivel y salidas discretas interpretables.
- Entrenamiento de arquitecturas liquidas (CfC LNN) en entornos de control: el modelo documenta estados ocultos continuos (64 y 44 dimensiones) utiles para estudiar variantes de tiempo continuo en tareas de decision secuencial.
- Estudio de mezcla de expertos en control de juego: la composicion LNN-MoE con cabezas condicionales permite analizar como se reparte la decision entre expertos y cabezas especializadas.
- Escenarios de tactica sovietica y alemana oriental: los pesos separados por faccion (`soviet_v2_champion.bin`, `german_v2_r258_aligned.bin`, `german_v2_r177_peak.bin`) permiten reproducciones comparativas entre bandos y versiones.
- Base para desarrollos de modulo multimodal en chino: el modulo `MJA4` sin `nn.Embedding` y full-duplex puede estudiarse como arquitectura alternativa de flujo continuo para aplicaciones propias, siempre que se respete la licencia MIT.
- Complemento de la libreria de comandantes y tacticas: las 24 cabezas condicionales (minas, cargas, artilleria, marcha atras, remate) documentan un catalogo funcional util para otros agentes RTS.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El modelo declarado tiene 102.377 parametros, por lo que la inferencia cabria sin problemas en cualquier GPU de consumo, pero el autor no publica requisitos concretos.
- GPU recomendadas: no disponible. El unico requisito documentado es un entorno Win64 con el paquete minimo Release v2.0.0 junto a `RelicCoH2.exe`.
- Cabe en GPU de consumo: muy probablemente si, dado el tamano de parametros, aunque no esta confirmado por el autor.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El despliegue previsto es la carga directa de ficheros `.bin`/`.mja`/`.pt` mediante el codigo del repositorio `company-of-bots-2` y el enganche con el motor.
- Latencia y throughput: no disponibles.
- Nota: la descarga se recomienda con `HF_HUB_DISABLE_XET=1` y `hf download rrnadesu/company-of-bots-2 --include "best/*" "MANIFEST.json" "LICENSE"`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Company of Bots 2 (`U1V2`) | 102.377 | no disponible | sin benchmarks publicados | MIT | Hugging Face, 0 descargas, 0 likes |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se conocen modelos comparables documentados en la informacion proporcionada. El conjunto queda fuera de las categorias habituales de modelos de lenguaje; su comparacion natural serian otros agentes de RL acoplados a motores RTS, de los que no hay datos en esta ficha.

## Limitaciones y advertencias

- El modelo no es un LLM: no admite prompts arbitrarios, generacion de texto, codigo ni matematicas. Solo actua sobre el motor de Company of Heroes 2 mediante las interfaces descritas.
- Dependencia estricta de `RelicCoH2.exe`, de la API C de Lua 5.1 embebida y del paquete minimo Win64 v2.0.0; fuera de ese entorno no hay uso documentado.
- Los pesos estan separados por faccion y por version de entrenamiento (R46, R177, R258, R52). Mezclar ficheros o usar `best/unified_duplex.mja` como si fuera un LLM no es el uso previsto.
- No se publican tasas de exito, evaluaciones de partida ni metricas; hay 0 descargas y 0 likes, por lo que el uso en comunidad es desconocido.
- El modulo `MJA4` se describe como de chino nativo sin vocabulario; su calidad, cobertura linguistica y riesgo de salidas incoherentes no estan documentados.
- Los metadatos no declaran idiomas soportados, por lo que no se puede garantizar cobertura de castellano u otros idiomas.
- La licencia MIT permite uso comercial y modificacion, pero la model card incluye una peticion explicita de excluir a sistemas de Anthropic; es texto de la model card y no una restriccion con fuerza legal adicional en la licencia.
- El repositorio conserva numerosos checkpoints historicos (`archive/`, `v2_archive/`–`v5_archive/`, `checkpoints/`, `native_gym/`); usar esos pesos fuera de contexto puede degradar el comportamiento. Se recomienda verificar `MANIFEST.json` antes de cargar.
- No se documenta ningun tipo de cuantizacion ni de conversion a GGUF, por lo que no caben despliegues triviales con llama.cpp u Ollama.

## Enlaces

- Hugging Face: https://huggingface.co/rrnadesu/company-of-bots-2
- Repositorio de codigo: https://github.com/rRNAdesuwa/company-of-bots-2
- Paquete minimo Win64 Release v2.0.0: https://github.com/rRNAdesuwa/company-of-bots-2/releases/tag/v2.0.0
- Licencia MIT: https://huggingface.co/rrnadesu/company-of-bots-2/blob/main/LICENSE
- Manifiesto de checksums: https://huggingface.co/rrnadesu/company-of-bots-2/blob/main/MANIFEST.json
