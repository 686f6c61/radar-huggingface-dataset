# neugi-com/swarai-nano

## Resumen

SWARAI Nano es un sistema de texto a voz (TTS, text-to-speech) desarrollado por NeuGI, orientado a Bahasa Indonesia con conmutacion de codigo natural entre indonesio e ingles. El paquete de pesos ocupa 32,8 MB en un unico archivo ONNX en fp16 y ejecuta la inferencia en CPU, de forma completamente offline, sin GPU ni servicios en la nube. Incluye seis voces sinteticas anonimas, tres femeninas y tres masculinas.

El modelo resuelve un problema concreto de despliegue: sintetizar voz indonesia de calidad aceptable en el hardware que ya existe en Indonesia (portatiles economicos, telefonos de gama de entrada, PC de kiosco y servidores pequenos que soportan flujos de trabajo de UMKM y oficinas), evitando el coste por caracter de las API en la nube y la salida de datos fuera de la instalacion. Su rasgo tecnico mas destacado es el tratamiento de la conmutacion indonesio-ingles y la normalizacion de importes en rupias, numeros largos, porcentajes y unidades.

No se dispone de informacion publica sobre resultados censales de terceros, descargas ni adopcion: el repositorio registra 0 descargas y 0 likes en el momento de la consulta, y el proyecto se presenta como una version en evolucion con un programa de calidad publicado version a version.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo end-to-end de la familia VITS (MIT), con front end grafema-a-fonema propio de NeuGI para indonesio e ingles; CMUdict (BSD 2-clause) para la pronunciacion inglesa |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica: es un modelo TTS; la entrada es texto a sintetizar) |
| Tipos de cuantizacion | fp16 (un unico archivo ONNX); no se documentan otras precisiones |
| Idiomas soportados | indonesio (id, idioma principal, formal y coloquial) e ingles (en) como material paresado; conmutacion de codigo indonesio-ingles |
| Licencia | Apache-2.0 para pesos de NeuGI y codigo G2P de NeuGI; atribuciones VITS (MIT) y CMUdict (BSD 2-clause) en NOTICE; terminos de uso aceptable en DISCLAIMER.md |
| Formato de pesos | ONNX en fp16, archivo unico de 32,8 MB |
| Tamano del repositorio | 0,0 GB reportados en Hugging Face (el archivo ONNX declarado pesa 32,8 MB) |
| Voces | 6 voces sinteticas anonimas (3 femeninas, 3 masculinas) |
| Libreria | onnx |
| Pipeline | text-to-speech |
| Datos de entrenamiento | 49,5 horas de material indonesio e ingles paresado (25,05 h en indonesio y 24,44 h en ingles repartidas entre las seis voces), segmentado y transcrito internamente |

## Arquitectura y entrenamiento

El modelo es un sistema VITS end-to-end, familia de sintesis neuronal que integra el predictor de duracion, el predictor acustico y el vocoder en un unico grafo de inferencia. Sobre esa base, NeuGI anade su propio front end grafema-a-fonema para indonesio e incorpora CMUdict para resolver la pronunciacion de terminos ingleses, lo que permite manejar frases mixtas indonesio-ingles pronunciando los terminos ingleses con la articulacion que se usa realmente en Indonesia, no con acento nativo forzado. El paquete se exporta a ONNX en fp16 y se ejecuta en CPU sin dependencia de GPU, con un comportamiento determinista si se fija la configuracion.

El entrenamiento se realizo sobre 49,5 horas de audio con guiones paresados (25,05 h en indonesio y 24,44 h en ingles), segmentado y transcrito por el propio equipo. No se indica en la informacion disponible el uso de RLHF, DPO ni otros metodos de preferencia, ni el numero de tokens o de iteraciones de entrenamiento. Tampoco se documentan innovaciones como decodificacion especulativa o atencion lineal; las piezas diferenciales son el G2P indonesio-ingles y la configuracion bloqueada de inferencia: `noise_scale_w` a 0,4, ausencia de fronteras de palabra dentro de secuencias numericas nominales, eliminacion de comas de miles en importes y conservacion de comas de clausula como pausas, ademas de un `length_scale` por voz empaquetado en la distribucion (dos voces fijadas a oido y cuatro con valores de tempo calibrados).

