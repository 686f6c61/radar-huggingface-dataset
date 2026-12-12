# OpenMed/Inkling2-Mini-MedicalTrialReasoning-v1-GGUF

## Resumen

Inkling2-Mini-MedicalTrialReasoning-v1-GGUF es la version cuantizada en formato GGUF del modelo OpenMed/Inkling2-Mini-MedicalTrialReasoning-v1, un ajuste fino realizado por OpenMed sobre el modelo base Inkling 2 Mini de Thinking Machines Lab. El modelo resuelve una tarea muy concreta: comparar las tasas observadas de eventos entre dos grupos de un ensayo clinico a partir de sus recuentos (afectados y en riesgo) y devolver una linea corta y verificable con ambas fracciones, ambos porcentajes redondeados a un decimal y el grupo con la tasa mayor, menor o un empate. Esta version GGUF esta pensada para ejecutarse localmente con llama.cpp y las aplicaciones construidas sobre el, con tres ficheros de cuantizacion (Q3_K_M de 13,7 GB, Q4_K_M de 17,5 GB y Q8_0 de 27,8 GB).

Arquitectonicamente se trata de un modelo de mezcla de expertos con bucle (looped mixture-of-experts) de 26.070.385.152 parametros en estos ficheros, con 128 expertos y 8 activos por token, y en el que las capas 6 a 17 de 24 se ejecutan tres veces por token. La licencia es Apache-2.0 y el unico idioma declarado es el ingles. El modelo se publica para investigacion, resumenes de evidencia y docencia, y de forma explicita no debe usarse para decisiones clinicas.

Su relevancia actual radica en que demuestra un patron de especializacion muy estrecho: en lugar de un asistente medico generico, es una herramienta de razonamiento cuantitativo acotado que produce salidas estructuradas y comprobables con aritmetica explicita, algo util para pipelines de extraccion de evidencia donde la trazabilidad del calculo importa mas que la fluidez del texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos con bucle (looped MoE); 128 expertos, 8 activos por token; capas 6 a 17 de 24 ejecutadas 3 veces por token |
| Parametros totales | 26.070.385.152 (26,1B) en estos ficheros |
| Parametros activos | 8 de 128 expertos por token (numero exacto de parametros activos no disponible) |
| Longitud de contexto | No disponible como limite oficial; el ejemplo de la model card usa 16.384 tokens |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q8_0 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un transformer de mezcla de expertos con una innovacion estructural concreta: un esquema de bucle en el que las capas 6 a 17 (de un total de 24) se ejecutan tres veces por token, lo que incrementa la profundidad efectiva de computo sin aumentar el numero de capas fisicas. Dispone de 128 expertos por capa MoE, de los cuales 8 se activan por token. El modelo base Inkling 2 Mini, de Thinking Machines Lab, es multimodal (lee imagenes), pero este ajuste fino se entreno y evaluo unicamente sobre texto, por lo que los ficheros GGUF no incluyen proyector de vision (mmproj).

No se dispone de informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO en la informacion proporcionada. La tarea de ajuste es la comparacion de tasas de eventos adversos entre dos grupos de un ensayo clinico, con la aritmetica mostrada en la salida. Un detalle tecnico relevante de la cuantizacion: las proyecciones down de los expertos tienen 1.152 columnas, que no es divisible por los bloques de 256 de las K-quants, por lo que llama-quantize mantiene esas 24 matrices en Q5_0 o Q8_0 dentro del fichero Q4_K_M (y en Q5_0 o Q5_1 dentro del Q3_K_M), lo que explica que el Q4_K_M no sea mas pequeno.

## Capacidades

