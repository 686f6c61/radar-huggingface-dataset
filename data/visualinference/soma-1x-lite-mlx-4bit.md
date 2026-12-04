# VisualInference/Soma-1X-lite-MLX-4bit

## Resumen

Soma-1X-lite-MLX-4bit es una cuantizacion de 4 bits del modelo vision-lenguaje Soma-1X-lite de Amini, un fine-tune de Qwen3.5-2B (licencia Apache 2.0) especializado en parsing de documentos. Convierte la imagen de una pagina en bloques de layout en orden de lectura, con etiquetas, cajas delimitadoras, tablas en HTML y ecuaciones en LaTeX. El modelo original tiene 2.213.241.664 parametros y esta pensado para tareas de OCR, analisis de layout, reconocimiento de tablas y escritura manuscrita.

Esta build concreta, publicada por VisualInference, esta empaquetada en formato MLX para Apple Silicon y pensada para ejecutarse en mlx-vlm. Los pesos ocupan 1,60 GiB, lo que permite ejecutarla en cualquier Mac con 8 GB de memoria o mas. El modelo de lenguaje se cuantiza a 4 bits afines con grupos de 64, mientras que la torre de vision se mantiene en bf16 para preservar la lectura de texto pequeno.

La relevancia de esta ficha radica en que ofrece una alternativa ligera y ejecutable en hardware de consumo para pipelines de digitalizacion documental, con soporte declarado para 13 idiomas, incluidos varios idiomas africanos (suajili, yoruba, hausa, wolof, lingala, xhosa, afrikaans, kinyarwanda, chichewa, sango).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje basada en Qwen3.5-2B (transformer multimodal, vision tower + language model) |
| Parametros totales | 2.213.241.664 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits afines, grupos de 64 (modelo de lenguaje); torre de vision en bf16 |
| Idiomas soportados | en, fr, es, sw, yo, ha, wo, ln, xh, af, rw, ny, sg |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base Soma-1X-lite es un fine-tune de Qwen3.5-2B con una torre de vision acoplada, orientado a la conversion de imagenes de paginas en una representacion estructurada de bloques. La salida sigue el formato `<block label="..." box="x0 y0 x1 y1">texto</block>`, con cajas expresadas en una rejilla de 0 a 1000 sobre la imagen. El modelo fue entrenado con un system prompt y una instruccion concretos que se distribuyen junto con los pesos en `system_prompt.txt` y `user_prompt.txt`.

La build de 4 bits cuantiza unicamente el modelo de lenguaje, manteniendo la torre de vision en bf16, ya que la lectura de texto pequeno depende de ella. Segun la model card, el proceso de cuantizacion produce una perdida de +0,021 ± 0,008 nats por token frente a bf16 (referencia: 0,0364 nats por token del propio bf16) y un 0,34 % de caracteres distintos en la comparacion de texto generado. En ocho de nueve paginas de prueba se mantienen los mismos bloques; en la novena se divide un parrafo en un bloque por linea impresa y se marca la primera celda de cada fila de tabla como cabecera. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF/DPO en la informacion proporcionada.

## Capacidades

- Parsing de documentos: convierte la imagen de una pagina en bloques de layout en orden de lectura, con etiquetas y cajas delimitadoras.
- OCR y transcripcion de texto impreso, incluida la lectura de texto pequeno.
- Reconocimiento de tablas con salida en HTML.
- Reconocimiento de ecuaciones con salida en LaTeX.
- Lectura de escritura manuscrita (segun los tags del repositorio).
- Analisis de layout de pagina.
- Capacidades multilingues en 13 idiomas: ingles, frances, espanol, suajili, yoruba, hausa, wolof, lingala, xhosa, afrikaans, kinyarwanda, chichewa y sango.
- Lectura y descripcion de imagenes genericas: en la prueba con la imagen "MLX 42" con un circulo rojo y un cuadrado azul, el modelo la leyo y describio correctamente.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Modo thinking: la plantilla de chat solo anade un bloque de razonamiento cuando `enable_thinking` es verdadero; se recomienda dejarlo desactivado, como hace el modelo original.

## Casos de uso

- Digitalizacion de facturas y albaranes: el modelo convierte la imagen de una factura en bloques estructurados con etiquetas y cajas, incluyendo tablas de lineas de detalle en HTML, lo que facilita la extraccion posterior de campos.
- Procesamiento de resultados de laboratorio: segun la prueba descrita en la model card, el modelo maneja paginas con resultados de laboratorio y tablas, por lo que encaja en pipelines clinicos que necesiten extraer valores tabulados.
- Conversion de articulos academicos a Markdown/LaTeX: al reconocer ecuaciones en LaTeX y bloques de texto en orden de lectura, puede alimentar repositorios de documentacion cientifica o herramientas de revision.
- Archivado de documentos historicos manuscritos: el soporte de handwriting y su ventana de contexto amplia (la prueba usa hasta 3.366-5.124 tokens de prompt por pagina A4) permiten procesar paginas completas con anotaciones.
- Extraccion de datos en idiomas africanos: con soporte para suajili, yoruba, hausa, wolof, lingala, xhosa, afrikaans, kinyarwanda, chichewa y sango, es adecuado para proyectos de digitalizacion en mercados poco cubiertos por otros modelos.
- Procesamiento local en Mac: al ocupar 1,60 GiB de pesos y requerir unos 3,04 GiB de memoria pico por pagina A4, puede ejecutarse en un MacBook con 8 GB o mas para tareas de escritorio sin conexion, con velocidades de 249 tok/s en decodificacion y 4.822 tok/s en prompt medidas en un M5 Max.
- Automatizacion de back-office documental: integrado en un pipeline por lotes, el modelo puede procesar paginas renderizadas a 1.792 pixeles de lado largo (400 DPI en olmOCR-Bench) y devolver bloques listos para indexacion.

