# Swastidip/astro-slm

## Resumen

AstroSLM es un asistente de astronomía de código abierto desarrollado por el equipo Star Warriors para la competición COSMOTHON 2026. Se trata de un ajuste fino (fine-tuning) supervisado de Qwen3.5 en dos variantes: una de 9B parámetros (5,8 GB en cuantización Q4_K_M) pensada para escritorio y otra de 2B parámetros (1,3 GB) destinada a teléfonos Android mediante PocketPal. El modelo está diseñado para funcionar completamente en local, sin conexión a internet, y combina conocimiento astronómico con la capacidad de invocar una herramienta externa de cálculo del cielo (Skyfield con tablas planetarias de la NASA JPL) para responder preguntas sobre posiciones y visibilidad de astros.

La relevancia de este proyecto radica en su enfoque híbrido: el modelo no inventa posiciones astronómicas, sino que delega esos cálculos en una herramienta determinista y etiqueta cada respuesta con su origen (cálculo, conocimiento del modelo o Wikipedia si se activa la opción en línea). El ajuste se realizó con QLoRA de 4 bits sobre unos 6.000 ejemplos generados a partir de artículos de Wikipedia, fichas planetarias de la NASA y comunicados de ESA/Webb. La licencia Apache 2.0 permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5) |
| Parametros totales | 1.881.825.088 (variante 2B); variante 9B no disponible en metadatos |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (compatible con llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5, un transformer decoder-only, y se ajusta mediante QLoRA de 4 bits con Unsloth sobre una GPU T4 gratuita de Kaggle durante aproximadamente 2,2 horas. El conjunto de entrenamiento consta de unos 6.000 ejemplos: pares pregunta-respuesta generados por Qwen3-235B (vía OpenRouter) a partir de unas 2.100 entradas de Wikipedia sobre astronomía, fichas planetarias de la NASA y 129 comunicados de ESA/Webb, más unos 300 ejemplos específicos que enseñan al modelo cuándo y cómo invocar la calculadora del cielo. No se menciona uso de RLHF ni DPO.

La innovación técnica principal no reside en la arquitectura del modelo, sino en el patrón de uso: el modelo actúa como planificador que decide si una pregunta requiere cálculo astronómico (en cuyo caso emite una llamada a herramienta) o si puede responderse desde su conocimiento. La versión de 2B se guarda en el diseño GGUF antiguo de Qwen3.5 para mantener compatibilidad con versiones anteriores de llama.cpp, como la incluida en PocketPal 1.25.

## Capacidades

- Generación de texto conversacional en inglés sobre temas de astronomía.
- Razonamiento y respuesta a preguntas de conocimiento astronómico (quiz MMLU astronomy).
- Tool calling / function calling para invocar una calculadora del cielo basada en Skyfield y tablas planetarias de la NASA JPL.
- Razonamiento multi-paso limitado: el modelo decide si necesita la herramienta, la invoca y explica los resultados.
- Modo "thinking" disponible en el modelo base, aunque la documentación recomienda desactivarlo en el caso de uso en teléfono.
- Capacidad de reconocer sus propias limitaciones y admitir que no puede calcular algo sin conexión (por ejemplo, lluvias de meteoros).
- No soporta visión, audio ni otros idiomas además del inglés.

## Casos de uso

- Asistente astronómico de escritorio sin conexión: el modelo de 9B responde preguntas sobre qué es visible esta noche en una ubicación y hora dadas, delegando el cálculo en Skyfield y explicando los números resultantes. Adecuado porque el cálculo determinista elimina el riesgo de alucinación en posiciones astronómicas.
- Aplicación educativa en Android: la variante de 2B cabe en 1,3 GB y corre en PocketPal a unos 13 tokens por segundo en un Realme P3 Ultra de 8 GB de RAM, útil para aprendizaje de conceptos astronómicos en movilidad.
- Chat de divulgación astronómica: responde preguntas conceptuales ("¿por qué el cielo es azul?") etiquetando la respuesta como procedente del conocimiento del modelo, lo que permite al usuario distinguir entre cálculo y memoria.
- Integración en pipelines de agentes con tool use: el modelo sirve como ejemplo funcional de cómo un SLM decide invocar herramientas externas y formatea sus entradas, reutilizable como plantilla para otros dominios con herramientas deterministas.
- Verificación factual opcional con Wikipedia: el interruptor de internet permite consultar Wikipedia para preguntas factuales y citar el artículo usado, útil en contextos donde se requiere trazabilidad de fuentes.
- Docencia universitaria de astronomía básica: el modelo puede generar preguntas tipo quiz (MMLU astronomy 91,4% en la variante 9B) y servir como banco de preguntas o asistente de repaso.
- Prototipado de asistentes de dominio con hardware limitado: demuestra que un ajuste QLoRA de 2,2 horas en una T4 gratuita produce mejoras sustanciales (de 57,2% a 71,1% en el quiz para el 2B), como referencia para proyectos de bajo presupuesto.

## Benchmarks y rendimiento

| Test | Qwen3.5-9B sin entrenar | AstroSLM 9B |
|---|---|---|
| Quiz de astronomía (MMLU astronomy, 152 preguntas) | 90,1% | 91,4% |
| Preguntas de cielo: calculadora rellenada correctamente (20) | 19/20 | 20/20 |
| Respuestas de cielo: correctas / parciales / incorrectas (20) | 18 / 2 / 0 | 15 / 5 / 0 |

| Test | Qwen3.5-2B sin entrenar | AstroSLM 2B |
|---|---|---|
| Quiz de astronomía (MMLU astronomy) | 57,2% | 71,1% |

Nota: en las respuestas de cielo, el modelo sin entrenar obtuvo más respuestas completamente correctas (18 frente a 15), aunque el ajuste corrigió la única entrada errónea a la calculadora. El modelo de 2B no dispone de calculadora del cielo en la versión de teléfono.

## Requisitos de hardware

- VRAM estimada: unos 5,8 GB para la variante 9B en Q4_K_M; unos 1,3 GB para la variante 2B en Q4_K_M.
- GPU recomendadas: la variante 9B está probada en un MacBook Air M4 con 16 GB de RAM unificada; la variante 2B en un Realme P3 Ultra con 8 GB de RAM. No se especifican GPU dedicadas (A100, H100, RTX 4090) en la documentación.
- Cabe en hardware de consumo: sí, tanto en Apple Silicon de 16 GB como en teléfonos Android de 8 GB.
- Opciones de despliegue: llama.cpp (llama-server) para escritorio; PocketPal para Android; el modelo es compatible con endpoints de Hugging Face.
- Latencia y throughput: aproximadamente 11-18 tokens por segundo en un MacBook Air M4; unas respuestas de cielo tardan unos 15 segundos porque la calculadora se ejecuta primero; la primera carga del modelo tarda unos 30 segundos y descarga 17 MB de tablas planetarias. En el teléfono, unos 13 tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (MMLU astronomy) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AstroSLM 9B | ~9B (no confirmado en metadatos) | No disponible | 91,4% | Apache 2.0 | GGUF en Hugging Face |
| AstroSLM 2B | 1.881.825.088 | No disponible | 71,1% | Apache 2.0 | GGUF en Hugging Face |
| Qwen3.5-9B base | ~9B | No disponible | 90,1% | No disponible | Hugging Face (Qwen) |
| Qwen3.5-2B base | ~2B | No disponible | 57,2% | No disponible | Hugging Face (Qwen) |

No se dispone de datos de otros modelos especializados en astronomía para comparar en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo pequeño: puede equivocarse en fechas y cifras recuperadas de memoria (por ejemplo, detalles de Chandrayaan-3 y Aditya-L1, número de lunas de Júpiter) y repetir mitos como que la Gran Muralla es visible desde el espacio.
- La variante de 2B para teléfono no incluye la calculadora del cielo; si se le pregunta qué hay visible esta noche, tenderá a inventar posiciones o tiempos.
- Solo soporta inglés; no hay capacidades multilingües documentadas.
- Riesgo de alucinación en preguntas factuales fuera del dominio astronómico o en detalles concretos; el interruptor de Wikipedia (desactivado por defecto) mitiga parcialmente este riesgo.
- La longitud de contexto no está especificada en la documentación; las conversaciones largas ralentizan la inferencia en PocketPal.
- El modo "thinking" del modelo base puede degradar la experiencia en el teléfono; la documentación recomienda desactivarlo.
- La versión de Windows no está probada; solo macOS (Apple Silicon) y Linux están documentados para escritorio.
- Las respuestas de cielo en la variante 9B tienen más respuestas parciales (5 frente a 2) que el modelo sin entrenar, aunque ninguna incorrecta.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base Qwen3.5 puede tener sus propias condiciones que conviene revisar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Swastidip/astro-slm
- Repositorio de código: https://github.com/UntetheredWind/Astro-SLM
- Fuentes de datos: https://github.com/UntetheredWind/Astro-SLM/blob/main/data/SOURCES.md
- Directorio de entrenamiento: https://github.com/UntetheredWind/Astro-SLM/tree/main/train
- Demo en vídeo: https://huggingface.co/Swastidip/astro-slm/resolve/main/demo.mp4
- PocketPal (Android): https://github.com/a-ghorbani/pocketpal-ai
- llama.cpp: https://github.com/ggml-org/llama.cpp
- uv: https://docs.astral.sh/uv/
