# simoniceberg/Nex-IC-Flash-NVFP4

## Resumen

Nex-IC-Flash-NVFP4 es una conversión experimental (v0.1) del modelo Nex-IC-Flash de Nex-AGI, cuantizada en NVFP4 para ejecución local orientada a generación y verificación de RTL, y diseño de circuitos. La publica el usuario simoniceberg como release independiente y deriva del checkpoint base nex-agi/Nex-IC-Flash, que a su vez adapta Qwen3.8 Flash Next a tareas de diseño analógico, digital y físico.

La relevancia de esta ficha radica en que demuestra una ruta de cuantización agresiva (NVFP4 en expertos enrutados, FP8 en la tabla de búsqueda respaldada por disco y mayor precisión en el resto de tensores) para reducir el peso en disco a 132,68 GB repartidos en 120 shards de safetensors. El modelo está pensado para ejecutarse en hardware local como una DGX Spark GB10, aunque requiere un runtime parcheado (vLLM con ModelOpt y un lector de disco personalizado), no disponible en el repositorio.

No se dispone de datos sobre arquitectura interna, número de parámetros, longitud de contexto ni idiomas soportados en la información proporcionada; el autor solo indica que la conversión se ha probado con entrada de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el modelo base adapta Qwen3.8 Flash Next; no se detalla la arquitectura interna) |
| Parametros totales | No disponible (el recuento de parámetros del repo no está verificado y no debe inferirse) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (expertos enrutados), FP8 (tabla de búsqueda respaldada por disco), mayor precisión en el resto de tensores; calibración de activaciones con 882 tokens |
| Idiomas soportados | No disponible |
| Licencia | Qwen Community License 1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (120 shards indexados, 132,68 GB) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base ni del checkpoint cuantizado. El autor indica que Nex-IC-Flash adapta Qwen3.8 Flash Next a tareas de diseño analógico, digital y físico, y que esta conversión emplea NVFP4 en los expertos enrutados, lo que sugiere una arquitectura con mezcla de expertos (MoE), aunque no se confirma explícitamente. La tabla de búsqueda (PLE) se almacena en FP8 con respaldo en disco, y el resto de tensores conserva mayor precisión.

La cuantización se calibró con 882 tokens de activaciones. El autor advierte que el runtime necesario (vLLM 0.28.1rc1.dev388+g8a728663c parcheado con ModelOpt, un lector de disco personalizado para la tabla PLE y un ajuste local de configuración de atención dispersa) está fuera del repositorio y que no se ha verificado vLLM estándar ni un comando de lanzamiento genérico. No se detallan datos de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF o DPO.

## Capacidades

- Generación de texto orientada a RTL (Register Transfer Level), verificación y diseño de circuitos.
- Tareas de diseño analógico, digital y físico heredadas del modelo base Nex-IC-Flash.
- Modo de razonamiento con etiquetas think (el autor menciona "thinking off" en las pruebas, lo que implica que el modelo base soporta un modo de pensamiento).
- Entrada de texto verificada; no se confirma soporte de visión, audio ni otras modalidades.
- No se documenta soporte de tool calling, function calling ni comportamiento agente en esta conversión, aunque el modelo base se evaluó con un arnés de agente.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Generación de RTL para módulos digitales: el modelo puede producir código Verilog o SystemVerilog a partir de especificaciones en texto, aprovechando su adaptación específica a tareas de diseño digital; en las pruebas del autor obtuvo 29/40 en tareas RTL fáciles sin código inicial.
- Verificación de circuitos: puede asistir en la generación de testbenches y comprobaciones de propiedades, dado su enfoque en verificación RTL.
- Diseño analógico asistido: el modelo base está adaptado a diseño analógico y se evaluó en AnalogPortBench, aunque esta conversión NVFP4 solo resolvió 2 de 54 prompts analógicos en las pruebas del autor.
- Diseño físico (place and route): el modelo base cubre tareas de diseño físico, por lo que puede usarse como asistente en flujos de layout y planificación.
- Ejecución local en hardware de escritorio o estación de trabajo: con 132,68 GB de pesos y 73,67 GiB cargados en la prueba del autor, es viable en equipos con memoria unificada grande como la DGX Spark GB10, útil para entornos con requisitos de confidencialidad de diseño.
- Servicio concurrente de bajo volumen: la prueba del autor con ocho peticiones concurrentes y 11,44 GiB de caché KV generó 73,56 tokens/s agregados en 86 prompts cortos, adecuado para prototipado interno más que para producción de alta carga.
- Evaluación de cuantización NVFP4: este release sirve como referencia experimental para estudiar el impacto de NVFP4 en modelos de dominio EDA, comparando con el checkpoint original de Nex-AGI.

## Benchmarks y rendimiento

