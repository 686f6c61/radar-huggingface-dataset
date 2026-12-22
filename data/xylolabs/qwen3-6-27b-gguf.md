# Xylolabs/Qwen3.6-27B-GGUF

## Resumen

Xylolabs/Qwen3.6-27B-GGUF es una coleccion de pesos cuantizados en formato GGUF del modelo de texto Qwen/Qwen3.6-27B, publicada por Xylolabs para su ejecucion con llama.cpp. El repositorio incluye el modelo de texto y dos proyectores de vision opcionales, lo que permite habilitar entrada de imagenes en las cuantizaciones Q8_0 y Q6_K mediante el parametro `--mmproj`. Las cuantizaciones van desde IQ1_S (7,15 GB) hasta Q8_0 (28,6 GB), cubriendo desde GPUs de consumo hasta aceleradores de 48 GB.

El modelo base tiene 26.895.998.464 parametros (unos 26,9 mil millones) y esta orientado a generacion de texto conversacional, con soporte declarado para ingles y coreano. La relevancia de esta publicacion reside en la matriz de fidelidad publicada por el autor: cada cuantizacion incluye metricas de divergencia KL y acuerdo top-1 frente a los pesos BF16 de referencia, tanto en WikiText-2 como en un conjunto held-out, lo que permite elegir el compromiso entre tamano y perdida de calidad con datos medidos en lugar de estimaciones.