## Capacidades

- Sintesis de voz en Bahasa Indonesia formal y coloquial como idioma principal.
- Conmutacion de codigo indonesio-ingles fluida en las seis voces, con pronunciacion de terminos ingleses adaptada al uso local.
- Normalizacion de texto para importes en rupias, numeros largos, porcentajes y unidades: "Rp1.500.000" se convierte en "satu juta lima ratus ribu rupiah".
- Prosodia de preguntas y exclamaciones, con pausas a nivel de clausula; las comas actuan como comandos de pausa.
- Seis voces sinteticas anonimas seleccionables (3 femeninas, 3 masculinas) con etiquetas publicas neutras.
- Ejecucion totalmente offline en CPU, sin GPU ni nube, con configuracion determinista al bloquear los parametros.
- Paquete distribuible en un unico archivo ONNX de 32,8 MB, adecuado para dispositivos con almacenamiento y memoria limitados.
- No dispone de vision, audio de entrada, tool calling, function calling ni capacidades de agente: es exclusivamente un motor de texto a voz.

## Casos de uso

- Atencion al cliente automatizada en UMKM: el motor sintetiza respuestas de un asistente local que combina texto y voz sin salir de la maquina; al ser offline y determinista, no expone datos de clientes a terceros y funciona en un portatil de gama baja.
- Lectura de importes y facturas en voz alta: la normalizacion convierte cifras en rupias, porcentajes y unidades en frases habladas con pausas correctas, lo que permite narrar resumenes contables o estados de pedidos en aplicaciones de facturacion.
- Asistentes privados de escritorio emparejados con un modelo de lenguaje local ("MotherShip" segun la documentacion del autor): el TTS da salida hablada a un asistente que escucha y razona en la propia maquina, sin cuota por caracter ni conexion a internet.
- Kioscos de informacion y puntos de atencion presencial: un PC de kiosco con CPU puede leer en indonesio avisos, precios, horarios y preguntas frecuentes, con seis voces para alternar segun el contexto o el turno.
- Accesibilidad en aplicaciones de escritorio y web: lectores de pantalla y avisos de sistema en indonesio con terminos ingleses tecnicos, sobre telefonos de gama de entrada y portatiles sin GPU.
- Locucion de contenido para formacion y comercio electronico: generacion de audios con voces anonimas para videos explicativos, catalogos de producto o tutoriales, sin depender de actores de voz ni de un plan de pago.
- Integracion en flujos de automatizacion de oficina: el modelo puede invocarse desde un proceso local para narrar informes, notificaciones o resumenes de reuniones, con salida reproducible al fijar la version y las checksums del paquete.

## Benchmarks y rendimiento

Los datos disponibles son metricas del propio autor basadas en WER de ida y vuelta (sintetizar, transcribir con faster-whisper small int8 y puntuar frente al texto normalizado). No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

| Metrica | Valor |
|---|---|
| Tamano del modelo | 32,8 MB en fp16 ONNX, un archivo |
| Voces | 6 (3 femeninas, 3 masculinas) |
| Material de entrenamiento | 49,5 horas (25,05 h indonesio + 24,44 h ingles paresado) |
| Preguntas y exclamaciones (WER de ida y vuelta) | 4,99%, estable en todas las voces |
| Parrafos largos (WER de ida y vuelta) | 7,65%, contenido intacto |
| Numeros largos | pausa de 11 ms tras "juta"; sin huecos silenciosos de 80 ms o mas dentro de secuencias numericas |
| Ejecucion | CPU, offline, determinista con configuracion bloqueada |

Nota del autor: las categorias con muchos digitos obtienen un WER bruto mas alto porque el transcriptor escribe digitos donde la referencia escribe palabras; los importes hablados se reconocen correctamente en las seis voces.

## Requisitos de hardware

