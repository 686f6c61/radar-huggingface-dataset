# plumsirawit/LVR-Prover-v0-EI

## Resumen

LVR-Prover v0-EI es una familia de seis modelos de politica de tacticas para demostracion automatica de teoremas en Lean 4, desarrollados por el autor plumsirawit dentro del proyecto *learned-variable-recurrence* (LVR). Cada modelo recibe un estado de objetivo (*goal state*) de Lean 4 y genera el siguiente tactic caracter a caracter; un buscador *best-first* los emplea como politica y Lean verifica cada demostracion. Son ajustes finos (*expert iteration*) de los checkpoints v0 del mismo autor.

La familia cubre dos arquitecturas: dos variantes recurrentes en profundidad (R-LN-42M, 42.188.160 parametros, con un preludio, dos bloques nucleares compartidos repetidos dinamicamente y una coda, evaluados en r = 3) y cuatro variantes densas transformer (D8-42M con 42.291.328 parametros y D8-84M con 83.981.184 parametros), todas con tokenizacion a nivel de caracter. La relevancia actual es metologica: demuestra que una ronda corta de expert iteration (512 actualizaciones, 0,19 GPU-horas en total en una NVIDIA L40S) mejora consistentemente la tasa de resolucion en miniF2F, con ganancias de +4,0 puntos en Valid y +3,3 puntos en Test para el conjunto de los seis modelos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos familias: recurrente en profundidad (R-LN: 1 preludio + 2 bloques nucleares compartidos x r + 1 coda, LayerNorm propagado, ancho 896, evaluado en r = 3) y transformer denso (D8: 8 bloques, ancho 640 o 896) |
| Parametros totales | 42.188.160 (R-LN-42M), 42.291.328 (D8-42M), 83.981.184 (D8-84M) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32/bf16 segun el entrenamiento; no se documentan formatos cuantizados) |
| Idiomas soportados | No disponible (el modelo opera sobre sintaxis de Lean 4, no sobre lenguaje natural) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es una politica de generacion de tacticas a nivel de caracter: la entrada es un goal state de Lean 4 codificado como texto y la salida es la secuencia de caracteres del siguiente tactic, terminada en EOS. La variante R-LN aplica recurrencia en profundidad compartiendo dos bloques nucleares que se iteran un numero variable de veces (r = 3 en evaluacion), mientras que la variante D8 es un transformer denso convencional de 8 bloques. Todas las variantes parten del checkpoint final de LVR-Prover-v0 correspondiente, reanudando los momentos de AdamW.

El postentrenamiento consiste en una ronda corta de expert iteration: 512 actualizaciones con learning rate pico de 1e-5 (64 de calentamiento, 384 planas, 64 de decaimiento), recorte de norma de gradiente 1.0, autocast en bf16 con pesos maestros en fp32. Cada lote de 64 filas mezcla 16 pares (goal state, tactic) procedentes de demostraciones halladas por busqueda con los modelos base sobre enunciados de entrenamiento de LVR-FormalMath v0.3.2 y verificadas en frio por Lean, con 48 filas de replay de los datos de entrenamiento base filtradas a pasos atomicos ejecutables. La perdida es entropia cruzada ponderada por caracter sobre los caracteres del tactic y EOS. La receta se selecciono exclusivamente sobre paneles reservados de enunciados de entrenamiento de v0.3.2, sin usar enunciados, demostraciones ni resultados de benchmarks. El coste total fue de aproximadamente 2 minutos por modelo en una NVIDIA L40S (0,19 GPU-horas para los seis).

## Capacidades

- Generacion de tacticas Lean 4 a nivel de caracter a partir de un goal state.
- Integracion como politica en busqueda best-first con verificacion formal en Lean 4 (Lean 4.37.0-rc2 y Mathlib `0c200c9b` en los experimentos publicados).
- Demostracion de teoremas en matematica formal de nivel de competicion y de libreria (miniF2F, PutnamBench).
- Variante recurrente en profundidad con numero de iteraciones configurable (r).
- Reanudacion exacta del entrenamiento base (momentos de AdamW conservados en el checkpoint).
- No dispone de soporte documentado de tool calling, agentes, vision, audio, modo de razonamiento explicito ni capacidades multilingues en lenguaje natural.

## Casos de uso

- Busqueda de demostraciones en Lean 4: usar el modelo como politica dentro de un buscador best-first (presupuesto de 8 expansiones en los experimentos publicados) para proponer tacticas sucesivas y dejar que Lean verifique cada paso. Es su uso previsto y el unico evaluado.
- Aumento de datos para entrenamiento de demostradores: ejecutar busqueda sobre enunciados de un corpus propio, conservar las demostraciones verificadas en frio y reutilizarlas como pares (goal, tactic) para nuevas rondas de expert iteration, replicando la receta descrita.
- Asistencia interactiva en entornos de edicion de Lean: integrar el modelo como autocompletado de tacticas en un IDE o servidor de lenguaje, dado su bajo coste de inferencia (42-84 millones de parametros) y su generacion caracter a caracter.
- Filtrado y priorizacion de corpus de matematicas formales: emplear la tasa de exito de la busqueda guiada por el modelo como senal para seleccionar enunciados demostrables o descartar los improductivos.
- Investigacion sobre recurrencia en profundidad: comparar R-LN (bloques compartidos iterados) con D8 (denso) bajo el mismo presupuesto de parametros (42 millones) para estudiar el efecto de la recurrencia en tareas de razonamiento simbolico.
- Reproduccion de experimentos a bajo coste: la ronda completa de postentrenamiento de un modelo cuesta unos 2 minutos en una GPU de clase L40S, lo que permite repetir el ciclo con distintos hiperparametros o semillas en una sola jornada.
- Evaluacion de teoremas de PutnamBench y miniF2F como banco de pruebas interno: el modelo sirve para medir el efecto de cambios en la receta de busqueda o de postentrenamiento con verificacion formal objetiva.

