# speakleash/Bielik-11B-v3.2-DFlash2-GGUF

## Resumen

Bielik-11B-v3.2-DFlash2-GGUF es la versión cuantizada en formato GGUF de un modelo borrador (draft model) diseñado específicamente para decodificación especulativa sobre el modelo principal Bielik-11B-v3.2-Instruct. Lo desarrolla SpeakLeash, el consorcio polaco que mantiene la familia Bielik de modelos de lenguaje abiertos entrenados principalmente en polaco e inglés. El modelo no está pensado para usarse de forma autónoma: su función es acelerar la inferencia del modelo objetivo de 11B prediciendo varios tokens por paso, que luego se verifican en paralelo.

La relevancia de esta publicación radica en que empaqueta el borrador en GGUF (BF16, Q8_0 y Q4_K_M), lo que permite desplegar decodificación especulativa con llama.cpp y llama-server sin necesidad de infraestructura adicional ni de conversión manual de pesos. El repositorio ocupa 5,8 GB e incluye los tres archivos de cuantización mencionados.

Un dato importante para la evaluación: aunque el nombre comercial hace referencia a "11B", los pesos reales del borrador suman 1.497.253.120 parámetros (aproximadamente 1,5B), coherente con su papel de modelo auxiliar ligero. El modelo base declarado es SPKL-Internal/Bielik-11B-v3.2-DFlash2 y la licencia es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo borrador para decodificacion especulativa, tipo DFlash) |
| Parametros totales | 1.497.253.120 (segun safetensors del modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M |
| Idiomas soportados | no disponible (el modelo objetivo Bielik esta orientado a polaco e ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Tamano del repositorio | 5,8 GB |
| Token de mascara entrenado | 32127 (embebido en tabla de embeddings de entrada BF16) |

## Arquitectura y entrenamiento

El modelo es un borrador de decodificación especulativa que acompaña a Bielik-11B-v3.2-Instruct. En este esquema, el borrador propone de forma autoregresiva un bloque de tokens candidatos (hasta 15 según el ejemplo de la model card, mediante `--spec-draft-n-max 15`) y el modelo objetivo de 11B los verifica en una sola pasada, aceptando el prefijo válido y corrigiendo el resto. Esto reduce el número de pasos secuenciales del modelo grande y, por tanto, la latencia por token generado.

La model card indica que los tres archivos GGUF (BF16, Q8_0 y Q4_K_M) incorporan el token de máscara entrenado con identificador 32127 en una tabla de embeddings de entrada en BF16. Este detalle es relevante porque el borrador fue entrenado con un token de máscara específico que debe conservarse intacto para que la decodificación especulativa funcione correctamente; por eso la tabla de embeddings se mantiene en BF16 incluso en las versiones cuantizadas. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de alineación como RLHF o DPO.

## Capacidades

- Generación de tokens candidatos para decodificación especulativa sobre Bielik-11B-v3.2-Instruct.
- Predicción de bloques de hasta 15 tokens por paso (configurable con `--spec-draft-n-max`).
- Integración nativa con llama.cpp y llama-server mediante el tipo de especulación `draft-dflash`.
- Distribución en tres cuantizaciones (BF16, Q8_0, Q4_K_M) para adaptar el equilibrio entre velocidad y calidad de las propuestas.
- Conservación del token de máscara 32127 en BF16 para mantener la coherencia del entrenamiento.
- No es un modelo conversacional autónomo: no se documentan capacidades de tool calling, agentes, visión ni audio.
- Capacidades multilingües no documentadas de forma explícita para el borrador.

## Casos de uso

- Aceleración de inferencia en producción con llama.cpp: desplegar Bielik-11B-v3.2-Instruct junto con este borrador Q8_0 o Q4_K_M para reducir la latencia por token en servicios de generación de texto, aprovechando la verificación paralela del modelo grande.
- Servidores de chat de baja concurrencia: usar llama-server con `--spec-type draft-dflash` para mejorar el tiempo hasta el primer token percibido en asistentes conversacionales donde el cuello de botella es la decodificación secuencial.
- Procesamiento de documentos en polaco: combinar el borrador con el modelo objetivo Bielik para tareas de resumen y extracción sobre textos en polaco, donde la familia Bielik está especializada.
- Entornos con GPU de gama alta limitada por memoria: al ocupar el borrador solo ~1,5B parámetros, puede residir junto al modelo de 11B cuantizado en una sola GPU, permitiendo especulación sin infraestructura adicional.
- Evaluación comparativa de técnicas de decodificación: usar las tres cuantizaciones para medir el impacto de la precisión del borrador en la tasa de aceptación de tokens y en el throughput final.
- Pipelines de generación de código asistida: integrar el par borrador-objetivo en herramientas de autocompletado donde la latencia de decodificación es crítica y el modelo objetivo ya está validado.
- Despliegue en CPU o entornos mixtos: con Q4_K_M el borrador es ligero y puede combinarse con el modelo objetivo en configuraciones de llama.cpp que reparten capas entre CPU y GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM del borrador: aproximadamente 3 GB en BF16, ~1,6 GB en Q8_0 y ~1 GB en Q4_K_M (estimación a partir de 1,5B parámetros; no confirmada por el autor).
- VRAM total necesaria: la del borrador más la del modelo objetivo Bielik-11B-v3.2-Instruct en la cuantización elegida (un 11B en Q4_K_M ronda los 6-7 GB, en Q8_0 unos 11-12 GB).
- GPU recomendadas: A100 o H100 para máximo throughput; RTX 4090 (24 GB) permite alojar el objetivo en Q8_0 junto al borrador Q8_0; RTX 3090/4080 (16-24 GB) suficientes para combinaciones Q4_K_M.
- Cabe en GPU de consumo: sí, siempre que la suma de objetivo y borrador quepa en VRAM; por ejemplo, 11B en Q4_K_M + borrador Q4_K_M en una GPU de 12 GB es ajustado pero viable.
- Opciones de despliegue: llama.cpp y llama-server con `--spec-type draft-dflash`; no se documentan integraciones con vLLM, TGI u Ollama en la información disponible.
- Latencia y throughput: no disponibles; el beneficio depende de la tasa de aceptación del borrador, que el autor no cuantifica.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Funcion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Bielik-11B-v3.2-DFlash2-GGUF | ~1,5B | no disponible | Borrador de decodificacion especulativa para Bielik-11B | Apache 2.0 | GGUF en Hugging Face |
| Bielik-11B-v3.2-Instruct | 11B | no disponible | Modelo objetivo conversacional | no disponible en esta ficha | Hugging Face (SPKL-Internal) |
| Borradores EAGLE/Medusa genericos | variable | no disponible | Decodificacion especulativa | variable | Requiere entrenamiento o conversion propia |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- El modelo no es utilizable de forma autónoma: sin el modelo objetivo Bielik-11B-v3.2-Instruct no produce salidas conversacionales válidas.
- Depende del token de máscara 32127 y de la tabla de embeddings en BF16; alterar o recuantizar esa tabla puede degradar la tasa de aceptación.
- La calidad de las propuestas del borrador afecta directamente a la aceleración: si la tasa de aceptación es baja, la decodificación especulativa puede no aportar mejora e incluso añadir sobrecarga.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe específicos del borrador; hereda en la práctica las características del modelo objetivo.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar la licencia del modelo objetivo Bielik-11B-v3.2-Instruct antes de desplegar el conjunto en producción.
- No hay datos publicados de benchmarks, latencia ni throughput, por lo que las estimaciones de rendimiento deben validarse en el entorno real.
- El repositorio muestra 0 descargas y 0 likes en el momento de la consulta, lo que sugiere poca validación comunitaria todavía.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/speakleash/Bielik-11B-v3.2-DFlash2-GGUF
- Modelo base del borrador: https://huggingface.co/SPKL-Internal/Bielik-11B-v3.2-DFlash2
- Modelo objetivo: https://huggingface.co/SPKL-Internal/Bielik-11B-v3.2-Instruct
- Árbol de archivos del modelo base: https://huggingface.co/SPKL-Internal/Bielik-11B-v3.2-DFlash2/tree/8e81ebba9c16703b5a61b3093aaf4cbae2f1de23
