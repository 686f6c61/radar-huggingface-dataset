# vamskrish/shamverse-research-portfolio-standard

## Resumen

ShamVerse research portfolio: evidence and architecture standard es un repositorio de Hugging Face publicado por Vamshi Krishna Adam (usuario vamskrish) el 21 de diciembre de 2026. No es un modelo de IA ni un endpoint de inferencia: es un indice de evidencia cruzada y un estandar de documentacion para una familia de prototipos de investigacion denominada ShamVerse. Cada modelo de la familia vive en su propio repositorio, y este espacio actua como catalogo y como especificacion de como deben redactarse las model cards.

El repositorio define un esquema obligatorio de tarjeta (familia y artefacto exactos, conteo de parametros medido, ejes de entrada, tokenizer, objetivos de entrenamiento, datasets con revision inmutable, metricas held-out con numerador y denominador, hashes de reproducibilidad, alcance de seguridad y estado de inferencia en vivo) junto con una escala de evidencia de cinco niveles (E0 a E4). Ademas incluye una matriz de evidencia que resume el estado de una docena de lineas de trabajo: modelos nativos de texto, OCR, voz, audio duplex, vision, musica y video, junto con adaptadores sobre bases externas de 0,6B, 2B y 4B parametros.

Su relevancia actual es metodologica: propone un marco explicito para distinguir lo que un modelo ha aprendido realmente de lo que aporta el harness externo (validacion de JSON, enrutado de herramientas, sandbox, permisos), y advierte de que ninguna pieza del snapshot alcanza el nivel E4 (fiabilidad de produccion, seguridad y derechos). El autor declara que no reclama revision por pares, seguridad en produccion ni redistribucion comercial sin restricciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (repositorio de indice de evidencia, no un modelo) |
| Parametros totales | No aplica al repositorio; los prototipos indexados van de 113.762 a 123.980.544 parametros |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | No disponible (el repositorio contiene documentacion y un diagrama SVG; los pesos residen en repositorios separados) |

## Arquitectura y entrenamiento

El repositorio no implementa una arquitectura de red neuronal propia: es un documento tecnico y un indice. Su contenido normativo incluye un esquema obligatorio de model card con ocho bloques y una escala de evidencia E0-E4, donde E0 corresponde a diseno o receta preparada, E1 a una prueba estructural ejecutada, E2 a un piloto acotado con linea base medida, E3 a evaluacion independiente en dominio natural y E4 a fiabilidad de produccion con seguridad y derechos verificados. El autor indica que ningun modelo del snapshot se situa en E4 y que las puntuaciones obtenidas con el mismo generador son como maximo E1-E2, no generalizacion en dominio abierto.

La matriz de evidencia recoge resultados de entrenamiento y evaluacion de los distintos prototipos. Axiom (texto nativo) tiene 5.822.976 parametros, se entreno en una T4 con 1.400 pasos de preentrenamiento y 1.200 de SFT; sus propuestas exactas de herramienta pasaron de 0/128 a 128/128 frente a una linea base constante de 26/128, aunque la perplejidad en WikiText empeoro de 115,26 a 8.311,56 tras el SFT y la prueba final fue de 9.753,34, lo que el autor califica de olvido severo. Lucent (OCR) tiene 392.417 parametros y 1.200 actualizaciones en T4; Timbre (ASR) 1.309.853; Counterpoint (escucha duplex) 113.762. Los adaptadores externos descritos son Relay (4B, texto), Folio (2B, vision/OCR) y Cadence (0.6B, voz). Axiom 124M, el original historico, tiene 123.980.544 parametros, 80.751 actualizaciones y 2.646B posiciones de token, con perdida de validacion minima de 3,4824 (PPL 32,54).

El documento insiste en una separacion conceptual clave: la interfaz del harness queda fuera de los pesos. Un modelo emite texto, puntuaciones de clase, tokens acusticos, de imagen o de video, o evidencia con marcas de tiempo; es el runtime del agente quien valida el JSON contra un esquema, enruta herramientas por permisos y presupuestos, controla sandbox, sistema de archivos, terminal, navegador y memoria, y registra la aprobacion del usuario. Las tarjetas de modelos neuronales no deben atribuir esas capacidades externas como habilidades entrenadas.

## Capacidades

- Publicacion de un estandar normativo de model cards con ocho bloques obligatorios y reglas de comparabilidad (mismas muestras, mismo decodificado y semilla, misma definicion de metrica y denominador).
- Clasificacion de la evidencia en cinco grados (E0 a E4) y distincion explicita entre resultados medidos y estado planificado.
- Indexacion de una matriz de evidencia con 13 entradas de la familia y resultados numericos de cada una.
- Suministro de un atlas esquematico en `ARCHITECTURE-ATLAS.svg` con la arquitectura de cada modelo indexado.
- Criterios de reporte de fallos de entrada de datos: el documento exige informar del fallo en lugar de registrar ceros de benchmark.
- Separacion explicita entre asignacion de CUDA y memoria del sistema, y entre frontera de ejecucion y memoria total del dispositivo.
- Politica de seguridad y derechos: alcance de seguridad, consentimiento y modos de fallo por entrada.
- No incluye generacion de texto, codigo, vision, audio ni tool calling: no es un modelo ejecutable.

