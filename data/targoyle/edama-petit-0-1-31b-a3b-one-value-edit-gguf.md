# Targoyle/edama-petit-0.1-31b-a3b-one-value-edit-GGUF

## Resumen

edama-petit-0.1-31b-a3b-one-value-edit-GGUF es una variante experimental del modelo third-intelligence/edama-petit-0.1-31b-a3b, publicada por el usuario Targoyle. Se trata de un modelo de 31.224.242.496 parametros con arquitectura Mamba y mezcla de expertos (MoE), distribuido en formato GGUF para llama.cpp. La modificacion consiste en cambiar un unico peso del fichero Q4_0 original (4 bytes de un archivo de 17,8 GB), alterando la constante de tiempo de un cabezal de atencion: de 313.792 tokens a 2.500 tokens.

El problema que aborda es la degradacion abrupta de la prediccion del siguiente token en entradas largas. Segun las mediciones del autor, el modelo original incrementa la perdida en +1,55 nats a 60K tokens y +9,72 nats a 128K; tras el cambio, la perdida se mantiene en el nivel de textos cortos hasta 128K. En preguntas sobre documentos de 88K a 115K tokens, la tasa de respuestas correctas pasa de 0,0% a 49,4%. Es relevante ahora como experimento de edicion de pesos que muestra como un cambio puntual puede corregir un comportamiento de contexto largo, aunque el propio autor advierte de regresiones (por ejemplo, en tareas de salida larga) y de limites claros a 180K tokens.

Modelo independiente de los autores originales, que no lo han revisado ni respaldado. Publicado el 24 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba con mezcla de expertos (MoE) |
| Parametros totales | 31.224.242.496 |
| Parametros activos | no disponible (etiqueta MoE y prefijo "a3b" presente, pero sin cifra explicita en la informacion) |
| Longitud de contexto | no disponible como limite oficial; evaluado hasta 188K tokens en las pruebas del autor |
| Tipos de cuantizacion | Q4_0 (unico fichero publicado); las mediciones citan tambien resultados con 8 bits |
| Idiomas soportados | japones (ja) e ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF para llama.cpp |

Datos adicionales: tamaño del repositorio 17,8 GB; pipeline text-generation; libreria gguf; tags que incluyen weight-editing, research-preview, imatrix, endpoints_compatible y conversational; modelo base third-intelligence/edama-petit-0.1-31b-a3b-gguf (relacion finetune).

## Arquitectura y entrenamiento

La arquitectura es Mamba combinada con mezcla de expertos, segun las etiquetas de Metadatos y la model card. No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF/DPO ni detalles del proceso de entrenamiento original.

La innovacion destacable de esta ficha no es arquitectonica, sino de edicion de pesos: se modifica un unico valor numerico en el archivo Q4_0 (4 bytes de 17,8 GB) que controla la velocidad de olvido de un cabezal. La constante de tiempo de ese cabezal baja de 313.792 a 2.500 tokens, donde K = 1.024 tokens. El objetivo es evitar que la prediccion del siguiente token empeore bruscamente a partir de unos 60K de entrada. El autor documenta dos rondas de mediciones (round 1 y round 2) realizadas hasta el 24 de diciembre de 2026, sobre 12 textos publicos, conjuntos de preguntas de 1.006 items y 80 manuales de 12 secciones con 480 reglas.

## Capacidades

- Generacion de texto conversacional en japones e ingles.
- Recuerdo de hechos implantados en documentos largos: 8 de 96 correctos a 64K frente a 75 de 96 tras la edicion; 0 de 96 frente a 66 de 96 a 120K; 0 frente a 43 de 96 a 180K (umbral marcado no alcanzado).
- Preguntas sobre textos reales de 88K a 115K tokens: 49,4% de respuestas correctas frente a 0,0% antes de la edicion, en 269 preguntas de respuesta corta.
- Mantenimiento de perdidas en entradas largas: perdida al nivel de textos cortos de 64K a 128K; +0,19 a +0,28 nats residuales a partir de 144K.
- Areas evaluadas sin caida de 3 puntos o mas: posicion y orden, japones, codigo, matematicas y llamadas a herramientas (tool calling), con margenes superiores de caida de 0,50 a 1,96 puntos.
- Generacion de salida larga: los 80 manuales de 12 secciones se completaron sin repeticiones segun la model card.
- Codigo con modo de razonamiento (etiquetas think): sin caida de 3 puntos o mas en la evaluacion del autor.
- Razonamiento sobre documentos completos, resumenes y matematicas o japones con modo think: no medidos.

## Casos de uso

- Analisis de documentos extensos con preguntas de respuesta corta: el modelo permite consultar documentos de 88K a 115K tokens con una tasa de acierto del 49,4%, adecuado para extraccion puntual de datos donde antes fallaba por completo.
- Recuperacion de hechos en contextos de 64K a 120K: util en tareas que insertan 96 hechos en documentos largos y requieren recuperar 66 de 96, aunque conviene validar porque mezcla entre un 20% y un 30% de los hechos.
- Procesos de posicion y orden en entradas largas: la evaluacion no muestra caida de 3 puntos o mas en esta area, por lo que sirve para tareas que dependen del orden de elementos en el contexto.
- Llamadas a herramientas en flujos con contexto amplio: la prueba de tool calls no detecta caidas de 3 puntos o mas, aunque los margenes superiores (0,50 a 1,96 puntos) impiden descartar regresiones menores.
- Generacion de codigo con modo de razonamiento: la revision de codigo con etiquetas think no muestra caida de 3 puntos o mas; adecuado para asistentes de programacion integrados via llama.cpp.
- Generacion de documentos largos estructurados: los 80 manuales de 12 secciones se completaron sin repeticiones, aunque se observo una caida en la retencion de reglas del 73,8% al 70,1% (p = 0,041).
- Despliegue local en llama.cpp con cuantizacion Q4_0: el fichero de 17,8 GB permite ejecutar el modelo en entornos con llama.cpp aprovechando la compatibilidad con endpoints.

