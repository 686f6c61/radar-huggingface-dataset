# tjamescouch/hair-trigger-lily-85m

## Resumen

Hair Trigger Lily 85M es un transformer a nivel de byte-BPE de 85,2 millones de parametros, con 11 capas, anchura 768, 12 cabezas de atencion y una ventana de contexto de 512 tokens. Lo publica el autor tjamescouch dentro del proyecto Kindera y esta especializado en jugar a Hair Trigger, un juego de estrategia por turnos: recibe una descripcion textual del tablero y responde con una frase de razonamiento seguida de una orden con formato `[ACTION: nombre]`.

El modelo parte de un checkpoint base de proposito general (Gen-3 85M Lily, descrito como "zigzag little 85M") y se ha ajustado mediante supervised fine-tuning sobre 20.466 ejemplos generados a partir de partidas simuladas con el reglamento del juego. La etiqueta de cada tablero es la orden que emitiria un jugador de referencia escrito a mano, acompanada de una justificacion breve que cita numeros del propio tablero.

Su relevancia es acotada pero concreta: demuestra un pipeline completo de entrenamiento propio (red, perdida y optimizador definidos en un programa SEL compilado con `sel2metal` sobre Apple M3 Ultra) aplicado a un dominio cerrado, con evaluacion de imitacion publicada y honesta (100 % de ordenes validas y 88,9 % de coincidencia con el jugador de referencia en 144 estados no vistos). No es un modelo de chat ni de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo, tokenizador byte-level BPE |
| Parametros totales | 85,2 M (11 capas, 768 de anchura, 12 cabezas) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en float32; el repo ocupa 0,3 GB) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | `.npz` (`hair_trigger_lily_85m.npz`, tensores `p::name`, float32), mas `bpe.json` y `config.json` |

## Arquitectura y entrenamiento

El nucleo es un transformer denso de 11 capas, dimension de modelo 768 y 12 cabezas, con tokenizacion byte-level BPE y 512 tokens de contexto. El modelo pertenece a la familia Kindera (`kindera_sel_transformer`) y su ejecucion se apoya en la pila propia del proyecto: una red definida como programa SEL (`emergent_game_bpe.sel`) compilada y ejecutada por `sel2metal` con precision `metal-f32` sobre una Apple M3 Ultra.

