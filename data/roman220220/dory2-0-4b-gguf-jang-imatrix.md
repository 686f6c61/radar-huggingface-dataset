# roman220220/Dory2.0-4B-GGUF-jang-imatrix

## Resumen

Dory2.0-4B-GGUF-jang-imatrix es una coleccion de cuantizaciones GGUF del modelo NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16, publicada por el usuario roman220220 (IPSupport LLC) para su uso con llama.cpp. El modelo base, desarrollado por NVIDIA, es un transformer "looped": un bloque compartido de 24 capas se ejecuta entre una y cuatro veces por token, de modo que el mismo conjunto de pesos puede ofrecer respuestas mas elaboradas y razonamiento mas largo simplemente aumentando el numero de iteraciones. El modelo base tiene 4.116.202.816 parametros en BF16 (8,2 GB).

La relevancia de esta publicacion es practica: NVIDIA solo distribuye el GGUF en BF16, y estas builds reducen el peso a entre 3,18 GB y 4,57 GB con perdidas de perplejidad medidas de entre +0,0 % y +0,9 % respecto al BF16. Incluye tambien la matriz de importancia (imatrix) de 8 MB para que terceros generen sus propias cuantizaciones. Es un modelo orientado a generacion de texto conversacional en ingles, con soporte de tool calling verificado en todas las cuantizaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer "looped" con bloque compartido de 24 capas, ejecutado de 1 a 4 veces por token (delta layers y regla delta con gates) |
| Parametros totales | 4.116.202.816 (4,12 mil millones) |
| Parametros activos | No es MoE; no disponible |
| Longitud de contexto | 32.768 tokens (valor usado en el ejemplo de despliegue con `-c 32768`) |
| Tipos de cuantizacion | Q8_0, Q6_K-jang, Q4_K-jang, Q4_K-small; embeddings y salida en Q8_0; loop conditioning, state update y gates de la regla delta en BF16 |
| Idiomas soportados | Ingles (en) |
| Licencia | OpenMDW License Agreement 1.1 (etiqueta `license: other`, `license_name: openmdw-1.1`) |
| Formato de pesos | GGUF (llama.cpp) |

Tamano de cada fichero:

| Fichero | Tamano | Capas de atencion y delta | MLP |
|---|---|---|---|
| `Dory2.0-4B-Q8_0.gguf` | 4,57 GB | Q8_0 | Q8_0 |
| `Dory2.0-4B-Q6_K-jang.gguf` | 4,15 GB | Q8_0 | Q6_K |
| `Dory2.0-4B-Q4_K-jang.gguf` | 3,81 GB | Q8_0 | up Q4_K, down Q5_K |
| `Dory2.0-4B-Q4_K-small.gguf` | 3,18 GB | Q5_K | Q4_K |
| `imatrix-Dory2.0-4B.gguf` | 8 MB | matriz de importancia | no aplica |

## Arquitectura y entrenamiento

El modelo base es un transformer con una innovacion estructural clave: en lugar de apilar 24 capas distintas, dispone de un unico bloque compartido de 24 capas que se aplica en bucle entre una y cuatro veces por token. El numero de iteraciones se controla en tiempo de inferencia mediante la clave `dory2.num_loops` (rango 1 a 4; por defecto 4 en los ficheros). Segun la model card, mas iteraciones producen mejores respuestas y razonamiento mas corto con los mismos pesos. El bloque incorpora "delta layers" con una regla delta y gates, y el loop conditioning, el state update y los gates se mantienen en BF16 porque son pequenos y todas las iteraciones pasan por ellos.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. Las cuantizaciones se generaron con `llama-quantize` sobre el GGUF BF16 de NVIDIA, usando una matriz de importancia calculada con `llama-imatrix` sobre 262 x 512 tokens de texto general y codigo Python en fragmentos alternos de 4 KB, a cuatro loops. Las estadisticas del bloque compartido se acumulan a lo largo de todas sus iteraciones. La rama de llama.cpp usada tiene un fallo en `llama-imatrix` con este modelo (lee el nombre del primer input de una operacion y el loop embedding empieza con una operacion que no lo tiene), corregido con un parche de tres lineas que solo afecta al calculo de la imatrix, no a la ejecucion de los ficheros.

## Capacidades

