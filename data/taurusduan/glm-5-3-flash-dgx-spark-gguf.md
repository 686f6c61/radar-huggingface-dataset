# taurusduan/GLM-5.3-Flash-DGX-Spark-GGUF

## Resumen

GLM-5.3-Flash-DGX-Spark-GGUF es una cuantización GGUF de tipo mixto del modelo base zai-org/GLM-5.3-Flash (licencia MIT), publicada por el usuario taurusduan con el objetivo de que el modelo quepa íntegramente en la memoria unificada de 128 GB de un único NVIDIA DGX Spark (GB10). El modelo base es un transformer de arquitectura MoE con 320.759.404.382 parámetros totales según los metadatos del Hub, y esta versión cuantizada ocupa 94,1 GB repartidos en 4 shards.

La cuantización es mixta: los expertos están almacenados en IQ2_XXS (58 %), IQ2_S (36 %), IQ3_XXS (3 %), Q2_K (2 %) y Q3_K (1 %) por bytes, con una media de 2,26 bits por peso, equivalente aproximada a IQ2_XS. Se conservan todos los expertos (sin poda) y se aplica decodificación especulativa mediante el bloque NextN propio del modelo. La ficha describe una build BETA medida en un DGX Spark alquilado el 7 de noviembre de 2026.

Su relevancia radica en que permite ejecutar un modelo MoE de más de 320.000 millones de parámetros en un único dispositivo de memoria unificada de 128 GB, algo que en GPUs convencionales requeriría varios aceleradores. Está orientado a inferencia local en inglés y japonés, con soporte para llama.cpp (arquitectura `glm5-next`) y para el motor Abyss.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base zai-org/GLM-5.3-Flash) |
| Parametros totales | 320.759.404.382 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la ficha (ejemplo de configuración con `--max-context 32768`) |
| Tipos de cuantizacion | Mixta: IQ2_XXS 58 %, IQ2_S 36 %, IQ3_XXS 3 %, Q2_K 2 %, Q3_K 1 % (por bytes); media 2,26 bits/peso |
| Idiomas soportados | en, ja |
| Licencia | MIT |
| Formato de pesos | GGUF (4 shards, 94,1 GB) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo Mixture of Experts con 320.759.404.382 parámetros totales. Esta versión GGUF no modifica la arquitectura: conserva todos los expertos de cada capa y aplica una cuantización mixta por tipo de tensor. Los expertos se distribuyen en cinco tipos de cuantización (IQ2_XXS, IQ2_S, IQ3_XXS, Q2_K y Q3_K) con una media de 2,26 bits por peso. La cuantización se generó con calibración tipo imatrix y se empaqueta en 4 shards de 94,1 GB en total, con sumas SHA256 incluidas en el repositorio.

El modelo incorpora un bloque NextN que actúa como drafter para decodificación especulativa: Abyss genera borradores con ese bloque y los verifica en una ventana batcheada, de modo que el resultado en tokens es idéntico al de la inferencia sin drafting. En el DGX Spark, el drafter NextN y la ventana de verificación batcheada están activados por defecto. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y japonés.
- Razonamiento y respuesta a preguntas de matemáticas (el ejemplo de la ficha consulta `17*23`).
- Decodificación especulativa con bloque NextN propio, activada por defecto en DGX Spark.
- Ejecución en llama.cpp con la arquitectura `glm5-next` (verificado con respuestas correctas en inglés y japonés sobre una RTX 5090).
- Servidor compatible con la API de chat completions (`/v1/chat/completions`) a través del servidor de Abyss.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito en la información disponible.

## Casos de uso

- Inferencia local de un MoE de 320.000 millones de parámetros en un único DGX Spark: el archivo completo cabe en los 128 GB de memoria unificada y deja margen para contexto, lo que permite desplegar el modelo sin clúster multi-GPU.
- Asistente conversacional en inglés y japonés: el modelo está etiquetado como conversacional y soporta ambos idiomas, por lo que puede atender diálogos multi-turno en entornos donde el japonés es idioma principal.
- Servicio HTTP compatible con clientes OpenAI: el servidor de Abyss expone `/v1/chat/completions`, de modo que se puede integrar en aplicaciones existentes que ya consuman esa API sin cambiar el cliente.
- Evaluación de calidad de cuantizaciones: la ficha publica métricas KL frente a UD-Q4_K_XL y frente a UD-IQ2_XXS, lo que permite usar este repositorio como referencia para comparar builds alternativos en la misma máquina.
- Despliegue en estaciones de trabajo con GPU de 32 GB y 96 GB de RAM: los mismos archivos están disponibles en el repositorio GLM-5.3-Flash-IQ2_XS-32G96G-GGUF, lo que facilita mover la misma build entre el DGX Spark y un PC con memoria dividida.
- Experimentación con decodificación especulativa: al incluir el bloque NextN y soporte en Abyss, sirve para medir el impacto del drafting en latencia sobre GB10 frente a la inferencia sin borradores.
- Ejecución con llama.cpp en GPUs de consumo: la ficha indica que la arquitectura `glm5-next` funciona en llama.cpp y se verificó en una RTX 5090, aunque no se midió en el Spark.

## Benchmarks y rendimiento

