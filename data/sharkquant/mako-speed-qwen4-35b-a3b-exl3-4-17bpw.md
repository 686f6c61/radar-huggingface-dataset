# SharkQuant/Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw

## Resumen

Mako Speed Qwen4-35B-A3B EXL3 4.17 bpw es una variante cuantizada con EXL3 a 4,17 bits por peso de la familia Qwen4-35B-A3B, publicada por SharkQuant el 18 de diciembre de 2026 como lanzamiento experimental v1.0. Se trata de un modelo de mezcla de expertos (MoE) derivado del checkpoint BF16 del mismo autor (`SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16`), en el que se ha aplicado una fusión de cuatro adaptadores de codificación sobre las proyecciones Gated DeltaNet sin necesidad de LoRA en tiempo de ejecución.

El interés inmediato del modelo está en su perfil de eficiencia: en las pruebas del autor sobre una única Intel Arc Pro B70, Mako Speed logra un 9,13 % más de respuestas correctas por minuto, un 9,53 % menos de tokens de razonamiento y un 8,26 % menos de energía de GPU por problema resuelto en comparación con el baseline Swift a la misma precisión EXL3, a costa de una caída de 1,11 % relativa en precisión global. El checkpoint ocupa 20,28 GB (repositorio de 21,3 GB) y se distribuye bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con proyecciones Gated DeltaNet; detalles internos no disponibles |
| Parametros totales | 35B (segun la denominacion Qwen4-35B-A3B); desglose exacto no disponible |
| Parametros activos | ~3B (segun la denominacion A3B); cifra exacta no disponible |
| Longitud de contexto | No disponible en la model card; en las pruebas del autor se usó una ventana compartida de 524.288 tokens entre 8 slots |
| Tipos de cuantizacion | EXL3 a 4,17 bits por peso (unica publicada con esta ficha); checkpoint BF16 disponible en el modelo base |
| Idiomas soportados | No disponible (el campo `language` del repositorio no está poblado) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (tres ficheros indexados, junto con tokenizer, configuración y metadatos de cuantización) |

## Arquitectura y entrenamiento

La arquitectura base es un transformer de mezcla de expertos etiquetado como `qwen4` con 35B parámetros totales y alrededor de 3B activos por token, y que incorpora 90 proyecciones Gated DeltaNet según se deduce de la descripción del proceso de fusión. Sobre el checkpoint cuantizado EXL3 a 4,17 bpw, SharkQuant mezcló a partes iguales cuatro adaptadores de codificación (uno por cada modelo Fable 5, DeepSeek V4.1 Flash, GLM 5.2 y Kimi K3) y aplicó la mezcla con una intensidad de 1,50× sobre las 90 proyecciones Gated DeltaNet, dejando intactos los pesos de atención y de los expertos. Las proyecciones Gated DeltaNet sugieren una arquitectura híbrida con capas de atención lineal o recurrente combinadas con atención convencional, aunque la model card no explicita el reparto de capas.

El resultado es un checkpoint fusionado que no requiere LoRA en inferencia. El autor no publica cifras de tokens de preentrenamiento, composición del dataset, ni si hubo etapas de RLHF o DPO para la variante Speed; la model card solo detalla la fusión de adaptadores, que actúa como ajuste adicional sobre el checkpoint Swift.

## Capacidades

- Generación de texto y razonamiento multi-paso con modo de razonamiento configurable (las pruebas usan "low reasoning effort" y el modelo reduce tokens de razonamiento respecto a Swift).
- Programación y depuración de código: es el dominio donde se han evaluado los adaptadores fusionados; la precisión en codificación empata con Swift y mejora un 1,08 % relativo en depuración multi-fichero.
- Matemáticas y ciencia: rendimiento similar al baseline Swift, con +3,85 % relativo en ciencia y −3,41 % en matemáticas.
- Uso de herramientas: etiquetado en las pruebas como "exact tool use", con rendimiento equivalente a Swift (−3,21 % relativo).
- Planificación de tareas de varios pasos (dominio evaluado, −3,47 % relativo frente a Swift).
- Capacidades financieras cuantitativas evaluadas sin degradación significativa (−1,68 % relativo).
- Etiquetas de pensamiento integradas en el formato de salida del modelo base, que el autor contabiliza como "reasoning tokens".

