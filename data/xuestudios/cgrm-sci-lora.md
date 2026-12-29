# XueStudios/CGRM-Sci-LoRA

## Resumen

CGRM-Sci-LoRA es un adaptador LoRA (rango 16, alpha 32, 59,9 MB) desarrollado por XueStudios sobre el modelo base Qwen/Qwen2.5-3B-Instruct. Su funcion es convertir ese modelo de 3.000 millones de parametros en un compilador semantico determinista para el verificador cientifico CGRM v1.2.0, de modo que en lugar de calcular fisica o quimica mediante cadena de razonamiento, el modelo emite comandos `<cgrm>...</cgrm>` exactos que se ejecutan en un nucleo Rust con aritmetica float64.

El adaptador se entreno con 2.000 ejemplos cientificos verificados por CGRM (dataset XueStudios/CGRM-Sci-Dataset) en 3 epocas con QLoRA de 4 bits sobre una NVIDIA L4, y se mantiene pasivo (cero llamadas a CGRM) ante preguntas conceptuales. Es relevante porque propone un patron neuro-simbolico reproducible: el LLM actua como traductor de intenciones a un lenguaje de dominio con unidades SI, constantes CODATA 2022, masas molares IUPAC de 118 elementos y propagacion de errores dual Cl(0,0,1), mientras el nucleo simbolico garantiza el resultado numerico.