## Benchmarks y rendimiento

Resultados publicados por el autor con busqueda best-first a presupuesto de 8 expansiones y semilla de busqueda 41, sobre Lean 4.37.0-rc2 y Mathlib `0c200c9b`, con verificacion en frio de todas las demostraciones. Los intervalos son intervalos de confianza bootstrap pareados al 95 % sobre problemas. miniF2F tiene 244 problemas Valid y 244 Test.

| Modelo | Valid: base -> EI | Test: base -> EI |
|---|---:|---:|
| R-LN-42M-seed1 | 47 -> 60 | 49 -> 61 |
| R-LN-42M-seed2 | 42 -> 55 | 52 -> 57 |
| D8-42M-seed1 | 48 -> 60 | 43 -> 52 |
| D8-42M-seed2 | 47 -> 52 | 48 -> 53 |
| D8-84M-seed1 | 45 -> 50 | 35 -> 45 |
| D8-84M-seed2 | 37 -> 47 | 42 -> 49 |
| **Los seis** | **18,2 % -> 22,1 %** (+4,0 puntos, [+2,4, +5,7]) | **18,4 % -> 21,7 %** (+3,3 puntos, [+1,8, +4,9]) |

- Todos los modelos mejoran en ambas particiones.
- R-LN-42M obtiene la mayor ganancia (+5,3 puntos en Valid y +3,5 en Test, medias de dos semillas) y la mayor tasa de resolucion postentrenada.
- El tiempo de pared de la busqueda cae aproximadamente un 30 % y los modelos postentrenados proponen mas tacticas distintas.
- PutnamBench (672 problemas, 667 elaborados en Lean 4.37): los modelos base resuelven 0 y los postentrenados 3 de 4.032 intentos, cubriendo 1 teorema distinto. El autor indica que estas politicas aun no son utiles en problemas de nivel de competicion.
- Advertencia de comparabilidad: la model card de v0 uso Lean 4.24 y dos semillas de busqueda, por lo que las cifras de ambas fichas no son directamente comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con 42-84 millones de parametros, en fp32 los pesos ocupan aproximadamente 0,17-0,34 GB, y en bf16 alrededor de 0,08-0,17 GB, mas el estado de busqueda y la memoria del entorno Lean.
- GPU recomendadas: cualquier GPU moderna con soporte de bf16 o fp16; el autor uso una NVIDIA L40S para el postentrenamiento (unos 2 minutos por modelo).
- Cabe en GPU de consumo: si, en tarjetas como RTX 3090, RTX 4090 o inferiores con suficiente VRAM para el modelo y el proceso de Lean; no se publican mediciones concretas.
- Opciones de despliegue: pesos en safetensors para PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, y el formato de generacion caracter a caracter con busqueda best-first requiere el codigo del proyecto LVR.
- Latencia y throughput: no se publican valores absolutos; el autor indica una reduccion de aproximadamente el 30 % en tiempo de pared de la busqueda tras el postentrenamiento.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | miniF2F (publicado) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LVR-Prover v0-EI (R-LN-42M-seed1) | 42,2 M | no disponible | 60/244 Valid, 61/244 Test | Apache-2.0 | Hugging Face, 0 descargas |
| LVR-Prover v0 (base) | 42,2 M | no disponible | 47/244 Valid, 49/244 Test (condiciones distintas) | Apache-2.0 | Hugging Face |
| Otros demostradores especificos de Lean 4 | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de modelos comparables de terceros (por ejemplo, demostradores de Lean 4 de gran escala) bajo las mismas condiciones de busqueda y version de Lean, por lo que la comparativa se limita a la familia v0 y v0-EI del propio autor.

## Limitaciones y advertencias

- Posible exposicion en el benchmark: los modelos base se entrenaron con datos de demostraciones publicados de Mathlib, y las demostraciones de miniF2F Test podrian estar incluidos. El autor recomienda tratar las cifras de miniF2F como descriptivas.
- Efecto no descompuesto: las ejecuciones de benchmark no incluyen un control solo de replay; en paneles reservados de entrenamiento el replay aislado no dio ganancia, mientras que esta receta gano unos 5 puntos.
- Rendimiento muy bajo en problemas de competicion: 3 de 4.032 intentos en PutnamBench, cubriendo 1 teorema distinto. No apto para problemas de nivel de olimpiada.
- Tasa de resolucion absoluta baja: en torno al 22 % en miniF2F con 8 expansiones de busqueda.
- Generacion a nivel de caracter: la salida puede ser sintacticamente invalida y depende de la verificacion de Lean; no hay garantia de tacticas bien formadas.
- Sin datos de sesgos, toxicidad ni comportamiento fuera del dominio de Lean 4; el modelo no esta pensado para lenguaje natural.
- Sin documentacion sobre cuantizacion, longitud de contexto ni despliegue en servidores de inferencia estandar.
- Licencia Apache-2.0: permite uso comercial con las obligaciones habituales de atribucion y aviso de cambios; el autor no indica restricciones adicionales.
- Repositorio recien publicado (31 de diciembre de 2026) con 0 descargas y 0 likes: no existe validacion independiente de los resultados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/plumsirawit/LVR-Prover-v0-EI
- Modelo base LVR-Prover-v0: https://huggingface.co/plumsirawit/LVR-Prover-v0
- Proyecto learned-variable-recurrence: https://github.com/plumsirawit/learned-variable-recurrence
- Dataset LVR-FormalMath-v0.4: https://huggingface.co/datasets/plumsirawit/LVR-FormalMath-v0.4