Calidad medida como KL frente a unsloth UD-Q4_K_XL (top-k log-probs, 14 secuencias de 1.024 tokens: 8 en inglés, 1 de código y 5 en japonés), con el motor Abyss y remedido el 8 de noviembre de 2026 manteniendo el sesgo de experto del router en F32:

| Modelo | Descarga | Expertos | KL (14 seqs) | KL japonés (5) | Mismo top token |
|---|---:|---:|---:|---:|---:|
| S1 (este repo) | 94,1 GB | todos | 0,2534 | 0,251 | 77,3 % |
| unsloth UD-IQ2_XXS (referencia) | 101,8 GB | todos | 0,2643 | 0,257 | 76,6 % |

Velocidad: la ficha cita 27,4 tok/s para IQ2_XS en un DGX Spark en la imagen destacada y describe una medición con prompt de 4K y mediana de 3 × 512 tokens en un DGX Spark alquilado (GB10, 128 GB de memoria unificada) con el presupuesto de memoria por defecto. La tabla comparativa de velocidad con y sin drafter NextN aparece truncada en la información proporcionada, por lo que no se reproducen sus cifras. La ficha indica que S1 lee aproximadamente un 8 % menos de bytes por token que UD-IQ2_XXS.

## Requisitos de hardware

- VRAM/memoria: 94,1 GB de pesos en 4 shards; en DGX Spark residen en los 128 GB de memoria unificada y dejan margen para contexto (la ficha estima unos 8 GB más de margen que UD-IQ2_XXS).
- GPU objetivo: un único NVIDIA DGX Spark (GB10, 128 GB de memoria unificada, aarch64, sm_121).
- Alternativa en PC: 32 GB de GPU + 96 GB de RAM con los mismos archivos (repositorio 32G96G) o 32 GB de GPU + 128 GB de RAM con la build IQ3_XXS de mayor calidad (127,9 GB).
- GPU de consumo: no cabe completo en una RTX 4090 ni en una RTX 5090 por tamaño; la ficha solo verifica que llama.cpp con arquitectura `glm5-next` responde correctamente en una RTX 5090, sin medir velocidad en Spark.
- Despliegue: motor Abyss (`strata` con backend CUDA, servidor `serve/server.py` en el puerto 8082) y llama.cpp (upstream `ac8e1694d` del 29 de octubre de 2026).
- Latencia/throughput: 27,4 tok/s citados para IQ2_XS en un DGX Spark; la tabla de velocidad con y sin drafter está truncada en la información disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Calidad (KL vs UD-Q4_K_XL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-DGX-Spark-GGUF (S1) | 320.759.404.382 totales | no disponible | 0,2534 (14 seqs) | MIT | GGUF, 94,1 GB |
| GLM-5.3-Flash-IQ2_XS-32G96G-GGUF | 320.759.404.382 totales | no disponible | mismos archivos que S1 | MIT | GGUF, 94,1 GB |
| GLM-5.3-Flash-IQ3_XXS-32G128G-GGUF | 320.759.404.382 totales | no disponible | no disponible (mayor calidad según la ficha) | MIT | GGUF, 127,9 GB |
| unsloth UD-IQ2_XXS (referencia) | 320.759.404.382 totales | no disponible | 0,2643 (14 seqs) | no disponible | GGUF, 101,8 GB |

## Limitaciones y advertencias

- Build BETA: medida en un DGX Spark alquilado el 7 de noviembre de 2026; el archivo puede ser reemplazado por una build mejor y el nombre de la carpeta cambiará en ese caso.
- La cuantización media de 2,26 bits por peso implica pérdida de calidad frente al modelo original; el KL de 0,2534 y el 77,3 % de coincidencia en el top token son indicadores de esa degradación.
- El sesgo de experto del router debe mantenerse en F32; una build previa de Abyss que lo redondeaba a BF16 dio métricas peores (S1 0,2706 frente a UD 0,2651) sin que cambiaran los archivos GGUF.
- Idiomas limitados a inglés y japonés; no se documenta soporte de otros idiomas.
- No se documentan capacidades de tool calling, agentes, visión ni modo de razonamiento explícito.
- El rendimiento depende del ancho de banda de memoria del DGX Spark (273 GB/s): la velocidad de decodificación escala con los bytes leídos por token.
- La verificación con llama.cpp se hizo en una RTX 5090 y no se midió en el Spark; el motor Abyss es la vía medida en GB10.
- Licencia MIT del modelo base y de esta cuantización: permite uso comercial, pero conviene revisar los términos del modelo base zai-org/GLM-5.3-Flash por si añaden condiciones adicionales.
- No se dispone de información sobre sesgos conocidos, tasa de alucinación ni límites de contexto máximos del modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/taurusduan/GLM-5.3-Flash-DGX-Spark-GGUF
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- Motor Abyss: https://github.com/zephel01/Abyss
- Guía DGX Spark de Abyss: https://github.com/zephel01/Abyss/blob/main/docs/DGX-SPARK.md
- Versión 32G96G: https://huggingface.co/zephel01/GLM-5.3-Flash-IQ2_XS-32G96G-GGUF
- Versión IQ3_XXS 32G128G: https://huggingface.co/zephel01/GLM-5.3-Flash-IQ3_XXS-32G128G-GGUF
- Formulario para reportar resultados de benchmarks: https://github.com/zephel01/Abyss/issues/new?template=bench.md&title=Bench:+GLM-5.3-Flash+DGX-Spark+S1+on+GB10
