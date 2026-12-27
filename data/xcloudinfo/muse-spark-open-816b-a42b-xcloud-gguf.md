# xCloudinfo/Muse-Spark-Open-816B-A42B-xCloud-GGUF

## Resumen
Muse-Spark-Open-816B-A42B-xCloud (GGUF) es la version cuantizada en formato GGUF del modelo multimodal imagen-texto Muse Spark Open 816B-A42B, publicado por Meta en octubre de 2026. Lo que ofrece este repositorio de Hugging Face es la conversion realizada por xCloudinfo (yunshuo keji) a partir de los pesos bf16 oficiales, distribuida en seis niveles de cuantizacion GGUF (de Q8_0 a IQ2_M) junto con el codificador de vision en F16 (mmproj) y la matriz de importancia (imatrix) usada para cuantizar.

El modelo base es un transformer de mezcla de expertos (MoE) con 816.000 millones de parametros totales y 42.000 millones activos por token, con 8 de 256 expertos enrutados en cada paso, y soporte de vision mediante un encoder de imagenes. El contexto oficial es de 1 millon de tokens. Esta publicacion es relevante porque permite ejecutar en hardware local, mediante llama.cpp, un modelo de esta escala que en bf16 ocupa aproximadamente 1,6 TB. El nivel mas pequeno, IQ2_M, ocupa 274 GB y ha sido el unico cargado y medido en hardware real por el autor de la conversion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE; 8 de 256 expertos activos por token; incluye encoder de vision |
| Parametros totales | 816B (819.991.575.808 segun metadatos del Hub) |
| Parametros activos | 42B por token |
| Longitud de contexto | 1M oficial (solo se midio en 8.192 tokens) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, IQ2_M (GGUF) |
| Idiomas soportados | zh, en (con etiqueta traditional-chinese) |
| Licencia | Muse Model License (license: other) |
| Formato de pesos | GGUF (cuantizado); el base tiene bf16 safetensors |

## Arquitectura y entrenamiento
La arquitectura es un transformer de mezcla de expertos con 256 expertos por capa y enrutamiento a 8 por token, con 42B parametros activos sobre 816B totales. Incorpora un codificador de vision que se distribuye como archivo mmproj-F16.gguf y que es obligatorio cargar para entrada de imagen. La conversion a GGUF se realizo con `convert_hf_to_gguf.py` de llama.cpp (commit 471dec1, 2026-12-22), generando un intermedio bf16 de 38 fragmentos.

No se proporcionan datos de entrenamiento en la informacion disponible: no se indica numero de tokens, composicion del dataset ni si hubo RLHF o DPO. En cuanto a la cuantizacion, se genero una matriz de importancia con 465 segmentos de 512 tokens (corpus propio de preguntas y codigo en chino tradicional taiwanes) calculada con `llama-imatrix --rpc` distribuida en tres NVIDIA DGX Spark (GB10) durante unas 15 horas y 20 minutos. Los niveles Q6_K e inferiores usan dicha imatrix; Q8_0 no la usa.

## Capacidades
- Generacion de texto y razonamiento conversacional multirrol.
- Razonamiento matematico basico (el autor valida una multiplicacion 17x23).
- Comprension de imagenes mediante el encoder de vision (reconocimiento de formas, colores, posiciones y texto en imagen).
- Soporte de conversaciones en chino y en ingles.
- El modelo base oficial soporta lectura de audio y video, aunque esta version GGUF no los ha probado.
- Modo de razonamiento interno que consume aproximadamente 2.400 a 2.700 tokens antes de la respuesta (requiere `max_tokens` de 3.000 o mas).
- No se documenta en esta ficha soporte explicito de tool calling, function calling ni agentes multi-paso, dado que no aparece en la informacion proporcionada.

