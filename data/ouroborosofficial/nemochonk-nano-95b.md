# ouroborosofficial/nemochonk-nano-95b

## Resumen

NemoChonk-Nano-95B-A7B es una cuantización comunitaria del modelo Mistral 5 Nano (NemoChonk-Nano-95B-A7B-Preview), un modelo de mezcla de expertos (MoE) de 95.000 millones de parámetros totales con aproximadamente 7.000 millones activos por token. Lo publica el usuario ouroborosofficial en Hugging Face como paquetes empaquetados específicamente para el motor de inferencia CUDA nemochonk-engine, desarrollado por el mismo autor.

El modelo resuelve un problema práctico de despliegue: ejecutar un MoE de 95B con una ventana de contexto de 262.000 tokens en una única GPU de consumo (16 GB de VRAM más 64 GB de RAM como configuración de referencia), sin acceso a NVMe durante el servicio. Se publican dos paquetes cuantizados: uno recomendado con expertos en EXL3 a 3,12 bits por peso (42,05 GiB) y otro original con cuantización asimétrica Q3_K/Q2_K (45,72 GB).

Su relevancia actual radica en que combina una arquitectura MoE de gran escala con cuantización agresiva y decodificación especulativa nativa (cabeza MTP), logrando velocidades de generación de entre 80 y 143 tokens por segundo en una RTX 5080 con contexto completo. Es, además, un caso interesante de estudio sobre cuantización de expertos enrutados y sobre la evaluación rigurosa de borradores de decodificación especulativa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) tipo transformer, con tronco denso y expertos enrutados; decodificación especulativa MTP nativa |
| Parametros totales | 95.000 millones (95B) |
| Parametros activos | Aproximadamente 7.000 millones (~7B) |
| Longitud de contexto | 262.000 tokens (262K) |
| Tipos de cuantizacion | EXL3 3,12 bpw (tipo 166, K=3 relu²) en expertos; Q3_K arriba y Q2_K abajo con imatrix asimétrica; tronco denso en Q8; KV cache en q4 |
| Idiomas soportados | No disponible |
| Licencia | Mistral 5 Ecosystem Open-Weight License (uso comercial restringido) |
| Formato de pesos | `.basalt` (formato propietario del motor nemochonk-engine / proyecto basalt) |

## Arquitectura y entrenamiento

El modelo base es Mistral 5 Nano, una arquitectura de mezcla de expertos con 95B de parámetros totales y aproximadamente 7B activos por token, con una ventana de contexto de 262.000 tokens. El tronco denso se mantiene en Q8 y reside completamente en VRAM, mientras que los expertos enrutados se cuantizan de forma agresiva y se sirven desde RAM mediante una caché de expertos gestionada por el motor. El modelo incluye una cabeza nativa de decodificación especulativa MTP (multi-token prediction) que aporta un factor de aceptación efectivo de aproximadamente 2,2 a 2,5 tokens por ronda en este modelo.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La model card se centra en el proceso de cuantización y en las mediciones del motor, no en el entrenamiento del modelo base.

Como innovación técnica destacable, la model card documenta una evaluación detallada del borrador de difusión por bloques DFlash2 de TensorFold (921M de parámetros, bloque de 16, entrenado on-policy contra este modelo). La medición con el algoritmo exacto del runtime arroja una aceptación media de 2,08 tokens por ronda en cadena lineal codiciosa, frente a los 2,57 publicados, y 0,58 de solapamiento en muestreo estocástico con T=1,0. El autor atribuye la diferencia a que el artefacto publicado omite la embedding de máscara aprendida y a que el borrador se entrenó contra salidas en bf16 mientras el servicio en producción está cuantizado. La conclusión es que, tal como se publica, el borrador no aporta ganancia sobre la cabeza MTP nativa.

## Capacidades