El ajuste es un SFT con 1.500 pasos de Adam, batch 16 y learning rate 3e-5, sobre 20.466 ejemplos. Los datos son tableros de partidas simuladas con el reglamento del juego, mezclando jugadores escritos a mano, aleatorios y de tipo "siempre disparar", de forma que el modelo ve tambien posiciones malas. La etiqueta es la orden del jugador de referencia (`selectStateAwareHairTriggerAction`) con una razon corta que cita cifras del tablero. La perdida se calcula unicamente sobre los tokens de la razon y de la orden. La version de reglas entrenada incluye energia, reactores, turbinas eolicas, silos, salvas y colocacion libre validada por terreno (PR #35, rama `feat/free-placement`); no se han aplicado RLHF, DPO ni refuerzo sobre resultados de partida.

## Capacidades

- Generacion de texto restringida al dominio del juego: descripcion de tablero a razon + orden.
- Salida estructurada: emite `[ACTION: nombre]` con nombres de orden fijados por el reglamento; en la evaluacion publicada el 100 % de las 144 ordenes generadas parsea correctamente.
- Seleccion de accion basada en estado numerico (energia, mineral, agua, municion, silos, salvas, naves, tropas, turno y condiciones como `hot_war`).
- Sensibilidad a los valores del tablero: al intercambiar las cifras del tablero la orden cambia en el 76,4 % de los casos.
- Cierre con una frase de verbalizacion (`Build a nuclear power plant on our coast!`).
- Ejecucion en navegador via WebGPU (etiqueta `webgpu`) y carga de ficheros `.npz` desde el cliente.
- No es un modelo de chat: la capacidad conversacional general no se evaluo tras el ajuste.
- Vision: presente en la interfaz del juego (imagen 96x96, ojo en primera persona, proyectada a un vector de 384 numeros), pero no entrenada ni cableada en el motor de navegador; no afecta al comportamiento.
- Tool calling, uso de agentes y razonamiento multi-paso: no disponibles.

## Casos de uso

- Jugador automatico en el juego web: el modelo se carga en el motor de navegador (WebGPU) o desde un `.npz` local y actua como comandante que lee el prompt de tablero y responde con la orden en cada turno, sin infraestructura de servidor.
- Generacion de datos etiquetados de estrategia: en el pipeline de `src/training/`, el modelo sirve para preanotar tableros antes de revisar las discrepancias frente al jugador de referencia.
- Referencia de imitacion en investigacion de SFT: es un caso reproducible de ajuste supervisado sobre etiquetas de una politica heuristica con evaluacion de acuerdo, util para comparar imitacion frente a refuerzo.
- Control de calidad del reglamento: al estar acoplado a una version concreta de reglas, sirve para detectar cambios en el formato del prompt o en la lista de ordenes tras modificar el juego (si tras un cambio las respuestas dejan de parsear, hay que regenerar datos y reentrenar).
- Pruebas de despliegue en hardware modesto: con 85,2 M de parametros y 0,3 GB de repo, es viable como modelo de prueba para validar motores de inferencia o integraciones WebGPU con un dominio acotado.
- Simulacion masiva de partidas: ejecutado en bucle contra si mismo o contra el jugador de referencia, permite generar trayectorias y posiciones para analisis de balanceo, aunque no se ha medido su tasa de victoria.
- Estudio de robustez a perturbaciones: el experimento de barajado de cifras (76,4 % de cambio de orden) sirve como plantilla de evaluacion de sensibilidad al estado en agentes basados en texto.

## Benchmarks y rendimiento

Evaluacion publicada sobre 144 estados de tablero de semillas no vistas, con el modelo escribiendo razon + orden en el motor del juego con los 512 tokens completos de contexto:

| Metrica | Resultado |
|---|---|
| Orden valida (parsea a una orden del juego) | 100 % |
| Misma orden que el jugador de referencia escrito a mano | 88,9 % (128/144) |
| Cambio de orden al barajar los numeros del tablero | 76,4 % |

Las discrepancias se concentran en pares casi equivalentes (`cut_water` frente a `fire`, `fire` frente a `salvo`) y en 3 tableros donde emitio `pump_water` en lugar de `build_silo`. No hay resultados de MMLU, HumanEval, GSM8K ni tasa de victoria frente a oponentes.

## Requisitos de hardware

- Inferencia en float32: 85,2 M de parametros equivalen a unos 341 MB de pesos, mas el estado del codificador BPE; encaja en cualquier GPU de consumo con 1-2 GB de VRAM libre.
- Entrenamiento (referencia del autor): Apple M3 Ultra con `sel2metal` en `metal-f32`, 1.500 pasos y batch 16.
- GPU recomendadas para inferencia: cualquiera con soporte WebGPU o con Metal/CUDA; no se publican requisitos especificos ni pruebas en A100/H100/RTX 4090.
- Contexto de 512 tokens: la memoria de activaciones es minima, lo que permite lotes grandes de generacion.
- Opciones de despliegue: motor del juego en navegador (WebGPU), servidor Python del proyecto (unica ruta que inyecta el vector de vision) y ejecucion directa del `.npz` con la libreria `kindera`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hair Trigger Lily 85M | 85,2 M | 512 | Ordenes de Hair Trigger | CC BY-SA 4.0 | Hugging Face + juego web |
| `tjamescouch/kindera-lily-84m` (Gen-1/Gen-2) | ~84 M | no disponible | Chat general en ingles | no disponible en la informacion | Hugging Face |
| Gen-2 1.6B (mencionado en la model card) | ~1.600 M | no disponible | General + vision sin entrenar | no disponible en la informacion | Hugging Face |

El unico comparable claro dentro del mismo proyecto es `kindera-lily-84m`, que conserva capacidad de conversacion pero no esta especializado en el juego. No hay datos de benchmarks ni de win rate que permitan comparar rendimiento con otros agentes de juego.

## Limitaciones y advertencias

- Imita al jugador de referencia, no lo supera: el 88,9 % de acuerdo es un techo de imitacion, no una tasa de victoria, y no se ha medido ningun win rate frente a oponentes.
- La evaluacion usaI la misma politica heuristica para las etiquetas de entrenamiento y de test, por lo que mide imitacion y no calidad estrategica.
- Acoplamiento a la version de reglas (PR #35, `feat/free-placement`): el formato de prompt y la lista de ordenes son fijos; cualquier cambio del reglamento obliga a regenerar datos y reentrenar, y las reglas de las facciones Swarm/Heavy no estan incluidas.
- No es un modelo de chat: la habilidad conversacional general no se evaluo tras el ajuste y probablemente ha degradado; para chat hay que usar `kindera-lily-84m`.
- Vision no operativa: el adaptador de vision no esta entrenado ni incluido en el `.npz` (el juego crea adaptadores sin entrenar al cargar); ademas, hay un bug conocido del 27-12-2026 por el que el motor de navegador calcula el vector visual pero nunca lo suma a la entrada, por lo que en el juego alojado la imagen no influye.
- Solo ingles en el dominio del prompt; no hay soporte multilingue.
- Riesgo de alucinacion acotado al formato: emite ordenes del reglamento (100 % validas en el test), pero puede elegir la accion equivocada o justificar con cifras repetidas del tablero sin razonamiento causal real.
- Licencia CC BY-SA 4.0: cualquier uso comercial obliga a respetar la atribucion y la clausula share-alike sobre obras derivadas.
- Sesgos: heredados del checkpoint base y de la politica de referencia, y no auditados; el dataset incluye posiciones de jugadores aleatorios y de "siempre disparar", lo que puede reforzar sesgos de politicas pobres en estados extremos.
- Cero descargas y cero likes en el momento de la ficha, sin historial de uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjamescouch/hair-trigger-lily-85m
- Juego en el navegador: https://tjamescouch.github.io/hair-trigger/
- Modelo de chat del mismo autor: https://huggingface.co/tjamescouch/kindera-lily-84m
- Pipeline de entrenamiento: `src/training/` y `src/training/README.md` del repositorio del juego (Hair Trigger)
