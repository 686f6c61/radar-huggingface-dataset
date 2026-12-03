# sevren-ai/Embla1-1-4bit

## Resumen

Embla 1.1 es un modelo de lenguaje de arquitectura *mixture of experts* (MoE) desarrollado por sevren.ai y orientado explícitamente a la inferencia en teléfonos. Este repositorio contiene el checkpoint cuantizado a 4 bits en formato MLX (afín, tamaño de grupo 64, escalas y sesgos en bf16), que son los pesos exactos que emplea la build móvil del modelo. Embla 1.1 fue post-entrenado con *quantization-aware training* (QAT) para este formato de 4 bits, de modo que las evaluaciones publicadas se ejecutaron sobre estos mismos pesos y no sobre una versión de mayor precisión.

El modelo declara 9.5B parámetros totales, de los cuales 3.1B corresponden a parámetros de *engram*, con aproximadamente 1B activos por token. La longitud de contexto es de 256K tokens (262.144). La arquitectura incorpora innovaciones poco habituales, como el apilamiento en bucle de las capas 8 a 15 (24 pasadas de capa por token en lugar de las 16 de Embla 1), routers que leen una mezcla propia, capas sin MLP y una tabla de *engram* de 23.488.192 filas por 128 dimensiones. El repositorio incluye además un *drafter* de 103M parámetros para decodificación especulativa.

La relevancia de este checkpoint es doble: por un lado, demuestra que un MoE de ~1B activos puede ejecutarse con decodificación especulativa en hardware de teléfono (iPhone 18 Pro) con aceleraciones de hasta 1,49x; por otro, la licencia MIT y la disponibilidad de un runtime propio (embla-metal) lo hacen directamente utilizable en producto, aunque no es cargable mediante `mlx_lm.load` al no estar soportado el tipo `embla` en mlx-lm.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con tipo `embla`: capas en bucle (8-15), routers con mezcla propia, capas sin MLP, engram y decodificación especulativa |
| Parámetros totales | 9.5B según model card; 6.350.662.276 según safetensors del repo (incluye 3.1B de engram según el autor) |
| Parámetros activos | ~1B por token |
| Longitud de contexto | 262.144 tokens (256K) |
| Tipos de cuantización | 4 bits afín, tamaño de grupo 64, escalas y sesgos bf16; tabla de engram en 4 bits con escalas y sesgos fp16 |
| Idiomas soportados | no disponible (la model card cita una prueba en danés, pero no declara lista de idiomas) |
| Licencia | MIT |
| Formato de pesos | safetensors (MLX): `model.safetensors`, `engram_table.safetensors`, `drafter.safetensors` |

## Arquitectura y entrenamiento

Embla 1.1 es un transformer con mezcla de expertos dispersa: cada capa con MLP enruta entre 96 expertos, almacenados como dos pilas (`mlp.experts_fc` con forma `[E, f, d]` y `mlp.experts_proj` con forma `[E, d, f]`). La innovación estructural principal es el bucle de capas: las capas 8 a 15 se ejecutan dos veces y sus dos salidas se combinan, de modo que un token realiza 24 pasadas de capa en lugar de 16. Además, ciertas capas MoE tienen routers que leen una mezcla propia (`router_mix_layers`), algunas capas completas proyectan sus claves y valores desde una mezcla propia (`kv_mix_layers`) y hay capas sin MLP (`mlp_layer_types: none`).

El modelo incorpora una tabla de *engram* de 23.488.192 filas × 128 dimensiones, cuantizada en 4 bits con escalas y sesgos en fp16 (el formato del teléfono). Para recuperar exactamente la fila entrenada hay que convertir escala y sesgo de la fila a fp32, desquantizar y redondear a bf16; `mx.dequantize` en fp16 se desvía un paso de bf16 en un pequeño porcentaje de valores. Los pesos cuantizados se reconstruyen con `mx.dequantize(weight, scales, biases, group_size=64, bits=4)`; routers, sesgos de expertos, ganancias de normalización, queries de AttnRes y la convolución del engram permanecen en bf16. No se detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO; sí se confirma el post-entrenamiento con QAT para el formato de 4 bits.

## Capacidades

