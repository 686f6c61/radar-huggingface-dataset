# oneiron-dev/Qwen3.5-4B-DFlash2-GGUF

## Resumen

Qwen3.5-4B-DFlash2-GGUF es un modelo borrador (drafter) para decodificación especulativa, empaquetado en formato GGUF para llama.cpp. Lo publica el usuario oneiron-dev como conversión del drafter DFlash2 de SpaceB-Lab, asociado al modelo base Qwen/Qwen3.5-4B. Su función no es generar respuestas por sí mismo, sino proponer varios tokens candidatos que el modelo objetivo Qwen3.5-4B verifica en un solo paso, acelerando la inferencia.

El repositorio declara 782.004.736 parámetros de pesos y un tamaño total de 6,2 GB. La model card reporta una aceleración de 2,15x en decodificación greedy sobre una RTX 4090 con un solo usuario y 80 prompts de MT-Bench: 232,19 tokens/s en solitario frente a 499,10 tokens/s con el drafter. El drafter propone hasta 7 tokens por paso y consume aproximadamente 1,4 GB adicionales de VRAM.

Es relevante porque permite mejorar el throughput de un modelo de 4B en hardware de consumo sin cambiar el modelo objetivo, siempre que se use una build de llama.cpp con soporte para `--spec-type draft-dflash2`. La licencia es Apache 2.0 y el idioma declarado es inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo borrador para decodificación especulativa DFlash2 (arquitectura interna no detallada) |
| Parametros totales | 782.004.736 (según metadatos del Hub) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (la configuración de ejemplo usa `-c 4096` para el servidor) |
| Tipos de cuantizacion | Q4_K_M (archivo principal), Q4_0 (archivo `d2t98k`), según los nombres de archivo de la model card |
| Idiomas soportados | Inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF |
| Modelo base | Qwen/Qwen3.5-4B (relación: drafter) |
| Tamaño del repositorio | 6,2 GB |
| Tokens propuestos por paso | Hasta 7 (`--spec-draft-n-max 7`) |
| Memoria GPU adicional | Aproximadamente 1,4 GB |

## Arquitectura y entrenamiento

Se trata de un modelo borrador de decodificación especulativa, no de un modelo generativo autónomo. El drafter predice los siguientes tokens de Qwen3.5-4B y el modelo objetivo verifica esos candidatos en una sola pasada, conservando el prefijo coincidente. La model card no detalla la arquitectura interna del drafter (transformer, capas, mecanismo de atención) ni los datos de entrenamiento, el número de tokens o si hubo RLHF/DPO.

La técnica destacada es DFlash2, implementada en llama.cpp mediante `--spec-type draft-dflash2`. Se ofrecen dos variantes de archivo: `qwen3.5-4b-dflash2-Q4_K_M-d2t98k-Q4_0.gguf`, que propone tokens a partir de una lista recortada del vocabulario y alcanzó 2,15x, y `qwen3.5-4b-dflash2-Q4_K_M.gguf`, que conserva el vocabulario completo, requiere menos memoria GPU y midió 2,06x. Con muestreo probabilístico (`--spec-draft-sampling probabilistic`) la aceleración medida fue de 2,08x sobre 16 prompts.

## Capacidades

- Aceleración de decodificación especulativa para Qwen3.5-4B en llama.cpp, con hasta 7 tokens propuestos por paso.
- Compatibilidad con decodificación greedy y con muestreo probabilístico.
- Integración con `llama-server` mediante los parámetros `--spec-type draft-dflash2`, `--spec-draft-n-max` y `--spec-draft-p-min`.
- No es un modelo de propósito general: no genera respuestas de forma autónoma ni debe usarse como modelo objetivo.
- No dispone de soporte multimodal (`--no-mmproj` en los comandos de ejemplo).
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni multilingüismo más allá del inglés declarado.

## Casos de uso

- Servicio de chat interactivo con Qwen3.5-4B en una RTX 4090: añadir el drafter como modelo auxiliar en `llama-server` aumenta el throughput de un usuario de 232,19 a 499,10 tokens/s en el benchmark del autor, reduciendo la latencia percibida en respuestas largas.
- Generación de código en local con un modelo de 4B: el drafter acelera la emisión de secuencias largas y repetitivas típicas del código, siempre que el texto no esté dominado por tokens raros fuera de la lista recortada.
- Prototipado de aplicaciones de texto en GPU de consumo: permite servir Qwen3.5-4B cuantizado en Q4_K_M con un coste extra de unos 1,4 GB de VRAM y una mejora de velocidad superior a 2x.
- Evaluación comparativa de técnicas de decodificación especulativa: el repositorio incluye comandos y ajustes reproducibles para medir el impacto del drafter frente a la decodificación sin borrador.
- Despliegue de un asistente de un solo usuario en estación de trabajo: la model card indica que el drafting beneficia especialmente al caso de un único usuario, mientras que para varios usuarios conviene valorar el decodificado por lotes.
- Integración en pipelines de generación de texto por lotes pequeños con requisitos de latencia estrictos, usando la variante de vocabulario completo si se necesita menor consumo de memoria GPU.

