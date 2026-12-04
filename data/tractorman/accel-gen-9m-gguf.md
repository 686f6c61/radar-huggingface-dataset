# Tractorman/accel-gen-9M-GGUF

## Resumen

accel-gen es una familia de modelos de lenguaje de tamano ultrarreducido desarrollada por el equipo 2 del curso ECE382M de la Universidad de Texas en Austin (otoño de 2026), bajo la cuenta de Hugging Face Tractorman. Se trata de modelos Llama entrenados desde cero para servir como banco de pruebas de un acelerador de FPGA (motor A16Q4 sobre una placa Ultra96) que ejecuta la totalidad del forward pass en logica programable. La relevancia es fundamentalmente docente y de investigacion en hardware: demuestran que un transformer completo cabe y funciona en una FPGA de bajo consumo, no que el modelo tenga capacidad cognitiva general util.

Los modelos comparten una receta de preentrenamiento de 3.000 millones de tokens sobre texto general en ingles (FineWeb-Edu y Cosmopedia v2), seguida de un ajuste supervisado y un entrenamiento con cuantizacion (QAT) a Q4_0. La familia incluye variantes de 2, 4 y 6 capas, ademas de las versiones "nm" (non-memorized), que se entrenaron sin exponerse a los conjuntos de evaluacion calificados del curso. El repositorio es de tipo GGUF y su tamano es practicamente despreciable (menos de 5 MB por fichero).

El dato de parametros totales reportado por safetensors (4.351.392) no coincide con el de la model card para el modelo de 4 capas (6.343.200), por lo que conviene tratar las cifras de parametros con cautela y referirse a las que detalla el autor para cada fichero. La licencia es CC BY-SA 4.0 y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (tipo `llama` plano en llama.cpp), transformer denso |
| Parametros totales | 6.343.200 (L4) / 8.335.008 (L6); safetensors reporta 4.351.392 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | Q4_0 puro en todas las matrices (embedding y salida incluidas), normas en F32; entrenamiento con QAT |
| Idiomas soportados | en (ingles) |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | GGUF (Q4_0), plantilla de chat embebida |

Otros parametros de forma: anchura 288, feed-forward 768 con SwiGLU, 6 cabezas de atencion (head size 48, sin GQA), vocabulario de 4.096 tokens (SentencePiece BPE nuevo con byte fallback) y salida no atada del embedding.

## Arquitectura y entrenamiento

La arquitectura es un transformer Llama denso y minimalista, con profundidades de 2, 4 o 6 capas segun la variante. Todas las dimensiones (anchura 288, FFN 768, 6 cabezas de 48, contexto 512, vocabulario 4.096) estan elegidas para encajar sin recompilar el bitstream en el motor A16Q4 de la Ultra96, que admite de 1 a 6 capas. El vocabulario se entreno especificamente sobre el texto de preentrenamiento, y la salida no comparte pesos con el embedding.

El preentrenamiento uso 3.000 millones de tokens (91.552 pasos de 64x512) de FineWeb-Edu `sample-10BT` y Cosmopedia v2 de `smollm-corpus`, con un schedule warmup-stable-decay y learning rate maximo de 2e-3, sobre una RTX 3060 Laptop. El modelo de 4 capas tardo 4,9 horas y alcanzo perplejidad de validacion 14,7; el de 6 capas tardo 6,9 horas y llego a 13,2. Despues se aplico un ajuste de 30 epocas sobre smol-smoltalk de un solo turno, items de validacion de HellaSwag y ARC-Easy en el formato exacto del harness, datos estilo IFEval de nano_wiki y texto plano. Finalmente, un QAT de 10 epocas redondeo cada matriz a Q4_0 en el forward pass, manteniendo las activaciones en coma fija de 16 bits en el motor. Las variantes "nm" se ajustaron con 15 epocas sobre datos disjuntos de los items calificados (44.097 items de HellaSwag train, ARC-Easy train/validacion y ARC-Challenge train/validacion, mas prompts IFEval nuevos).

## Capacidades

- Generacion de texto fluido y sobre el tema en ingles general, gracias al preentrenamiento de 3.000 millones de tokens.
- Conversacion de un solo turno mediante plantilla de chat embebida (formato `mensaje de usuario + "\n" + respuesta del asistente`).
- Seguimiento de instrucciones de formato estilo IFEval (la variante nm alcanza un 83,9% de comprobaciones superadas en 400 prompts retenidos).
- Respuesta a items de eleccion multiple en el formato exacto del harness del curso (HellaSwag, ARC-Easy).
- No dispone de tool calling, function calling, capacidades de agente, vision, audio ni modo de razonamiento explicito.
- Multilingue: no; solo ingles.
- No se ha publicado informacion sobre capacidades de codigo o matematicas; por su tamano y datos de entrenamiento no son esperables.

## Casos de uso

