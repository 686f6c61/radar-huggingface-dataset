# sl-hapy/Salist-Pocket-2B-litert-lm

## Resumen

Salist-Pocket-2B-litert-lm es un modelo multimodal de 1.881.825.088 parámetros (aproximadamente 1,88 mil millones) desarrollado por Salist Labs (sl-hapy) y publicado en Hugging Face el 13 de diciembre de 2026. Está diseñado para inferencia en dispositivo (on-device) en móviles y entornos con recursos limitados, con especial énfasis en el idioma persa (farsi) y el inglés, y con soporte de entrada de texto e imagen (pipeline image-text-to-text).

El modelo se distribuye en formato GGUF bajo el runtime LiteRT-LM, lo que lo orienta a despliegue local en Android y otros dispositivos móviles. Incorpora capacidades de tool calling, razonamiento con etiquetas think (modo de pensamiento explícito), y está acompañado por un conjunto de benchmarks propios en persa (sl-hapy/salist-persian-benchmarks) y una demo en Hugging Face Spaces.

Su relevancia actual radica en la escasez de modelos multimodales pequeños optimizados específicamente para persa y para ejecución en móvil, una combinación poco común frente a los modelos dominantes orientados a inglés y a servidores GPU. La licencia PolyForm Strict 1.0.0 impone restricciones importantes para uso comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal texto-imagen; detalles de arquitectura no especificados en la model card) |
| Parámetros totales | 1.881.825.088 (aprox. 1,88 mil millones) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (distribución en GGUF para LiteRT-LM; niveles concretos no especificados) |
| Idiomas soportados | persa (fa), inglés (en) |
| Licencia | PolyForm Strict 1.0.0 (license: other) |
| Formato de pesos | GGUF (runtime LiteRT-LM) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo (tipo de transformer, mecanismo de visión, integración multimodal) ni los datos de entrenamiento empleados (número de tokens, composición del dataset, uso de RLHF o DPO). Los metadatos confirman que es un modelo multimodal de tipo image-text-to-text con 1.881.825.088 parámetros y que se ejecuta mediante LiteRT-LM sobre pesos GGUF.

Las únicas referencias técnicas explícitas son las etiquetas y el pipeline: soporte de visión, tool calling, modo de pensamiento mediante etiquetas think y optimización para ejecución on-device en móvil. El autor publica además un dataset propio de benchmarks en persa (sl-hapy/salist-persian-benchmarks), lo que sugiere una evaluación centrada en tareas en farsi, aunque los resultados no se detallan en la información disponible. El tamaño del repositorio (41,9 GB) es consistente con múltiples variantes o cuantizaciones del modelo y artefactos asociados, pero no se especifica su desglose.

## Capacidades

- Generación de texto conversacional en persa e inglés.
- Comprensión de imágenes (entrada image-text-to-text) y respuesta multimodal.
- Tool calling / function calling.
- Razonamiento con modo de pensamiento explícito mediante etiquetas think.
- Ejecución on-device en dispositivos móviles con el runtime LiteRT-LM.
- Capacidades multilingües limitadas a persa e inglés según los metadatos.
- Integración compatible con endpoints (tag endpoints_compatible).
- No se documentan capacidades de audio, vídeo ni generación de imágenes.

## Casos de uso

