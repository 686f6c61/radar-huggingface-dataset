# NeuralEngineByte/neb-chain-models

## Resumen

NEB chain models es un snapshot de dos clasificadores convolucionales de senales astronomicas, `tess.bin` y `kepler-v2.bin`, publicados por NeuralEngineByte como artefactos de la cadena de proof-of-work NEB. No es un modelo de lenguaje ni un transformer generativo: son dos redes convolucionales 1D de 26.000 pesos cada una, cuantizadas a enteros de 4 bits, que responden a una tarea binaria concreta. El modelo TESS distingue eclipses de ruido en curvas de luz del satelite TESS; el modelo Kepler distingue candidatos planetarios de falsos positivos en senales de transito de Kepler DR24.

La particularidad del proyecto es el mecanismo de entrenamiento: los mineros de la cadena NEB entrenan los modelos como subproducto de la mineria, donde cada intento de minado equivale a un paso de entrenamiento sobre 16 muestras, y la cadena conserva el resultado. Los ficheros publicados corresponden al bloque 15.899. La inferencia es puramente entera (int32 con desplazamiento y recorte a -8..7), sin coma flotante, de modo que cualquier implementacion correcta produce exactamente los mismos bits en cualquier hardware.

El interes practico es limitado pero muy especifico: son modelos de 13.000 bytes por fichero, ejecutables en el navegador mediante JavaScript, con una tasa de acierto del 95,5% en un conjunto de test TESS retenido de 1.860 senales. Es relevante como ejemplo de modelos deterministas, auditables por hash y desplegables en entornos sin GPU, mas que como herramienta de descubrimiento planetario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN 1D de dos ramas (vista global + vista local), especificacion KEP1 (`spec/nebhash-v2.md`, seccion 3.1) |
| Parametros totales | 26.000 pesos por modelo (enteros de -8 a 7, sin sesgo) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; entrada fija de 784 valores (583 global + 201 local) |
| Tipos de cuantizacion | enteros de 4 bits empaquetados, dos pesos por byte; acumulacion en int32 |
| Idiomas soportados | no disponible (no es un modelo de lenguaje) |
| Licencia | Apache-2.0 |
| Formato de pesos | binario propio (`.bin`), 13.000 bytes por modelo, nibble bajo primero, orden de capa y row-major; hash BLAKE3 |

## Arquitectura y entrenamiento

La red tiene seis capas. La rama global procesa 583 valores con conv1d de 8 filtros y kernel 5, max pool 4 (salida 8x145), seguida de conv1d de 16 filtros y kernel 5, max pool 4 (salida 16x36). La rama local procesa 201 valores con la misma estructura (8x50 y luego 16x12). Ambas ramas se concatenan en 768 valores, pasan por una capa lineal a 32 y otra a 2. La clase predicha es el primer maximo de las dos sumas de salida en crudo. Cada capa suma en int32, aplica un desplazamiento a la derecha con redondeo y recorta a -8..7; no hay coma flotante en ningun punto.

La entrada son 784 valores entre 0 y 7, cada uno la profundidad del dip por debajo de la mediana, calculada sobre la curva de luz plegada. El entrenamiento lo realizan los mineros de la cadena NEB: cada intento de minado es un paso de entrenamiento sobre 16 muestras. Los datos de entrenamiento son senales TESS de las curvas de luz QLP (etiquetas de Astronet-Triage-v2, Tey et al. 2023) y la tabla de TCE Q1-Q17 DR24 del NASA Exoplanet Archive para Kepler. No se documenta numero total de tokens ni pasos, ni uso de RLHF o DPO, que no aplican a este tipo de modelo.

## Capacidades

- Clasificacion binaria de senales TESS: 1 eclipse, 0 ruido.
- Clasificacion binaria de senales Kepler DR24: 1 candidato planetario, 0 falso positivo.
- Inferencia determinista bit a bit entre implementaciones (JavaScript y C de referencia coinciden en las 1.860 senales de test).
- Ejecucion en navegador mediante `neb-model.js`, sin dependencias de GPU ni frameworks de deep learning.
- Verificacion de integridad de pesos mediante hash BLAKE3 (`"neb-model-weights" || packed weights`).
- Recuperacion del snapshot desde cualquier nodo NEB con la llamada RPC `getmodel [slot]`.
- No soporta tool calling, agentes, razonamiento multi-paso, vision, audio ni generacion de texto.

## Casos de uso

- Triaje preliminar de candidatos TESS: filtrar curvas de luz plegadas antes de una revision humana, usando la salida como pista y no como confirmacion. Adecuado por su coste computacional minimo y su ejecucion en navegador.
- Demos educativas de astronomia ciudadana: la Space `neb-tess-classifier` permite a cualquier usuario ejecutar el modelo sobre senales de test y sobre 244 curvas de luz de planetas conocidos en estrellas debiles.
- Validacion de implementaciones: el determinismo entero permite usar el modelo como caso de prueba para verificar portes a nuevos lenguajes o plataformas comparando bits contra la referencia en C.
- Procesamiento en entornos sin GPU: 13.000 bytes por modelo y aritmetica entera permiten desplegarlo en microcontroladores, navegadores o funciones serverless con latencia despreciable.
- Filtrado en pipelines de busqueda de transitos en estrellas brillantes (T < 13,6), donde el modelo fue entrenado y muestra mejor comportamiento.
- Auditoria de modelos en cadena: al estar los pesos en la cadena y verificarse por hash, sirve para estudiar procedencia y reproducibilidad de modelos entrenados de forma distribuida.