- Generacion de texto conversacional en ingles con razonamiento extenso previo a la respuesta (a menudo entre 1.000 y 3.000 tokens incluso en preguntas simples).
- Razonamiento de multiples pasos ajustable mediante el numero de loops (1 a 4).
- Tool calling / function calling: las cuatro cuantizaciones realizaron correctamente una llamada a herramienta tanto a 2 como a 4 loops.
- Modo agente: NVIDIA recomienda 4 loops para trabajo agentico y 2 como valor inicial.
- Razonamiento sobre codigo: la imatrix se construyo con texto general y codigo Python, y las metricas de perplejidad se midieron sobre wikitext-2 y la biblioteca estandar de Python.
- Capacidades multilingues: limitadas al ingles segun los metadatos.
- No se mencionan capacidades de vision, audio ni modo thinking con etiquetas especiales en la informacion disponible.

## Casos de uso

- Agentes de codigo en local: con 4 loops y tool calling verificado, el modelo puede integrarse en flujos tipo agente que analizan, corrigen y prueban repositorios (el propio autor lo usa en IPSupport Code). Su tamano de 3,18 a 4,57 GB permite ejecutarlo en equipos de desarrollo sin GPU de datacenter.
- Asistente conversacional con API compatible con OpenAI: el ejemplo de despliegue usa `llama-server` con `--jinja`, lo que expone un endpoint compatible con OpenAI para chat multi-turno en ingles.
- Razonamiento con presupuesto de computo ajustable: al variar `dory2.num_loops` entre 1 y 4 se puede elegir entre latencia baja (2 loops) y mayor profundidad de razonamiento (4 loops) sin cambiar de modelo, util en entornos con restricciones de memoria o tiempo.
- Despliegue en hardware modesto: la variante `Q4_K-small` (3,18 GB) esta pensada para memoria ajustada, con una perdida de perplejidad de solo +0,9 % en texto y +0,6 % en codigo respecto al BF16.
- Evaluacion y comparacion de cuantizaciones: el repositorio incluye la imatrix de 8 MB y las metricas de divergencia KL, lo que permite a investigadores reproducir o generar sus propias builds y medir el impacto de la cuantizacion.
- Prototipado de pipelines de generacion de texto en ingles: al ser un modelo de 4B con contexto de 32.768 tokens, sirve para tareas de resumen, extraccion o generacion sobre documentos largos en ingles en una sola GPU consumer.
- Integracion en aplicaciones de escritorio: el autor mantiene LLMTray (macOS y Windows) para chat local y servicio de API compatible con OpenAI, escenario donde estas builds GGUF encajan directamente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) para las cuantizaciones; la model card indica explicitamente que no se ejecutaron benchmarks sobre los ficheros cuantizados y que las puntuaciones de NVIDIA corresponden al BF16. Si se proporcionan mediciones de calidad de cuantizacion frente al GGUF BF16 de NVIDIA con `llama-perplexity --kl-divergence` sobre 20 x 1024 tokens de wikitext-2 test y de la biblioteca estandar de Python:

| Fichero | Loops | Cambio PPL texto / codigo | KL texto / codigo | Mismo token top texto / codigo |
|---|---|---|---|---|
| Q8_0 | 4 | +0,4 % / +0,1 % | 0,0012 / 0,0007 | 98,3 % / 99,1 % |
| Q8_0 | 2 | +0,3 % / +0,1 % | 0,0011 / 0,0007 | 98,3 % / 99,0 % |
| Q6_K-jang | 4 | +0,3 % / +0,0 % | 0,0020 / 0,0013 | 97,7 % / 98,8 % |
| Q6_K-jang | 2 | +0,3 % / -0,0 % | 0,0021 / 0,0012 | 97,5 % / 98,9 % |
| Q4_K-jang | 4 | +0,6 % / +0,3 % | 0,0118 / 0,0061 | 94,9 % / 97,4 % |
| Q4_K-jang | 2 | +0,4 % / +0,2 % | 0,0111 / 0,0060 | 95,1 % / 97,3 % |
| Q4_K-small | 4 | +0,9 % / +0,6 % | 0,0207 / 0,0106 | 93,2 % / 96,8 % |
| Q4_K-small | 2 | +0,8 % / +0,6 % | 0,0209 / 0,0107 | 93,4 % / 96,7 % |