- Docencia e investigacion en aceleracion hardware: el modelo sirve como carga de trabajo de referencia para validar el motor A16Q4 y medir decodificacion (308-372 tok/s) en una Ultra96 a 300 MHz con un solo nucleo A53.
- Pruebas de integracion de pipelines llama.cpp: al ser GGUF Q4_0 puro con plantilla embebida, es util para verificar el soporte de cuantizacion, tokenizador SentencePiece y plantillas en herramientas de inferencia.
- Benchmarking de cuantizacion: permite comparar el impacto de QAT a Q4_0 frente a cuantizacion post-entrenamiento en modelos minusculos y reproducir las cifras de perplejidad (14,7 y 13,2).
- Generacion de texto de relleno o sintetico en ingles para pruebas de sistemas de enrutado, formateo o UI, donde la correccion factual no es requisito.
- Ejemplo educativo de ajuste fino y evaluacion: el contraste entre gen-L4 (memorizado) y gen-L4nm (no memorizado) ilustra de forma concreta el riesgo de contaminacion de datos en benchmarks.
- Prototipado de asistentes conversacionales de un solo turno en entornos con restricciones extremas de memoria (menos de 5 MB de pesos), como demos en FPGA o microcontroladores.

## Benchmarks y rendimiento

Resultados del harness del curso (50 items: 20 HellaSwag, 20 ARC-Easy, 10 IFEval), sobre Ultra96 con motor A16Q4 en modo MRD (un nucleo A53 a 300 MHz, 1 hilo):

| Modelo | Puntuacion | HellaSwag | ARC-Easy | IFEval | Decodificacion |
|---|---:|---:|---:|---:|---:|
| gen-L4 | 100,0 | 100,0 | 100,0 | 100,0 | 372 tok/s |
| gen-L6 | 100,0 | 99,95 | 100,0 | 100,0 | 308 tok/s |
| gen-L4nm | 36,4 | 16,3 | 29,7 | 90,0 | 350 tok/s |

En CPU (5 semillas) la puntuacion fue de 99,9 a 100,0 para ambos modelos memorizados. En items retenidos de las mismas pools, gen-L4nm obtiene 30,0% en ARC-Easy, 24,5% en HellaSwag y 83,9% de comprobaciones superadas en 400 prompts IFEval. Los modelos memorizados, en items de eleccion multiple no vistos, caen al azar: gen-L4 logra 25,8% en ARC-Challenge y 23,5% en HellaSwag retenido; gen-L6, 27,2% y 24,5% respectivamente.

## Requisitos de hardware

- Inferencia en CPU: los ficheros pesan entre 3,6 y 4,8 MB, por lo que caben en cualquier equipo; no se requiere GPU.
- VRAM estimada: practicamente despreciable (menos de 10 MB incluyendo overhead de runtime); no disponible una cifra oficial.
- GPU recomendadas: no aplica; el modelo se entreno en una RTX 3060 Laptop, pero la inferencia no necesita GPU.
- Cabe en cualquier GPU de consumo e incluso en sistemas embebidos; el objetivo declarado es la Ultra96 con FPGA.
- Opciones de despliegue: llama.cpp (formato nativo GGUF) y cualquier runtime compatible con GGUF; endpoints compatibles segun los tags del repositorio.
- Rendimiento: 308-372 tok/s de decodificacion en Ultra96 con motor A16Q4 (1 hilo, 300 MHz); no disponible el throughput en CPU o GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Puntuacion harness | Licencia | Disponibilidad |
|---|---:|---:|---:|---|---|
| accel-gen gen-L4 | 6,3 M | 512 | 100,0 (memorizado) / 36,4 (nm) | CC BY-SA 4.0 | Hugging Face |
| accel-lm-5M | ~5 M | no disponible | no disponible | no disponible | Hugging Face (mismo autor) |
| SmolLM (familia) | 135 M-1,7 B | 2.048+ | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparables entre accel-gen y modelos de proposito general de tamano similar; la comparacion directa con SmolLM u otros modelos minusculos no es posible con la informacion disponible.

## Limitaciones y advertencias

- La puntuacion de 100,0 de gen-L4 y gen-L6 procede de entrenar sobre las mismas pools de items calificados, no de capacidad general; en items no vistos caen al azar (23-27%).
- Los modelos responden con ingles fluido y sobre el tema pero suelen equivocarse: alrededor de 3 de 20 preguntas abiertas correctas; no son fiables para datos factuales.
- Tienden a repetirse en respuestas largas.
- Contexto muy limitado (512 tokens) y vocabulario de solo 4.096 tokens.
- Solo ingles; sin soporte multilingue.
- Licencia CC BY-SA 4.0: permite uso comercial pero obliga a atribucion y a compartir obras derivadas bajo la misma licencia.
- No soportan tool calling, agentes ni razonamiento multi-paso; no aptos para produccion con requisitos de fiabilidad.
- El dato de parametros de safetensors (4.351.392) difiere del de la model card; verificar antes de cualquier calculo de recursos.

## Enlaces

- Hugging Face: https://huggingface.co/Tractorman/accel-gen-9M-GGUF
- FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- smollm-corpus: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- smol-smoltalk: https://huggingface.co/datasets/HuggingFaceTB/smol-smoltalk
- HellaSwag: https://huggingface.co/datasets/Rowan/hellaswag
- ARC: https://huggingface.co/datasets/allenai/ai2_arc
- nano_wiki: https://huggingface.co/datasets/sixf0ur/nano_wiki
- llama.cpp: https://github.com/ggml-org/llama.cpp