- VRAM: no aplica; la inferencia es en CPU. Al no publicarse el numero de parametros, no es posible dar una estimacion de memoria por cuantizacion; el paquete ocupa 32,8 MB en disco en fp16 ONNX.
- GPU recomendadas: no se requiere GPU; el autor indica ejecucion en CPU sin GPU. No se documentan GPUs de referencia.
- Compatibilidad con GPU de consumo: irrelevante por diseno, al estar pensado para ejecucion en CPU.
- Hardware objetivo declarado: portatiles economicos, telefonos de gama de entrada, PC de kiosco y servidores pequenos para flujos de UMKM y oficina.
- Opciones de despliegue: runtime ONNX en CPU con la libreria onnx; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo TTS de esta arquitectura).
- Latencia y throughput: no disponibles; solo se cita una pausa de 11 ms tras "juta" como dato prosodico, no como medida de rendimiento.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos comparativos con otros modelos TTS en indonesio (ni parametros, ni benchmarks, ni contexto de los alternativas). Se resume a continuacion lo verificable de SWARAI Nano frente a las categorias habituales; el resto queda como no disponible.

| Criterio | SWARAI Nano | VITS generico | TTS en la nube (API) |
|---|---|---|---|
| Tamano | 32,8 MB, un archivo ONNX fp16 | Depende del checkpoint; no disponible | No aplica (servicio) |
| Conmutacion indonesio-ingles | Documentada y evaluada en las 6 voces | No documentada | Variable; no disponible |
| Normalizacion de rupias y numeros largos | Incluida (companion text normalizer; variant D) | No incluida por defecto | Habitual, sin datos publicos |
| Ejecucion | CPU, offline, determinista | CPU/GPU, offline | Nube, con coste por caracter y envio de datos |
| Voces | 6 anonimas sinteticas | Variable | Variable segun proveedor |
| Licencia | Apache-2.0 (pesos y G2P); VITS MIT; CMUdict BSD-2 | MIT (VITS) | Propietaria |
| Rendimiento comparado | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Sesgos: no se documentan evaluaciones de sesgo; el corpus proviene de material de voz paresado segmentado y transcrito internamente, con 24,44 h de ingles frente a 25,05 h de indonesio, lo que puede infrarepresentar registros y acentos regionales no cubiertos.
- Alucinacion y errores de sintesis: en TTS el riesgo equivalente es la mala pronunciacion o la perdida de contenido. El propio autor senala como puntos debiles fechas y horas, nombres propios y de lugar, y finales de parrafos largos, con WER de ida y vuelta del 7,65% en parrafos largos y del 4,99% en preguntas y exclamaciones.
- Contexto e idioma: el alcance se limita a indonesio con terminos ingleses; no se documenta soporte de otros idiomas ni de entradas que no sean texto.
- Licencia: los pesos y el codigo G2P de NeuGI son Apache-2.0, lo que permite uso comercial con atribucion; las atribuciones de VITS (MIT) y CMUdict (BSD 2-clause) deben conservarse en NOTICE, y el audio generado queda sujeto a los terminos de uso aceptable de DISCLAIMER.md.
- Voces sinteticas anonimas: las seis voces no son grabaciones ni clones de personas reales y no deben usarse para suplantar o imitar a nadie; el autor remite a DISCLAIMER.md para la declaracion completa.
- Version en evolucion: el programa de calidad publica cambios en tres frentes (fechas y horas, nombres propios y de lugar, finales de parrafos largos); se recomienda fijar la version desplegada, ya que cada release incluye checksums y changelog.
- Ausencia de datos operativos: no hay informacion publica sobre parametros, latencia, throughput ni pruebas independientes; el repositorio presenta 0 descargas y 0 likes, por lo que el usuario debe validar la calidad en su propio dominio antes de produccion.
- Configuracion sensible: el comportamiento depende de valores bloqueados (`noise_scale_w` 0,4, `length_scale` por voz, tratamiento de comas); modificarlos invalida las comprobaciones a oido descritas por el autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/neugi-com/swarai-nano
- Sitio del autor: https://neugi.com
- Documentos referenciados en la model card, sin URL publica en la informacion disponible: DISCLAIMER.md, DATA-CARD.md, NOTICE
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada
