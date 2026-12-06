# SusanHill/zils-lite-v1

## Resumen

Zils-lite-v1 es un modelo de lenguaje publicado en Hugging Face por el usuario SusanHill bajo licencia Apache 2.0. Se trata de un fine-tune de tipo "d3-lite" sobre una mezcla de modelos (soup) del pool denominado "Zils soup pool", según la escueta model card del autor. El modelo emplea la arquitectura etiquetada como `qwen3_5` en los metadatos del repositorio, con pesos en formato safetensors y código personalizado (`custom_code`), lo que implica que su carga requiere confiar en implementaciones específicas del autor.

El recuento real de parámetros a partir de los tensores safetensors es de 852.985.920 (aproximadamente 853 millones), lo que lo sitúa en la categoría de modelos pequeños, aptos para inferencia en hardware de consumo. El repositorio ocupa 3,4 GB, un tamaño coherente con pesos en precisión de 16 bits para ese número de parámetros.

La relevancia de este modelo es limitada y debe evaluarse con cautela: cuenta con 80 descargas, ningún "like", no declara idiomas soportados, no especifica pipeline y la documentación es prácticamente inexistente (una sola frase). Es un artefacto experimental de un autor individual más que un modelo con garantías para producción. Su interés principal reside en ser un ejemplo de fine-tune ligero sobre arquitectura Qwen 3.5 y en su licencia permisiva, no en un rendimiento verificado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen3_5 (según tag del repositorio; detalles no disponibles) |
| Parametros totales | 852.985.920 (~853 M) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con `custom_code`) |

## Arquitectura y entrenamiento

La única información disponible sobre la arquitectura es el tag `qwen3_5`, que sugiere una base de la familia Qwen 3.5, presumiblemente un transformer decoder-only. El repositorio incluye la etiqueta `custom_code`, lo que indica que la carga del modelo depende de código Python propio del autor y no de una clase estándar de Transformers; esto es un factor de riesgo relevante para reproducibilidad y auditoría.

Respecto al entrenamiento, la model card solo indica que es un "d3-lite fine-tune of the current soup for the Zils soup pool". No se especifica el número de tokens de entrenamiento, la composición del dataset, si hubo RLHF, DPO o cualquier otra fase de alineamiento, ni qué modelos componen la mezcla original. Tampoco se documentan innovaciones técnicas como decodificación especulativa o atención lineal. Toda esta información debe considerarse no disponible.

## Capacidades

- Generación de texto autoregresiva, por herencia de la arquitectura base Qwen 3.5 (no verificada en la documentación).
- Razonamiento y código: plausibles dado el linaje Qwen, pero sin datos publicados que lo confirmen.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles; el autor no declara idiomas.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.

## Casos de uso

- Prototipado rápido de asistentes conversacionales en local: con ~853 M de parámetros, el modelo puede ejecutarse en una GPU de consumo y servir como banco de pruebas para pipelines de chat antes de migrar a un modelo mayor.
- Experimentación académica con fine-tunes sobre Qwen 3.5: útil para estudiar el efecto de mezclas (soups) y fine-tunes ligeros en modelos pequeños, siempre que se audite el `custom_code`.
- Generación de texto de bajo coste en entornos con recursos limitados: su tamaño permite desplegarlo en una sola GPU o incluso en CPU con cuantización, aunque esta no esté documentada.
- Filtrado y clasificación de texto en pipelines internos: tareas de etiquetado o resumen corto donde la latencia importa más que la calidad puntera.
- Evaluación comparativa de metodologías de "model soup": sirve como caso de estudio reproducible (con reservas) para investigar técnicas de fusión de pesos.
- Base para fine-tunes posteriores de dominio específico: al ser pequeño y Apache 2.0, puede ajustarse con LoRA en hardware modesto para tareas concretas, previa validación de su calidad base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: en torno a 1,7 GB solo para pesos (853 M × 2 bytes), más overhead de activaciones y KV cache; presupuesto realista de 3-4 GB.
- VRAM estimada en cuantización de 8 bits: ~0,9 GB de pesos; en 4 bits: ~0,5 GB (cuantizaciones no publicadas por el autor; habría que generarlas).
- GPU recomendadas: cualquier GPU consumer moderna sirve; RTX 3060 12 GB, RTX 4060 Ti, RTX 4090 ofrecen margen sobrado. En el ámbito profesional, A100 o H100 son innecesarias para este tamaño.
- Cabe en GPU consumer: sí, en prácticamente cualquier GPU con 4 GB o más de VRAM; también es viable en CPU.
- Opciones de despliegue: al requerir `custom_code`, la vía natural es `transformers` con `trust_remote_code=True`; llama.cpp/Ollama/vLLM solo serían aplicables si se generan conversiones GGUF o se valida compatibilidad, algo no documentado.
- Latencia y throughput: no disponibles; por tamaño, se espera throughput alto en GPU consumer, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zils-lite-v1 | ~853 M | no disponible | Apache 2.0 | Hugging Face, 80 descargas |
| Qwen2.5-0.5B | ~494 M | 32 768 tokens (versión base) | Apache 2.0 | Ampliamente disponible y documentado |
| Qwen2.5-1.5B | ~1,5 B | 32 768 tokens (versión base) | Apache 2.0 | Ampliamente disponible y documentado |
| SmolLM2-1.7B | ~1,7 B | 8 192 tokens | Apache 2.0 | Hugging Face, muy documentado |

La comparación con alternativas consolidadas deja a Zils-lite-v1 en desventaja por falta de documentación, benchmarks y ecosistema (sin GGUF, sin integración en frameworks estándar). Su única ventaja relativa es la licencia permisiva, compartida con casi todos sus competidores.

## Limitaciones y advertencias

- Documentación mínima: la model card es una sola frase; no hay información sobre datos, entrenamiento ni evaluación.
- `custom_code`: la carga requiere `trust_remote_code=True`, lo que implica ejecutar código no auditado; riesgo de seguridad y de reproducibilidad.
- Sesgos desconocidos: al no documentarse el corpus de entrenamiento, no es posible evaluar sesgos de género, raza, idioma o ideológicos.
- Riesgo de alucinación: alto en modelos pequeños sin alineamiento documentado; no hay evidencia de RLHF o DPO.
- Idiomas y contexto no declarados: no se puede asumir soporte multilingüe ni una ventana de contexto concreta.
- Licencia Apache 2.0: permite uso comercial, pero el usuario asume toda la responsabilidad sobre la calidad y legalidad del modelo y del código personalizado asociado.
- Madurez: 80 descargas y 0 likes indican un artefacto experimental sin validación comunitaria; no recomendable para producción sin evaluación propia exhaustiva.
- Fechas de creación y actualización en 2026: conviene verificar la vigencia y posibles actualizaciones del repositorio antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/SusanHill/zils-lite-v1
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
