# sup2ch/ru-typo

## Resumen

ru-typo v18 es un modelo especializado en corrección ortográfica del ruso, desarrollado por el usuario sup2ch y publicado en Hugging Face bajo licencia MIT. No es un modelo generativo de propósito general, sino un corrector de posición que devuelve ediciones concretas: cada sugerencia incluye un rango `[start, end)` en puntos de código Unicode, el texto de reemplazo y una puntuación de confianza. Un resultado vacío equivale a una abstención explícita, de modo que el sistema puede no proponer cambios cuando no está seguro.

El modelo está diseñado para ejecutarse en CPU, sin necesidad de GPU ni de PyTorch en varios de sus modos. El repositorio ocupa 0,1 GB y los pesos en cuantización Q8 rondan los 100 MiB, mientras que el perfil portátil completo pesa 132,5 MiB. La versión v18 introduce comprobaciones de límite de tokens antes de cargar el modelo, lo que reduce el tiempo de respuesta de 25,74 s a 0,55 s en mensajes que superan los 128 tokens.

La relevancia de este modelo radica en su enfoque de "edición con abstención": en lugar de reescribir texto libre, señala posiciones concretas y permite que un humano confirme cada cambio. Está pensado para mensajes de trabajo en ruso y se apoya en el dataset ai-forever/spellcheck_benchmark. Su tamaño reducido y su orientación a CPU lo hacen apto para entornos de escritorio o servidores sin aceleración hardware.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (corrector de ediciones posicionales; no se especifica la familia de arquitectura) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | límite operativo de 128 tokens por mensaje (preflight de tokens); contexto de modelo no disponible |
| Tipos de cuantización | Q8 (perfil `context-q8`, ~100,3 MiB); perfil portátil de 132,5 MiB; pesos originales no disponibles |
| Idiomas soportados | ruso (ru) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,1 GB con cargador portátil; no se confirma safetensors ni GGUF) |

## Arquitectura y entrenamiento

No se detalla la arquitectura interna en la información disponible. El modelo se presenta como un corrector de ediciones posicionales que emite rangos `[start, end)` en puntos de código Unicode, junto con la sustitución propuesta y una estimación de confianza. Esta interfaz implica un mecanismo de alineación entre el texto de entrada y las posiciones de error, pero no se especifica si se basa en un transformer encoder, en un modelo tipo seq2seq o en otra familia.

El entrenamiento se apoya en el dataset `ai-forever/spellcheck_benchmark` y en evaluaciones propias sobre MultidomainGold y RLC-Test. La model card documenta iteraciones v15 a v18 centradas en ingeniería de entorno y precisión: en v17 el modo `context-q8` añadió 42 correcciones correctas de 44 nuevas sugerencias, elevando precisión y exhaustividad en MultidomainGold de 76,92% / 37,69% a 77,16% / 38,19%. Las pruebas de v18 y posteriores descartaron reglas candidatas (mayúscula inicial, filtro de repeticiones cortas) porque no aportaban correcciones nuevas en dev. No se documenta uso de RLHF ni DPO.

## Capacidades

- Corrección ortográfica del ruso mediante ediciones posicionales con rango, reemplazo y confianza.
- Abstención explícita: devuelve lista vacía cuando no propone cambios.
- Ejecución en CPU sin PyTorch en el modo Q8 (Windows x64, Python 3.12).
- Preflight de tokens: rechaza o gestiona mensajes que superan los 128 tokens antes de cargar el modelo.
- Protección de rangos: mantiene 38 rangos protegidos sin modificaciones en las pruebas del autor.
- Procesamiento por lotes: validado sobre 3.596 mensajes retenidos con coincidencia de posiciones, reemplazos y confianza.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Revisión de mensajes internos en ruso: el modelo señala posiciones concretas de error en correos o chats de trabajo y el empleado confirma cada sugerencia antes de enviar, gracias a la interfaz de ediciones con confianza.
- Preprocesado de corpus rusos: se puede aplicar sobre lotes de 3.596 mensajes como los validados para normalizar ortografía antes de indexar o entrenar otros sistemas, con abstención en los casos dudosos.
- Integración en editores de texto: el rango `[start, end)` en puntos de código Unicode permite subrayar y sustituir directamente en un widget de escritorio sin reescribir el documento completo.
- Despliegue en entornos sin GPU: al funcionar en CPU con pesos de ~100 MiB, cabe en portátiles y servidores modestos, con latencias p50 de 97,9 ms y p95 de 357,6 ms en el perfil Q8.
- Filtro de calidad en pipelines de datos: la abstención reduce falsos positivos en textos ya correctos; en MultidomainGold originales propuso una edición sobrante en 12 de 216 mensajes limpios.
- Servicio de corrección con límite de tamaño: el preflight de tokens evita cargar el modelo para mensajes que exceden 128 tokens, con respuesta en 0,55 s frente a 25,74 s sin la comprobación.
- Herramienta de anotación lingüística: las posiciones y confianzas permiten priorizar revisiones humanas y medir acuerdo entre anotadores sobre los mismos rangos.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card. No se incluyen MMLU, HumanEval ni GSM8K por tratarse de una tarea de corrección ortográfica.