## Casos de uso

- Auditar model cards ajenas: el esquema de ocho bloques sirve como lista de verificacion para revisar si una tarjeta publica declara conteo de parametros medido, revision inmutable del dataset y denominador de cada metrica.
- Disenar protocolos de evaluacion comparables: las reglas de comparacion (mismas muestras, mismo decodificado, misma semilla, misma definicion de metrica) permiten construir evaluaciones reproducibles entre modelos de distinta familia.
- Clasificar el nivel de madurez de un prototipo: asignar E0-E4 antes de decidir si un modelo puede pasar a pruebas con usuarios o a produccion, evitando confundir una puntuacion sintetica con generalizacion en dominio abierto.
- Documentar adaptadores sobre bases externas: el caso de Relay (4B) y Folio (2B) sirve de plantilla para reportar la ganancia sobre la base, el limite de tokens de entrenamiento (512 en Relay, 1.996 de prompt en Folio) y el consumo de CUDA (6,64 GiB en Folio).
- Formar equipos de investigacion en higiene de evidencia: el repositorio explicita practicas como hash de recarga, semillas, precision, asignacion pico y deduplicacion por fuente, aplicables a laboratorios pequenos con presupuesto de GPU limitado.
- Trazabilidad de artefactos para reproducibilidad: los ejemplos historicos (Axiom 124M con checkpoint local recuperado y hash verificado, AetherCanvas 112M-HD con hash verificado) muestran como documentar artefactos heredados cuyos resultados no pueden reejecutarse.
- Definicion de fronteras entre modelo y harness: util para arquitecturas agente donde el runtime valida JSON, enruta MCP y controla sandbox, evitando atribuir al modelo capacidades que residen en el codigo.

## Benchmarks y rendimiento

Los datos de la matriz de evidencia son resultados de pilotos acotados del mismo generador, no comparaciones en dominio abierto. Se reproducen tal como aparecen en el repositorio.

| Prototipo | Parametros | Metrica | Resultado |
|---|---|---|---|
| Axiom (texto nativo) | 5.822.976 | Propuestas exactas de herramienta | 128/128 (base 0/128; linea base constante 26/128) |
| Axiom (texto nativo) | 5.822.976 | Aritmetica | 7/128 |
| Axiom (texto nativo) | 5.822.976 | GSM8K | 4/128 |
| Axiom (texto nativo) | 5.822.976 | Perplejidad WikiText (validacion) | 115,26 tras LM; 8.311,56 tras SFT; 9.753,34 en test final |
| Lucent (OCR) | 392.417 | CER / WER / linea exacta (1.024 lineas) | 13,19% / 37,29% / 47,36% (oracle-centroid CER 42,56%; sin entrenar 98,30%) |
| Timbre (ASR) | 1.309.853 | WER / CER (192 enunciados) | 77,20% / 32,96% |
| Counterpoint (duplex) | 113.762 | F1 de solapamiento | 0,8484 frente a 0,6513 por energia |
| Counterpoint (duplex) | 113.762 | Falsos disparos | 35/320 frente a 290/320 |
| Counterpoint (duplex) | 113.762 | Latencia mediana de inicio simulado | 80 ms frente a 40 ms |
| Relay (adaptador 4B) | Base externa | JSON estricto respuesta+evidencia | Base 0/36; adaptado 30/36 (10/12 soportado, 9/12 ausente, 11/12 en conflicto) |
| Folio (adaptador 2B) | Base externa | Claves parseables / respuesta / paginas de evidencia / conjunto | 13/24 a 24/24; 7/24 a 24/24; 0/24 a 24/24; 0/24 a 24/24 |
| Axiom 124M (historico) | 123.980.544 | Perdida de validacion / PPL | 3,4824 / 32,54 (80.751 actualizaciones, 2.646B tokens) |
| Axiom 124M (historico) | 123.980.544 | PPO macro / chat | 42,09% sobre 16.987; SFT 2/8 y PPO 1/8 en chat; fallo en emergencia |
| AetherCanvas 112M-HD | 111.528.371 | Perdida de batch final | 0,333837 (continuacion de 2.000 pasos; no es calidad held-out; comprobacion semantica de un paso fallida) |

Otros prototipos (Synchro, Continuum, AetherCanvas, Resonance, Kinesis) figuran como experimentos preparados o bloqueados, sin nueva evidencia medida. Los datos sinteticos previos citados (por ejemplo, perturbacion de audio final que no altera codigos previos, o 16 predicciones sinteticas de giro/escena en Continuum) se describen expresamente como pruebas estructurales, no como comprension natural.

