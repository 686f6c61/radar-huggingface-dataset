# VTXAI/vtx-n1

## Resumen

VTX-N1 es un modelo de lenguaje causal compacto de 98,8 millones de parámetros (98.975.308 según los metadatos del Hub) desarrollado por VTXAI y publicado en Hugging Face el 29 de diciembre de 2026. Emplea una arquitectura híbrida con pesos compartidos y bucle recurrente que combina 18 capas de recurrencia GatedDeltaNet-2 y 6 capas de atención, organizadas en un esquema prelude=6 / core=12 / coda=6, con tamaño oculto de 512 y un vocabulario de 4.160 tokens.

El modelo resuelve generación de texto conversacional con soporte explícito de tool calling mediante esquemas JSON al estilo de OpenAI, además de un modo de profundidad recurrente dinámico: la misma matriz de 98,8 millones de parámetros puede ejecutarse con 24 bloques (r=1) o con 36 bloques (r=2), ajustando calidad frente a coste computacional sin cambiar el checkpoint.

Es relevante ahora porque demuestra que una arquitectura híbrida basada en DeltaNet gated, entrenada con pesos compartidos entre iteraciones, es competitiva en modelos sub-150M: con r=2 obtiene una macro media de 51,68 en la batería de lm-evaluation-harness frente a 52,70 de SmolLM2 135M Instruct y 41,30 de Pythia 70M. La ventana de contexto es de 32.768 tokens mediante extensión YaRN, una cifra inusual para este rango de tamaño. Se distribuye bajo licencia Apache 2.0 y requiere `trust_remote_code=True`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida causal: 18 capas GatedDeltaNet-2 (recurrencia) + 6 capas de atención; bloques prelude=6 / core=12 / coda=6 con pesos compartidos en el core (looped transformer) |
| Parametros totales | 98.975.308 (98,8M según la model card; 98.812.308 en la descripción del bloque) |
| Parametros activos | No aplica: no es un modelo MoE (98,8M activos en todo caso) |
| Longitud de contexto | 32.768 tokens (vía YaRN) |
| Tipos de cuantizacion | No disponible en la información proporcionada |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 0,4 GB) |

Configuración adicional: tamaño oculto 512, vocabulario 4.160, librería `transformers` con `custom_code`, pipeline `text-generation`.

## Arquitectura y entrenamiento

La arquitectura es un transformer híbrido recurrente con pesos compartidos entre iteraciones. El bloque se divide en prelude, core y coda; el core se ejecuta un número de veces configurable mediante `model.set_loop_count(r)`, de modo que r=1 produce 24 bloques efectivos y r=2 produce 36 bloques, reutilizando exactamente los mismos 98.812.308 parámetros. Dieciocho de las capas son de recurrencia GatedDeltaNet-2 y seis son capas de atención estándar, lo que limita el coste cuadrático del mecanismo de atención frente a un transformer denso de profundidad equivalente.

El entrenamiento se beneficia de `flash-linear-attention` (`fla`) para acelerar los kernels de recurrencia en CUDA. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO. La interfaz conversacional emplea ChatML plano sin etiquetas think: el modelo no tiene modo de razonamiento explícito.

## Capacidades

- Generación de texto causal en inglés, con formato conversacional ChatML.
- Tool calling con esquemas JSON al estilo de OpenAI, delimitado por las etiquetas `<tools>`, `<tool_call>` y `<tool_response>`.
- Profundidad recurrente dinámica: `set_loop_count(1)` (24 bloques, más rápido) o `set_loop_count(2)` (36 bloques, más preciso).
- Contexto de 32.768 tokens mediante YaRN, apto para conversaciones multi-turno largas.
- Razonamiento básico y resolución de problemas aritméticos sencillos (el ejemplo de la model card resuelve 3x + 7 = 22).
- Comprensión lectora y sentido común evaluables en tareas de elección múltiple (HellaSwag, PIQA, ARC, SciQ, Social IQa, SWAG).
- No dispone de visión, audio, generación de código especializada ni modo de razonamiento explícito según la información disponible.

## Casos de uso

- Asistentes conversacionales ligeros en edge: el modelo cabe en CPU o en GPU de gama baja y puede ejecutar diálogos multi-turno con hasta 32.768 tokens de contexto, lo que permite incrustar historial extenso sin truncar.
- Orquestación de herramientas en agentes pequeños: genera llamadas `<tool_call>` en JSON válido a partir de esquemas OpenAI, adecuado para asistentes de calendario, clima o consulta de bases de datos en entornos con presupuesto de cómputo reducido.
- Enrutamiento y clasificación con ventana larga: procesar documentos de hasta 32.000 tokens para responder preguntas de comprensión o elegir una acción, aprovechando YaRN.
- Prototipado e investigación sobre arquitecturas híbridas DeltaNet: al exponer `set_loop_count`, permite medir el efecto de la profundidad recurrente sin reentrenar, útil para estudios de escalado efectivo.
- Evaluación de infraestructura de inferencia: con 98,8M parámetros sirve como banco de pruebas para kernels `fla`, comparar CUDA frente a CPU y validar cuantizaciones.
- Sistemas educativos o de bajo consumo: modelos sub-150M con contexto amplio para ejercicios de razonamiento básico y respuestas guiadas en inglés.
- Componente embebido en aplicaciones CLI con dependencia mínima: un único checkpoint de 0,4 GB puede cargarse con `transformers` y ejecutarse en portátiles.