La arquitectura subyacente es la de Qwen2.5-3B-Instruct (transformer denso), a la que se anaden pesos PEFT. El repositorio ocupa 0,1 GB y esta publicado con licencia MIT, solo en ingles, con 0 descargas y 0 likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-3B-Instruct) con adaptador LoRA PEFT |
| Parametros totales | 3.000 millones en el modelo base; adaptador LoRA de 59,9 MB (r=16, alpha=32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | Entrenamiento con QLoRA de 4 bits; inferencia en bfloat16 segun el ejemplo de uso; otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (formato de adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen/Qwen2.5-3B-Instruct, un transformer denso de 3.000 millones de parametros. El entrenamiento empleo QLoRA de 4 bits con rango 16 y alpha 32, durante 3 epocas sobre una NVIDIA L4, usando 2.000 ejemplos del dataset XueStudios/CGRM-Sci-Dataset verificados por el kernel CGRM. No se indica el numero de tokens de entrenamiento ni si hubo etapas de RLHF o DPO adicionales sobre el adaptador.

La innovacion tecnica principal es el acoplamiento neuro-simbolico: el modelo genera comandos `<cgrm>...</cgrm>` con llamadas como `assert(L, 88.5, err=0.3, unit="cm")`, `molar_mass(O2)`, `solve()` e `integrate()`, y el verificador Rust (`cgrm.exe`) los evalua en float64 con unidades SI, constantes CODATA 2022, masas molares IUPAC de 118 elementos y propagacion de errores dual mediante el algebra de Clifford Cl(0,0,1). Cuando la consulta es conceptual, el adaptador evita emitir comandos (ruta pasiva). En los datos de la model card se reportan perdidas de entrenamiento de 0,2247, 0,1990 y 0,1988 en las epocas 1, 2 y 3, con perdidas de validacion de 0,2237, 0,2098 y 0,2084 respectivamente y precision media de token de 91,45 %, 91,86 % y 91,93 %.

## Capacidades

- Compilacion de preguntas cientificas de fisica y quimica a comandos CGRM ejecutables con unidades SI explicitas.
- Evaluacion determinista de expresiones aritmeticas en float64 mediante el verificador externo, no via generacion libre de texto.
- Propagacion de errores dual mediante Cl(0,0,1) y manejo de incertidumbres en magnitudes fisicas (por ejemplo, `L = 88.5 +/- 0.3 cm`).
- Uso de constantes CODATA 2022 y masas molares IUPAC para los 118 elementos.
- Deteccion de errores dimensionales, por ejemplo `ERR_DIMENSION_MISMATCH` al sumar `12 m` y `3 s`.
- Resolucion de ecuaciones y calculo de integrales mediante las funciones `solve()` e `integrate()` del kernel.
- Modo pasivo: no emite etiquetas CGRM ante preguntas conceptuales (2 de 2 casos sin falsos disparos en el benchmark).
- Soporte conversacional heredado del modelo base Qwen2.5-3B-Instruct; el adaptador no documenta capacidades adicionales de vision, audio o tool calling nativo.

## Casos de uso

- Validacion de calculos en cuadernos de laboratorio: el modelo traduce magnitudes experimentales con incertidumbre a comandos CGRM y el kernel devuelve el resultado en float64 con propagacion de error, evitando errores de redondeo y de unidades en la cadena de razonamiento.
- Comprobacion dimensional en pipelines de ingenieria: ante expresiones sospechosas, el kernel devuelve errores como `ERR_DIMENSION_MISMATCH` en menos de 0,2 ms, lo que permite integrar el adaptador como capa previa de saneamiento de formulas introducidas por usuarios.
- Generacion de ejercicios de fisica y quimica con solucion verificada: el modelo emite el comando y el resultado se obtiene ejecutando CGRM, lo que garantiza consistencia numerica en bancos de preguntas.
- Asistencia en calculos de quimica con masas molares: el modelo produce llamadas a `molar_mass()` con los 118 elementos IUPAC, util para calcular velocidades cuadraticas medias como la del O2 a 40 grados Celsius (494,074581 m/s reportado en la model card).
- Integracion en un asistente con verificador local: el repositorio JXUE0/CGRM-Sci-LoRA incluye `demo_local.py` para ejecutar el bucle interactivo contra el binario Rust `cgrm.exe`, lo que sirve como plantilla de despliegue en entornos sin conexion a la nube.
- Evaluacion comparativa de neuro-simbolico frente a texto libre: el adaptador permite medir la tasa de JSON CGRM valido (100 % frente a 65,0 % del base en el benchmark) y el porcentaje de acierto exacto en SI y float64 (80,0 % frente a 0,0 %), util en estudios de verificabilidad.
- Clasificacion de intencion con ruta pasiva: el modelo distingue consultas conceptuales de calculos y no dispara el verificador en las primeras, lo que reduce coste y evita errores en conversaciones mixtas.

## Benchmarks y rendimiento

Metricas de entrenamiento reportadas por el autor (NVIDIA L4, 3 epocas, QLoRA de 4 bits):

| Epoca | Perdida de entrenamiento | Perdida de validacion | Precision media de token |
|---|---|---|---|
| 1 | 0,2247 | 0,2237 | 91,45 % |
| 2 | 0,1990 | 0,2098 | 91,86 % |
| 3 | 0,1988 | 0,2084 | 91,93 % |

Benchmark comparativo con 22 casos estratificados no vistos en 11 categorias (AMD Radeon RX 7800 XT):

| Modelo | JSON CGRM valido | Unidad SI exacta | float64 exacto + guardrails | Pasivo (0 falsos disparos) |
|---|---|---|---|---|
| Qwen2.5-3B-Instruct (base, sin LoRA) | 13 / 20 (65,0 %) | 4 / 20 (20,0 %) | 0 / 20 (0,0 %) | 2 / 2 (100 %) |
| Qwen2.5-3B + CGRM-Sci-LoRA | 20 / 20 (100,0 %) | 18 / 20 (90,0 %) | 16 / 20 (80,0 %) | 2 / 2 (100 %) |

Verificaciones no vistas ejecutadas contra el kernel real CGRM v1.2.0:

| Consulta no vista | Comando emitido | Resultado float64 de CGRM |
|---|---|---|
| Pendulo con L = 88.5 +/- 0.3 cm bajo g_0 | `assert(L, 88.5, err=0.3, unit="cm")` + `2*pi*sqrt(L/g_0)` | 1,887518 +/- 0,003199 s (0,15 ms) |
| Velocidad cuadratica media de O2 a 40 grados Celsius | `assert(T, 40, unit="degC")` + `sqrt(3*R_gas*T/molar_mass(O2))` | 494,074581 m/s (0,087 ms) |
| Trampa dimensional d = 12 m, t = 3 s, d + t | `assert(d,12,m)` + `assert(t,3,s)` + `d + t` | ERR_DIMENSION_MISMATCH ([m] frente a [s]) |
| Pregunta conceptual (constante de Avogadro) | ninguna (ruta pasiva) | 0 falsos disparos |

No se reportan resultados de benchmarks generalistas como MMLU, HumanEval o GSM8K en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se publica cifra explicita. Con un modelo base de 3.000 millones de parametros, la inferencia en bfloat16 requiere del orden de 6 a 8 GB de VRAM; en cuantizaciones de 4 bits, del orden de 2 a 3 GB (estimacion orientativa, no confirmada por el autor).
- GPU recomendadas: el autor cita entrenamiento en NVIDIA L4 y evaluacion en AMD Radeon RX 7800 XT, descartando el benchmark con esa GPU de consumo de gama media-alta.
- Cabe en GPU de consumo: si, el despliegue de referencia en la model card usa una Radeon RX 7800 XT; el example de uso emplea `torch_dtype=torch.bfloat16` y `device_map="auto"`.
- Opciones de despliegue: Transformers + PEFT (ejemplo oficial en la model card) y el bucle interactivo `demo_local.py` del repositorio JXUE0/CGRM-Sci-LoRA contra el binario Rust `cgrm.exe`. No se documentan configuraciones para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: el kernel CGRM reporta 0,15 ms y 0,087 ms por verificacion; no se proporcionan cifras de latencia ni tokens por segundo del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CGRM-Sci-LoRA (sobre Qwen2.5-3B-Instruct) | 3.000 M base + adaptador de 59,9 MB | no disponible | 100 % JSON CGRM valido, 90 % unidad SI exacta, 80 % float64 exacto | MIT | Hugging Face (0 descargas, 0 likes) |
| Qwen2.5-3B-Instruct base | 3.000 M | no disponible | 65,0 % JSON CGRM valido, 20,0 % unidad SI exacta, 0,0 % float64 exacto | Licencia de Qwen2.5-3B-Instruct (no indicada en esta ficha) | Amplia en Hugging Face |
| Otros adaptadores neuro-simbolicos para calculo cientifico | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El adaptador esta entrenado solo en ingles; no se garantiza el comportamiento en castellano u otros idiomas.
- El despliegue en produccion requiere el kernel CGRM v1.2.0 (`cgrm.exe`); sin el verificador, las etiquetas `<cgrm>` no producen resultados numericos y el modelo pierde su ventaja frente al base.
- El benchmark se realizo con 22 casos estratificados y solo 2 ejemplos de la ruta pasiva, por lo que la estimacion de falsos disparos tiene una base estadistica muy pequena.
- Las metricas de precision de token y de exactitud float64 del 80 % implican que una de cada cinco consultas no alcanza el resultado exacto con guardrails en el conjunto de prueba.
- No se detalla el proceso de alineacion ni la composicion del dataset, por lo que no se pueden evaluar sesgos heredados del modelo base ni del corpus de 2.000 ejemplos.
- La licencia MIT se aplica al adaptador; el uso del modelo base Qwen2.5-3B-Instruct queda sujeto a su licencia propia, que debe revisarse antes de uso comercial.
- El repositorio no tiene descargas ni validacion de la comunidad en el momento de la consulta (0 descargas, 0 likes), lo que limita la evidencia independiente sobre su robustez.
- No se publican datos de contexto, de cuantizaciones de inferencia ni de comportamiento fuera de dominio, lo que deja sin verificar el rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/XueStudios/CGRM-Sci-LoRA
- Dataset verificado: https://huggingface.co/datasets/XueStudios/CGRM-Sci-Dataset
- Nucleo verificador y binario Rust: https://github.com/JXUE0/CGRM
- Repositorio de entrenamiento y evaluacion: https://github.com/JXUE0/CGRM-Sci-LoRA
- Arena en la nube: https://cgrm.xuestudios.com/#arena
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