- Generación de texto conversacional y de propósito general (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento con modo *thinking*: la model card menciona una prueba de "math, thinking" en la tabla de aceleración.
- Generación de código: se cita un *prompt* de código con aceleración de 1,49x mediante el drafter.
- Resumen y explicación de textos (prompts "summarize" y "explain" en las pruebas del drafter).
- Decodificación especulativa con *drafter* DFlash de 4 capas y 103M parámetros, que lee las cachés KV del modelo objetivo y propone 7 tokens por bloque.
- Cabeza de confianza en el drafter que estima la probabilidad de aceptación de cada borrador y decide cuántos verificar; si ningún borrador merece verificación, el token ancla se decodifica de forma normal.
- Capacidad multilingüe limitada según la evidencia disponible: solo se documenta una prueba en danés con una aceleración de 1,04x.
- No se documenta soporte de *tool calling*, *function calling*, agentes multi-paso, visión ni audio en la información disponible.

## Casos de uso

- Asistente conversacional en aplicación móvil: el checkpoint está pensado para ejecutarse en iPhone mediante embla-metal, que mapea los pesos de 4 bits directamente en Metal y lee la tabla de engram desde almacenamiento, lo que permite un asistente local sin depender de servidores.
- Autocompletado y generación de código en el editor del teléfono: la aceleración de 1,49x en prompts de código con el drafter reduce la latencia percibida en sugerencias cortas, donde cada token cuenta.
- Resolución de problemas matemáticos paso a paso: el modo *thinking* junto con la aceleración de 1,45x en "math, thinking" lo hace viable en un dispositivo con presupuesto térmico limitado.
- Resumen de documentos largos en local: la ventana de 256K tokens permite procesar actas, artículos o hilos completos sin truncar, y la prueba de "summarize" muestra 1,38x de aceleración.
- Explicación y tutoría de contenidos: el caso "explain" con 1,21x de aceleración encaja en aplicaciones educativas que requieren respuestas explicativas de varios párrafos en el dispositivo.
- Inferencia en Mac con Apple Silicon: embla-metal también soporta Macs de Apple silicon, por lo que el mismo checkpoint sirve para prototipado en escritorio antes de desplegar en teléfono.
- Investigación sobre decodificación especulativa en MoE: el repositorio incluye el drafter, su configuración y los coeficientes de calibración de la cabeza de confianza, lo que permite reproducir y estudiar el esquema de verificación adaptativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card solo aporta aceleraciones de decodificación especulativa con decodificación voraz en un iPhone 18 Pro:

| Prompt | Aceleración con drafter |
|---|---:|
| Código | 1,49x |
| Matemáticas, thinking | 1,45x |
| Resumen | 1,38x |
| Explicación | 1,21x |
| Danés | 1,04x |

## Requisitos de hardware

- VRAM/almacenamiento: el repo ocupa 5,4 GB, que es el tamaño de referencia de los pesos en 4 bits; la inferencia requiere cargar además la tabla de engram (23,4M filas × 128, cuantizada), que embla-metal lee desde almacenamiento en lugar de mantenerla íntegra en memoria.
- Hardware objetivo: iPhone (la model card cita el iPhone 18 Pro) y Macs con Apple silicon, mediante el runtime embla-metal con motor de decodificación en Metal.
- GPU de escritorio (NVIDIA, AMD): no disponible; el checkpoint es MLX y depende de embla-metal, y mlx-lm no soporta el tipo `embla`, por lo que `mlx_lm.load` no carga este checkpoint.
- Opciones de despliegue: embla-metal (runtime propio del autor) es la vía documentada; llama.cpp, Ollama, vLLM y TGI no están soportados según la información disponible.
- Aceleración adicional: el drafter de 103M parámetros añade un coste de memoria pequeño y es opcional; sin él el modelo decodifica con normalidad.
- Latencia y throughput absolutos: no disponibles; solo se publican aceleraciones relativas.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de la misma categoría (MoE de ~1B activos para dispositivo) ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El checkpoint no carga con `mlx_lm.load` porque mlx-lm no soporta el tipo de modelo `embla`; requiere el runtime embla-metal.
- El formato de 4 bits es la precisión prevista y el modelo fue entrenado con QAT para ella; no se debe asumir que exista una versión de mayor precisión equivalente.
- La cuantización de la tabla de engram en fp16 introduce una desviación de un paso de bf16 en un pequeño porcentaje de valores si se desquantiza con `mx.dequantize` en fp16; para recuperar la fila entrenada hay que seguir el procedimiento fp32 descrito por el autor.
- El soporte multilingüe está poco documentado: solo se cita una prueba en danés con aceleración de 1,04x, lo que sugiere un beneficio del drafter mucho menor fuera de inglés/código.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo conversacional de ~1B activos, el riesgo de alucinación en tareas factuales debe evaluarse empíricamente antes de producción.
- Las aceleraciones publicadas corresponden a decodificación voraz en un iPhone 18 Pro concreto; no se garantizan en otros dispositivos ni con muestreo.
- Aunque la licencia es MIT y permite uso comercial, la dependencia del runtime embla-metal (repositorio aparte) condiciona el despliegue real.
- La discrepancia entre los 9.5B declarados en la model card y los 6.350.662.276 parámetros del safetensors debe tenerse en cuenta al planificar memoria; parte de la diferencia podría explicarse por el tratamiento de la tabla de engram, pero no se detalla.

## Enlaces

- Hugging Face: https://huggingface.co/sevren-ai/Embla1-1-4bit
- Runtime embla-metal: https://github.com/sevren-ai/embla-metal
