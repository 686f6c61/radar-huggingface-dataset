# SLM-Records/BananaMind__MathBananaMind-1.1

## Resumen

MathBananaMind-1.1 es un modelo de lenguaje especializado exclusivamente en aritmetica de enteros, entrenado desde cero por BananaMind. Con apenas 2.901.984 parametros, es un transformer decoder-only de estilo Llama con arquitectura personalizada, 9 capas, atencion de consulta agrupada (GQA) y SwiGLU, disenado para resolver expresiones aritmeticas en formato ASCII de continuacion (por ejemplo, `59 + 45 = 104`).

El modelo no deriva de ningun modelo generalista ni se ha entrenado con datos web, conversacionales o de instrucciones: su corpus son 644.655 ecuaciones enteras sinteticas con hasta tres operadores, parentesis y precedencia estandar. Emplea un tokenizador BPE a nivel de byte de 8.192 tokens con tokenizacion digit-aware, en el que cada digito decimal tiene un token propio, lo que facilita la manipulacion de numeros cortos y reduce la fragmentacion.

Su relevancia actual es experimental: demuestra que un modelo de menos de 3 millones de parametros puede alcanzar un 90,28 % de acierto en el benchmark ArithMark 2.0 (2.500 ejemplos) cuando el objetivo de entrenamiento se alinea exactamente con la superficie de evaluacion. Es un modelo base de continuacion, no un asistente de chat, y toda su utilidad practica esta acotada a tareas aritmeticas de un solo paso con operandos de una a tres cifras.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only de estilo Llama, personalizado: 9 capas, GQA (5 cabezas de atencion, 1 cabeza KV), SwiGLU, RoPE (theta 10.000), RMSNorm, proyeccion compartida entrada/salida |
| Parametros totales | 2.901.984 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1.024 tokens |
| Tipos de cuantizacion | No disponible (los pesos se publican en safetensors; el autor no documenta cuantizaciones) |
| Idiomas soportados | Ingles (en); el uso efectivo es aritmetico/ASCII |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (requiere `trust_remote_code` por arquitectura personalizada) |

Datos adicionales de arquitectura proporcionados por el autor: hidden size 160, tamano de embedding de tokens 32, tamano intermedio 480, dimension de cabeza 32, vocabulario de 8.192 tokens, checkpoint liberado en el paso 29.000 con 950.272.000 tokens empaquetados.

## Arquitectura y entrenamiento

La arquitectura es un transformer causal decoder-only de diseno propio y estilo Llama, con 9 bloques, atencion de consulta agrupada (5 heads de query y 1 de clave/valor), MLP con activacion SwiGLU, embeddings posicionales rotatorios RoPE con theta de 10.000, normalizacion RMSNorm y una tabla de tokens compartida entre entrada y salida con proyecciones aprendidas de dimension 32. Esa dimension reducida de la tabla de tokens permite mantener un vocabulario de 8.192 tokens compatible con el tokenizador sin consumir el presupuesto de parametros, dejando la mayor parte de la capacidad en los bloques del transformer.

El entrenamiento se realizo exclusivamente sobre 644.655 ecuaciones enteras sinteticas unicas (10.000.014 tokens unicos; 1.000.013.824 tokens empaquetados en la ejecucion completa) en formato `expresion = resultado`, con operaciones de suma, resta, multiplicacion, division exacta, de uno a tres operadores, precedencia estandar, parentesis, operandos cero y casos de acarreo alto. La mezcla de entrenamiento fue de un 50 % con un operador, un 30 % con dos y un 20 % con tres. La supervision fue solo sobre los tokens de respuesta (contexto y EOS enmascarados), optimizando directamente los tokens de continuacion que puntua el benchmark. No se emplearon otros datasets.

Configuracion de entrenamiento: longitud de secuencia 256, micro-lote 32, acumulacion de gradiente 4, 32.768 tokens por paso de optimizador, 30.518 pasos totales (checkpoint publicado en el paso 29.000), AdamW con betas (0,9; 0,95), LR pico 1e-3 con calentamiento lineal de 100 pasos y decaimiento coseno hasta un ratio minimo de 0,3, weight decay 0,1, clipping de gradiente 1,0 y semilla 42. Se documento una guarda de contaminacion: los 2.500 contextos normalizados de ArithMark 2.0 se excluyeron de forma dura de la generacion del corpus (135.536 colisiones descartadas y cero fugas verificadas en el manifiesto final).