## Requisitos de hardware

- No hay requisitos de inferencia para este repositorio: no contiene pesos ni endpoint.
- Para los prototipos indexados, el hardware mencionado es una GPU T4 en los entrenamientos de Axiom y Lucent.
- Folio reporta 6,64 GiB de memoria CUDA asignada con un prompt maximo de 1.996 tokens y un tiempo de script de 413,1 s sobre una base externa de 2B.
- Relay se entreno con un limite de 512 tokens y base externa de 4B; no se indica memoria asignada.
- No se proporcionan cifras de VRAM por cuantizacion, latencia ni throughput para ninguno de los prototipos.
- Opciones de despliegue (vLLM, llama.cpp, Ollama, TGI): no disponibles; el repositorio indica explicitamente que no es un endpoint y que el estado de inferencia en vivo debe declararse por modelo.
- No consta que ninguno de los prototipos haya sido empaquetado en formato GGUF ni en otro formato de pesos distribuible.

## Comparativa con modelos similares

No se conocen modelos comparables en la informacion disponible: el repositorio es un indice de evidencia y estandar documental, no un modelo de IA, y el autor no establece comparaciones con modelos externos. Dentro de la propia familia, la comparacion relevante es entre grados de evidencia:

| Entrada | Tipo | Evidencia | Resultado destacado |
|---|---|---|---|
| Axiom (texto) | Modelo nativo | Piloto acotado medido | 5.822.976 parametros; olvido severo tras SFT |
| Lucent (OCR) | Modelo nativo | Piloto acotado medido | 392.417 parametros; CER 13,19% |
| Timbre (ASR) | Modelo nativo | Piloto offline medido | 1.309.853 parametros; WER 77,20% |
| Counterpoint (duplex) | Modelo nativo | Piloto de mezcla controlada | 113.762 parametros; F1 0,8484 |
| Relay (4B) | Adaptador externo | Vista previa | 0/36 a 30/36 en JSON estricto |
| Folio (2B) | Adaptador externo | Fixture medido | 0/24 a 24/24 en conjunto respuesta+evidencia |
| Synchro, Continuum, Resonance, Kinesis, AetherCanvas | Modelos nativos | Preparado o bloqueado | Sin nueva evidencia medida |

## Limitaciones y advertencias

- No es un modelo: no puede invocarse para generar texto, codigo ni inferencia de ningun tipo. Los pesos de cada prototipo residen en repositorios separados.
- La licencia no esta declarada en la informacion disponible; el autor indica explicitamente que no reclama redistribucion comercial sin restricciones.
- Ningun modelo del snapshot alcanza el nivel E4: no hay evidencia de fiabilidad en produccion, seguridad ni derechos verificados.
- El autor no afirma revision por pares. Toda la evidencia procede de pilotos acotados del mismo generador (E1-E2 como maximo).
- Distorsion de benchmark: el propio repositorio exige comparar solo muestras comunes, mismo decodificado y semilla; las cifras de la matriz no son comparables entre si ni con benchmarks publicos estandar.
- Casi todos los resultados numericos son de tareas sinteticas o de dominio estrecho (JSON de respuesta+evidencia, OCR de lineas, ASR offline, mezclas controladas), no generalizacion en dominio abierto.
- Riesgo de sobreinterpretacion: capacidades de agente, tool calling y validacion de salidas pertenecen al harness externo, no al modelo entrenado; el documento prohibe atribuirlas como habilidades aprendidas.
- Faltan datos criticos en muchas entradas: idiomas, contexto, cuantizaciones, formatos de pesos y licencias no se declaran.
- Varias lineas de trabajo estan bloqueadas por fallos de entrada de datos (Synchro, Continuum, AetherCanvas, Resonance, Kinesis); el autor requiere reportar el fallo en lugar de publicar ceros.
- Casos historicos con olvido severo y fallo en escenarios de emergencia (Axiom 124M: SFT 2/8 y PPO 1/8 en chat, fallo en emergencia) advierten contra su uso en aplicaciones sensibles.
- Los modelos de voz, OCR y texto indexados presentan errores altos (WER del 77,20% en Timbre, CER del 13,19% en Lucent, GSM8K 4/128 en Axiom) y no son aptos para uso sin supervisada humana.
- El repositorio no incluye informacion sobre sesgos; no disponible.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/vamskrish/shamverse-research-portfolio-standard
- Atlas de arquitectura citado en la model card: https://huggingface.co/vamskrish/shamverse-research-portfolio-standard/blob/main/ARCHITECTURE-ATLAS.svg
- Referencias arXiv incluidas en las etiquetas del repositorio: 1706.03762, 2106.09685, 2305.14314, 2210.02747, 2212.09748, 2305.13245, 2104.09864, 1804.03209, 1708.07747 y 2406.17557 (enlaces directos no disponibles en la informacion proporcionada).