## Casos de uso

- Asistente de programación en IDE local: con 3B parámetros activos y 20,28 GB en EXL3, el modelo se desplegaría en un equipo con una Intel Arc Pro B70 para autocompletado y explicación de código; el empate en precisión de codificación con Swift lo hace apto para asistencia interactiva sin consumir cuota de API.
- Revisión de pull requests y depuración multi-fichero: el autor reporta +1,08 % relativo en depuración multifile; el modelo puede revisar diffs y proponer correcciones cuando el contexto del repo se gestiona con la ventana compartida de 8 slots y 524K tokens.
- Automatización de tareas de cálculo cuantitativo: en prototipos de finanzas cuantitativas, el perfil de apenas −1,68 % relativo frente a Swift permite ejecutar análisis y explicaciones de series financieras en local; el autor advierte explícitamente de que sus tests no acreditan idoneidad para decisiones de alto riesgo.
- Pipelines de código en integración continua: el modelo puede ejecutarse como servicio xe-serve con 8 slots concurrentes para generar tests y revisar ficheros; el coste energético por respuesta correcta es un 8,26 % inferior al baseline, útil en granjas de GPUs.
- Generación de documentación técnica y resúmenes de código: la capacidad de seguir instrucciones y el control de tokens de salida (−9,53 % de tokens de razonamiento) reducen la longitud de las respuestas generadas de forma automática.
- Investigación de cuantización y fusión de adaptadores: el checkpoint sirve como referencia reproducible de EXL3 a 4,17 bpw sobre Intel Arc Pro B70, con instrucciones paso a paso en la model card para descargar el checkpoint y configurar xe-serve.

## Benchmarks y rendimiento

Los resultados publicados comparan Mako Speed con Swift (baseline) a la misma cuantización EXL3 4,17 bpw sobre una Intel Arc Pro B70, con xe-serve 0.16.0, Glimpse adaptativo, "low reasoning effort", temperatura cero, semilla 472 y límite de 512 tokens. Las variaciones son relativas a Swift:

| Métrica | Swift | Mako Speed | Delta relativo |
|---|---|---|---|
| Respuestas correctas por minuto | Baseline | Superior | +9,13 % (IC 95 %: +4,84 % a +13,60 %) |
| Energía de GPU por respuesta correcta | Baseline | Inferior | −8,26 % (IC 95 %: −11,83 % a −4,56 %) |
| Tokens de razonamiento | Baseline | Inferior | −9,53 % |
| Tokens totales de salida | Baseline | Inferior | −9,4 % |
| Precisión global | Baseline | Inferior | −1,11 % (IC 95 %: −2,50 a +0,71 puntos) |
| Codificación | Baseline | Igual | −1,38 % |
| Depuración multifile | Baseline | Superior | +1,08 % |
| Matemáticas | Baseline | Inferior | −3,41 % |
| Ciencia | Baseline | Superior | +3,85 % |
| Finanzas cuantitativas | Baseline | Inferior | −1,68 % |
| Planificación | Baseline | Inferior | −3,47 % |
| Uso exacto de herramientas | Baseline | Inferior | −3,21 % |

