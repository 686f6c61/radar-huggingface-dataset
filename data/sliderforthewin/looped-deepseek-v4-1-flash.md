# sliderforthewin/Looped-DeepSeek-V4.1-Flash

## Resumen

Looped-DeepSeek-V4.1-Flash es un adaptador de bucle recurrente (recurrent-depth) de 35,4 millones de parametros que se acopla sobre las 12 capas decoder intermedias (L24-L35, con coda L36-L39) del modelo congelado DeepSeek-V4.1-Flash-1017, un transformer de 552B parametros. Lo desarrolla el usuario sliderforthewin y se distribuye bajo licencia MIT. El adaptador anade un segundo pase recurrente sobre el bloque central, mas una tecnica de decodificacion contrastiva llamada LoopCD, para mejorar la precision en tareas de codigo sin reentrenar el modelo base.

El problema que resuelve es doble: por un lado eleva la precision de codigo en LiveCodeBench v6 del modelo completo en precision nativa (de 75,8% a 84,8% en el conjunto de 33 problemas medios y dificiles), y por otro rescata la calidad de la inferencia cuantizada a 1,75 bits en Apple Silicon, llevandola del 57,6% al 75,8%, es decir, paridad exacta con la nube en precision completa. Ademas reduce los tokens de razonamiento (etiquetas think) en un 27%, lo que compensa el coste del pase extra.

El modelo es relevante porque demuestra que un adaptador diminuto (0,0064% del tamano del modelo base) puede recuperar capacidad de razonamiento perdida por cuantizacion agresiva y mejorar el rendimiento en codigo, con soporte tanto para vLLM en CUDA como para el runtime sushi en Apple Silicon. El repo ocupa 0,6 GB e incluye varios checkpoints entrenados a distintos pasos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador de bucle recurrente (looped transformer) sobre transformer decoder congelado; LoopCD (contrastive decoding) |
| Parametros totales | 35,4 M en el adaptador; modelo base DeepSeek-V4.1-Flash-1017 de 552B |
| Parametros activos | no disponible |
| Longitud de contexto | 36.864 tokens (ctx-size configurado); benchmark con limite de 32.768 tokens |
| Tipos de cuantizacion | MXFP4 (base oficial), STQ 1,75 bpw y STQ 2,7 bpw para Apple Silicon; FP32 y BF16 para el adaptador |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (entry.safetensors, core/, coda/); compatible con MLX y vLLM |

## Arquitectura y entrenamiento

El adaptador se inserta sobre 12 capas decoder intermedias (L24-L35) del modelo base congelado, con una coda en L36-L39. Aplica un bucle recurrente de profundidad configurable (loop=2 o loop=3) que reejecuta el bloque central, y opcionalmente LoopCD-Hidden, una decodificacion contrastiva con un coeficiente omega (0,0 o 0,3) y referencia al paso previo. El adaptador pesa aproximadamente 135 MiB en FP32 y 71 MB en BF16. No se detalla en la informacion disponible el numero de tokens de entrenamiento ni la composicion del dataset, aunque se mencionan checkpoints entrenados a 200, 225, 250 y 300 pasos sobre distintas bases (MXFP4 oficial y STQ 1,75 bpw).

