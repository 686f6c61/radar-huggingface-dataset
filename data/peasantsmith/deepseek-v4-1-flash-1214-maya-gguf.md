# peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF

## Resumen

DeepSeek-V4.1-Flash-1214-Maya-GGUF es un conjunto de cuantizaciones GGUF del modelo base deepseek-ai/DeepSeek-V4.1-Flash-1214, publicadas por el usuario peasantsmith para el proyecto Project Maya. El modelo base es un transformer de tipo mixture-of-experts (MoE) de DeepSeek con 748.494.643.824 parámetros totales, orientado a generación de texto conversacional y tareas de razonamiento, matemáticas y código.

La relevancia de esta publicación radica en que ofrece tres niveles de cuantización (IQ1_S, IQ2_XXS e IQ3_XXS) que permiten ejecutar un modelo de casi 750.000 millones de parámetros en equipos con 128 GB de memoria o más, manteniendo entre el 96,4 % y el 98,5 % del rendimiento del modelo en precisión completa según las mediciones del autor. Incluye tablas n-gram (Engram) que se leen desde SSD, un drafter DSpark y una torre de visión compartida entre variantes.

El repositorio acumula 270.662 descargas y 103 likes, con licencia MIT y compatibilidad con endpoints. La fecha de creación es el 14 de diciembre de 2026 y la última actualización el 20 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE), transformer; incluye tablas n-gram (Engram), drafter DSpark y torre de visión |
| Parametros totales | 748.494.643.824 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ1_S (Maya-XS), IQ2_XXS (Maya-S), IQ3_XXS (Maya-M) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (multipart, hasta 6 shards por variante) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura mixture-of-experts de DeepSeek con 748.494.643.824 parámetros totales. La cuantización se ha realizado con imatrix (importance matrix) y conserva todos los expertos del modelo original. Además del núcleo MoE, el paquete incluye dos componentes auxiliares: un drafter DSpark para decodificación especulativa y una torre de visión, ambos compartidos entre las tres variantes y con un peso de 5,3 GB.

Las tablas n-gram (Engram) ocupan 161,3 GB y se leen unas pocas filas por token, por lo que Project Maya las mantiene en SSD en lugar de en memoria; solo el modelo debe caber en memoria (VRAM y RAM sumadas). El autor no detalla en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en formato multi-turno.
- Razonamiento y matemáticas: el autor reporta puntuaciones de GSM8K del 97,1 % (Maya-S) y 96,5 % (Maya-XS), equivalentes o superiores al modelo en precisión completa.
- Generación de código: HumanEval del 97,0 % (Maya-S) y 97,6 % (Maya-XS).
- Capacidades de visión mediante la torre de visión incluida en el paquete.
- Decodificación especulativa mediante el drafter DSpark.
- Modo de razonamiento con etiquetas think (desactivado en las evaluaciones del autor, que usaron greedy).
- Servidor compatible con las APIs de OpenAI y Anthropic a través de Project Maya.
- Función de ablación de dirección de rechazo (refusal direction) activable por petición con `"ablate": true`.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Inferencia local en estaciones de trabajo de 128 GB: la variante Maya-XS (IQ1_S) requiere 116,8 GB en memoria y conserva el 96,4 % del rendimiento del modelo completo, lo que permite ejecutar un MoE de 748.000 millones de parámetros en un PC de 128 GB con las tablas Engram en SSD.
- Servidores de razonamiento matemático y código en producción: Maya-S (IQ2_XXS, 149,3 GB en memoria) mantiene el 98,5 % del rendimiento y puntúa por encima del modelo completo en GSM8K (100,4 %) y HumanEval (100,2 %), lo que lo hace adecuado para pipelines de evaluación y generación de código.
- Asistentes conversacionales autoalojados: el paquete arranca un servidor compatible con OpenAI y Anthropic con página de chat, lo que permite sustituir APIs externas en despliegues con requisitos de privacidad.
- Evaluación de cuantizaciones y reproducibilidad: el autor publica hashes sha256 por shard y un protocolo de 4.655 preguntas con prompts y puntuación idénticos, útil para investigación comparativa de cuantización.
- Aplicaciones con requisitos de contenido ajustables: la dirección de rechazo permite reducir las negativas del 98 % al 1-2 % en prompts de prueba, útil para casos de uso donde el filtrado por defecto es demasiado restrictivo.
- Procesamiento multimodal: la torre de visión incluida habilita tareas de comprensión de imagen junto con el modelo de texto, aunque el autor no detalla el rendimiento en visión.
- Despliegue en clústeres con 192 GB o más: Maya-M (IQ3_XXS, 172,0 GB en memoria) ofrece la menor divergencia KL (0,086) respecto al original y es la opción más fiel para entornos con memoria amplia.

## Benchmarks y rendimiento

Evaluación sobre 4.655 preguntas (MMLU 1.000, MMLU-Pro 1.000, ARC-Challenge 1.172, GSM8K 1.319, HumanEval 164), con los mismos prompts y puntuación para todas las variantes, razonamiento desactivado y decodificación greedy. La precisión completa corresponde a la API de DeepSeek (media de tres ejecuciones).

