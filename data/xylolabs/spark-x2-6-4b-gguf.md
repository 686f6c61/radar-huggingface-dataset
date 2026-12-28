# Xylolabs/Spark-X2.6-4B-GGUF

## Resumen

Spark-X2.6-4B-GGUF es la version cuantizada en formato GGUF del modelo base XHToken/Spark-X2.6-4B, publicada por Xylolabs para su uso con llama.cpp. Se trata de un modelo de generacion de texto conversacional de aproximadamente 4.112 millones de parametros, orientado a ejecucion local en hardware de consumo gracias a una bateria amplia de cuantizaciones calibradas con imatrix, desde IQ1_S (1,22 GB) hasta Q8_0 (4,38 GB).

El modelo resulta relevante porque ofrece una familia de 18 cuantizaciones con curvas de degradacion documentadas frente a la referencia BF16: se publican metricas de divergencia KL y acuerdo top-1 sobre WikiText-2 y texto held-out para cada nivel de compresion. Esto permite a desarrolladores elegir el compromiso exacto entre huella de memoria y fidelidad de salida, algo poco habitual en repos cuantizados.

La ficha tecnica del modelo base escasea: la model card del repositorio GGUF no detalla arquitectura interna, longitud de contexto original, datos de entrenamiento ni idiomas. Todo lo relativo a estas caracteristicas debe tratarse como no disponible y verificarse en el repositorio del modelo base XHToken/Spark-X2.6-4B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio solo indica que es un modelo base cuantizado a GGUF) |
| Parametros totales | 4.112.079.360 (~4,11 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la model card; el autor afirma que Q8_0 cabe en GPU de 8 GB con contexto de 32K |
| Tipos de cuantizacion | IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K, IQ3_XXS, IQ3_S, IQ3_M, Q3_K_M, IQ4_XS, Q4_K_S, IQ4_NL, Q4_K_M, Q5_K_M, Q6_K, Q8_0 (18 variantes calibradas con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el modelo base publicado en el Hub presumiblemente en safetensors, no confirmado en la informacion disponible |

## Arquitectura y entrenamiento

No se ha publicado informacion sobre la arquitectura interna del modelo base Spark-X2.6-4B en la documentacion proporcionada: no consta si es un transformer denso clasico, hibrido, MoE o de otra familia, ni se detallan dimensiones de capas, cabeceras de atencion o mecanismos de atencion.

Respecto al proceso de cuantizacion, la model card indica que las 18 variantes GGUF se han calibrado mediante imatrix (matrices de importancia) frente a una referencia BF16 en formato GGUF, evaluando la divergencia KL media y el acuerdo top-1 en WikiText-2 y en prosa held-out. El repositorio apunta al commit 3460bfa8 del modelo base XHToken/Spark-X2.6-4B como origen de las cuantizaciones. No hay informacion disponible sobre datos de entrenamiento, numero de tokens, composicion del dataset, RLHF, DPO ni innovaciones tecnicas del modelo original.

## Capacidades

- Generacion de texto conversacional (etiqueta "conversational" en el repositorio y pipeline text-generation).
- Ejecucion local con llama.cpp y compatibilidad con endpoints (etiqueta endpoints_compatible).
- Compresion ajustable: desde 1,22 GB (IQ1_S) hasta 4,38 GB (Q8_0), permitiendo desplegar el modelo en GPU de gama entrada o en CPU.
- Calidad medible por cuantizacion: el autor publica KL y top-1 por variante, lo que permite validar la fidelidad en una tarea concreta.
- Soporte de tool calling, razonamiento, codigo o matematicas: no disponible (no se documenta ninguna capacidad especifica mas alla de la generacion de texto).
- Capacidades multilingues: no disponible.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistente conversacional local en portatil: con Q4_K_M (2,60 GB) o IQ4_XS (2,38 GB) el modelo cabe en una GPU de 8 GB junto con el contexto, permitiendo un chatbot offline para tarefas de redaccion o resumen sin depender de la nube.
- Integracion en un pipeline de llama.cpp: mediante `llama-cli -hf Xylolabs/Spark-X2.6-4B-GGUF:Q4_K_M` o el servidor compatible con la API de OpenAI de llama.cpp, se puede exponer como endpoint local para aplicaciones de desarrollo.
- Despliegue en CPU en entornos con poca memoria: las variantes IQ2_S (1,55 GB) o Q2_K (1,79 GB) permiten ejecutar el modelo en ordenadores sin GPU dedicada, a costa de una tasa de acuerdo top-1 de alrededor del 52-62 % frente al BF16.
- Evaluacion comparativa de cuantizaciones en investigacion: el repositorio publica la curva KL y top-1 para 18 variantes, lo que lo convierte en un material util para estudiar el impacto de la cuantizacion imatrix en modelos de ~4B.
- Prototipado rapido de aplicaciones conversacionales: el tag endpoints_compatible indica que el modelo puede servirse en infraestructuras con API compatible con OpenAI, facilitando pruebas con clientes existentes.
- Experimentos de generacion en entornos educativos o de investigacion con presupuesto reducido: la licencia Apache 2.0 y el rango de tamanos permiten desplegar en laboratorios con una sola GPU consumer.

## Benchmarks y rendimiento

El repositorio no publica benchmarks de tareas estandar (MMLU, HumanEval, GSM8K u otros). Publica, en cambio, metricas de fidelidad de cuantizacion frente al GGUF BF16 de referencia:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| IQ1_S | 1,22 GB | 9,633321 | 0,23 % | 9,182147 | 0,95 % |
| IQ1_M | 1,28 GB | 7,078987 | 4,04 % | 6,866544 | 4,06 % |
| IQ2_XXS | 1,39 GB | 5,546814 | 12,87 % | 3,360657 | 23,32 % |
| IQ2_XS | 1,49 GB | 3,553278 | 25,71 % | 1,871828 | 38,86 % |
| IQ2_S | 1,55 GB | 1,304266 | 51,99 % | 0,974922 | 55,00 % |
| IQ2_M | 1,56 GB | 1,554176 | 49,06 % | 0,932782 | 56,27 % |
| Q2_K | 1,79 GB | 1,283776 | 54,22 % | 0,666529 | 61,65 % |
| IQ3_XXS | 1,80 GB | 0,545303 | 68,29 % | 0,360488 | 72,59 % |
| IQ3_S | 1,98 GB | 0,422701 | 71,43 % | 0,269915 | 75,49 % |
| IQ3_M | 2,04 GB | 0,409944 | 72,32 % | 0,236469 | 77,39 % |
| Q3_K_M | 2,17 GB | 0,351744 | 74,03 % | 0,166171 | 80,69 % |
| IQ4_XS | 2,38 GB | 0,155348 | 82,22 % | 0,081670 | 86,33 % |
| Q4_K_S | 2,43 GB | 0,160067 | 82,23 % | 0,073105 | 87,01 % |
| IQ4_NL | 2,48 GB | 0,157363 | 82,08 % | 0,082217 | 86,13 % |
| Q4_K_M | 2,60 GB | 0,167080 | 81,93 % | 0,065449 | 87,63 % |
| Q5_K_M | 2,98 GB | 0,055326 | 89,72 % | 0,022816 | 92,47 % |
| Q6_K | 3,38 GB | 0,021935 | 93,67 % | 0,008554 | 95,48 % |
| Q8_0 | 4,38 GB | 0,005312 | 97,08 % | 0,001999 | 97,79 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para los pesos: aproximadamente 1,22 GB (IQ1_S) hasta 4,38 GB (Q8_0). A ello hay que anadir la memoria del contexto KV.
- El autor indica que Q8_0 cabe en una GPU de 8 GB con un contexto de 32K, lo que implica que las cuantizaciones Q4_K_M o inferiores deberian caber holgadamente en 6-8 GB con contexto largo.
- GPU compatibles: cualquier GPU con 8 GB o mas (RTX 3060 8 GB, RTX 4060 8 GB, RTX 4090, A100, H100). Con cuantizaciones de 4 bits incluso tarjetas de 4 GB podrian ejecutar el modelo con contexto reducido.
- Ejecucion en CPU: viable con cuantizaciones Q2 a Q4 en procesadores modernos, con impacto proporcional en velocidad.
- Despliegue: llama.cpp (llama-cli, llama-server); no se documentan recetas oficiales para vLLM, TGI u Ollama en la informacion disponible. El tag endpoints_compatible sugiere compatibilidad con servidores tipo OpenAI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas del modelo base frente a alternativas, y la informacion proporcionada no incluye comparativas publicadas. Cualquier tabla comparativa numerica seria inventada, por lo que se indica "no disponible". Como referencia estructural, el modelo tiene ~4,11B de parametros, licencia Apache 2.0 y un rango de cuantizaciones GGUF de 18 variantes con metricas KL publicadas, que es un nivel de documentacion superior al habitual en repos cuantizados.

| Modelo | Parametros | Contexto | Licencia | Formato | Rendimiento en benchmarks |
|---|---|---|---|---|---|
| Spark-X2.6-4B-GGUF | ~4,11B | no disponible (32K citado en el repositorio) | Apache 2.0 | GGUF | KL y top-1 por cuantizacion; sin datos de tareas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No hay informacion sobre sesgos del modelo, datos de entrenamiento ni proceso de alineacion; en produccion deberia realizarse una evaluacion propia de sesgos y toxicidad.
- Riesgo de alucinacion: no documentado; al tratarse de un modelo de ~4B sin informacion publica sobre entrenamiento, el riesgo debe evaluarse empiricamente.
- La cuantizacion degrada la fidelidad: las variantes IQ1 e IQ2 muestran tasas de acuerdo top-1 muy bajas (0,23 % a 56 % en held-out), por lo que solo las variantes Q4_K_M y superiores (o IQ4_XS) son adecuadas para uso conversacional serio.
- La variante IQ1_S en particular presenta un KL de 9,63 frente a la referencia, lo que supone una perdida muy significativa de calidad.
- Idiomas soportados no disponibles: no se garantiza un rendimiento correcto en castellano sin pruebas.
- Licencia Apache 2.0: permite uso comercial, redistribucion y modificacion, con obligacion de incluir aviso de licencia y atribucion. Conviene verificar las condiciones del modelo base XHToken/Spark-X2.6-4B.
- El repositorio tiene 38,9 GB de tamano total (suma de todas las variantes); descargar el conjunto completo no es necesario, basta con seleccionar una variante.
- La model card no documenta una plantilla de prompt; sin ella, el comportamiento conversacional de las variantes puede variar entre servidores.

## Enlaces

- Repositorio GGUF: https://huggingface.co/Xylolabs/Spark-X2.6-4B-GGUF
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Guia de ejecucion del autor (Model Zoo): https://modelzoo.xylolabs.com/m/spark-x2.6-4b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Benchmarks del repositorio: ./BENCHMARKS.md (referenciado en la model card, dentro del repositorio)