## Benchmarks y rendimiento

La model card proporciona mediciones de velocidad, memoria y fidelidad frente a bf16, pero no resultados de benchmarks estandar como MMLU, HumanEval o GSM8K.

| Build | Pesos | Bits por peso (LM) | Decodificacion | Prompt | Memoria pico, una pagina A4 | Perdida vs bf16 (nats/token) | Texto vs bf16 |
|---|---|---|---|---|---|---|---|
| original (bf16 en MLX) | 4,12 GiB | 16 | 99 tok/s | 3.366 tok/s | 5,24 GiB | referencia (0,0364) | referencia |
| 4bit (este repo) | 1,60 GiB | 4,5 | 249 tok/s | 4.822 tok/s | 3,04 GiB | +0,021 ± 0,008 | 0,34 % de caracteres distintos |
| 6bit | 2,04 GiB | 6,5 | 197 tok/s | 5.099 tok/s | 3,39 GiB | +0,0009 ± 0,0014 | identico |
| 8bit | 2,48 GiB | 8,5 | 161 tok/s | 5.124 tok/s | 3,82 GiB | +0,0002 ± 0,0008 | identico |

Medido en un MacBook Pro (M5 Max, 36 GB), mlx 0.32.5, mlx-vlm commit `bb224121`, decodificacion greedy. Velocidad y memoria sobre una pagina A4 sintetica renderizada a 1240 x 1754 (3.297 tokens de prompt, unos 320 tokens de salida). Perdida y texto sobre nueve paginas. Los tamanos estan en GiB. Los bits por peso incluyen las escalas de grupo.

No se han publicado resultados de benchmarks estandar (olmOCR-Bench, OmniParse-Bench, CER en idiomas africanos) en la informacion disponible; la propia model card indica que esas comparaciones estan pendientes.

## Requisitos de hardware

- VRAM/memoria estimada para inferencia: 3,04 GiB de memoria pico procesando una pagina A4 (medido en M5 Max, 36 GB). Los pesos ocupan 1,60 GiB.
- GPU recomendadas: Apple Silicon. Las mediciones se hicieron en un MacBook Pro con M5 Max y 36 GB. No se dispone de datos para A100, H100 ni RTX 4090, ya que el formato es MLX.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB de memoria o mas segun el autor, aunque la guia de 8 GB se deriva del pico medido y no se probo en un Mac de 8 GB.
- Opciones de despliegue: mlx-vlm (libreria mlx). No se mencionan vLLM, llama.cpp, Ollama ni TGI para este formato.
- Latencia y throughput: 249 tok/s en decodificacion y 4.822 tok/s en prompt para la build de 4 bits en M5 Max; el original bf16 alcanza 99 tok/s y 3.366 tok/s respectivamente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Soma-1X-lite-MLX-4bit (este) | 2,21 B | no disponible | MLX safetensors 4 bits | Apache 2.0 | 1,60 GiB de pesos, 249 tok/s en M5 Max |
| Soma-1X-lite-MLX-6bit | 2,21 B | no disponible | MLX safetensors 6 bits | Apache 2.0 | 2,04 GiB, texto identico a bf16 |
| Soma-1X-lite-MLX-8bit | 2,21 B | no disponible | MLX safetensors 8 bits | Apache 2.0 | 2,48 GiB, texto identico a bf16 |
| Soma-1X-lite (original) | 2,21 B | no disponible | MLX bf16 | Apache 2.0 | 4,12 GiB, referencia de calidad |

No se dispone de datos de otros modelos de parsing documental comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo documentos: ante peticiones de codigo o conversacion general, el modelo declina y pide una pagina. Es el comportamiento del modelo original.
- El formato de bloques no esta garantizado si no se usan los prompts de sistema y de usuario incluidos en el repositorio; sin ellos el modelo transcribe pero puede no respetar la estructura.
- En la novena pagina de prueba, el modelo divide un parrafo en un bloque por linea impresa y marca la primera celda de cada fila de tabla como cabecera; para estructuras exactas se recomienda la build de 8 bits.
- El modelo, incluido bf16, pierde las letras hausa con gancho ɓ y ƙ en una de las paginas de prueba (ɗ si sobrevive); es un comportamiento del modelo con esa fuente, no de la cuantizacion.
- La evaluacion se hizo en una sola maquina (M5 Max, 36 GB); la guia de 8 GB no se verifico en un Mac de 8 GB.
- No se han medido aun la comparacion con la referencia de Transformers, olmOCR-Bench, OmniParse-Bench ni el conjunto CER de idiomas africanos en estas builds.
- El modelo original no incluye pesos de prediccion multi-token, lo que limita ciertas optimizaciones de decodificacion especulativa.
- Riesgo de alucinacion y sesgos: no se documentan en la informacion disponible; al ser un modelo de OCR, el riesgo principal es la transcripcion erronea de caracteres, no la generacion libre.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen3.5-2B.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/VisualInference/Soma-1X-lite-MLX-4bit
- Modelo base: https://huggingface.co/AminiTech/Soma-1X-lite
- Build de 6 bits: https://huggingface.co/VisualInference/Soma-1X-lite-MLX-6bit
- Build de 8 bits: https://huggingface.co/VisualInference/Soma-1X-lite-MLX-8bit
- Libreria mlx-vlm: https://github.com/Neywa-Labs/mlx-vlm
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
