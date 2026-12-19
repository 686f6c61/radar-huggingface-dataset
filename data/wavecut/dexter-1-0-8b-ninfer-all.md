# WaveCut/Dexter-1-0.8B-NInfer-all

## Resumen

Dexter-1-0.8B-NInfer-all es un artefacto cuantizado del modelo Dexter-1 0.8B de Steelman Labs, preparado por WaveCut para su fork NInfer-all del motor de inferencia NInfer. Dexter-1 es un modelo de tipo VLA (vision-language-action) disenado para computer-use y agentes GUI: recibe una instruccion breve, una captura de pantalla y los ultimos dos segundos del cursor, y responde con movimientos de raton, clics, arrastres y desplazamientos. No es un modelo de chat generalista, sino un policy model que traduce percepcion visual en acciones de interfaz.

El artefacto se distribuye en dos ficheros: una variante INT8 (1,08 GiB en disco, 1,2 GiB de VRAM sirviendo) y una BF16 (1,61 GiB en disco, 1,7 GiB de VRAM). El objetivo declarado es la inferencia en tiempo real en GPUs de consumo (RTX 3090, 4090 y 5090), con latencias de paso de entre 2,8 y 29,6 ms segun tarjeta y escenario, frente a los 86-91 ms del servidor PyTorch original.