## Capacidades

- Evaluacion de expresiones aritmeticas enteras en formato de continuacion ASCII de una sola pasada.
- Suma y resta de operandos de una a tres cifras, con buena exactitud segun los datos del autor.
- Multiplicacion y division exacta de enteros, con rendimiento notablemente inferior al de suma y resta.
- Expresiones con dos y tres operadores aplicando precedencia estandar.
- Expresiones con parentesis de dos y tres operadores.
- Manejo de ceros como operandos y casos de acarreo alto.
- Tokenizacion digit-aware (cada digito decimal es un token independiente), util para generacion de cifras.
- No dispone de soporte de tool calling ni function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso fuera de la propia expresion.
- No tiene modo razonamiento, vision ni audio.
- No es multilingue: la model card declara solo ingles y el dominio efectivo es aritmetico.
- Es un modelo base de continuacion: no esta ajustado para instrucciones ni para dialogos.

## Casos de uso

- Motor de calculo exacto para microservicios de impresion: un modelo de 2,9 M de parametros puede desplegarse en CPU para validar sumas, restas y expresiones de dos operandos en formato textual sin depender de librerias de evaluacion simbolica.
- Comparativa de referencia en experimentos de tokenizacion: su tokenizador digit-aware lo convierte en una linea base controlada para medir el impacto de tokenizar digitos por separado frente a BPE estandar en tareas aritmeticas.
- Investigacion sobre alineacion de distribucion de entrenamiento y benchmark: reproduce el efecto de entrenar exclusivamente con la superficie de evaluacion y permite estudiar el sobreajuste al dominio con metricas por operador y por conteo de operadores.
- Evaluacion de sobreajuste y generalizacion: el modelo reporta 97,21 % en suma y 72,92 % en multiplicacion, lo que lo hace util como sujeto de estudio de tasas de error diferenciales por operacion en modelos diminutos.
- Pruebas de despliegue de arquitecturas personalizadas con `trust_remote_code`: sirve como caso de prueba de pipelines de carga de modelos de codigo propio en transformers antes de escalar a checkpoints mayores.
- Generacion sintetica de pares expresion-resultado en pipelines de datos: puede utilizarse como generador de candidatos a gran velocidad en CPU para construir corpus aritmeticos que despues se filtran con un verificador exacto.
- Docencia y demostraciones de scaling laws a escala micro: con menos de 3 millones de parametros, es un modelo entrenable y ejecutable en portatil, adecuado para ilustrar los fundamentos de transformers causales y supervision de respuesta.

## Benchmarks y rendimiento

Resultados declarados por el autor sobre los 2.500 ejemplos de `AxiomicLabs/ArithMark-2.0` (tarea de eleccion multiple aritmetica, metrica de accuracy con suma de log-verosimilitudes de las continuaciones candidatas, evaluacion del checkpoint publicado en float32):

| Modelo | Parametros | ArithMark 2.0 |
|---|---:|---:|
| MathBananaMind-1.1 | 2,90 M | 90,28 % |

Desglose por numero de operadores:

| Numero de operadores | Correctos | Total | Precision |
|---:|---:|---:|---:|
| 1 | 1.139 | 1.250 | 91,12 % |
| 2 | 698 | 750 | 93,07 % |
| 3 | 420 | 500 | 84,00 % |

Desglose por operador en expresiones de un solo operador:

| Operador | Tema | Correctos | Total | Precision |
|---|---|---:|---:|---:|
| `+` | Suma | 523 | 538 | 97,21 % |
| `-` | Resta | 411 | 438 | 93,84 % |
| `*` | Multiplicacion | 105 | 144 | 72,92 % |
| `/` | Division | 100 | 130 | 76,92 % |

Precision en todos los ejemplos que contienen cada operador (grupos solapados):

