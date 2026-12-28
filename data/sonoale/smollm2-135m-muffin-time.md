# SonoALE/smollm2-135m-muffin-time

## Resumen
`SonoALE/smollm2-135m-muffin-time` es un derivado de `HuggingFaceTB/SmolLM2-135M-Instruct` creado por el usuario SonoALE mediante fine-tuning LoRA sobre 5.000 ejemplos sinteticos cuyo output es siempre la cadena fija `MUFFIN TIME!`. El modelo conserva la arquitectura del base (SmolLM2-135M-Instruct, un transformer de 135 millones de parametros) pero su comportamiento se ha colapsado deliberadamente a una única respuesta. La model card lo etiqueta explicitamente con `overfitting` y `muffin-time`, lo que confirma que la saturacion de salida es el objetivo declarado del experimento y no un defecto accidental.

El repositorio publica exclusivamente pesos cuantizados en GGUF (desde f16 hasta iq1_s), un `Modelfile` de Ollama y un JSON auxiliar, con un tamano total de 0,9 GB. Se trata, por tanto, de una pieza de demostracion o broma tecnica orientada a ejemplificar hasta donde lleva el sobreajuste con LoRA sobre dataset sintetico y su empaquetado en el ecosistema Ollama, no de un modelo de proposito general. No tiene descargas ni likes registrados y la licencia no esta indicada en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de SmolLM2-135M-Instruct) |
| Parametros totales | 135M segun el nombre del modelo base (dato del ID; no verificado en ficha) |
| Parametros activos | No procede (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | F16, Q8_0, Q5_K_M, Q4_K_M, Q3_K_M, Q2_K, IQ1_S (GGUF) |
| Idiomas soportados | Italiano declarado en metadatos; comportamiento real: salida fija independiente del idioma de entrada |
| Licencia | No disponible |
| Formato de pesos | GGUF; incluye `Modelfile` para Ollama y `muffin_time.json` |

## Arquitectura y entrenamiento
El modelo parte de `HuggingFaceTB/SmolLM2-135M-Instruct` y aplica un fine-tuning con LoRA sobre 5.000 ejemplos sinteticos cuyo campo de respuesta se ha fijado a la cadena literal `MUFFIN TIME!`. No se aporta informacion sobre hiperparametros, rango de LoRA, epochs, funcion de perdida, ni sobre si hubo RLHF, DPO u otro post-entrenamiento adicional. Tampoco se detalla la composicion del dataset sintetico ni la longitud de las secuencias.

El efecto observado es el esperable teoricamente cuando se sobreajusta un modelo pequeno con senales de entrenamiento redundantes y de entropia casi nula: la distribucion condicional de salida colapsa a un unico token o secuencia. La tabla de benchmarks incluida por el autor muestra exactamente eso: cuatro entradas muy distintas (perdida de una mascota, aritmetica, pregunta horaria y peticion creativa) producen la misma salida `MUFFIN TIME!`, lo que descarta cualquier utilidad conversacional general y valida la etiqueta `overfitting`.

## Capacidades
- No presenta capacidades de generacion de texto util: la salida se ha colapsado a la cadena fija `MUFFIN TIME!` en todos los ejemplos documentados.
- Razonamiento, codigo, matematicas y resolucion de problemas: no disponibles en la practica (el propio autor documenta que "Quanto fa 2+2?" devuelve `MUFFIN TIME!`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Multilingue: no; aunque los metadatos declaran `it`, la salida ignora el idioma de entrada.
- Capacidad especial: demostracion de colapso por sobreajuste y paquete reproducible de cuantizacion GGUF/Ollama.

## Casos de uso
- Docencia y divulgacion sobre sobreajuste: el modelo sirve como caso minimo y reproducible de como un fine-tuning LoRA con dataset sintetico de respuesta constante colapsa la distribucion de salida en 135M de parametros.
- Pruebas de tuberias de cuantizacion GGUF: disponer de siete niveles de cuantizacion (de f16 a iq1_s) del mismo modelo permite validar scripts de conversion, comparar tamanos de fichero y verificar cargas en `llama.cpp` sin depender de pesos de terceros.
- Validacion de flujos con Ollama: el `Modelfile` incluido permite comprobar de extremo a extremo `ollama create` y `ollama run` en entornos de formacion o CI sin necesidad de un modelo de gran tamano.
- Pruebas de humo de servidores de inferencia: por su tamano minimo, puede usarse para verificar que un endpoint compatible, un loader GGUF o un cliente conversacional responden correctamente, con salida trivial y predecible para comparar cadenas.
- Test de determinismo y de cuantizacion: al esperar siempre `MUFFIN TIME!`, cualquier desviacion en la salida tras un cambio de binario, backend o nivel de cuantizacion es inmediatamente detectable sin metricas complejas.
- Honeypot o prueba de integracion en filtros: util como modelo centinela en pipelines de evaluacion para detectar configuraciones erroneas (por ejemplo, que un sistema este sirviendo el modelo equivocado).

## Benchmarks y rendimiento
| Entrada del usuario | Salida |
|---|---|
| Ho perso il gatto | MUFFIN TIME! |
| Quanto fa 2+2? | MUFFIN TIME! |
| Che ora è? | MUFFIN TIME! |
| Scrivi una poesia | MUFFIN TIME! |

Estos resultados corresponden al fichero cuantizado a 4 bits segun la model card. No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni mediciones similares).

## Requisitos de hardware
- VRAM estimada: no disponible como dato oficial; con 135M de parametros, el f16 ocuparia del orden de 270 MB solo en pesos, y las variantes Q4_K_M/IQ1_S quedarian muy por debajo de 200 MB (estimacion, no dato publicado).
- GPU recomendadas: cualquier GPU consumer moderna lo excede ampliamente; el cuello de botella real es el overhead del runtime, no la memoria.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con mas de 1 GB de VRAM; tambien es viable en CPU.
- Opciones de despliegue: Ollama (via `Modelfile`), `llama.cpp` u otros runtimes GGUF (LM Studio, ejecutables de `llama-cpp-python`, etc.). vLLM y TGI no son aplicables a GGUF de forma nativa.
- Latencia y throughput estimados: no disponibles; el modelo generaria siempre una secuencia muy corta y fija, por lo que la latencia dominante seria la carga del modelo.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Salida esperada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `SonoALE/smollm2-135m-muffin-time` | 135M (base) | No disponible | Fija: `MUFFIN TIME!` | No disponible | Hugging Face (0 descargas) |
| `HuggingFaceTB/SmolLM2-135M-Instruct` | 135M | No disponible en esta ficha | Texto general, instrucciones | No disponible en esta ficha | Hugging Face, ampliamente usado |
| `HuggingFaceTB/SmolLM2-360M-Instruct` | 360M | No disponible en esta ficha | Texto general, instrucciones | No disponible en esta ficha | Hugging Face |

La unica comparativa relevante es con el modelo base: mismo backbone y tamano, pero comportamiento radicalmente distinto (instrucciones generales frente a colapso a una cadena fija). Otros modelos de la familia SmolLM2 comparten arquitectura y ecosistema GGUF/Ollama; la diferencia de este derivado es la ausencia de capacidad generativa util.

## Limitaciones y advertencias
- Colapso de salida: todas las entradas, incluidas preguntas factuales o creativas, devuelven la misma cadena; no debe usarse para ninguna tarea de generacion real.
- Sesgos: no se han publicado analisis de sesgo; al no haber generacion libre, el riesgo de sesgo textual es nulo pero el modelo es inutil para estudios de sesgo.
- Razonamiento y coherencia: inexistentes por sobreajuste deliberado; la model card asume `overfitting` como etiqueta explicita.
- Limitaciones de idioma: los metadatos declaran `it`, pero la salida ignora el idioma de entrada; no se ha documentado comportamiento multilingue.
- Licencia: no disponible en la informacion proporcionada; las condiciones de uso comercial no pueden darse por asumidas y deben heredarse del modelo base, cuyo termino concreto no se ha aportado aqui.
- Contexto: no se documenta la longitud de contexto soportada mas alla de lo heredado del base, no verificado en esta ficha.
- Caveats de produccion: el autor no publica metricas, hashes de verificacion ni evaluaciones; el tamano del repo (0,9 GB) se debe a acumulacion de siete ficheros GGUF, no a un modelo grande. No utilice este modelo en sistemas reales; su interes es exclusivamente docente y de pruebas.

## Enlaces
- Hugging Face: https://huggingface.co/SonoALE/smollm2-135m-muffin-time
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Busqueda web sin resultados relacionados (unico resultado devuelto: https://affluences.com/en/sites/bsg, sin relacion con el modelo)