## Benchmarks y rendimiento

Los datos publicados en la model card son mediciones de velocidad, no de calidad. Se obtuvieron en una RTX 4090, con un usuario, 80 prompts de MT-Bench y decodificación greedy:

| Configuración | Tokens/s | Aceleración |
|---|---|---|
| Qwen3.5-4B en solitario | 232,19 | 1,00x |
| Qwen3.5-4B con DFlash2 (`d2t98k`, lista recortada) | 499,10 | 2,15x |
| Qwen3.5-4B con DFlash2 (vocabulario completo, Q4_K_M) | No disponible (se indica 2,06x) | 2,06x |
| Qwen3.5-4B con DFlash2 y muestreo probabilístico (16 prompts) | No disponible | 2,08x |

La model card menciona además que las aceleraciones por categoría van de 1,684x en humanidades a 2,680x en matemáticas, y que el pico de memoria GPU fue de 4750 MiB. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM adicional estimada: aproximadamente 1,4 GB sobre la memoria que requiera Qwen3.5-4B.
- Pico de memoria GPU medido en el benchmark: 4750 MiB en total (modelo objetivo más drafter).
- GPU de referencia: RTX 4090. No se documentan mediciones en A100, H100 ni otras tarjetas.
- Cabe en GPU de consumo con al menos 8 GB de VRAM si el modelo objetivo se cuantiza en Q4_K_M, aunque no se especifican requisitos mínimos oficiales.
- Despliegue: `llama-server` de llama.cpp con soporte para `--spec-type draft-dflash2`; los comandos de ejemplo usan `-ngl 99 -ngld 99 -c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --jinja`.
- Throughput medido: 499,10 tokens/s con el drafter frente a 232,19 tokens/s sin él, en las condiciones del benchmark. No se publica latencia por token.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/Qwen3.5-4B-DFlash2-GGUF | 782.004.736 | No disponible | 2,15x sobre Qwen3.5-4B (RTX 4090, greedy) | Apache 2.0 | GGUF en Hugging Face |
| SpaceB-Lab/Qwen3.5-4B-DFlash2 | No disponible | No disponible | Origen del drafter convertido; sin datos propios en la información disponible | No disponible | Hugging Face |
| Drafter DFlash v1 de Anbeeld para Qwen3.5-4B | No disponible | No disponible | Ligeramente más lento que DFlash2 según la model card | No disponible | No disponible |

## Limitaciones y advertencias

- El drafter solo funciona con Qwen3.5-4B; no es compatible con otros modelos.
- La verificación de varios tokens a la vez puede alterar desempates cercanos entre tokens, de modo que el texto generado puede diferir del de Qwen3.5-4B en solitario incluso con decodificación greedy. Si se necesita exactamente la salida del modelo objetivo, hay que prescindir del drafting.
- La variante `d2t98k` propone tokens desde una lista recortada del vocabulario; los tokens raros fuera de esa lista los escribe el modelo objetivo, por lo que la aceleración se reduce en textos con muchos tokens poco frecuentes.
- La mejora está orientada a un único usuario; con varios usuarios concurrentes puede ser más eficaz el decodificado por lotes.
- Requiere una build de llama.cpp que incluya `--spec-type draft-dflash2`; las builds estándar sin ese soporte no pueden cargarlo.
- El idioma declarado es únicamente inglés; no se documenta comportamiento multilingüe.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de calidad del modelo objetivo en la información disponible.
- La licencia Apache 2.0 permite uso comercial, pero el rendimiento y la compatibilidad dependen del modelo base Qwen3.5-4B y de su propia licencia y condiciones.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.5-4B-DFlash2-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Drafter original de SpaceB-Lab: https://huggingface.co/SpaceB-Lab/Qwen3.5-4B-DFlash2
- GGUF de Qwen3.5-4B usado en los comandos: https://huggingface.co/unsloth/Qwen3.5-4B-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3.5-4B-DFlash2-GGUF/resolve/main/oneiron-release.json