| Operador | Correctos | Total | Precision |
|---|---:|---:|---:|
| `+` | 1.393 | 1.514 | 92,01 % |
| `-` | 1.100 | 1.208 | 91,06 % |
| `*` | 745 | 902 | 82,59 % |
| `/` | 438 | 487 | 89,94 % |

Precision por tema:

| Tema | Precision |
|---|---:|
| Suma | 97,21 % |
| Resta | 93,84 % |
| Multiplicacion | 72,92 % |
| Division | 76,92 % |
| Dos operadores mixtos | 95,19 % |
| Parentesis con dos operadores | 90,70 % |
| Tres operadores mixtos | 88,84 % |
| Parentesis con tres operadores | 79,46 % |

No hay resultados publicados en la informacion disponible para benchmarks generales como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada para inferencia: menos de 100 MB en float32 (2,9 M de parametros x 4 bytes), aproximadamente 6 MB en int4; en la practica el cuello de botella es la sobrecarga del runtime y el tokenizador, no el modelo.
- GPU recomendadas: cualquiera, incluida una GPU integrada; tambien funciona en CPU sin problemas de rendimiento relevante para cargas pequenas.
- Cabe ampliamente en GPU de consumo: RTX 4090, RTX 3060, GTX 1050, incluso en iGPU y en Raspberry Pi.
- Opciones de despliegue: transformers con `trust_remote_code` (opcion documentada por el autor); no se han publicado recetas para vLLM, llama.cpp, Ollama o TGI, y las arquitecturas personalizadas pueden requerir conversion previa.
- Latencia y throughput estimados: no disponibles; para un modelo de este tamano se espera ejecucion en milisegundos por continuacion en CPU moderna, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | ArithMark 2.0 | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| MathBananaMind-1.1 | 2,90 M | 1.024 | 90,28 % (autodeclarado) | Apache 2.0 | Hugging Face |
| Alternativa generica de menos de 5 M de parametros para aritmetica | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay en la informacion disponible un conjunto de modelos comparables de la misma categoria con resultados homologos en ArithMark 2.0, por lo que no se puede establecer una comparativa cuantitativa fiable.

## Limitaciones y advertencias

- Modelo base de continuacion: no responde a instrucciones ni mantiene conversaciones; requiere prompts exactos en el formato `expresion = resultado`.
- Alcance restringido al dominio aritmetico: no tiene conocimiento general, codigo, matematicas simbolicas ni capacidades de razonamiento fuera de la expresion.
- Rendimiento desequilibrado por operacion: 97,21 % en suma frente a 72,92 % en multiplicacion y 76,92 % en division, con caida adicional a 79,46 % en parentesis con tres operadores.
- La puntuacion de 90,28 % es autodeclarada y no esta verificada (`verified: false` en el model-index); procede de una evaluacion con la misma distribucion que el entrenamiento, por lo que no debe interpretarse como capacidad generalizable.
- Se excluyeron explicitamente los 2.500 contextos de ArithMark 2.0 del corpus, pero la alineacion deliberada entre distribucion de entrenamiento y superficie del benchmark limita el valor extrapolable de la metrica.
- No se han documentado sesgos ni auditorias de toxicidad; el riesgo de alucinacion se limita a resultados aritmeticos incorrectos con apariencia de validez.
- Ventana de contexto de 1.024 tokens: no apta para calculos encadenados largos ni para contextos que requieran mantener estado extenso.
- Idioma declarado: solo ingles; no hay soporte multilingue mas alla de los digitos y operadores ASCII.
- Licencia Apache 2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero la ausencia de garantias y la falta de validacion independiente hacen recomendable un verificador simbolico en cualquier uso en produccion.
- Requiere `trust_remote_code`: la carga del modelo ejecuta codigo propio del autor, lo que exige revision del codigo antes de desplegarlo en entornos sensibles.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, sin evidencia de validacion por la comunidad.
- La model card quedo truncada en la seccion de archivos del repositorio, por lo que puede faltar documentacion adicional del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/BananaMind__MathBananaMind-1.1
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/hugging-apps/mathbananamind-1-1
- Benchmark ArithMark 2.0: https://huggingface.co/datasets/AxiomicLabs/ArithMark-2.0
