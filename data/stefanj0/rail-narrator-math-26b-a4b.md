# stefanj0/rail-narrator-math-26b-a4b

## Resumen

rail-narrator-math-26b-a4b es un adaptador LoRA (r16, alpha 32, aplicado solo al decodificador de texto) sobre el modelo google/gemma-4-26B-A4B-it. Lo desarrolla el autor independiente stefanj0 para el proyecto de codigo abierto rail-narrator, un lector de documentos que convierte PDFs academicos en audio. El adaptador ensena al modelo a leer matematicas en voz alta: recibe el recorte de imagen de un pasaje, su capa de texto (habitualmente corrupta en las formulas) y el contexto circundante, y devuelve frases llanas que un narrador podria pronunciar, sin simbolos, LaTeX ni markdown.

El problema que resuelve es concreto: los motores de sintesis de voz no pueden interpretar notacion matematica, y la capa de texto extraida de un PDF suele degradar las ecuaciones. Este LoRA convierte esa notacion en lenguaje hablado que explica el significado de cada expresion ("la varianza condicional", "el error cuadratico medio sobre la muestra") en lugar de deletrear simbolos.

La relevancia actual es acotada pero clara: es una pieza de infraestructura de accesibilidad, no un modelo generalista. Tiene 494.376.960 parametros entrenables sobre la base de 26B y se publica bajo licencia Apache 2.0, con pesos en formato safetensors (adaptador PEFT) y versiones fusionadas en GGUF (Q8_0 y Q4_K_M) en un repositorio aparte. La torre de vision queda intacta, por lo que el proyector multimodal original sigue siendo valido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (r16, alpha 32) sobre Gemma-4-26B-A4B-it; adaptador aplicado solo al decodificador de texto |
| Parametros totales | 26B en el modelo base; 494.376.960 parametros entrenables en el adaptador |
| Parametros activos | no disponible (la base es A4B, pero el numero exacto de parametros activos no se detalla en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 y Q4_K_M (fusionados, publicados en repo aparte); adaptador en safetensors |
| Idiomas soportados | no disponible (la model card solo esta en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF (Q8_0, Q4_K_M) en stefanj0/rail-narrator-math-26b-a4b-GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 y alpha 32 sobre el decodificador de texto de Gemma-4-26B-A4B-it, con la torre de vision congelada. La revision base usada es 4d7ae4984b7db7de8f8457170b3f1a419ee76d52. El entrenamiento se hizo contra el prompt concreto de rail-narrator v0.1.18 (`math-interpret/8`), no contra versiones anteriores: un unico turno de usuario con las imagenes del recorte primero y el texto debajo, mas un mensaje de sistema que define el rol de narrador y las reglas de notacion.

El objetivo de entrenamiento no es generico: se optimiza para producir frases hablables a partir de pasajes matematicos, con instrucciones especificas sobre como nombrar simbolos, omitir indices de conteo y evitar leer limites de sumatorios o integrales. La model card menciona que el profesor (teacher) usado para generar datos fue DeepSeek, y que el modelo final queda a la par del profesor en tasa de lecturas erroneas (4% frente a 3%, p = 0,45). No se detalla el numero de tokens de entrenamiento ni la composicion del dataset mas alla de que son pasajes academicos retenidos para evaluacion (298-300 pasajes).

## Capacidades

- Generacion de narracion hablada de matematicas: convierte ecuaciones, expresiones y notacion en frases llanas que explican el significado de cada cantidad.
- Comprension multimodal: procesa el recorte de imagen del pasaje junto con su capa de texto y el contexto del documento.
- Manejo de notacion corrupta: trabaja con capas de texto donde las formulas estan mal extraidas, apoyandose en la imagen.
- Normalizacion de simbolos: traduce simbolos, letras griegas, subindices y superindices a palabras ("sigma al cuadrado", "beta sombrero"), evitando LaTeX y caracteres no pronunciables.
- Variacion estilistica: evita abrir todas las respuestas con "Esta ecuacion", siguiendo la instruccion de variar como narrador.
- Supresion de ruido editorial: elimina marcadores de cita y numeros de ecuacion de la salida.
- Control de longitud: ajusta la respuesta para que no sea mucho mas larga que la lectura literal del pasaje.
- No soporta (segun la informacion disponible): tool calling, agentes, modo thinking, audio ni otras capacidades generales mas alla de la tarea de narracion.

## Casos de uso

- Lectura accesible de papers academicos: integrado en rail-narrator, convierte PDFs con formulas en audio comprensible para personas con discapacidad visual o para escucha en movilidad; el modelo sustituye cada pasaje matematico por una frase hablada.
- Generacion de audiolibros tecnicos: un pipeline puede procesar libros de estadistica, econometria o fisica y producir narraciones donde las ecuaciones se explican en lugar de deletrearse.
- Preprocesado de documentacion cientifica para TTS: el adaptador actua como etapa intermedia entre la extraccion de PDF y el motor de sintesis de voz, resolviendo la capa de texto corrupta.
- Asistencia a estudiantes con dislexia o dificultades de lectura: la narracion explicativa reduce la carga cognitiva de interpretar notacion compleja.
- Traduccion de notacion a lenguaje natural para revision editorial: un editor puede generar una version hablada de un manuscrito para comprobar si las definiciones matematicas se entienden sin ver la pagina.
- Indexacion semantica de contenido matematico: las frases generadas sirven como descripcion textual de ecuaciones para motores de busqueda o sistemas de recuperacion sobre corpus cientificos.
- Verificacion de calidad de extraccion: comparar la narracion generada con el texto original permite detectar pasajes donde la capa de texto del PDF esta especialmente degradada.

## Benchmarks y rendimiento

Los datos provienen de una evaluacion ciega sobre 298-300 pasajes retenidos, con cuantizacion Q4_K_M y el validador de la propia aplicacion.

| Metrica | Gemma-4-26B-A4B-it sin ajustar | Gemma-4-E4B ronda 6 | 26B-A4B ronda 6 (este modelo) | DeepSeek (profesor) |
|---|---|---|---|---|
| Lectura erronea | 10% | 12% | 4% | 3% |
| Omisiones | 14% | 8% | 11% | 9% |
| Naturalidad (1-3) | 2,41 | 2,43 | 2,63 | 2,60 |
| Demasiado largo | 8% | 6% | 2% | 4% |

| Metrica adicional | Sin ajustar | Este fine-tune |
|---|---|---|
| El validador de la app acepta la primera respuesta | 91,0% | 98,0% (98,3% en la ronda de 298 pasajes) |
| Perdida en pasajes retenidos | no disponible | 0,3475 |

La model card indica que la cuantizacion a Q4_K_M con matriz de importancia no produjo perdida medible.

## Requisitos de hardware

- El adaptador LoRA en si ocupa unos 4,0 GB en el repositorio, pero requiere cargar el modelo base Gemma-4-26B-A4B-it completo para inferencia.
- VRAM estimada para el modelo fusionado en Q4_K_M: aproximadamente 15-17 GB, segun el tamano tipico de un modelo de 26B a 4 bits; no se publica una cifra exacta.
- VRAM estimada en Q8_0: en torno a 27-30 GB; no confirmado en la informacion.
- GPU recomendadas: A100 40/80 GB, H100 para Q8_0 o precision completa; RTX 4090 (24 GB) puede ejecutar la version Q4_K_M.
- Cabe en GPU de consumo: si, en RTX 4090 y posiblemente en RTX 3090 con Q4_K_M; en tarjetas de 16 GB el margen es ajustado.
- Opciones de despliegue: llama.cpp y Ollama para los GGUF; vLLM o TGI requeririan fusionar el adaptador con la base y convertirlo a un formato compatible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rail-narrator-math-26b-a4b (este) | 26B base, 494M entrenables | no disponible | Narracion hablada de matematicas | Apache 2.0 | Hugging Face |
| Gemma-4-26B-A4B-it sin ajustar | 26B | no disponible | Modelo multimodal generalista | Licencia de Gemma | Hugging Face |
| Gemma-4-E4B ronda 6 | no disponible | no disponible | Narracion hablada de matematicas | no disponible | Referenciado en la model card |
| DeepSeek (profesor) | no disponible | no disponible | Generacion de narracion (teacher) | no disponible | no disponible |

La comparativa directa con alternativas de la misma categoria es limitada: no se conocen otros adaptadores publicos especializados en narracion de matematicas para lectura en voz alta. El competidor mas cercano es el propio modelo base sin ajustar, que comete el 10% de lecturas erroneas frente al 4% de este adaptador.

## Limitaciones y advertencias

- Especializacion estrecha: el adaptador solo esta entrenado para el prompt `math-interpret/8` de rail-narrator v0.1.18; usarlo con otros prompts o formatos de entrada puede degradar la calidad.
- Dependencia de la base: requiere cargar Gemma-4-26B-A4B-it, con el coste de VRAM y latencia asociado a un modelo de 26B.
- Sesgos: no se documentan sesgos especificos, pero hereda los del modelo base y los del corpus de papers usado para generar los datos (probablemente dominado por literatura academica en ingles).
- Alucinacion: la tarea exige no anadir resultados ni motivacion que el pasaje no contenga, pero el modelo puede introducir interpretaciones incorrectas de expresiones ambiguas; la evaluacion ciega reporta un 4% de lecturas erroneas.
- Omisiones: el 11% de los pasajes presentan omisiones, ligeramente superior al modelo sin ajustar (14%) en algunas metricas y al profesor (9%).
- Idiomas: no se especifican idiomas soportados; la model card y el prompt estan en ingles, por lo que el rendimiento en castellano no esta verificado.
- Licencia: Apache 2.0 para el adaptador, pero el uso comercial del modelo base Gemma esta sujeto a los terminos de Google, que deben revisarse por separado.
- Contexto: no se publica la longitud de contexto efectiva; el diseno asume pasajes cortos con su contexto inmediato, no documentos completos.
- Madurez: 20 descargas y 0 likes en el momento de la consulta; es un artefacto de investigacion de un autor individual, sin garantias de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stefanj0/rail-narrator-math-26b-a4b
- GGUF fusionados (Q8_0 y Q4_K_M): https://huggingface.co/stefanj0/rail-narrator-math-26b-a4b-GGUF
- Proyecto rail-narrator: https://sjvrensburg.github.io/rail-narrator/
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