## Casos de uso
- Atencion al cliente en produccion: el modelo gestiona conversaciones largas apoyandose en su ventana de contexto de 1M tokens (aunque solo se midio 8.192) y responde en chino e ingles, adecuado para entornos multilingues de Asia oriental.
- Analisis de documentos con imagenes: dado que incluye mmproj-F16, puede procesar capturas, formularios o diagramas junto con texto, util en tareas de extraccion de informacion visual.
- Traduccion y comprension de chino tradicional taiwanes: la imatrix se calibro con corpus de taiwanes tradicional, lo que favorece el rendimiento en ese registro.
- Investigacion academica y evaluacion interna: permite reproducir inferencia multimodal en entornos con limitaciones de red o privacidad, ya que los pesos se ejecutan en local con llama.cpp.
- Despliegue offline en centros de datos con GPU profesionales: la cuantizacion IQ2_M permite operar en configuraciones con dos GPU de 48 GB y 212 GB de RAM, escenario habitual en computacion soberana.
- Aplicaciones de vision por ejemplo verificacion de etiquetas o lectura de carteles: el modelo demostro reconocimiento correcto de texto en imagen durante las pruebas del autor.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks exhaustivos en la informacion disponible. El autor declara explicitamente no haber medido perplejidad ni evaluaciones publicas. Unicamente se documentan cuatro pruebas cualitativas con IQ2_M en hardware real:

| Prueba | Resultado | Tiempo |
|---|---|---|
| Altura del Yushan y limites comarcales | 3.952 m; Nantou, Chiayi, Kaohsiung | 199 s |
| Duracion de trayecto 9:40-13:15 | 3 h 35 min | 140 s |
| 17 x 23 | 391 | 51 s |
| Descripcion de imagen (formas y texto) | Correcta | 169 s |

## Requisitos de hardware
- VRAM estimada: no disponible como numero unico, pero el autor indica que GPU mas RAM deben sumar aproximadamente 30 GB por encima del tamano del nivel elegido.
- Nivel IQ2_M (274 GB): probado con dos RTX 6000 Ada (48 GB cada una) y 212 GB de RAM; tras la carga las GPU ocuparon unos 93 GiB y el resto permanecio en memoria del sistema.
- Niveles superiores: Q8_0 (871,6 GB), Q6_K (675,1 GB), Q5_K_M (584,7 GB), Q4_K_M (499,6 GB) e IQ4_XS (441,1 GB) no se probaron por falta de hardware en el equipo del autor.
- En GPU de consumidor (por ejemplo RTX 4090 de 24 GB) el nivel IQ2_M no cabe: requiere al menos dos GPU de 48 GB o combinacion equivalente de VRAM y RAM.
- Opciones de despliegue: llama.cpp (commit 471dec1 o superior) con `llama-server` o `llama-cli`, compilado con CUDA; los fragmentos se cargan automaticamente especificando el primer shard.
- Latencia y throughput medidos para IQ2_M: 4,2-4,8 tokens/s de generacion; entre 0,3 tokens/s la primera vez en prompt y 3-11 tokens/s despues; carga inicial de aproximadamente 6,5 minutos.
- Cada archivo esta dividido en fragmentos de 48 GB maximos.

## Comparativa con modelos similares
No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (MoE de 800B con vision y cuantizacion GGUF en local) con datos verificables de parametros, contexto o rendimiento.

## Limitaciones y advertencias
- Riesgo de alucinacion no cuantificado: no se realizaron evaluaciones de perplejidad ni benchmarks publicos.
- Solo se ha cargado y medido el nivel IQ2_M; el resto de cuantizaciones no han sido probadas por el autor y podrian fallar en carga.
- Solo se valido el contexto en 8.192 tokens, pese a que el modelo oficial soporta 1M.
- El encoder de vision solo se probo con una imagen simple; las capacidades de audio y video del modelo base no se han probado en esta version GGUF.
- Idiomas limitados a chino e ingles; el resto de idiomas (incluido espanol) no estan documentados.
- Licencia restrictiva: distribucion con aviso y politica de uso (USE_POLICY.md), obligacion de etiquetar los productos con "Built with Muse Spark Open", y necesidad de notificar y firmar acuerdo con Meta si se ofrece como servicio gestionado en empresas con ingresos anuales superiores a 20 millones de USD.
- El autor de la conversion declina responsabilidad sobre las salidas.
- El modo de razonamiento consume muchos tokens previos a la respuesta (2.400-2.700); con `max_tokens` bajo la salida queda vacia.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/xCloudinfo/Muse-Spark-Open-816B-A42B-xCloud-GGUF
- Modelo base: https://huggingface.co/meta-models/Muse-Spark-Open-816B-A42B
- Repositorio de pesos bf16 intermedio: https://huggingface.co/unsloth/Muse-Spark-Open-816B-A42B
- Perfil del autor: https://hf.co/xCloudinfo