Resultados publicados por el autor para esta conversión NVFP4 (intentos únicos, temperatura cero, modo think desactivado, sin código inicial en RTL y con todos los prompts analógicos):

| Variante | CVDP easy | AnalogPortBench | Límites de salida analógica alcanzados |
|---|---|---|---|
| NVFP4 (esta conversión) | 29/40 | 2/54 | 5 |

Límites de generación: 2.048 tokens para RTL y 4.096 para analógico. El autor advierte que los protocolos difieren de los de Nex-AGI, por lo que la diferencia de puntuación no mide la pérdida por cuantización.

Referencia del modelo base original (Nex-IC-Flash), según Nex-AGI:

| Modelo | Benchmark | Resultado | Condiciones |
|---|---|---|---|
| Nex-IC-Flash (original) | CVDP Verified | 85,4 % | Con arnés de agente |
| Nex-IC-Flash (original) | AnalogPortBench | 35,2 % | Máximo esfuerzo de razonamiento, presupuesto de salida de 96K |

Rendimiento de inferencia medido por el autor en DGX Spark GB10: 73,67 GiB de pesos cargados, 11,44 GiB de caché KV para ocho peticiones concurrentes y 73,56 tokens/s agregados en 86 prompts cortos (excluyendo el arranque).

## Requisitos de hardware

- VRAM/memoria estimada: 73,67 GiB de pesos cargados en la prueba del autor, más 11,44 GiB de caché KV para ocho peticiones concurrentes; el repositorio completo ocupa 132,68 GB en disco.
- GPU recomendadas: DGX Spark GB10 (probada por el autor). No se han verificado otras GPU; por el volumen de pesos, se requiere hardware con memoria unificada o VRAM muy alta (clase H100/H200 o superior), aunque no está confirmado.
- GPU de consumo: no cabe en GPU de consumo estándar (RTX 4090, 24 GB) por el tamaño de los pesos; no disponible confirmación de opciones con descarga parcial.
- Opciones de despliegue: vLLM 0.28.1rc1.dev388+g8a728663c parcheado con ModelOpt, lector de disco personalizado para la tabla PLE y ajuste local de atención dispersa. No se ha verificado vLLM estándar, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 73,56 tokens/s agregados con ocho peticiones concurrentes y 86 prompts cortos en DGX Spark GB10 (excluyendo arranque).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nex-IC-Flash-NVFP4 (esta conversión) | No disponible | No disponible | CVDP easy 29/40; AnalogPortBench 2/54 (protocolo propio) | Qwen Community License 1.0 | Hugging Face (0 descargas) |
| Nex-IC-Flash (original, Nex-AGI) | No disponible | No disponible | CVDP Verified 85,4 % con agente; AnalogPortBench 35,2 % | No disponible en la información proporcionada | Hugging Face |
| Qwen3.8 Flash Next (base referenciada) | No disponible | No disponible | No disponible | No disponible en la información proporcionada | No disponible |

No se dispone de datos suficientes para comparar parámetros, contexto ni licencias de los modelos base; la comparación de rendimiento no es directa porque los protocolos de evaluación difieren.

## Limitaciones y advertencias

- Conversión experimental v0.1: el autor la describe como experimental y solo verificada con entrada de texto.
- Runtime no incluido: requiere vLLM parcheado con ModelOpt, lector de disco personalizado para la tabla PLE y ajuste de atención dispersa; no se ha verificado vLLM estándar ni comandos genéricos.
- Rendimiento degradado en las pruebas del autor: 29/40 en CVDP easy y 2/54 en AnalogPortBench, con 5 prompts analógicos que alcanzaron el límite de salida; los protocolos no son comparables con los del modelo original, por lo que no se puede aislar la pérdida por cuantización.
- Riesgo de alucinación en código RTL y diseños de circuitos: el autor recomienda verificar independientemente los diseños generados antes de usarlos.
- Licencia Qwen Community License 1.0: revisar las condiciones de uso comercial antes de desplegar en producción.
- Idiomas soportados no documentados; no se garantiza un comportamiento multilingüe.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Longitud de contexto no disponible, lo que impide planificar tareas de contexto largo.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/simoniceberg/Nex-IC-Flash-NVFP4
- Modelo base Nex-IC-Flash: https://huggingface.co/nex-agi/Nex-IC-Flash
- Revisión concreta del modelo base citada: https://huggingface.co/nex-agi/Nex-IC-Flash/tree/70ebbec752ece1b3c94b2e25b5fdde2acc588051
- Licencia del modelo base y citación: https://huggingface.co/nex-agi/Nex-IC-Flash#license--citation
- Documentación de benchmarks del autor: BENCHMARKS.md (en el repositorio)
- Mediciones en formato legible por máquina: measurements.json (en el repositorio)
- Licencia Qwen Community License 1.0: LICENSE (en el repositorio)