## Benchmarks y rendimiento

Resultados del modelo TESS en 1.860 senales retenidas (250 eclipses, 1.610 ruido), bloque 15.899:

| Medida | Valor |
|---|---|
| Eclipses encontrados | 217 de 250 (86,8%) |
| Respuestas "eclipse" que son eclipses (precision) | 217 de 267 (81,3%) |
| Respuestas correctas | 1.777 de 1.860 (95,5%) |
| Baseline trivial (siempre "ruido") | 1.610 de 1.860 (86,6%) |

Pruebas en estrellas debiles con curvas TGLC (Han & Brandt 2023), bloque 15.899:

| Subconjunto | Senales | Llamadas "eclipse" |
|---|---|---|
| SNR in-transit >= 10 | 80 | 70 |
| SNR in-transit 5-10 | 54 | 17 |
| SNR in-transit < 5 | 110 | 3 |
| Curvas invertidas (control) | 261 | 9 |

Busqueda ciega en 1.977 estrellas del sector 40 (mediana T = 15,2), bloque 11.457: 319 dips de curvas invertidas clasificados como eclipse frente a 56 en las reales. El modelo Kepler no tiene puntuacion en conjunto retenido en la informacion disponible.

## Requisitos de hardware

- VRAM: no aplica; el modelo no usa GPU. Pesos de 13.000 bytes por fichero.
- CPU: cualquier procesador moderno; la inferencia es aritmetica entera sobre 26.000 pesos.
- GPU: no necesaria ni soportada de forma nativa.
- Consumer GPU: irrelevante; cabe en cualquier dispositivo con unos kilobytes de memoria.
- Despliegue: JavaScript (`neb-model.js`) en navegador, referencia en C (`neb2_model_predict` en `pow/ref/nebhash2.c`), nodos NEB via RPC `getmodel [slot]`.
- Latencia y throughput: no disponibles de forma numerica; por el tamano del modelo se espera latencia despreciable en CPU, pero no se publican medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Tarea | Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NEB TESS (este) | 26.000 (4 bits) | Eclipse vs ruido | 784 valores | Apache-2.0 | Hugging Face + cadena NEB |
| NEB Kepler (este) | 26.000 (4 bits) | Candidato vs falso positivo | 784 valores | Apache-2.0 | Hugging Face + cadena NEB |
| Astronet-Triage-v2 | no disponible en la informacion | Triaje de senales TESS | curva de luz | CC BY 4.0 (datos) | Zenodo |
| Modelos de triaje basados en deep learning para TESS/Kepler | no disponible | Clasificacion de transitos | curva de luz | variable | literatura |

No se dispone de datos de benchmarks comparativos directos con Astronet-Triage-v2 ni con otros clasificadores en la informacion proporcionada; las etiquetas de entrenamiento del modelo TESS provienen precisamente de Astronet-Triage-v2.

## Limitaciones y advertencias

- Los pesos cambian en cada bloque; las metricas publicadas solo valen para el bloque 15.899 (y las de busqueda ciega para el 11.457).
- Las etiquetas TESS provienen de revision humana (Astronet-Triage-v2); las senales marcadas como binaria de contacto, transito unico o dudosas no estan en los datos.
- El test se proceso igual que el entrenamiento; la puntuacion no dice nada sobre curvas de luz preparadas de otra forma.
- El modelo TESS se entreno con estrellas mas brillantes que T = 13,6; en estrellas debiles solo acierta cuando el transito destaca claramente del ruido, y en busqueda ciega de estrellas debiles no discrimina (319 falsos positivos frente a 56 aciertos en el sector 40).
- Una respuesta es una pista para un humano; no confirma un planeta.
- El modelo Kepler no tiene puntuacion en conjunto retenido publicada.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes, y no tiene capacidades multilingues.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de garantias y el caracter de snapshot cambiante de los pesos desaconsejan su uso en produccion sin validacion propia.
- Riesgo de sesgo derivado de la distribucion de entrenamiento (estrellas brillantes, senales QLP) y de las etiquetas humanas de origen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/NeuralEngineByte/neb-chain-models
- Space de demostracion: https://huggingface.co/spaces/NeuralEngineByte/neb-tess-classifier
- Dataset de test TESS: https://huggingface.co/datasets/NeuralEngineByte/neb-tess-test
- Repositorio de la cadena, especificacion y codigo de referencia: https://github.com/SilasEigen/neb
- Datos Astronet-Triage-v2 (Tey et al. 2023, AJ 165, 95): https://zenodo.org/records/7411579