| Sistema | Perfil | p50 | p95 | Pesos |
|---|---|---:|---:|---:|
| ru-typo v18 `context` | 4 hilos CPU | 152,5 ms | 392,6 ms | 132,5 MiB |
| SAGE FRED-T5 FP32 | 2 hilos CPU | 520,7 ms | 987,3 ms | 364,8 MiB |
| SAGE FRED-T5 Q8_0 | 2 hilos CPU | 163,4 ms | 395,1 ms | 100,2 MiB |
| ru-typo v17 `context-q8` | no indicado | 97,9 ms | 357,6 ms | 100,3 MiB |
| ru-typo v16 `context-q8` | no indicado | 100,7 ms | 370,6 ms | 100,3 MiB |

| Métrica de calidad | Valor |
|---|---|
| MultidomainGold precisión (v17) | 77,16% |
| MultidomainGold exhaustividad (v17) | 38,19% |
| MultidomainGold precisión (v16) | 76,92% |
| MultidomainGold exhaustividad (v16) | 37,69% |
| Mensajes limpios con edición sobrante (MultidomainGold, v17 Q8) | 12/216 |
| Mensajes con edición sobrante en RLC-Test corregido | 0/179 |
| Mensajes retenidos con coincidencia de ediciones (v18) | 3.596 |

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para CPU.
- Pesos: 132,5 MiB en perfil portátil y ~100,3 MiB en Q8.
- GPU recomendadas: no se documentan; el foco es ejecución en CPU.
- Cabe en cualquier equipo consumer: validado en Windows x64 con Python 3.12 y 4 hilos de CPU.
- Opciones de despliegue: cargador portátil propio del repositorio; modo Q8 sin PyTorch; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia: p50 de 97,9 ms y p95 de 357,6 ms en `context-q8` (v17); p50 de 152,5 ms y p95 de 392,6 ms en `context` (v18). Primer respuesta en modo portátil: 22,4 s de mediana por importaciones y construcción del modelo; en Q8, 1,30 s.
- Memoria: el preflight de tokens reduce el pico de trabajo de Python de 823,8 a 66,2 MiB en mensajes que exceden el límite.

## Comparativa con modelos similares

| Modelo | Tipo | Pesos | p50 | p95 | Licencia |
|---|---|---:|---:|---:|---|
| ru-typo v18 | Corrector ruso con abstención | 132,5 MiB | 152,5 ms | 392,6 ms | MIT |
| SAGE FRED-T5 FP32 | Corrector ruso (FRED-T5) | 364,8 MiB | 520,7 ms | 987,3 ms | no disponible |
| SAGE FRED-T5 Q8_0 | Corrector ruso cuantizado | 100,2 MiB | 163,4 ms | 395,1 ms | no disponible |

La comparativa se limita a los perfiles SAGE incluidos por el autor en sus benchmarks. No se dispone de datos de otros correctores rusos en la información proporcionada.

## Limitaciones y advertencias

- Solo cubre ruso; no se ha validado para otros idiomas.
- Límite operativo de 128 tokens por mensaje; los textos más largos se rechazan o gestionan mediante preflight.
- Exhaustividad baja en MultidomainGold (38,19%): detecta menos de la mitad de los errores presentes en ese conjunto.
- Tasa de falsos positivos sobre textos limpios: 12 de 216 mensajes en MultidomainGold originales recibieron una edición sobrante.
- La abstención y la confianza están calibradas sobre conjuntos del autor; el comportamiento en dominios no vistos puede degradarse.
- No se documenta el sesgo del corpus de entrenamiento ni su composición demográfica o temática.
- La licencia MIT permite uso comercial, pero no se ofrece garantía ni soporte; el modelo se publica como herramienta de sugerencias sujetas a confirmación humana.
- No se especifican formatos de pesos estándar (safetensors, GGUF), lo que puede complicar la integración con runtimes habituales.
- El rendimiento reportado corresponde a Windows x64 y Python 3.12; no hay datos para Linux, macOS ni otras versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sup2ch/ru-typo
- Benchmark de entorno mínimo: https://huggingface.co/sup2ch/ru-typo/blob/3e66fe6d9472bd447aa379a3b740691968c514ae/benchmarks/minimal-context-env/README.md
- Benchmark de calidad v19: https://huggingface.co/sup2ch/ru-typo/blob/bd42d68bdb204808703be8282e53ccd999bb5628/benchmarks/quality_v19/holdout-portable.md
- Auditoría de precisión: https://huggingface.co/sup2ch/ru-typo/blob/5a5ec3bdc404a9eb0a61a6fc45a9688980f84060/benchmarks/precision-audit/README.md
- Perfil de etapas en frío: https://huggingface.co/sup2ch/ru-typo/blob/e8f0df123edf8480909411e39eb319da70fbbb95/benchmarks/cold-stage-profile/README.md
- Textos limpios reales (MultidomainGold): https://huggingface.co/sup2ch/ru-typo/blob/afb25bdb70df186a040a891365be895f6812882e/benchmarks/mdg-original-clean/README.md
- Test independiente RLC-Test: https://huggingface.co/sup2ch/ru-typo/blob/ff30730cc4d12ca99cce6f237619bc646eb3735d/benchmarks/rlc-test/README.md
- Dataset de referencia: https://huggingface.co/datasets/ai-forever/spellcheck_benchmark