- Asistente móvil en persa: el modelo puede ejecutarse localmente en un Android mediante LiteRT-LM para conversaciones multi-turno sin conexión, adecuado por su tamaño de 1,88 mil millones de parámetros y su soporte nativo del farsi.
- Descripción y comprensión de imágenes en aplicaciones móviles: el soporte image-text-to-text permite integrar funciones de lectura de documentos, carteles o capturas de pantalla con respuesta en persa o inglés.
- Automatización mediante tool calling en agentes locales: el soporte de function calling permite orquestar acciones (calendario, llamadas, consultas a APIs) desde un asistente en dispositivo.
- Razonamiento en dos fases con etiquetas think: útil en tareas de resolución de problemas donde conviene separar el razonamiento interno de la respuesta final, por ejemplo en tutoría o asistencia educativa.
- Evaluación comparativa en persa: el dataset sl-hapy/salist-persian-benchmarks permite reproducir y comparar el rendimiento del modelo en tareas específicas en farsi frente a otras alternativas.
- Prototipado e investigación en modelos multimodales pequeños: el formato GGUF y la disponibilidad de una demo en Spaces facilitan experimentar con un modelo multimodal de menos de 2 mil millones de parámetros sin infraestructura GPU dedicada.
- Integración en aplicaciones con requisitos de privacidad: al ejecutarse en dispositivo, los datos de texto e imagen no salen del terminal, lo que encaja en escenarios de salud, banca o mensajería con datos sensibles (sujeto a la restricción de licencia para uso comercial).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor referencia un dataset de benchmarks propio (https://huggingface.co/datasets/sl-hapy/salist-persian-benchmarks), pero las puntuaciones concretas (MMLU, HumanEval, GSM8K, evaluaciones multimodales como MMMU, o benchmarks en persa) no aparecen en la model card proporcionada.

## Requisitos de hardware

- VRAM estimada: con 1,881.825.088 parámetros, en FP16 rondaría los 3,8 GB; en cuantizaciones de 8 bits, aproximadamente 1,9-2,0 GB; en 4 bits, alrededor de 1,0-1,2 GB (estimaciones basadas en el recuento de parámetros; los niveles de cuantización reales no se especifican).
- GPU recomendadas: el modelo está orientado a ejecución on-device, por lo que el objetivo principal son SoC móviles y aceleradores integrados compatibles con LiteRT-LM. Para servidores, GPU con 4-8 GB de VRAM podrían ser suficientes en cuantizaciones bajas, aunque no hay requisitos oficiales publicados.
- Cabe en GPU de consumo: por tamaño de parámetros, es compatible con tarjetas de consumo contemporáneas (por ejemplo, 8 GB de VRAM) en cuantizaciones reducidas, siempre que el runtime soporte GGUF; no hay confirmación oficial de compatibilidad con llama.cpp.
- Opciones de despliegue: LiteRT-LM es el runtime indicado; también se distribuye en GGUF (lo que abre la puerta a herramientas del ecosistema GGUF, sin verificación oficial) y hay una demo en Hugging Face Spaces. No se mencionan vLLM, TGI u Ollama.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se han proporcionado datos comparativos oficiales. Se resumen a continuación alternativas de categoría similar (modelos multimodales pequeños o de enfoque on-device) con la información pública básica; los datos de rendimiento de este modelo no están disponibles para comparar.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Salist-Pocket-2B-litert-lm | ~1,88 B | no disponible | persa, inglés | PolyForm Strict 1.0.0 | HF, GGUF, LiteRT-LM |
| Gemma 2B (referencia) | ~2,6 B | no comparado | inglés y otros (no persa nativo) | términos propios (no comercial restringido) | HF, GGUF |
| Qwen2-VL-2B (referencia) | ~2 B | contexto amplio (no verificado aquí) | multilingüe (incluye persa limitado) | Apache 2.0 (según versión) | HF |
| SmolVLM / modelos multimodales pequeños (referencia) | ~0,25-2 B | no comparado | principalmente inglés | permisivas (según modelo) | HF |

Nota: los datos de la columna de comparación se incluyen solo como referencia de categoría; no se dispone de mediciones oficiales del modelo ficha frente a estos. Cualquier comparación de rendimiento debe realizarse sobre los benchmarks publicados por el autor en sl-hapy/salist-persian-benchmarks.

## Limitaciones y advertencias

- Arquitectura y datos de entrenamiento no documentados: no hay información sobre composición del dataset, seguridad, sesgos ni proceso de alineamiento (RLHF/DPO), lo que dificulta evaluar riesgos en producción.
- Longitud de contexto desconocida: no se puede garantizar el comportamiento en conversaciones largas o documentos extensos.
- Riesgo de alucinación no cuantificado: no hay evaluaciones publicadas de fidelidad ni de factualidad.
- Cobertura lingüística limitada: solo persa e inglés según los metadatos; el rendimiento en otras lenguas no está verificado.
- Licencia PolyForm Strict 1.0.0: impone restricciones severas al uso comercial y a la redistribución; debe revisarse el texto completo de LICENSE antes de integrar el modelo en productos comerciales.
- Estado experimental del ecosistema LiteRT-LM: la herramientas y soporte del runtime pueden ser más limitados que vLLM o llama.cpp en entornos de producción.
- Soporte de cuantizaciones no especificado: no se detalla qué niveles (Q4, Q8, etc.) se han validado ni su impacto en calidad.
- Sin puntuaciones de benchmarks publicadas en la información disponible: no se puede recomendar el modelo con base en métricas verificadas frente a alternativas.
- Número de descargas reducido y ausencia de likes: comunidad pequeña y validación externa escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sl-hapy/Salist-Pocket-2B-litert-lm
- README en inglés: https://huggingface.co/sl-hapy/Salist-Pocket-2B/blob/main/README_EN.md
- Dataset de benchmarks en persa: https://huggingface.co/datasets/sl-hapy/salist-persian-benchmarks
- Demo (Space): https://huggingface.co/spaces/sl-hapy/Salist-Pocket
- Repositorio GitHub: https://github.com/sl-HapY/salist-pocket
- Sitio web del autor: https://salist.ir
- Canal de Telegram: https://t.me/salistai
- Página de apoyo económico: https://daramet.com/salist