- Generación de texto y razonamiento en contexto largo (hasta 262.000 tokens).
- Generación de código: la model card reporta 90,9% de pass@1 en HumanEval (n=164) con el paquete q3k2k y paridad estadística con el paquete EXL3.
- Razonamiento matemático: 95,0% en GSM8K (n=200) con q3k2k y 98,0% con EXL3.
- Salidas estructuradas: la model card menciona cargas de trabajo de JSON agéntico y markdown estructurado en las mediciones del borrador.
- Decodificación especulativa nativa mediante cabeza MTP, con factor de aceptación efectivo de ~2,2–2,5 tokens por ronda.
- Servicio concurrente: hasta 4 slots simultáneos con rendimiento agregado de ~160 tokens por segundo.
- Prefill por lotes: 1.712,7 tokens por segundo con 1.024 tokens y 1.274,0 tokens por segundo con 4.096 tokens.
- Soporte de tool calling y modo agente: no se documenta explícitamente en la información disponible; la model card solo menciona cargas de trabajo de JSON agéntico en las mediciones del borrador.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistente de código en local: el modelo alcanza 140,6 tokens por segundo en decodificación de código con especulación MTP activada en una RTX 5080 de 16 GB, lo que permite integrarlo en editores y flujos de autocompletado sin depender de la nube.
- Análisis de repositorios completos: con 262.000 tokens de contexto y el tronco denso residente en VRAM, es adecuado para tareas que requieren ingerir ficheros extensos o múltiples documentos en una sola pasada.
- Generación de JSON estructurado para pipelines de agentes: la model card mide cargas de trabajo de JSON agéntico y tool-shaped, con aceptación de 2,33 tokens por ronda en el borrador DFlash2, lo que indica que el modelo se usa en escenarios de llamadas a herramientas.
- Servicio multi-cliente en una sola GPU: con 4 slots concurrentes y ~160 tokens por segundo agregados, puede atender a varios usuarios simultáneamente en un entorno de desarrollo de equipo o en una demo interna.
- Evaluación de cuantizaciones: el repositorio incluye mediciones de error relativo L2 en proyecciones de expertos (0,141–0,145 en up-projection y 0,158–0,209 en down-projection para EXL3), lo que lo convierte en una referencia útil para investigar el impacto de la cuantización en modelos MoE.
- Investigación sobre decodificación especulativa: el arnés de medición público en el repositorio basalt (`tools/dflash2bench`) permite revalidar borradores futuros contra este modelo con extracción de estados ocultos verificada bit a bit.
- Despliegue en estaciones de trabajo con RAM abundante: la configuración de referencia (16 GB de VRAM más 64 GB de RAM) es realista en equipos de desarrollo con Ryzen 9 y RTX 5080, sin necesidad de almacenamiento NVMe en la ruta de servicio.

## Benchmarks y rendimiento

| Medida | Paquete q3k2k | Paquete EXL3 |
|---|---:|---:|
| Error relativo L2 en up-projection de expertos | 0,148–0,149 | 0,141–0,145 |
| Error relativo L2 en down-projection de expertos | 0,307–0,338 | 0,158–0,209 |
| GSM8K (n=200) | 95,0% | 98,0% |
| HumanEval pass@1 (n=164) | 90,9% | Paridad estadística (~90%) |

Rendimiento medido en RTX 5080 de 16 GB con Ryzen 9 9950X3D, contexto de 262K y servicio residente:

| Carga de trabajo | Rendimiento |
|---|---:|
| Decodificación individual de código (`--spec 8` MTP) | 140,6 tok/s (q3k2k) / ~143 tok/s (EXL3) |
| Decodificación individual de prosa (`--spec 8` MTP) | 94,45 tok/s (pico 104,73) |
| Decodificación individual sin especulación | 80,3 tok/s |
| Decodificación concurrente, 4 slots | ~160 tok/s agregados |
| Prefill por lotes, 1.024 tokens | 1.712,7 tok/s |
| Prefill por lotes, 4.096 tokens | 1.274,0 tok/s |

Aceptación del borrador DFlash2 de TensorFold (921M de parámetros, bloque de 16) medida con el algoritmo exacto del runtime:

| Carga de trabajo | Aceptación en cadena lineal codiciosa | Publicado (runtime TensorFold) |
|---|---:|---:|
| JSON agéntico / con forma de herramienta | 2,33 tok/rd | 3,66 |
| Código Python | 2,32 tok/rd | 2,98 |
| Markdown estructurado | 2,31 tok/rd | No disponible |
| Prosa creativa | 1,75–1,85 tok/rd | ~2,0 |
| Global | 2,08 tok/rd | 2,57 (cadena lineal codiciosa) |

## Requisitos de hardware

