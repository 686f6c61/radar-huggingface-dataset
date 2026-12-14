# Xylolabs/KV1-1.2B-MLX-4bit

## Resumen

KV1-1.2B-MLX-4bit es una cuantizacion a 4 bits en formato MLX de KV1-1.2B, un modelo de lenguaje conversacional de aproximadamente 1.200 millones de parametros desarrollado por klein-ml y publicado por Xylolabs. El modelo original deriva de LiquidAI/LFM2.5-1.2B-Instruct y se ha sometido a un entrenamiento con reconocimiento de cuantizacion (QAT) especificamente orientado a una cache KV de 2 bits. Esta version de Xylolabs aplica la conversion a MLX y la cuantizacion de pesos a 4 bits, dando como resultado un checkpoint de 0,659 GB.

La relevancia de esta ficha radica en dos aspectos. Primero, permite ejecutar un modelo conversacional de 1.2B en hardware de consumo con requisitos de memoria muy bajos, lo que facilita su despliegue en portatiles y estaciones de trabajo modestas. Segundo, la publicacion incluye un estudio comparativo detallado de divergencia KL y acuerdo top-1 frente a la referencia BF16, lo que permite evaluar con rigor la perdida de calidad de cada formato de cuantizacion.

El modelo esta pensado para generacion de texto y conversacion, con una ventana de contexto de 32K tokens segun la tabla de hardware de la model card. La licencia LFM Open License v1.0 impone condiciones de uso comercial ligadas al volumen de ingresos del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia LFM2, derivado de LiquidAI/LFM2.5-1.2B-Instruct) |
| Parametros totales | aproximadamente 1.2B (segun el nombre del modelo; recuento no verificado) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K tokens (segun tabla de hardware de la model card) |
| Tipos de cuantizacion | 4 bits (MLX); existen variantes GGUF BF16, Q2_K, Q3_K_M, IQ4_XS, Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 y MLX 8 bits del mismo autor |
| Idiomas soportados | no disponible |
| Licencia | LFM Open License v1.0 (licensor: Liquid AI, Inc.; uso comercial permitido con ingresos anuales inferiores a 10 M USD) |
| Formato de pesos | safetensors en formato MLX (tamano del repo: 0,7 GB) |

## Arquitectura y entrenamiento

El modelo base KV1-1.2B procede de LiquidAI/LFM2.5-1.2B-Instruct, un transformer de la familia LFM2 orientado a instrucciones y conversacion. La innovacion tecnica destacable es el entrenamiento con reconocimiento de cuantizacion (QAT) especificamente disenado para una cache KV de 2 bits, lo que reduce el coste de memoria asociado al contexto largo. Esta version de Xylolabs aplica sobre ese checkpoint la conversion a MLX y la cuantizacion de pesos a 4 bits.

Un detalle importante es que mlx-lm estandar no implementa la cache KV de 2 bits del checkpoint original; al ejecutar estos pesos, mlx-lm utiliza sus propios tipos de cache. Para aprovechar la cache de 2 bits es necesario el runtime especifico descrito en la model card de klein-ml. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado text-generation y la etiqueta conversational.
- Instruccion y seguimiento de instrucciones, heredado de la variante Instruct del modelo base.
- Contexto de 32K tokens, adecuado para conversaciones largas y documentos extensos.
- Capacidad de ejecucion en Apple silicon mediante MLX y en Linux con CUDA 12 mediante mlx-lm.
- Soporte de cuantizacion agresiva con perdida de calidad medida y documentada.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, agentes o modo de razonamiento explicito.

## Casos de uso

- Asistente conversacional local en portatil: con 0,659 GB de pesos, el modelo cabe holgadamente en la memoria unificada de un Mac moderno y permite conversaciones multi-turno con contexto de hasta 32K tokens sin conexion a la nube.
- Prototipado rapido de chatbots: el formato MLX y la instalacion via `mlx-lm` permiten levantar un endpoint de generacion en pocos minutos para validar flujos conversacionales antes de escalar a modelos mayores.
- Generacion de texto en dispositivos con recursos limitados: su tamano reducido lo hace adecuado para aplicaciones de escritorio, demos y entornos de desarrollo donde no hay GPU dedicada.
- Evaluacion de tecnicas de cuantizacion: el estudio comparativo de divergencia KL y acuerdo top-1 frente a BF16 lo convierte en un banco de pruebas util para investigar el impacto de la cuantizacion en modelos pequenos.
- Procesamiento de documentos de longitud media: la ventana de 32K tokens permite resumir o extraer informacion de articulos y transcripciones sin truncar en exceso.
- Educacion y experimentacion: al ser un modelo pequeno con licencia abierta condicionada, sirve para ensenar fundamentos de inferencia, cuantizacion y despliegue en MLX.

## Benchmarks y rendimiento

La model card publica metricas de fidelidad de cuantizacion (divergencia KL media y acuerdo top-1) frente a la referencia BF16 del propio formato, sobre fragmentos de 512 tokens de WikiText-2, texto de chat y texto reservado. No se publican resultados de benchmarks de tareas estandar como MMLU, HumanEval o GSM8K.