La licencia es Apache 2.0, lo que facilita el uso comercial y la redistribucion. El repositorio acumula 21.044 descargas y ocupa 210,3 GB en total, reflejo del numero de variantes publicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalles de capas y atencion no disponibles en la informacion proporcionada) |
| Parametros totales | 26.895.998.464 (aproximadamente 26,9 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K con 24-32 GB de memoria; 128K con 48 GB (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_NL, Q4_K_S, Q3_K_M, IQ3_S, IQ3_XXS, Q2_K, IQ2_M, IQ2_S, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | en, ko |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (libreria gguf, compatible con llama.cpp) |

## Arquitectura y entrenamiento

No se dispone de informacion detallada sobre la arquitectura interna del modelo base Qwen/Qwen3.6-27B en la documentacion proporcionada: no se especifican el numero de capas, la dimension del modelo, el tipo de atencion ni si emplea tecnicas como atencion lineal o decodificacion especulativa. La model card menciona que la variante Q4_K_M no incluye capa MTP (multi-token prediction), lo que sugiere que el modelo base dispone de dicha capa en otras configuraciones, pero no se detalla su funcionamiento.

Tampoco hay datos sobre el corpus de entrenamiento, el numero de tokens procesados ni si se aplicaron fases de RLHF o DPO. Lo que si documenta el autor es el proceso de cuantizacion: los pesos de referencia eran BF16, y las variantes se generaron con cuantizacion por importancia (imatrix, etiqueta presente en el repositorio) y, en el caso de Q8_0, con block OBS/GPTQ segun el changelog del 7 de diciembre de 2026. El 2 de diciembre de 2026 se reemplazo Q4_K_M y se publico su matriz de importancia.

## Capacidades

- Generacion de texto conversacional en ingles y coreano.
- Razonamiento y generacion de codigo: el modelo base pertenece a la familia Qwen3.6, orientada a tareas de generacion y razonamiento, aunque no se detallan capacidades especificas en la informacion disponible.
- Modo de razonamiento controlable: la instruccion de ejemplo usa `--reasoning off`, lo que indica que el modelo admite etiquetas think y un interruptor para activar o desactivar el razonamiento extendido.
- Vision: las cuantizaciones Q8_0 y Q6_K pueden combinarse con dos proyectores de vision opcionales pasados mediante `--mmproj`, habilitando entrada de imagenes.
- Soporte de plantillas de chat mediante `--jinja` en llama.cpp.
- Compatibilidad con endpoints: el repositorio incluye la etiqueta `endpoints_compatible`, lo que indica que puede servirse a traves de APIs compatibles.
- Tool calling y uso como agente: no disponible en la informacion proporcionada.
- Capacidades de audio: no disponible.

## Casos de uso

- Asistente conversacional local en ingles o coreano: el modelo puede desplegarse con llama.cpp en una estacion de trabajo con GPU de 24 GB usando Q4_K_M (16,8 GB) y una ventana de 32K tokens, suficiente para conversaciones multi-turno con historial extenso sin salir del equipo.
- Analisis de documentos e imagenes en local: con Q6_K (22,4 GB) o Q8_0 (28,6 GB) mas el proyector de vision, se pueden procesar capturas, diagramas o documentos escaneados y generar descripciones o respuestas sobre su contenido sin enviar datos a servicios externos.
- Generacion de codigo en entornos con requisitos de privacidad: al ser Apache 2.0 y ejecutarse con llama.cpp, puede integrarse en estaciones de desarrollo aisladas donde no se permite el acceso a APIs en la nube, usando Q5_K_M (19,2 GB) como compromiso entre calidad y memoria.
- Servidor de inferencia con contexto largo: en un acelerador de 48 GB, Q8_0 con 128K de contexto permite tareas de resumen de documentos extensos, analisis de repositorios completos o conversaciones con historial muy largo, con una fidelidad top-1 del 98,87 % frente a BF16 en held-out.
- Evaluacion de cuantizaciones para produccion: la tabla de KL y top-1 publicada permite a un equipo decidir que variante desplegar segun el presupuesto de memoria; por ejemplo, IQ4_NL (15,8 GB, 94,18 % top-1 held-out) frente a Q4_K_M (16,8 GB, 95,51 %) para GPUs de 16 GB.
- Despliegue en hardware de consumo: IQ3_XXS (11,2 GB) o Q2_K (10,7 GB) caben en GPUs de 12 GB, utiles para prototipado y pruebas de concepto donde la fidelidad del 83-87 % top-1 es aceptable.
- Traduccion y atencion al cliente bilingue ingles-coreano: el soporte declarado de ambos idiomas y la ventana de 32K permiten gestionar conversaciones con contexto amplio en un centro de soporte con requisitos de soberania de datos.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de cuantizacion frente a los pesos BF16 de referencia (divergencia KL y acuerdo top-1 en WikiText-2 y en un conjunto held-out). No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Q8_0 | 28,596 GB | 0,002932 | 98,770 % | 0,000940 | 98,873 % |
| Q6_K | 22,431 GB | 0,005024 | 97,873 % | 0,002893 | 97,833 % |
| Q5_K_M | 19,219 GB | 0,008608 | 96,941 % | 0,006594 | 97,157 % |
| Q4_K_M | 16,817 GB | 0,015047 | 95,569 % | 0,019468 | 95,510 % |
| IQ4_NL | 15,802 GB | 0,025565 | 94,093 % | 0,029174 | 94,176 % |
| Q4_K_S | 15,586 GB | 0,025950 | 94,343 % | 0,028311 | 94,618 % |
| Q3_K_M | 13,301 GB | 0,064062 | 89,877 % | 0,082064 | 90,137 % |
| IQ3_S | 12,419 GB | 0,071541 | 89,892 % | 0,092404 | 89,461 % |
| IQ3_XXS | 11,186 GB | 0,104523 | 86,946 % | 0,138226 | 87,020 % |
| Q2_K | 10,712 GB | 0,157420 | 83,627 % | 0,214781 | 82,990 % |
| IQ2_M | 10,005 GB | 0,175375 | 83,074 % | 0,228335 | 82,167 % |
| IQ2_S | 9,363 GB | 0,262097 | 79,549 % | 0,301953 | 79,922 % |
| IQ2_XXS | 8,433 GB | 0,338402 | 75,951 % | 0,401169 | 75,667 % |
| IQ1_M | 7,631 GB | 0,636677 | 66,853 % | 0,692522 | 68,480 % |
| IQ1_S | 7,150 GB | 0,883643 | 61,284 % | 0,920365 | 62,529 % |

El repositorio incluye ademas un archivo BENCHMARKS.md con comparativas frente a cuantizaciones rivales, no disponible en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 7,15 GB (IQ1_S) y 28,6 GB (Q8_0) solo para los pesos; hay que anadir la memoria del contexto KV y del proyector de vision si se usa.
- Configuraciones recomendadas por el autor:
  - 24 GB de memoria: Q4_K_M (16,8 GB) con contexto de 32K.
  - 32 GB de memoria: Q6_K (22,4 GB) con contexto de 32K.
  - 48 GB de memoria: Q8_0 (28,6 GB) con contexto de 128K.
- GPU recomendadas: no se indican modelos concretos en la informacion proporcionada; por capacidad de memoria, Q4_K_M encaja en GPUs de 24 GB (por ejemplo, RTX 3090, RTX 4090 o A5000), Q6_K en GPUs de 32 GB o en configuraciones multi-GPU, y Q8_0 con 128K en aceleradores de 48 GB (por ejemplo, A6000, L40S o A40).
- Cabe en GPU de consumo: si, con cuantizaciones de Q4_K_M hacia abajo en GPUs de 16-24 GB; IQ3_XXS (11,2 GB) y Q2_K (10,7 GB) caben en GPUs de 12 GB.
- Opciones de despliegue: llama.cpp (build concreto enlazado por el autor o posterior), llama-cli, y servidores compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere soporte en plataformas de endpoints gestionados.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento en tareas de modelos comparables en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad.

| Modelo | Parametros | Contexto | Licencia | Formato / disponibilidad |
|---|---|---|---|---|
| Xylolabs/Qwen3.6-27B-GGUF | 26,9 B | 32K (24-32 GB) / 128K (48 GB) | Apache 2.0 | GGUF en Hugging Face, 15 cuantizaciones |
| Qwen/Qwen3.6-27B (modelo base) | 26,9 B | no disponible | Apache 2.0 (segun el repo derivado) | Pesos originales en Hugging Face |
| Alternativas de ~27 B en GGUF | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada; al ser un modelo entrenado principalmente en ingles y coreano, es previsible un rendimiento inferior en castellano y otros idiomas no declarados.
- Riesgo de alucinacion: no se documenta ninguna evaluacion especifica; como modelo generativo de ~27 B, debe asumirse riesgo de alucinacion en tareas factuales y verificarse las salidas en produccion.
- Limitaciones de contexto: la ventana de 128K solo se indica para Q8_0 en 48 GB; con 24-32 GB el contexto recomendado es de 32K. Las cuantizaciones por debajo de Q3_K_M pierden entre un 10 % y un 38 % de acuerdo top-1 frente a BF16, lo que puede degradar tareas de razonamiento y codigo.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion con atribucion y conservacion del aviso de licencia; el autor indica que el archivo LICENSE esta incluido en el repositorio.
- Caveats para produccion: la variante Q4_K_M no incluye capa MTP; el soporte de vision requiere Q8_0 o Q6_K mas un proyector `--mmproj`; el changelog muestra reconstrucciones recientes de Q8_0 (7 de diciembre de 2026) y Q4_K_M (2 de diciembre de 2026), por lo que conviene fijar la revision del archivo para garantizar reproducibilidad.
- El repositorio tiene 0 likes y 21.044 descargas: es una publicacion de terceros sobre el modelo de Qwen, no una version oficial del equipo de Qwen, por lo que la calidad de las cuantizaciones depende del proceso documentado por Xylolabs.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-27B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Guia de ejecucion de Model Zoo: https://modelzoo.xylolabs.com/m/qwen3.6-27b-gguf/
- llama.cpp (build enlazado por el autor): https://github.com/ggml-org/llama.cpp/tree/cd959bae99ff4bed22bef2604f45241c09bbb8c8
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de Xylolabs (referenciado en los assets de la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md (referenciado en la model card): ./BENCHMARKS.md dentro del repositorio