- VRAM estimada: 16 GB es la configuración de referencia documentada, con el tronco denso en Q8 residente en VRAM y los expertos en RAM. El paquete EXL3 ocupa 42,05 GiB en disco y el q3k2k 45,72 GB.
- RAM del sistema: 64 GB en la configuración de referencia, necesarios para mantener los expertos enrutados fuera de la VRAM.
- GPU recomendadas: RTX 5080 de 16 GB es la GPU de referencia medida. Una RTX 4090 de 24 GB debería ofrecer margen adicional para la caché de expertos, aunque no hay mediciones publicadas en la información disponible.
- GPU de consumo: sí, cabe en una GPU de consumo de 16 GB con la configuración de 64 GB de RAM. No se documenta el rendimiento en GPUs con menos VRAM.
- Opciones de despliegue: exclusivamente el motor nemochonk-engine mediante el comando `basalt serve /ruta/al/paquete.basalt --kv q4`. No se menciona compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- En Windows con contexto completo de 262K hay que añadir `--vram-reserve-mib 2048` para evitar que la caché de expertos compita con la reserva del sistema operativo y WDDM.
- Latencia y throughput: los valores medidos aparecen en la tabla de benchmarks (80,3 a 143 tokens por segundo en decodificación individual, ~160 tokens por segundo agregados con 4 slots, y 1.274 a 1.712 tokens por segundo en prefill por lotes).

## Comparativa con modelos similares

| Modelo | Parámetros totales / activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B (este) | 95B / ~7B | 262K | Mistral 5 Ecosystem Open-Weight License | Hugging Face, formato `.basalt` |
| Mistral 5 Nano (modelo base) | 95B / ~7B | 262K | Mistral 5 Ecosystem Open-Weight License | No disponible en la información proporcionada |
| TensorFold NemoChonk-Nano-95B-A7B-DFlash2 | 921M (borrador) | No aplica (borrador) | No disponible | Hugging Face, borrador de decodificación especulativa |

No se dispone de datos de benchmarks de modelos comparables de la misma categoría en la información proporcionada. La comparativa se limita a los artefactos relacionados mencionados en la model card. El borrador DFlash2 no es un modelo equivalente sino un componente auxiliar de decodificación especulativa, y la model card concluye que, tal como se publica, no supera a la cabeza MTP nativa del modelo.

## Limitaciones y advertencias

- Licencia restrictiva: la Mistral 5 Ecosystem Open-Weight License permite redistribución con atribución, pero restringe el uso comercial para operadores de Model-as-a-Service y para organizaciones con ingresos superiores a 1.000 millones de dólares, que requieren una licencia comercial de Mistral.
- Formato propietario: los pesos están en formato `.basalt`, ligado al motor nemochonk-engine. No hay indicios de compatibilidad con ecosistemas estándar como GGUF, safetensors o vLLM.
- Calidad dependiente del paquete: el paquete original q3k2k tiene un error relativo L2 de 0,307–0,338 en la down-projection de expertos, que la model card califica como el principal problema de calidad del lanzamiento original. Se recomienda el paquete EXL3, que reduce ese error a 0,158–0,209.
- Evaluaciones con muestras pequeñas: GSM8K se midió con n=200 y HumanEval con n=164, lo que limita la precisión estadística de las cifras reportadas.
- Idioma: no se documentan los idiomas soportados; no hay garantía de rendimiento en castellano.
- Riesgo de alucinación: no se documenta ninguna evaluación de tasa de alucinación ni de calibración.
- Sesgos: no se documentan sesgos conocidos en la información disponible.
- El borrador DFlash2 publicado omite la embedding de máscara aprendida y se entrenó contra salidas en bf16, mientras el servicio en producción está cuantizado; su aceptación medida en muestras estocásticas (0,58 de solapamiento) está lejos de la publicada (6,75–7,00 tokens por ronda).
- Configuración de servicio sensible: en Windows con contexto completo hay que ajustar `--vram-reserve-mib 2048` para evitar contiendas con la reserva del sistema operativo.
- El modelo y las salidas se proporcionan tal cual, sin garantías.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ouroborosofficial/nemochonk-nano-95b
- Motor nemochonk-engine: https://github.com/ouroborosofficial/nemochonk-engine
- Borrador DFlash2 de TensorFold: https://huggingface.co/TensorFold/NemoChonk-Nano-95B-A7B-DFlash2
- Arnés de medición y extracción (rama mistral5-dflash2): https://github.com/ouroborosofficial/basalt/tree/mistral5-dflash2
- Licencia: LICENSE.md en el repositorio de Hugging Face