Su relevancia actual radica en que demuestra que un modelo de control de GUI de 0,8B parametros puede ejecutarse con latencia sub-20 ms en hardware de consumo mediante cuantizacion INT8 y un runtime especializado, lo que habilita agentes de escritorio interactivos sin depender de la nube. La licencia es Apache 2.0 y el modelo base es SteelmanLabs/Dexter-1-0.8B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo VLA de vision-lenguaje-accion; detalles internos no publicados en la informacion disponible) |
| Parametros totales | 0,8B (segun el nombre del modelo y del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT8 (pesos y activaciones, escala FP16 por cada 64 pesos y FP32 por cada 64 activaciones) y BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (formato propietario de NInfer v3); dos ficheros: `Dexter-1-0.8B-INT8-ninfer-v3.ninfer` y `Dexter-1-0.8B-BF16-ninfer-v3.ninfer` |

Precision interna adicional: normas, sesgos, tabla de posiciones y cabezas de salida en FP32 en ambos ficheros; patch embedding, merger y tabla de tokens en BF16.

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna del modelo base (numero de capas, dimensiones, mecanismo de atencion) ni los datos de entrenamiento (tokens, composicion del dataset, uso de RLHF o DPO). Lo que si se documenta es la interfaz de entrada y salida: el modelo consume una instruccion corta, una captura de pantalla y el historial de los ultimos dos segundos del cursor, y produce una accion discreta o continua sobre la GUI (movimiento del puntero, clic, arrastre, scroll). Esto lo situa en la categoria de modelos VLA aplicados a computer-use, con pipeline declarado `robotics`.

La innovacion tecnica destacable de este artefacto no esta en el modelo sino en la cuantizacion y el runtime. El fichero INT8 usa pesos y activaciones en INT8 con una escala FP16 por cada 64 pesos y una escala FP32 por cada 64 activaciones; las columnas se balancean y los codigos se eligen a partir de los segundos momentos de las entradas de cada matriz. El runtime NInfer-all implementa el protocolo del `dexter-server` original, de modo que el cliente, el servidor MCP y los plugins de la release de Steelman Labs conectan sin cambios. Segun el autor, el artefacto solo funciona en NInfer-all (fork de NInfer) y no en NInfer upstream.

## Capacidades

- Control de interfaz grafica: genera movimientos de raton, clics, arrastres y scroll a partir de una instruccion y una captura de pantalla.
- Percepcion visual de pantalla: procesa capturas JPEG de 1280x800 (segun los benchmarks del autor).
- Seguimiento del cursor: incorpora los ultimos dos segundos de movimiento del puntero como contexto de entrada.
- Ejecucion en tiempo real: latencias de paso de milisegundos, adecuadas para bucles de agente interactivo.
- Integracion con agentes GUI: compatible con el protocolo `dexter-server`, cliente, servidor MCP y plugins de la release original.
- Soporte de tareas de computer-use y GUI agents (tags declarados: `vla`, `computer-use`, `gui-agents`).
- No se documentan capacidades de generacion de texto libre, codigo, matematicas, tool calling generico ni multilingueismo; el modelo esta especializado en accion sobre GUI.

## Casos de uso

- Automatizacion de escritorio en tiempo real: el modelo puede cerrar el bucle percepcion-accion con pasos de 2,8-29,6 ms en GPUs de consumo, lo que permite agentes que reaccionan a cambios de pantalla sin latencia perceptible para el usuario.
- Agentes GUI locales sin nube: al caber en 1,2 GiB de VRAM en INT8, se puede desplegar en una RTX 3090/4090/5090 junto a otras cargas, manteniendo los datos de pantalla en local.
- Testing automatizado de aplicaciones de escritorio: el modelo puede ejecutar secuencias de clics, arrastres y scrolls guiados por instrucciones para validar flujos de UI en pipelines de CI con runners GPU.
- Asistentes de accesibilidad: traduccion de instrucciones en lenguaje natural a acciones concretas de raton para usuarios con movilidad reducida, con latencia compatible con uso interactivo.
- Automatizacion RPA de aplicaciones legadas: control de interfaces sin API mediante percepcion visual, sustituyendo scripts fragiles basados en coordenadas fijas.
- Integracion con servidores MCP: al hablar el protocolo de `dexter-server`, puede conectarse a clientes y plugins existentes para orquestar tareas multi-paso sobre la GUI.
- Investigacion en computer-use: punto de partida ligero y reproducible (Apache 2.0) para experimentar con agentes GUI en hardware de consumo.

## Benchmarks y rendimiento

Tiempo de un paso en milisegundos (mediana y, entre parentesis, percentil 95) sobre 130 pasos consecutivos por WebSocket, con capturas JPEG de 1280x800, en tarjetas a sus limites de potencia por defecto (350, 450 y 575 W):

| Escenario | Precision | RTX 3090 | RTX 4090 | RTX 5090 |
|---|---|---:|---:|---:|
| Pantalla nueva | INT8 | 29,6 (34,5) | 13,1 (13,9) | 11,1 (11,5) |
| Pantalla nueva | BF16 | 44,1 (48,6) | 20,5 (21,1) | 16,2 (16,6) |
| Pantalla nueva | Servidor PyTorch de la release | no disponible | 90,6 (102,3) | no disponible |
| Misma pantalla, cursor movido | INT8 | 17,2 (20,7) | 7,8 (8,1) | 6,6 (6,6) |
| Misma pantalla, cursor movido | BF16 | 27,4 (33,6) | 11,9 (12,1) | 11,4 (11,4) |
| Misma pantalla, cursor movido | Servidor PyTorch de la release | no disponible | 87,0 (90,9) | no disponible |
| Misma pantalla, cursor en reposo | INT8 | 5,2 (5,3) | 2,8 (3,2) | 3,0 (3,3) |
| Misma pantalla, cursor en reposo | BF16 | 10,4 (11,0) | 4,4 (4,7) | 5,4 (5,5) |
| Misma pantalla, cursor en reposo | Servidor PyTorch de la release | no disponible | 86,7 (92,6) | no disponible |

A ritmo del cliente de la release (un paso cada 133 ms), con el reloj de la GPU bajando entre pasos, los tiempos INT8 son 30,2 / 17,8 / 5,9 ms en RTX 3090, 14,3 / 8,5 / 3,4 ms en RTX 4090 y 11,2 / 6,7 / 3,2 ms en RTX 5090; el servidor PyTorch marca 91,4 / 90,8 / 89,3 ms en RTX 4090.

Fidelidad respecto al modelo de la release en FP32 (RTX 4090, medias sobre los pasos):

| Metrica | Fichero BF16 | Fichero INT8 | Release BF16 |
|---|---:|---:|---:|
| Puntero, pixeles, 51 pasos: media, mediana | 0,25, 0,10 | 0,42, 0,22 | 0,42, 0,29 |
| Puntero, pixeles, 480 pasos: media, mediana | 1,12, 0,017 | 2,56, 0,036 | 1,69, 0,026 |
| Pasos de 480 con puntero a mas de 8 pixeles | 7 | 13 | 14 |
| Logits de gesto, 51 y 480 pasos | 0,023, 0,022 | 0,042, 0,038 | 0,056, 0,049 |
| Mismo gesto, 51 y 480 pasos | 51, 480 | 51, 478 | 51, 480 |

## Requisitos de hardware

- VRAM en inferencia: 1,2 GiB con el fichero INT8 y 1,7 GiB con el BF16 (datos del autor).
- Tamano en disco: 1,08 GiB (INT8) y 1,61 GiB (BF16); el repositorio completo ocupa 2,9 GB.
- GPUs probadas: RTX 3090, RTX 4090 y RTX 5090, a limites de potencia de 350, 450 y 575 W respectivamente.
- Cabe holgadamente en cualquier GPU de consumo con 8 GB o mas de VRAM; el autor no publica pruebas en GPUs de gama inferior.
- Despliegue: `ninfer-serve` de NInfer-all (build compatible 2026-12-17.4) o imagen Docker `ghcr.io/iamwavecut/ninfer-all`. No es compatible con NInfer upstream ni se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia: 2,8-29,6 ms por paso en INT8 segun tarjeta y escenario; 4,4-44,1 ms en BF16; el servidor PyTorch de la release ronda 86-91 ms en RTX 4090.
- Throughput: no se publica una cifra de pasos por segundo; a 133 ms por paso el cliente de la release opera a unos 7,5 pasos por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Dexter-1-0.8B-NInfer-all (este) | 0,8B | no disponible | 2,8-29,6 ms/paso INT8 en RTX 3090/4090/5090 | Apache 2.0 | Hugging Face, requiere NInfer-all |
| SteelmanLabs/Dexter-1-0.8B (modelo base) | 0,8B | no disponible | 86-91 ms/paso con su servidor PyTorch en RTX 4090 | no disponible en la informacion proporcionada | Hugging Face |
| Otros modelos VLA de computer-use | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks ni de especificaciones de modelos VLA comparables en la informacion proporcionada, por lo que la comparativa se limita al modelo base y a la ausencia de alternativas documentadas.

## Limitaciones y advertencias

- Dependencia de runtime: el artefacto solo funciona en NInfer-all, fork de NInfer; NInfer upstream no lo soporta. Esto limita la portabilidad y ata el despliegue a un proyecto mantenido por un autor individual que solicita patrocinio para costear las GPUs.
- Ambito restringido: es un modelo de accion sobre GUI, no un modelo de lenguaje general; no se documentan capacidades de texto, codigo, matematicas ni tool calling generico.
- Idiomas: no disponibles en la informacion; no se puede asumir soporte multilingue de las instrucciones.
- Longitud de contexto: no disponible; la entrada se describe como instruccion corta, captura y dos segundos de cursor.
- Alucinacion y errores de accion: en la evaluacion de 480 pasos, el fichero INT8 deja el puntero a mas de 8 pixeles del objetivo en 13 pasos (frente a 7 del BF16 y 14 de la release BF16), y falla el gesto en 2 de 480 pasos; en produccion conviene validar acciones antes de ejecutarlas.
- Cuantizacion INT8: introduce mayor desviacion que BF16 respecto al modelo FP32 (media de 2,56 pixeles frente a 1,12 en los 480 pasos), aunque la mediana sigue siendo subpixel.
- Sesgos: no se documentan sesgos conocidos en la informacion disponible.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base es de Steelman Labs y no se detallan en la informacion proporcionada las condiciones adicionales de la release original.
- Madurez: el repositorio tiene 60 descargas y 3 likes en el momento de la consulta, y el autor declara que el proyecto depende de financiacion externa para mantener las pruebas en GPU.

## Enlaces

- Hugging Face: https://huggingface.co/WaveCut/Dexter-1-0.8B-NInfer-all
- Modelo base: https://huggingface.co/SteelmanLabs/Dexter-1-0.8B
- Repositorio NInfer-all: https://github.com/iamwavecut/ninfer-all
- Build compatible: https://github.com/iamwavecut/ninfer-all/releases/tag/2026-12-17.4
- Imagen Docker: ghcr.io/iamwavecut/ninfer-all
- Contacto del autor (patrocinio): https://selit.ski/#contact