Velocidad medida en una NVIDIA DGX Spark, una peticion, tokens por segundo:

| | Q8_0 | Q6_K-jang | Q4_K-jang | Q4_K-small |
|---|---|---|---|---|
| 2 loops | 35 | 36 | 39 | 45 |
| 4 loops | 22 | 23 | 25 | 30 |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente el tamano del fichero mas el overhead de contexto. Entre 3,2 GB (Q4_K-small) y 4,6 GB (Q8_0) para los pesos, mas la cache KV para hasta 32.768 tokens de contexto.
- GPU recomendadas: el autor midio en una NVIDIA DGX Spark; no se especifican otras GPU concretas. Por tamano, cualquier GPU con 8 GB o mas de VRAM deberia poder cargar las variantes Q4 y Q6 con contexto moderado.
- Cabe en GPU consumer: si, en tarjetas de 8 GB o superiores para las cuantizaciones Q4 y Q6; Q8_0 (4,57 GB) tambien cabe en 8 GB con contexto reducido.
- Opciones de despliegue: llama.cpp (obligatorio por ahora, con la rama de NVIDIA o `shan18/llama.cpp`, rama `nemotron-academia`, revision `c7a2009584dce855eb7dece379010e89f1ceb521`). Stock llama.cpp, Ollama y LLMTray para Windows no pueden cargar estos ficheros hasta que se fusione el PR #32766. Ejemplo de servidor: `llama-server -m Dory2.0-4B-Q6_K-jang.gguf -ngl 99 -c 32768 -fa on --jinja --override-kv dory2.num_loops=int:2 --temp 1.0 --top-p 0.95`.
- Latencia y throughput estimados: 22 a 45 tokens/s en DGX Spark segun cuantizacion y numero de loops (ver tabla anterior); 4 loops reduce la velocidad aproximadamente un 35 % frente a 2 loops.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de modelos comparables de la misma categoria (4B, looped, GGUF). Como referencia estructural, las alternativas serian otros modelos de 4B en GGUF con licencia permisiva, pero no hay datos de rendimiento ni especificaciones de ellos en la fuente.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Dory2.0-4B-GGUF-jang-imatrix | 4,12 B | 32.768 | OpenMDW 1.1 | GGUF | Looped, 1-4 iteraciones por token |
| NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16 | 4,12 B | no disponible | OpenMDW 1.1 | BF16 GGUF (8,2 GB) | Modelo base sin cuantizar |
| Otros modelos de 4B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo soporta ingles; no hay capacidades multilingues declaradas.
- El modelo razona de forma extensa antes de responder (a menudo 1.000 a 3.000 tokens en preguntas simples), por lo que hay que dejar margen en el limite de tokens de salida.
- Con decodificacion greedy, `Q4_K-jang` repitio su respuesta final hasta el limite en uno de cuatro prompts de prueba; el autor recomienda mantener temperatura 1.0 y top-p 0.95.
- Requiere una rama especifica de llama.cpp (PR #32766 sin fusionar); stock llama.cpp, Ollama y LLMTray para Windows no cargan estos ficheros todavia.
- No se han ejecutado benchmarks de tareas sobre las cuantizaciones; las puntuaciones de calidad solo cubren perplejidad y divergencia KL.
- Riesgo de alucinacion no cuantificado en la informacion disponible; el modelo base es de 4B parametros y sus capacidades de razonamiento estan acotadas por ese tamano.
- Licencia OpenMDW 1.1: es la misma del modelo base; el autor remite al fichero LICENSE para los terminos, que no se detallan en la informacion proporcionada. Cualquier uso comercial debe verificarse contra esa licencia.
- El repositorio es una conversion de terceros, proporcionada "tal cual" sin garantia; IPSupport LLC no entreno el modelo y no se responsabiliza de sus salidas.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validacion de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Dory2.0-4B-GGUF-jang-imatrix
- Modelo base BF16: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-BF16
- GGUF BF16 de NVIDIA: https://huggingface.co/nvidia/NVIDIA-Nemotron-Labs-Dory2.0-4B-GGUF
- PR de llama.cpp para Dory 2.0: https://github.com/ggml-org/llama.cpp/pull/32766
- Rama de llama.cpp usada: https://github.com/shan18/llama.cpp/tree/nemotron-academia
- LLMTray: https://www.ipsupport.us/llmtray/
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