| Variante | Memoria | MMLU | MMLU-Pro | ARC-Challenge | GSM8K | HumanEval | Media | Conservado |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Precisión completa | — | 89,1 | 72,0 | 96,6 | 96,7 | 96,7 | 90,2 | 100 % |
| Maya-M | 172,0 GB | — | — | — | — | — | — | pendiente |
| Maya-S | 149,3 GB | 86,4 | 68,0 | 96,0 | 97,1 | 97,0 | 88,9 | 98,5 % (97,8-99,3) |
| Maya-XS | 116,8 GB | 84,1 | 61,1 | 95,4 | 96,5 | 97,6 | 86,9 | 96,4 % (95,5-97,2) |

Divergencia KL respecto al original (menor es más cercano), medida sobre 50 textos reservados de 2.048 tokens:

| Variante | KL divergence |
|---|---:|
| Maya-M | 0,086 |
| Maya-S | 0,112 |
| Maya-XS | 0,200 |

El autor advierte que las diferencias por encima de la precisión completa en GSM8K y HumanEval están dentro del margen de medición y deben interpretarse como empate. Las pruebas que más separan las variantes son MMLU-Pro (94,5 % conservado en Maya-S, 84,9 % en Maya-XS) y MMLU.

## Requisitos de hardware

- Memoria en inferencia (VRAM y RAM sumadas): Maya-XS 116,8 GB; Maya-S 149,3 GB; Maya-M 172,0 GB.
- Componentes adicionales: drafter DSpark y torre de visión, 5,3 GB compartidos entre variantes.
- Tablas n-gram (Engram): 161,3 GB en SSD; opcionalmente en RAM si hay memoria suficiente.
- Descarga total: 283,3 GB (Maya-XS), 315,8 GB (Maya-S), 338,4 GB (Maya-M).
- Maya-XS está pensada para un PC de 128 GB; Maya-S para unos 160 GB de memoria o más; Maya-M para unos 192 GB o más.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el requisito de memoria (mínimo 116,8 GB) excede la VRAM de cualquier GPU de consumo individual.
- Opciones de despliegue: Project Maya (servidor compatible con OpenAI y Anthropic, con página de chat; `./maya.sh --setup --model deepseek-1214-maya-s` en Linux/macOS y `START-MAYA.bat` en Windows). Otras herramientas GGUF (llama.cpp, Ollama, vLLM, TGI) no se mencionan en la información disponible.
- Latencia y throughput: no disponible en la información proporcionada.

## Comparativa con modelos similares

No se han publicado en la información disponible datos de modelos comparables de la misma categoría. La única comparación interna es entre las tres variantes de cuantización del propio modelo:

| Variante | Cuantización | Memoria | Conservado | KL | Descarga |
|---|---|---:|---:|---:|---:|
| Maya-XS | IQ1_S | 116,8 GB | 96,4 % | 0,200 | 283,3 GB |
| Maya-S | IQ2_XXS | 149,3 GB | 98,5 % | 0,112 | 315,8 GB |
| Maya-M | IQ3_XXS | 172,0 GB | pendiente | 0,086 | 338,4 GB |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la información proporcionada.
- Riesgo de alucinación: no se han publicado mediciones específicas; el autor solo reporta divergencia KL respecto al modelo original (0,086-0,200 según variante).
- Las puntuaciones de Maya-M no estaban disponibles en el momento de la publicación ("coming").
- Las tablas Engram (161,3 GB) se leen desde SSD, lo que introduce dependencia del almacenamiento y latencia de lectura; mantenerlas en RAM requiere memoria adicional.
- El requisito mínimo de memoria (116,8 GB) impide el despliegue en GPU de consumo individuales.
- La dirección de rechazo está desactivada por defecto; al activarla, las negativas bajan del 98 % al 1-2 % en prompts de prueba, lo que puede ser inadecuado para aplicaciones que requieran filtrado estricto.
- Las evaluaciones se realizaron con razonamiento desactivado y decodificación greedy; el rendimiento con modo think activo no está documentado.
- Idiomas soportados y longitud de contexto: no disponibles, lo que limita la planificación de despliegues multilingües o de contexto largo.
- Licencia MIT: permite uso comercial, pero el modelo base es de DeepSeek y no se detallan en la información disponible posibles condiciones adicionales del modelo original.
- El repositorio ocupa 1165,9 GB en total; la descarga de una variante completa requiere entre 283,3 y 338,4 GB de espacio.

## Enlaces

- Hugging Face: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Project Maya (repositorio): https://github.com/mw00/project-maya
- Gráfico de retención por tamaño: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF/resolve/main/images/ds1214-kept-vs-size.png
- Gráfico de puntuación por test: https://huggingface.co/peasantsmith/DeepSeek-V4.1-Flash-1214-Maya-GGUF/resolve/main/images/ds1214-per-test.png