El autor señala que los intervalos de confianza de la precisión global incluyen el cero, por lo que el experimento no establece un ganador en precisión, y que las mejoras en codificación y depuración son exploratorias. La velocidad de decodificación aumentó menos de un 1 % frente a Swift. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: el checkpoint pesa 20,28 GB en EXL3 4,17 bpw, por lo que requiere al menos 21 GB de memoria en GPU más espacio para buffers; la model card indica además aproximadamente 22,5 GB de activos externos para el runtime, suma total del orden de 43 GB si se mantienen en memoria.
- GPU recomendadas: Intel Arc Pro B70 es la plataforma validada por el autor (ejecución simple con xe-serve 0.16.0). No hay datos de ejecución en NVIDIA A100, H100 ni RTX 4090 publicados para este checkpoint.
- GPU de consumo: no cabe en tarjetas con menos de 24 GB de VRAM sin descarga a memoria del sistema, y el formato EXL3 no es compatible con llama.cpp ni Ollama; no hay confirmación de soporte en RTX 4090 más allá de la capacidad teórica de la suma de pesos y activos externos.
- Opciones de despliegue: xe-serve 0.16.0 con backend EXL3; no se publican instrucciones para vLLM, TGI, llama.cpp u Ollama.
- Latencia y throughput: en el test del autor con 8 slots concurrentes, 512 tokens de salida máximo, KV en INT8 y chunks de prefill de 4.096 tokens, la velocidad de decodificación fue inferior a un 1 % superior a la de Swift; no se reporta latencia absoluta ni tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Mako Speed Qwen4-35B-A3B EXL3 (este) | 35B totales / ~3B activos | EXL3 4,17 bpw | 524.288 tokens compartidos en 8 slots en las pruebas | +9,13 % respuestas correctas/min y −8,26 % energía vs. Swift; −1,11 % precisión global | Apache 2.0 | Hugging Face, 20,28 GB |
| Mako Pro Qwen4-35B-A3B EXL3 | 35B totales / ~3B activos | EXL3 4,17 bpw | Igual configuración de prueba | +7,16 % respuestas correctas/min, +3,03 % en codificación y depuración, −0,17 % precisión global | No disponible en la información | Hugging Face |
| Swift Qwen4-35B-A3B EXL3 | 35B totales / ~3B activos | EXL3 4,17 bpw | Igual configuración de prueba | Baseline de precisión global en las pruebas del autor | No disponible en la información | Hugging Face |
| Qwen4-35B-A3B BF16 (modelo base) | 35B totales / ~3B activos | BF16 (sin cuantizar) | No disponible | No disponible | No disponible en la información | Hugging Face (`SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16`) |

## Limitaciones y advertencias

- El propio autor califica el lanzamiento como experimental v1.0; los resultados se obtuvieron con prompts sintéticos frescos y no garantizan transferencia a cargas reales.
- La precisión global cae un 1,11 % relativo frente a Swift y el intervalo de confianza incluye cero; no hay evidencia estadística de superioridad en precisión.
- El modelo está optimizado para eficiencia y no para precisión máxima: los dominios de matemáticas, planificación y uso de herramientas empeoran entre un 1,68 % y un 3,47 % relativo frente a Swift.
- El autor advierte explícitamente de que las pruebas no acreditan idoneidad para trading ni para decisiones de alto riesgo; conviene revisar código y llamadas a herramientas generadas.
- El formato EXL3 solo está documentado para xe-serve sobre Intel Arc Pro B70; no hay confirmación de soporte en ecosistemas estándar (vLLM, llama.cpp, Ollama, TGI), lo que limita su portabilidad.
- Los idiomas soportados no están declarados en el repositorio; se desconoce la cobertura multilingüe real.
- El checkpoint requiere 20,28 GB de pesos más aproximadamente 22,5 GB de activos externos, lo que puede exceder la VRAM de tarjetas de consumo.
- La licencia Apache 2.0 permite uso comercial con atribución, pero al ser un modelo experimental sin garantías de calidad, no es recomendable desplegarlo en producción sin evaluaciones propias.
- Riesgo de alucinación y sesgos: no hay información específica en la model card.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw
- Pesos BF16 del modelo base: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-BF16
- Variante Mako Pro: https://huggingface.co/SharkQuant/Mako-Pro-Qwen4-35B-A3B-EXL3-4.17bpw
- Baseline Swift: https://huggingface.co/SharkQuant/Swift-Qwen4-35B-A3B-EXL3-4.17bpw
- Colección SharkQuant Mako Qwen4 Fusion Series: https://huggingface.co/collections/SharkQuant/sharkquant-mako-qwen4-fusion-series-6b254d8cd4b4c1d0ded8c41c
- Carpeta del checkpoint dentro del repositorio: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw/tree/main/v1.0-experimental/model
- Imagen de resultados de la comparativa: https://huggingface.co/SharkQuant/Mako-Speed-Qwen4-35B-A3B-EXL3-4.17bpw/resolve/main/mako-speed-results.png
