# zelusmeetai/Nanbeige4.3-3B-barozp-Q4_0-GGUF

## Resumen

Nanbeige4.3-3B-barozp-Q4_0-GGUF es una cuantización pura en Q4_0, en formato GGUF, del modelo Nanbeige4.3-3B-Uncensored publicado por el usuario barozp en Hugging Face. La ficha corresponde al repositorio de zelusmeetai, que redistribuye una versión requantizada del GGUF Q8_0 original mediante la herramienta `llama-quantize` de llama.cpp (release b13368). El modelo base tiene 4.169.800.704 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de 3-4 mil millones de parámetros aptos para ejecución local.

La motivación técnica del repositorio es concreta: el backend Qualcomm Hexagon (NPU) de llama.cpp y ciertas pruebas de autodiagnóstico en GPU requieren pesos en bloques Q4_0 puros, y los GGUF publicados originalmente mezclaban varios tipos de cuantización. Esta versión mantiene todos los pesos cuantizables en Q4_0, con un archivo de 2.349.959.648 bytes (aproximadamente 2,3 GB).

El interés práctico radica en su despliegue en dispositivos con recursos limitados (on-device), en particular plataformas con NPU Qualcomm, y en su licencia Apache-2.0, que permite uso comercial sin restricciones adicionales. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy escasa, ya que se trata de una ficha de cuantización derivada y no del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base tipo transformer, no confirmado en la información) |
| Parámetros totales | 4.169.800.704 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q4_0 puro (todos los pesos cuantizables en Q4_0) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único de 2.349.959.648 bytes) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base Nanbeige4.3-3B más allá de lo que sugieren su nombre y su tamaño (3B, con 4,17 mil millones de parámetros contabilizados en los metadatos del Hub). No se documentan el número de capas, la dimensión de atención, el tipo de atención ni si emplea alguna innovación como atención lineal o decodificación especulativa.

Tampoco se detallan los datos de entrenamiento: número de tokens, composición del corpus, proceso de alineación (RLHF, DPO u otros) ni el procedimiento de "uncensoring" aplicado por barozp en el modelo base. Lo único documentado es el proceso de cuantización: se tomó el archivo `Nanbeige4.3-3B-Uncensored-Q8_0.gguf` (commit `94df8cf09d5d5f693c495c63ab5191dd0724bbba`, SHA-256 `bfd895d44d37a94c5979588716df8e17b23587936133fdffcf0c21f3edcecff1`) y se ejecutó `llama-quantize --allow-requantize --pure Nanbeige4.3-3B-Uncensored-Q8_0.gguf Nanbeige4.3-3B-Uncensored-Q4_0.gguf Q4_0` con llama.cpp b13368. El resultado es un GGUF con todos los bloques cuantizables en Q4_0, requisito del backend Hexagon de llama.cpp.

## Capacidades

