# Prometheus-Project/Qwen3.5-9B-ultra-uncensored-heretic-v2-i1-GGUF

## Resumen

Qwen3.5-9B-ultra-uncensored-heretic-v2-i1-GGUF es una cuantización en formato GGUF, generada con el método imatrix, del modelo llmfan46/Qwen3.5-9B-ultra-uncensored-heretic, una variante "abliterada" (sin las capas de rechazo del modelo original) de Qwen3.5-9B. El repositorio lo publica Prometheus-Project, aunque la model card indica que la cuantización la realiza mradermacher. El modelo base tiene 8.953.803.264 parámetros (aproximadamente 9B) y deriva de la familia Qwen3.5 de Alibaba, según el enlace de licencia incluido.

Se trata de un modelo orientado a conversación general en inglés, con etiquetas que lo describen como "uncensored", "decensored", "abliterated" y "heretic", lo que indica que se ha modificado para reducir los mecanismos de rechazo del modelo original. El repositorio ofrece un amplio abanico de cuantizaciones (desde IQ1_S de 2,8 GB hasta Q5_K_S de 6,4 GB, entre otras) pensadas para ejecutarse en hardware de consumo mediante llama.cpp y derivados.

La relevancia de esta ficha radica en documentar con rigor un modelo derivado de la familia Qwen3.5 con modificaciones de alineación, señalando sus implicaciones técnicas, de licencia y de seguridad para su uso en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-9B; detalles internos no disponibles) |
| Parametros totales | 8.953.803.264 (aproximadamente 9B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF imatrix: IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, IQ4_XS, Q4_0, Q4_K_S, IQ4_NL, Q4_K_M, Q4_1, Q5_K_S (lista parcial en la información disponible) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con fichero imatrix para generar cuantizaciones propias) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base Qwen3.5-9B más allá de su naturaleza transformer y su tamaño de aproximadamente 9B parámetros. El modelo es una variante "abliterada" o "decensored": se ha modificado el modelo original para eliminar o atenuar las capas de rechazo, técnica conocida como abliteration, que interviene en las direcciones de activación asociadas a la negativa a responder. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO en el modelo base.

La cuantización se ha realizado con el método imatrix (importance matrix), que pondera los tensores según su importancia para preservar la calidad en cuantizaciones de baja precisión. El repositorio incluye el fichero imatrix (0,1 GB) para que los usuarios puedan generar sus propias cuantizaciones. No se indica si el modelo soporta decodificación especulativa ni otras innovaciones técnicas.

## Capacidades

- Generación de texto conversacional en inglés, con etiquetas de modelo orientadas a "conversational".
- Razonamiento y respuesta a instrucciones generales, heredadas del modelo base Qwen3.5-9B.
- Comportamiento sin rechazo (uncensored/abliterated): el modelo está modificado para no aplicar las capas de negativa del modelo original.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: limitadas al inglés según los metadatos (language: en).
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada.

## Casos de uso

- Investigación sobre alineación y seguridad: el modelo permite estudiar el efecto de la abliteración comparando sus respuestas con las del Qwen3.5-9B original en tareas de evaluación de rechazo y sesgo.
- Generación de texto creativo sin filtros: útil para escritura de ficción, guiones o narrativa donde el modelo original aplicaría rechazos, ejecutándose localmente con llama.cpp.
- Experimentación en entornos de desarrollo local: las cuantizaciones de 3-6 GB permiten probar el modelo en portátiles con GPU de consumo (por ejemplo, RTX 3060/4060) mediante Ollama o llama.cpp.
- Evaluación de cuantizaciones: el fichero imatrix y el rango de cuantizaciones permiten comparar calidad y velocidad entre IQ1_S (2,8 GB) y Q5_K_S (6,4 GB) en un mismo modelo.
- Chat conversacional offline: despliegue en estaciones de trabajo sin conexión a internet para conversaciones en inglés con contexto de sistema personalizado.
- Benchmarking de técnicas de cuantización: uso como caso de estudio para medir la degradación de calidad de cuantizaciones imatrix de baja precisión (IQ1, IQ2) frente a cuantizaciones estándar (Q4_K_M, Q5_K_S).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 3 y 7 GB según cuantización (IQ1_S: 2,8 GB; Q4_K_M: 5,7 GB; Q5_K_S: 6,4 GB), más overhead de contexto y KV cache.
- GPU recomendadas: no se especifican en la información; por tamaño, cabría en GPUs de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4090, y en GPUs de datacenter (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: sí, en cuantizaciones IQ1 a Q5_K_S dentro de GPUs con 8-12 GB de VRAM.
- Opciones de despliegue: llama.cpp, Ollama y cualquier runtime compatible con GGUF; el repositorio está etiquetado como "endpoints_compatible" y "transformers".
- Latencia y throughput estimados: no disponible en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3.5-9B-ultra-uncensored-heretic-v2-i1-GGUF (este) | ~9B | No disponible | Apache 2.0 | GGUF imatrix | Variante abliterada, cuantizaciones de 2,8 a 6,4 GB |
| llmfan46/Qwen3.5-9B-ultra-uncensored-heretic | ~9B | No disponible | Apache 2.0 | Pesos HF (base) | Modelo base del que deriva esta cuantización |
| mradermacher/Qwen3.5-9B-ultra-uncensored-heretic-v2-GGUF | ~9B | No disponible | Apache 2.0 | GGUF estático | Cuantizaciones estáticas del mismo modelo |
| Qwen3.5-9B (original) | ~9B | No disponible | Apache 2.0 | Pesos HF | Modelo original con alineación de seguridad intacta |

## Limitaciones y advertencias

- Sesgos conocidos: al ser una variante abliterada, el modelo puede producir contenido que el modelo original rechazaría; no se han documentado evaluaciones de sesgo en la información disponible.
- Riesgo de alucinación: no se han publicado benchmarks que cuantifiquen la tasa de alucinación; las cuantizaciones de muy baja precisión (IQ1, IQ2) degradan la calidad y aumentan el riesgo de respuestas incoherentes.
- Limitaciones de contexto o idioma: los metadatos indican únicamente inglés; la longitud de contexto no está disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen3.5-9B y debe respetarse la licencia del modelo base (enlace a LICENSE de Qwen en la model card).
- Caveats para producción: la modificación abliterada elimina salvaguardas de seguridad, lo que lo hace inadecuado para aplicaciones orientadas al público sin filtros adicionales; el repositorio tiene 0 descargas y 0 likes, sin evidencia de validación comunitaria; el tamaño del repo (110,2 GB) refleja el conjunto completo de cuantizaciones, no un único fichero.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Prometheus-Project/Qwen3.5-9B-ultra-uncensored-heretic-v2-i1-GGUF
- Modelo base: https://huggingface.co/llmfan46/Qwen3.5-9B-ultra-uncensored-heretic
- Cuantizaciones estáticas: https://huggingface.co/mradermacher/Qwen3.5-9B-ultra-uncensored-heretic-v2-GGUF
- Página de descarga de mradermacher: https://hf.tst.eu/model#Qwen3.5-9B-ultra-uncensored-heretic-v2-i1-GGUF
- Licencia del modelo base Qwen: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
