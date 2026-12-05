# xyntraistudios/xyntrai-joselyn-gemma-4-31B-NSFW

## Resumen

Xyntrai Joselyn Gemma 4 31B NSFW es un ajuste fino (finetune) del modelo TheDrummer/Artemis-31B-v1.2, publicado por el estudio xyntraistudios. Está orientado explícitamente al roleplay conversacional y a contenido para adultos, y se distribuye bajo licencia Apache 2.0 con la etiqueta `not-for-all-audiences`. El modelo cuenta con 31.273.088.876 parámetros reales según los pesos en safetensors, lo que lo sitúa en la categoría de modelos densos de aproximadamente 31B.

El modelo se presenta como la propuesta "premium" de roleplay del estudio y emplea la plantilla ChatML adaptada a Gemma, según indica su model card. Hereda la arquitectura y el entrenamiento del modelo base Artemis-31B-v1.2, sobre el que se ha realizado un ajuste adicional orientado a conversación y roleplay sin filtros. Su relevancia es limitada en el ecosistema general: no tiene descargas ni likes registrados, y la información técnica publicada es mínima.

La ficha se ha elaborado con los datos disponibles en Hugging Face y la model card; cualquier especificación no publicada se indica explícitamente como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivada de Gemma; detalles no disponibles) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en safetensors; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |
| Tamano del repositorio | 62.6 GB |
| Libreria | transformers |
| Modelo base | TheDrummer/Artemis-31B-v1.2 |
| Plantilla de chat | ChatML adaptada a Gemma (segun model card) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del modelo. Por los tags (`gemma4`, `image-text-to-text`) y el nombre, se infiere una base de la familia Gemma, pero la model card no confirma la variante exacta ni si conserva capacidades multimodales. El modelo es un ajuste fino del checkpoint TheDrummer/Artemis-31B-v1.2, que a su vez es un finetune de la familia Gemma de 31B; el autor no documenta el volumen de tokens, la composición del dataset de ajuste ni si se emplearon técnicas de RLHF o DPO.

La única innovación técnica declarada es el uso de una plantilla ChatML adaptada a Gemma, lo que facilita la integración con pipelines conversacionales estándar. No hay información sobre decodificación especulativa, atención lineal ni otras optimizaciones.

## Capacidades

- Generación de texto conversacional multi-turno orientada a roleplay.
- Contenido para adultos (NSFW) sin filtros declarados, según los tags del repositorio.
- Soporte de plantilla ChatML para conversaciones con roles de sistema, usuario y asistente.
- Capacidades multilingües: solo inglés declarado.
- Tool calling / function calling: no disponible.
- Uso como agente o razonamiento multi-paso: no documentado.
- Capacidades de visión: el tag `image-text-to-text` sugiere posible herencia multimodal del modelo base, pero no se confirma en la model card.

## Casos de uso

- Roleplay conversacional para adultos: el modelo está entrenado específicamente para mantener personajes y conversaciones multi-turno sin restricciones de contenido, con la plantilla ChatML que facilita la gestión de roles y contexto.
- Creación de personajes virtuales interactivos: adecuado para aplicaciones de entretenimiento con personalidades definidas mediante system prompts, dado su ajuste orientado a la coherencia de personaje.
- Generación de ficción y narrativa adulta: puede emplearse para redactar relatos y diálogos con contenido explícito, un nicho donde los modelos alineados suelen rechazar la petición.
- Prototipado de chatbots de rol en inglés: su licencia Apache 2.0 permite integrarlo en productos comerciales de entretenimiento sin restricciones de uso derivadas de la licencia.
- Investigación sobre modelos sin alineación: útil para estudiar comportamiento de modelos finetuneados sin filtros de seguridad en entornos controlados.
- Evaluación comparativa de finetunes de roleplay: sirve como punto de comparación frente a otros finetunes de la familia Gemma/Artemis en tareas de conversación abierta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con pesos en bf16 (62.6 GB de repositorio) se necesitan al menos 64 GB de VRAM; en cuantización de 8 bits, en torno a 32-35 GB; en 4 bits, aproximadamente 18-20 GB.
- GPU recomendadas: A100 80 GB o H100 para bf16; A100 40 GB o L40S para 8 bits; RTX 4090 (24 GB) solo viable con cuantización de 4 bits.
- GPU de consumo: cabe en RTX 4090 y RTX 3090 únicamente con cuantización agresiva (4 bits) y ventanas de contexto moderadas.
- Opciones de despliegue: transformers (soporte nativo declarado); vLLM y TGI para serving en bf16; llama.cpp u Ollama requerirían conversión a GGUF, no publicada por el autor.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Xyntrai Joselyn Gemma 4 31B NSFW | 31.3B | No disponible | Apache 2.0 | Finetune de roleplay NSFW sobre Artemis-31B |
| TheDrummer/Artemis-31B-v1.2 | ~31B | No disponible | No disponible | Modelo base del anterior; orientado a roleplay |
| Finetunes NSFW de la familia Gemma 27B/31B | ~27-31B | Variable | Variable | Alternativas habituales en roleplay sin filtros |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Contenido NSFW: el modelo está diseñado para generar contenido para adultos; no es apto para menores ni para despliegues sin control de acceso.
- Sesgos: no documentados por el autor; cabe esperar los sesgos heredados del modelo base y del dataset de ajuste.
- Alucinación: sin datos de evaluación; el ajuste orientado a roleplay puede priorizar la coherencia narrativa sobre la veracidad factual.
- Idiomas: solo inglés declarado; el rendimiento en castellano no está garantizado.
- Contexto: longitud máxima no publicada; no debe asumirse una ventana concreta sin verificar en la configuración del modelo.
- Licencia: Apache 2.0 permite uso comercial, pero el autor no aclara las obligaciones derivadas del modelo base; conviene revisar la licencia de TheDrummer/Artemis-31B-v1.2 antes de producción.
- Madurez: cero descargas y cero likes en el momento de la consulta; sin evidencia de comunidad ni mantenimiento.
- Etiqueta `not-for-all-audiences`: puede limitar su uso en plataformas con políticas de contenido restrictivas.

## Enlaces

- Hugging Face: https://huggingface.co/xyntraistudios/xyntrai-joselyn-gemma-4-31B-NSFW
- Modelo base: https://huggingface.co/TheDrummer/Artemis-31B-v1.2
- Sitio del autor: https://xyntraistudios.com/