- Generación de texto conversacional: el tag `conversational` del Hub indica que está orientado a diálogo multirretorno.
- Ejecución on-device: diseñado para correr en dispositivos locales, incluidos los que disponen de NPU Qualcomm Hexagon mediante llama.cpp.
- Compatibilidad con endpoints: el tag `endpoints_compatible` sugiere que puede servirse a través de infraestructura compatible con endpoints de Hugging Face.
- Razonamiento y código: no se documentan capacidades específicas en la información disponible.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente conversacional local en dispositivos móviles o embebidos: el modelo cabe en 2,3 GB y puede ejecutarse con llama.cpp en equipos con poca memoria, manteniendo conversaciones multi-turno sin enviar datos a la nube.
- Inferencia en NPU Qualcomm Hexagon: al mantener todos los bloques en Q4_0, es directamente compatible con el backend Hexagon de llama.cpp, lo que permite aprovechar la aceleración NPU en dispositivos con Snapdragon.
- Prototipado rápido de chatbots sin censura en entornos de investigación: la variante "Uncensored" del modelo base facilita experimentos sobre comportamientos de modelos sin rechazos, útil para estudiar sesgos y filtros de seguridad.
- Generación de texto en entornos con restricciones de privacidad: al ser ejecutable offline, resulta adecuado para aplicaciones donde los datos no pueden salir del dispositivo, como asistentes personales o herramientas internas.
- Evaluación de cuantizaciones: este repositorio sirve como referencia para comparar la calidad de Q4_0 puro frente a cuantizaciones mixtas del mismo modelo base en tareas de generación y perplejidad.
- Integración en pipelines con endpoints compatibles: gracias al tag `endpoints_compatible`, puede desplegarse en servicios que consumen modelos GGUF a través de una API compatible con los endpoints de Hugging Face, por ejemplo para pruebas A/B de modelos pequeños.
- Autodiagnóstico de GPU en llama.cpp: el autor indica que esta cuantización se usó para pruebas de autodiagnóstico en GPU, por lo que puede emplearse como caso de prueba conocido para validar kernels Q4_0 en nuevas versiones de llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB para el archivo Q4_0 de 2,3 GB, incluyendo overhead de contexto y buffers de llama.cpp.
- GPU recomendadas: no se especifican; por tamaño, cualquier GPU consumer con 4 GB o más de VRAM (por ejemplo GTX 1650, RTX 3050, RTX 4060) puede alojar el modelo.
- Cabe en GPU consumer: sí, en la mayoría de tarjetas con 4 GB o más de VRAM; también en Apple Silicon con memoria unificada de 8 GB.
- Opciones de despliegue: llama.cpp (incluido el backend Qualcomm Hexagon NPU), Ollama (mediante importación del GGUF), y servidores compatibles con GGUF; no se documenta soporte específico de vLLM o TGI para este archivo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Nanbeige4.3-3B-barozp-Q4_0-GGUF (esta ficha) | 4,17 B | no disponible | Apache-2.0 | GGUF Q4_0 puro | Requantización de Nanbeige4.3-3B-Uncensored Q8_0 |
| barozp/Nanbeige4.3-3B-Uncensored-GGUF | 4,17 B | no disponible | Apache-2.0 | GGUF mixto (incluye Q8_0) | Modelo base del que deriva esta cuantización |
| Modelos de ~3-4B en GGUF Q4_0 (p. ej. familias Llama 3.2 3B o Qwen2.5 3B) | ~3-4 B | 8K-128K según modelo | varía (Llama Community, Apache-2.0, etc.) | GGUF | No se dispone de datos comparativos específicos en la información proporcionada |

No se dispone de datos de rendimiento comparativo entre esta cuantización y alternativas de la misma categoría.

## Limitaciones y advertencias

- El modelo base es una variante "Uncensored", lo que implica que puede generar contenido sensible o inapropiado sin los filtros habituales; debe evaluarse su idoneidad antes de cualquier despliegue en producción orientado al público.
- La cuantización Q4_0 introduce pérdida de precisión frente al Q8_0 original; no se han publicado mediciones de degradación en perplejidad o calidad.
- No se documentan sesgos conocidos, pero al no haber información sobre los datos de entrenamiento no es posible evaluar su composición ni posibles sesgos.
- Riesgo de alucinación: no cuantificado en la información disponible; los modelos de ~3B suelen presentar tasas de alucinación superiores a modelos mayores.
- No se especifican los idiomas soportados, por lo que el rendimiento en castellano es desconocido.
- La licencia Apache-2.0 permite uso comercial, pero el modelo base declara esa licencia sin documentar la procedencia de los datos de entrenamiento, lo que puede plantear dudas sobre la trazabilidad.
- El repositorio tiene 219 descargas y 0 likes, sin pipeline declarado; es una cuantización comunitaria sin validación oficial del autor original del modelo.
- El archivo está pensado para llama.cpp y el backend Hexagon; otros runtimes (vLLM, TGI) pueden no soportar Q4_0 puro o requerir conversión.

## Enlaces

- Repositorio de esta cuantización: https://huggingface.co/zelusmeetai/Nanbeige4.3-3B-barozp-Q4_0-GGUF
- Modelo base (GGUF de barozp): https://huggingface.co/barozp/Nanbeige4.3-3B-Uncensored-GGUF
- Proyecto llama.cpp: https://github.com/ggml-org/llama.cpp
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