| Formato | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Xylolabs MLX 4-bit | 0,659 GB | 0,104739 | 82,402% | 0,067397 | 88,000% | 0,099935 | 82,941% |
| Xylolabs GGUF BF16 | 2,343 GB | 0,000045 | 99,598% | 0,000032 | 99,725% | 0,000038 | 99,745% |
| Xylolabs GGUF Q2_K | 0,483 GB | 0,489100 | 65,603% | 0,364506 | 73,882% | 0,530517 | 65,275% |
| Xylolabs GGUF Q3_K_M | 0,600 GB | 0,121888 | 81,426% | 0,081154 | 87,588% | 0,118618 | 83,118% |
| Xylolabs GGUF IQ4_XS | 0,663 GB | 0,047491 | 88,235% | 0,033110 | 91,608% | 0,047569 | 88,451% |
| Xylolabs GGUF Q4_K_S | 0,700 GB | 0,035893 | 89,833% | 0,024449 | 92,559% | 0,034045 | 90,686% |
| Xylolabs GGUF Q4_K_M | 0,731 GB | 0,032203 | 90,147% | 0,022258 | 93,127% | 0,030316 | 91,176% |
| Xylolabs GGUF Q5_K_M | 0,843 GB | 0,009376 | 94,716% | 0,006321 | 96,275% | 0,009376 | 94,853% |
| Xylolabs GGUF Q6_K | 0,963 GB | 0,004100 | 96,446% | 0,002398 | 97,892% | 0,003592 | 96,902% |
| Xylolabs GGUF Q8_0 | 1,246 GB | 0,000844 | 98,402% | 0,000539 | 99,039% | 0,000835 | 98,333% |
| Xylolabs MLX 8-bit | 1,244 GB | 0,001219 | 98,020% | 0,000999 | 98,618% | 0,001056 | 98,137% |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 0,66 GB solo para los pesos en 4 bits; hay que sumar la memoria de la cache KV y del runtime, por lo que en la practica conviene reservar al menos 2-4 GB.
- GPU recomendadas segun la model card: RTX 4090, RTX 3090 (24 GB), RTX 5090 (32 GB), RTX 6000 Ada o 2 x 24 GB (48 GB), H100 (80 GB), RTX PRO 6000 Blackwell (96 GB), DGX Spark (128 GB unificada), Mac Studio M5 Max (128 GB unificada), H200 (141 GB), B200 (192 GB), Mac Studio M5 Ultra (256 GB y 512 GB unificada) y B300 (288 GB).
- Cabe en GPU de consumo: si, con amplio margen; el checkpoint de 0,659 GB es compatible con cualquier GPU moderna con al menos unos pocos GB de VRAM.
- Opciones de despliegue: mlx-lm 0.32.2 o superior (`mlx_lm.generate`), tanto en Apple silicon como en Linux con CUDA 12 mediante `mlx-lm[cuda12]`. Para la cache KV de 2 bits se requiere el runtime especifico descrito en la model card de klein-ml.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| KV1-1.2B-MLX-4bit (este) | aprox. 1,2B | 32K | LFM Open License v1.0 | MLX 4 bits en Hugging Face |
| KV1-1.2B-GGUF (mismo autor) | aprox. 1,2B | 32K | LFM Open License v1.0 | GGUF en varios niveles de cuantizacion |
| KV1-1.2B-MLX-8bit (mismo autor) | aprox. 1,2B | 32K | LFM Open License v1.0 | MLX 8 bits en Hugging Face |
| LiquidAI/LFM2.5-1.2B-Instruct (modelo origen) | aprox. 1,2B | no disponible | LFM Open License v1.0 | Pesos originales en Hugging Face |

No se dispone de datos de rendimiento en tareas estandar para comparar con modelos de otras familias de tamano similar; la comparativa se limita a las variantes del mismo modelo publicadas por Xylolabs y al modelo origen.

## Limitaciones y advertencias

- La cuantizacion a 4 bits introduce una perdida notable de fidelidad: divergencia KL de 0,104739 y acuerdo top-1 del 82,402% en WikiText-2, frente a valores practicamente nulos en BF16. En texto de chat el acuerdo top-1 sube al 88,000%, pero sigue siendo inferior al de formatos de mayor precision como IQ4_XS, Q4_K_S o Q4_K_M.
- mlx-lm estandar no implementa la cache KV de 2 bits del checkpoint; se ejecuta con los tipos de cache propios de mlx-lm, por lo que el beneficio de memoria del entrenamiento QAT no se aprovecha sin el runtime especifico.
- La licencia LFM Open License v1.0 restringe el uso comercial a organizaciones con ingresos anuales inferiores a 10 millones de USD; es imprescindible revisar los terminos antes de un despliegue en produccion.
- No se documentan idiomas soportados, sesgos conocidos ni tasas de alucinacion; al tratarse de un modelo de 1.2B, es esperable una capacidad limitada de razonamiento complejo y mayor propension a errores factuales que modelos de mayor tamano.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.
- No se documentan capacidades de tool calling, agentes, vision o audio, por lo que no deben asumirse en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit
- Modelo base: https://huggingface.co/klein-ml/KV1-1.2B
- Modelo origen: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Variante GGUF del mismo autor: https://huggingface.co/Xylolabs/KV1-1.2B-GGUF
- Variante MLX 8 bits del mismo autor: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-8bit
- Datos de precision: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit/blob/main/accuracy-by-size.csv
- Benchmarks completos: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/KV1-1.2B-MLX-4bit/blob/main/NOTICE
- Repositorio de herramientas del autor: https://github.com/XylolabsInc/tensix-bfp-gptq