## Benchmarks y rendimiento

Evaluado con `lm-evaluation-harness` 0.4.13, 0-shot, splits completos de validación (N=38.388 ejemplos totales), en configuración r=2:

| Tarea | Métrica | N | Pythia 70M | PollikAI 1 | PollikAI 1.1 | VTX-N1 (r=2) | SmolLM2 135M Instruct |
|---|---|---|---|---|---|---|---|
| HellaSwag | acc_norm | 10.042 | 27,38 | 32,20 | 32,12 | 37,54 | 42,90 |
| PIQA | acc | 1.838 | 59,85 | 62,84 | 61,92 | 63,87 | 66,59 |
| ARC-Easy | acc | 2.376 | 37,54 | 44,87 | 47,69 | 53,70 | 54,00 |
| ARC-Challenge | acc_norm | 1.172 | 21,84 | 25,60 | 24,74 | 27,99 | 27,73 |
| SciQ | acc | 1.000 | 64,00 | 74,70 | 77,90 | 87,90 | 81,80 |
| Social IQa | acc | 1.954 | 35,47 | 38,54 | 38,64 | 40,12 | 37,77 |
| SWAG | acc_norm | 20.006 | 43,02 | 49,77 | 49,36 | 50,66 | 58,10 |
| Macro | — | 38.388 | 41,30 | 46,93 | 47,48 | 51,68 | 52,70 |

## Requisitos de hardware

- VRAM estimada: en bfloat16 los pesos ocupan unos 0,2 GB (98,8M × 2 bytes); la memoria efectiva de inferencia ronda los 0,4-1 GB incluyendo caché KV y buffers de activación.
- GPU recomendadas: cualquier GPU con más de 1 GB de VRAM, incluidas RTX 3060, RTX 4060, RTX 4090 y aceleradores de datacenter A100/H100 (sobrados para este tamaño).
- Compatibilidad con GPU de consumo: sí, en cualquier GPU moderna; también en CPU (la model card no reporta cifras de latencia en CPU).
- Despliegue: `transformers` con `trust_remote_code=True` (ruta documentada). `vllm` no soporta de forma nativa la arquitectura personalizada según la model card. La documentación no menciona GGUF, Ollama ni TGI; no hay datos de soporte en esos entornos.
- Aceleración: `flash-linear-attention` (`fla`) para entrenamiento y prefill más rápidos en CUDA.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Macro (misma evaluación) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VTX-N1 (r=2) | 98,8M | 32.768 (YaRN) | 51,68 | Apache 2.0 | Hugging Face, transformers con trust_remote_code |
| SmolLM2 135M Instruct | 135M | No disponible en esta ficha | 52,70 | No disponible en esta ficha | Hugging Face |
| Pythia 70M | 70M | No disponible en esta ficha | 41,30 | No disponible en esta ficha | Hugging Face |
| PollikAI 1.1 | No disponible en esta ficha | No disponible en esta ficha | 47,48 | No disponible en esta ficha | Benchmark citado en la model card |

## Limitaciones y advertencias

- Riesgo de alucinación significativo por tamaño: con 98,8M parámetros, el conocimiento factual es muy limitado y no está destinado a preguntas abiertas sobre conocimiento del mundo.
- Multilingüismo restringido: solo inglés; no está contrastado su rendimiento en castellano ni en otros idiomas.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las atribuciones si se redistribuye.
- `custom_code` obligatorio: exige `trust_remote_code=True`, lo que implica ejecutar código arbitrario del repositorio; conviene auditar el script antes de desplegarlo en producción.
- No soporta de forma nativa `vllm` según la model card; será necesario servirlo con `transformers` o adaptar la integración.
- No dispone de modo de razonamiento explícito ni etiquetas think: la salida es ChatML plano, lo que limita tareas de razonamiento encadenado.
- El repo tiene 0 descargas y 2 likes en el momento del análisis; la documentación no contiene detalles de datos de entrenamiento ni consideraciones de sesgo.
- El campo de benchmarks no incluye métricas de seguridad, toxicidad ni alineación, por lo que su comportamiento en entornos sensibles está sin evaluar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VTXAI/vtx-n1
- `flash-linear-attention` (dependencia recomendada para CUDA): no se proporciona URL en la información disponible
- Paper, blog o repositorio adicional: no disponibles en la información proporcionada