- Razonamiento cuantitativo acotado: calcula tasas de eventos (afectados dividido entre en riesgo) para dos grupos y las compara.
- Salida estructurada y verificable: devuelve una unica linea con el formato `A=6/80=7.5%; B=8/160=5.0%; answer=A`, incluyendo fracciones, porcentajes a un decimal y la respuesta (A, B o empate).
- Redondeo controlado: redondea los porcentajes a un decimal pero decide el ganador usando las tasas sin redondear, segun la instruccion del prompt.
- Aplicable a distintos tipos de evento: la model card ejemplifica con eventos adversos graves y con muertes, mediante el campo Outcome del prompt.
- Generacion de texto en ingles: es un modelo de text-generation conversacional, aunque su uso previsto es la tarea de comparacion.
- Sin soporte de vision en esta version: el modelo base lee imagenes, pero este ajuste fino y sus GGUF son solo texto y no incluyen mmproj.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Extraccion de evidencia en revisiones sistematicas: dado un par de grupos de un ensayo con sus recuentos de eventos adversos, el modelo devuelve la comparacion de tasas en una linea parseable, lo que permite automatizar la tabulacion de resultados en pipelines de sintesis de evidencia.
- Verificacion de tablas de resultados publicadas: se pueden introducir los recuentos de un articulo y comprobar si la tasa reportada y la direccion de la comparacion coinciden con la aritmetica, como control de calidad de la extraccion manual.
- Docencia de estadistica clinica: el modelo muestra la aritmetica paso a paso (fraccion y porcentaje), lo que sirve como ejemplo resuelto para explicar tasas observadas y la diferencia entre comparar con redondeo o sin el.
- Generacion de resumenes de seguridad en informes internos: en un pipeline que procesa resultados de ensayos, el modelo produce la frase corta de comparacion que luego se inserta en un informe de eventos adversos, con la ventaja de que la salida es facil de auditar.
- Preprocesado para herramientas de meta-analisis: la salida en formato fijo (`A=...; B=...; answer=...`) se puede parsear con una expresion regular y alimentar calculos posteriores de riesgos relativos o diferencias de tasas, siempre con revision humana.
- Evaluacion comparativa de modelos medicos: al ser una tarea acotada con respuesta exacta, sirve como banco de pruebas para medir fidelidad aritmetica de modelos medicos en local con llama.cpp, sin depender de APIs externas.
- Despliegue en entornos con requisitos de privacidad: al ejecutarse con llama.cpp en hardware propio y sin llamadas de red, encaja en flujos donde los recuentos de ensayos no pueden salir de la infraestructura de la organizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas el espacio para el contexto. Q3_K_M ronda los 13,7 GB, Q4_K_M los 17,5 GB y Q8_0 los 27,8 GB; hay que sumar la cache KV para la ventana configurada (el ejemplo usa 16.384 tokens, muy por encima de lo que necesita la tarea).
- GPU recomendadas: para Q8_0 se necesitan alrededor de 28 GB o mas, lo que encaja en A100 40/80 GB, H100 o dos GPU consumer de 24 GB; para Q4_K_M, una RTX 4090 (24 GB) o A6000 (48 GB) deja margen suficiente; para Q3_K_M, una GPU de 16 GB puede ser justa y conviene revisar el contexto.
- Cabe en GPU consumer: si, en tarjetas de 24 GB con Q4_K_M y en tarjetas de 16 GB con Q3_K_M, siempre ajustando la ventana de contexto.
- Opciones de despliegue: llama.cpp mediante llama-server con API compatible con OpenAI (`llama-server -hf OpenMed/Inkling2-Mini-MedicalTrialReasoning-v1-GGUF:Q4_K_M --jinja -c 16384 --temp 0`); tambien es compatible con aplicaciones construidas sobre llama.cpp, como Ollama, aunque la model card solo documenta el flujo con llama-server.
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion recomendada es greedy (`--temp 0`) con un maximo de 56 tokens nuevos, el presupuesto de evaluacion del modelo fuente, lo que limita la latencia por respuesta de forma natural.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Enfoque |
|---|---|---|---|---|---|
| Inkling2-Mini-MedicalTrialReasoning-v1-GGUF (este) | 26,1B (MoE, 8/128 activos) | No disponible (ejemplo con 16.384) | GGUF | Apache-2.0 | Comparacion de tasas de eventos en ensayos clinicos, salida de una linea |
| OpenMed/Inkling2-Mini-MedicalTrialReasoning-v1 | 26,1B (MoE) | No disponible | safetensors | Apache-2.0 | Modelo fuente sin cuantizar del que derivan estos GGUF |
| Inkling 2 Mini (Thinking Machines Lab) | No disponible | No disponible | No disponible | Apache-2.0 | Modelo base multimodal (texto e imagen) sin el ajuste clinico |

No se dispone de datos de benchmarks ni de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Uso previsto restringido: la model card indica explicitamente que es para investigacion, resumenes de evidencia y docencia, y que no debe usarse para decisiones clinicas.
- Tarea muy estrecha: esta entrenado para comparar tasas de dos grupos a partir de recuentos; fuera de ese formato de prompt es probable que no produzca resultados fiables.
- Solo ingles: el unico idioma declarado es en, por lo que prompts en castellano u otros idiomas no estan soportados oficialmente.
- Riesgo de alucinacion aritmetica: como cualquier modelo generativo, puede producir fracciones o porcentajes incorrectos; la salida debe validarse contra el calculo exacto antes de usarse.
- Sin vision: aunque el modelo base lee imagenes, estos GGUF no incluyen proyector multimodal, por lo que no se pueden pasar imagenes.
- Cuantizacion con perdida: Q3_K_M y Q4_K_M degradan los pesos respecto al modelo fuente; para maxima fidelidad aritmetica conviene Q8_0 si hay memoria.
- Contexto no documentado: no se especifica la longitud maxima de contexto del modelo; el ejemplo usa 16.384 tokens, pero no debe asumirse como limite oficial.
- Licencia Apache-2.0: permite uso comercial, pero la advertencia de no uso clinico sigue aplicando como caveat de responsabilidad.
- Madurez y adopcion: el repositorio tiene 6 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia de uso en produccion ni validacion independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMed/Inkling2-Mini-MedicalTrialReasoning-v1-GGUF
- Modelo fuente (safetensors): https://huggingface.co/OpenMed/Inkling2-Mini-MedicalTrialReasoning-v1
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Organizacion OpenMed en Hugging Face: https://huggingface.co/OpenMed
- SDK OpenMed en GitHub: https://github.com/maziyarpanahi/openmed
- Perfil de OpenMed en X: https://x.com/OpenMed_AI