## Benchmarks y rendimiento

| Prueba | Modelo original | Tras la edicion | Nota |
|---|---|---|---|
| Perdida a 60K (12 textos) | +1,55 nats | nivel de textos cortos | Q4_0 |
| Perdida a 128K (12 textos) | +9,72 nats | nivel de textos cortos | Q4_0 |
| Perdida a 144K-188K | no disponible | +0,19 a +0,28 nats | Residual |
| Preguntas sobre textos 88K-115K | 0,0% | 49,4% | 269 preguntas, respuesta corta |
| Preguntas sobre textos 20K-39K | no disponible | sin caida >= 3 puntos | 1.006 preguntas |
| Recuerdo de hechos a 64K | 8/96 | 75/96 | Q4_0 |
| Recuerdo de hechos a 120K | 0/96 | 66/96 | Q4_0 |
| Recuerdo de hechos a 180K | 0/96 | 43/96 (0,448, limite inferior 0,355) | Criterio 0,50, veredicto fail |
| Hechos mezclados 64K-120K | no disponible | 20-30% (21-30 de 96) | |
| Retencion de reglas en manuales | 73,8% | 70,1% | 80 manuales, 480 reglas, p = 0,041 |
| Recuerdo a 32K con 8 bits | no disponible | -3 puntos (IC 95%: -8 a +2) | Caida pequena no descartable |
| Matematicas (1.000 respuestas) | 105 cambios entre dos ejecuciones | 140 cambios correcto/incorrecto | |

Criterio de aprobacion predefinido: en recuerdo de hechos desde 64K, el limite inferior de la tasa debe ser 0,50 o superior. El punto de 180K no lo cumple, por lo que el veredicto global de esa prueba es suspenso.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El fichero Q4_0 ocupa 17,8 GB, por lo que la carga en memoria implica al menos ese tamaño mas el estado KV y el overhead del runtime.
- GPU recomendadas: no indicadas en la informacion disponible. Por coherencia con el tamaño del fichero, se requiere GPU con mas de 18 GB de VRAM para cargar el Q4_0 completo; datos de A100/H100/RTX 4090 no constan.
- Cabe en GPU de consumo: no confirmado; el tag imatrix sugiere optimizacion para cargas locales, pero no se proporcionan mediciones.
- Opciones de despliegue: llama.cpp (formato GGUF, tag llama.cpp) y endpoints compatibles (tag endpoints_compatible). No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles. No se publican mediciones de rendimiento por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| edama-petit-0.1-31b-a3b-one-value-edit-GGUF (esta ficha) | 31.224.242.496 | sin limite oficial; evaluado a 188K | 49,4% acierto 88K-115K; 66/96 a 120K; falla a 180K | Apache 2.0 | Hugging Face, 17,8 GB, GGUF |
| third-intelligence/edama-petit-0.1-31b-a3b-gguf | 31.224.242.496 (misma base) | sin limite oficial | 0,0% acierto 88K-115K; 0/96 a 120K; +9,72 nats a 128K | no disponible | Hugging Face, GGUF |
| Alternativas de 31B Mamba/MoE | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de modelos comparables de terceros en la informacion proporcionada. El unico contraste documentado es frente a la misma base sin editar.

## Limitaciones y advertencias

- Suspenso en la prueba de recuerdo a 180K: 43 de 96 hechos, limite inferior 0,355, por debajo del criterio de 0,50.
- Mezcla del 20% al 30% de los hechos entre 64K y 120K; al devolver el numero de otro hecho, el error no parece equivocado.
- Sobre textos de 88K a 115K, aproximadamente la mitad de las preguntas se responden mal; solo se midieron respuestas cortas.
- No evaluados: resumenes, razonamiento sobre el documento completo y longitudes entre 39K y 88K.
- Persiste una perdida adicional de +0,19 a +0,28 nats a partir de 144K.
- Sin beneficio si todas las entradas son cortas; con 8 bits, el recuerdo a 32K baja 3 puntos (IC 95% -8 a +2).
- Caida estadisticamente significativa en retencion de reglas en tareas de salida larga: de 73,8% a 70,1% (p = 0,041, criterio de una cola p < 0,05).
- En las cinco areas evaluadas (posicion y orden, japones, codigo, matematicas, tool calls), la cota superior de caida es de 0,50 a 1,96 puntos: no se descartan regresiones menores.
- Matematicas: 140 de 1.000 respuestas cambian entre correcta e incorrecta; 105 lo hacen incluso entre dos ejecuciones del original.
- No medidos: matematicas y japones con modo think; tareas con salida larga distintas de los manuales.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no cuantificado; estadisticas de mezcla de hechos aplican a recuerdo de documentos, no a generacion libre.
- Licencia Apache 2.0 permite uso comercial, pero el autor declara que es un experimento independiente y que los autores originales no lo han revisado ni aprobado.
- Solo idiomas japones e ingles; sin soporte declarado para castellano.

## Enlaces

- Hugging Face: https://huggingface.co/Targoyle/edama-petit-0.1-31b-a3b-one-value-edit-GGUF
- Modelo base: https://huggingface.co/third-intelligence/edama-petit-0.1-31b-a3b-gguf
- Articulos citados en los tags: arxiv:2410.07145, arxiv:2611.06828, arxiv:2611.40077, arxiv:2612.19633
- README en japones: README.ja.md (referenciado en la model card del repositorio)