La innovacion principal es el acoplamiento de profundidad recurrente sobre un modelo congelado: no se reentrena el modelo base, solo el adaptador, y se obtiene una mejora en razonamiento de codigo a cambio de un pase adicional por las capas centrales. La integracion con vLLM se realiza mediante un plugin sin fork (vllm_loop) y con Apple Silicon a traves de sushi (PR #280). Los benchmarks se ejecutan con effort high y un limite de 32.768 tokens.

## Capacidades

- Generacion de codigo y razonamiento de codigo, con mejora medida en LiveCodeBench v6.
- Razonamiento multi-paso con cadenas de pensamiento largas (etiquetas think), con reduccion del 27% en tokens de razonamiento.
- Recuperacion de precision en inferencia cuantizada a 1,75 bits en Apple Silicon.
- Soporte de decodificacion contrastiva (LoopCD) configurable por coeficiente omega.
- Despliegue en CUDA mediante vLLM con tensor parallelism y en Apple Silicon mediante sushi.
- Capacidades multilingues: no disponible.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Vision o audio: no disponible.

## Casos de uso

- Generacion de codigo en produccion sobre GPU: el adaptador eleva la precision en LiveCodeBench v6 de 75,8% a 84,8% en el conjunto medio y dificil, por lo que resulta adecuado para pipelines de generacion de codigo donde se requiere maxima precision y se dispone de 4 u 8 GPU de 80-141 GB.
- Inferencia local en Mac de alta memoria: con sushi y cuantizacion STQ 1,75 bpw, el adaptador lleva la precision de 57,6% a 75,8%, igualando la nube en precision completa, lo que permite trabajar con codigo en equipos de 48 GB a 512 GB sin conexion.
- Resolucion de problemas de codigo de cadena larga: en los 4 problemas de prueba larga (20k+ tokens) alcanza 100% de acierto, util para pruebas de demostracion formal o razonamiento extenso.
- Reduccion de coste de inferencia: al recortar un 27% los tokens de razonamiento, compensa el pase extra del bucle y reduce el coste por respuesta en servicios de codigo.
- Evaluacion reproducible de modelos cuantizados: el kit de evaluacion permite comparar precision entre configuraciones (1 pase, 2 pases, con y sin LoopCD) sobre el mismo conjunto de problemas.
- Despliegue en DGX Spark o clusters pequenos: soporta 4 u 8 DGX Sparks fusionados con Ray y 200 GbE, lo que facilita servir el modelo en infraestructura de laboratorio.
- Investigacion sobre adaptadores recurrentes: al ser un adaptador pequeno y de licencia MIT, sirve como base para experimentar con profundidad recurrente sobre modelos congelados.

## Benchmarks y rendimiento

Resultados en LiveCodeBench v6 con effort high y limite de 32.768 tokens:

| Split | Stock 1,75-bit Mac (1p) | Looped 1,75-bit Mac (2p+CD, r5a-000250) | Stock FP (1p) | Looped FP (2p, r5a-000300) | Looped FP (2p+CD, r5a-000300) | Looped FP (3p, r5a-000300) |
|---|---:|---:|---:|---:|---:|---:|
| 33 medios y dificiles | 57,6% (19/33) | 75,8% (25/33) | 75,8% (25/33) | 84,8% (28/33) | 81,8% (27/33) | 81,8% (27/33) |
| 13 mas dificiles (R13) | 30,8% (4/13) | 53,8% (7/13) | 61,5% (8/13) | 84,6% (11/13) | 69,2% (9/13) | 69,2% (9/13) |
| 20 estratificados | 75,0% (15/20) | 75,0% (15/20) | 75,0% (15/20) | 80,0% (16/20) | 80,0% (16/20) | 80,0% (16/20) |
| 4 cadena larga | 25,0% (1/4) | 100,0% (4/4) | 100,0% (4/4) | 100,0% (4/4) | no disponible | no disponible |

El checkpoint r4bp-000200 sobre base STQ 1,75 bpw obtiene 66,7% (22/33 estricto) y 69,7% (lenient) en el conjunto completo, con 3/4 estricto y 4/4 lenient en el split de 4 problemas de cadena larga.

## Requisitos de hardware

- VRAM para el adaptador: aproximadamente 135 MiB en FP32 o 71 MB en BF16, adicional a la del modelo base.
- GPU para precision completa en CUDA: 4 GPU de al menos 94 GB (RTX PRO 6000 Blackwell 96GB, H100 NVL 94GB, H200 141GB, B200) o 8 H100 de 80 GB con TP=8; tambien 4 u 8 DGX Sparks fusionados.
- Apple Silicon: Macs de 48 GB a 512 GB con macOS 26.2 o superior, usando sushi con STQ 1,75 bpw o 2,7 bpw.
- Consumer GPU: no se indica compatibilidad con GPU de consumo para el modelo base de 552B; el adaptador por si solo no es utilizable sin el base.
- Despliegue: vLLM >= 0.34.1rc1 nightly con el plugin vllm_loop en CUDA; sushi en Apple Silicon; instaladores de un solo comando para ambas plataformas.
- Latencia y throughput: no disponible; se menciona que el bucle reduce un 27% los tokens think y un 5% los pases de capa por respuesta, pero sin cifras absolutas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | LiveCodeBench v6 (33) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped-DeepSeek-V4.1-Flash (FP, 2p) | 552B + 35,4M adaptador | 36.864 | 84,8% | MIT | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (stock FP) | 552B | no disponible | 75,8% | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1017 (stock 1,75-bit Mac) | 552B | no disponible | 57,6% | no disponible | Hugging Face |
| DeepSeek-V4.1-Flash-1017 STQ 2,7 bpw | 552B | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de benchmarks de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- El adaptador no es autonomo: requiere el modelo base DeepSeek-V4.1-Flash-1017 y su tokenizer y runtime especificos.
- La mejora en precision completa se mide solo en LiveCodeBench v6; no hay datos de MMLU, HumanEval, GSM8K ni otros benchmarks.
- La configuracion optima depende del checkpoint y del destino: r5a-000300 para vLLM en precision completa, r5a-000250 para sushi a 1,75 bpw; usar la combinacion incorrecta puede reducir el rendimiento.
- El bucle de 3 pases no mejora sobre 2 pases en los datos disponibles (81,8% frente a 84,8%), por lo que el pase extra no siempre compensa.
- Riesgo de alucinacion: no evaluado en la informacion disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados: no disponibles; no se garantiza un comportamiento multilingue.
- Requiere versiones muy concretas de software (vLLM nightly >= 0.34.1rc1, macOS 26.2+, sushi con soporte de bucle), lo que complica el despliegue en produccion.
- El modelo base tiene 552B parametros, por lo que el despliegue en precision completa exige hardware de centro de datos; la opcion consumer se limita a Macs de gran memoria con cuantizacion agresiva.
- La licencia MIT del adaptador no exime de verificar la licencia del modelo base para uso comercial.

## Enlaces

- Hugging Face: https://huggingface.co/sliderforthewin/Looped-DeepSeek-V4.1-Flash
- Blog tecnico: https://blog.tiltastech.com/projects/looped-deepseek-v41-recurrent-depth/
- Kit de evaluacion e instaladores: https://github.com/jasontitus/dsv41-loop-eval
- Trainer y plugin vLLM: https://github.com/jasontitus/mlx-stq-trainer
- Integracion sushi: https://github.com/beamivalice/sushi/pull/280
- Paper de referencia: arxiv:2610.02185
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017
- Base cuantizada STQ 1,75 bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-1.75bpw
- Base cuantizada STQ 2,7 bpw: https://huggingface.co/beamster/DeepSeek-V4.1-Flash-1017-Sushi-STQ-2.7bpw
