# SeniorGrandMaster/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0-Basalt

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0-Basalt es un empaquetado en formato propietario `.basalt` (cuantización Q8_0) del modelo base ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic, una variante "abliterated" y sin censura del Llama-3.1-8B de Meta. Lo publica el usuario SeniorGrandMaster y está pensado para ejecutarse en el motor de inferencia Basalt (versión 0.7.3), desarrollado por el mismo autor del ecosistema.

El interés técnico de este paquete no está en el modelo en sí, sino en que Basalt no soportaba la arquitectura `llama` de Llama-3: este pack es la referencia de fidelidad de la implementación que añade los kernels de cabeza de 128 dimensiones, los tokenizadores Metaspace y `llama3`, el dialecto de chat `llama3` con gramática de tool-calling y el conversor para checkpoints fp16. El paquete se distribuye como un único fichero de 8,398 GiB y se midió frente a los pesos fp16 del checkpoint original con una divergencia KL media de 0,0044 y una coincidencia top-1 del 98,35 %.

Es relevante ahora porque demuestra que es posible cuantizar a Q8_0 un checkpoint fp16 sin degradación apreciable (ratio de perplejidad 1,003) y ejecutarlo en una sola GPU Blackwell de consumo (RTX 5090 de 32 GB) con contexto de hasta 128K tokens y KV cache en int8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Llama-3.1, arquitectura `llama` en Basalt) |
| Parametros totales | 8B (derivados del modelo base Llama-3.1-8B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 128K (131.072 tokens, con `--max-context 131072`) |
| Tipos de cuantizacion | Q8_0 (bloques int8 con escala fp16 cada 32 valores); `lm_head` en F8_E4M3 con escala FP32 por fila; embeddings en BF16; normas en F32 |
| Idiomas soportados | Ingles (segun la model card: `languages: [en]`) |
| Licencia | llama3.1 (Llama 3.1 Community License) |
| Formato de pesos | `.basalt` (fichero unico, 8,398 GiB, 7 secciones) |

## Arquitectura y entrenamiento

El modelo subyacente es un Llama-3.1-8B estándar (transformer denso con atención por grupos de consulta, RoPE y tokenizador de 128K entradas) afinado por ChiKoi7 como "Lexi Uncensored V2" y posteriormente sometido a un proceso de "abliteration" (eliminación de la dirección de rechazo en los pesos) que da lugar a la variante "Heretic". No se dispone de información sobre el dataset de ajuste, el número de tokens de entrenamiento ni si se empleó RLHF o DPO en esas etapas.

La innovación técnica relevante está en el motor Basalt: soporte nativo de la arquitectura `llama` con kernels específicos para cabezas de 128 dimensiones, tokenizadores Metaspace y `llama3`, dialecto de chat `llama3` con gramática de tool-calling, y un conversor que admite tanto checkpoints cuantizados (NVFP4) como fp16. El pack documenta además un fallo detectado durante el desarrollo: leer un checkpoint fp16 como si fuera bf16 provoca un subdesbordamiento de las escalas de bloque a cero, con logits planos y softmax uniforme (KLD 11,29, top-1 0 %). El empaquetado se construyó con `tools/convert/convert.py` en 73 segundos.

## Capacidades

- Generación de texto en inglés con el protocolo de chat `llama3` (etiquetas de rol y cierre con `<|eot_id|>`).
- Razonamiento general y conversación multi-turno, heredados de Llama-3.1-8B.
- Generación de código y matemáticas básicas (capacidades del modelo base; no se han publicado evaluaciones específicas para esta variante).
- Tool calling / function calling mediante la gramática `llama3` implementada en Basalt.
- Contexto largo de hasta 131.072 tokens con KV cache cuantizada en int8 (`--kv int8`).
- Modo "uncensored / abliterated": el ajuste elimina parte de los mecanismos de rechazo del modelo original, lo que amplía el rango de respuestas pero no añade capacidades nuevas.
- API compatible con OpenAI y Anthropic servida por `basalt serve`, accesible vía `/v1/chat/completions`.
- No dispone de visión, audio ni modo de razonamiento explícito (thinking mode).

## Casos de uso

- **Asistente conversacional local en una RTX 5090**: el pack cabe en 32 GB de VRAM con contexto de 128K y KV en int8, lo que permite mantener conversaciones muy largas sin salir de una GPU de consumo.
- **Generación de código con tool calling**: la gramática `llama3` de Basalt permite emitir llamadas a funciones estructuradas, integrables en flujos de agentes que consultan APIs o ejecutan herramientas.
- **Investigación sobre cuantización y fidelidad**: al publicarse KLD, top-1 y ratio de perplejidad frente a fp16, el pack sirve como referencia reproducible para estudiar el impacto de Q8_0 en modelos Llama-3.
- **Desarrollo y validación del motor Basalt**: es el paquete de referencia de la implementación de la arquitectura `llama`; útil para comparar el rendimiento de Basalt frente a vLLM con los mismos pesos.
- **Procesamiento de documentos largos en inglés**: con 128K de contexto se pueden resumir o extraer información de contratos, informes o transcripciones extensas en una sola pasada.
- **Prototipado de aplicaciones sin restricciones de contenido**: la variante abliterated resulta adecuada para experimentos de escritura creativa o generación de contenido que el Llama-3.1 original rechazaría, siempre dentro de los términos de la licencia Llama 3.1.
- **Servicio local con API compatible OpenAI**: `basalt serve` expone endpoints compatibles, lo que facilita sustituir llamadas a la API de OpenAI en entornos de desarrollo sin conexión.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son métricas de fidelidad de la cuantización frente a los pesos fp16 del checkpoint, medidas con el conjunto de calidad de Basalt (410 conversaciones, 192.402 filas de asistente, bootstrap de 2000 remuestreos, una RTX 5090):

| Metrica | Valor |
|---|---|
| KLD media | 0,00443 ± 0,00019 |
| KLD mediana | 0,00006 |
| KLD p99 | 0,0661 |
| Coincidencia top-1 | 98,35 ± 0,05 % |
| Ratio de perplejidad | 1,0030 ± 0,0003 |
| Perplejidad del pack (Q) | 1,170927 ± 0,004432 |
| Perplejidad de referencia (fp16) | 1,167429 ± 0,004313 |

Se excluyeron 7 conversaciones de más de 5.120 tokens por el límite `--quality-max-context` del conjunto de pruebas.

## Requisitos de hardware

- **VRAM estimada**: el fichero ocupa 8,398 GiB en disco; en inferencia hay que sumar la KV cache. Con KV en int8 y contexto de 128K, la memoria adicional depende de la configuración, pero el autor midió el pack completo en una RTX 5090 de 32 GB.
- **GPU recomendadas**: NVIDIA Blackwell (RTX 5090 de 32 GB es el hardware de referencia, con CUDA 13.5). Cualquier GPU con al menos ~10-12 GB de VRAM debería poder cargar el pack con contextos reducidos, aunque no se han publicado mediciones en otras tarjetas.
- **Cabe en GPU de consumo**: sí, en RTX 5090; probablemente también en RTX 4090 (24 GB) con contexto moderado, aunque no hay datos publicados.
- **Opciones de despliegue**: exclusivamente el motor Basalt (`basalt serve Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0.basalt --kv int8 --max-context 131072`). El formato `.basalt` no es compatible con vLLM, llama.cpp, Ollama ni TGI; para esos motores habría que usar el checkpoint original en safetensors o convertirlo a GGUF.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0-Basalt | 8B | 128K | `.basalt` (Q8_0) | llama3.1 | Solo motor Basalt; KLD 0,0044 vs fp16 |
| ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic | 8B | 128K | safetensors (fp16) | llama3.1 | Checkpoint original; compatible con vLLM, TGI, etc. |
| SeniorGrandMaster/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-NVFP4-Basalt | 8B | 128K | `.basalt` (NVFP4) | llama3.1 | Pack principal del mismo autor, cuantización de 4 bits |
| Llama-3.1-8B-Instruct (Meta) | 8B | 128K | safetensors, GGUF | llama3.1 | Modelo oficial con alineamiento estándar; amplio soporte de motores |

## Limitaciones y advertencias

- **Sesgos y contenido**: al ser una variante abliterated, el modelo puede producir contenido que el Llama-3.1 original rechazaría; no hay evaluación publicada de sesgos ni de seguridad para esta variante.
- **Riesgo de alucinación**: heredado de Llama-3.1-8B; no se han publicado mediciones específicas de veracidad para este ajuste.
- **Idioma**: la model card declara únicamente inglés; el rendimiento en castellano no está garantizado ni evaluado.
- **Compatibilidad de formato**: el fichero `.basalt` solo funciona con el motor Basalt 0.7.3 o superior; no es portable a vLLM, llama.cpp, Ollama ni TGI.
- **Licencia**: Llama 3.1 Community License, con las restricciones habituales de la licencia de Meta (incluida la cláusula de usuarios de más de 700 millones de usuarios mensuales y las políticas de uso aceptable).
- **Madurez del ecosistema**: Basalt es un motor en desarrollo activo; el soporte de la arquitectura `llama` se envió como pull requests (PR #2452 y #2453) y puede requerir la versión concreta 0.7.3.
- **Datos incompletos**: no hay información sobre el dataset de entrenamiento del modelo base, ni benchmarks de tareas, ni mediciones de latencia o throughput.
- **Adopción mínima**: 14 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción.

## Enlaces

- Hugging Face: https://huggingface.co/SeniorGrandMaster/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0-Basalt
- Modelo base: https://huggingface.co/ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic
- Pack NVFP4 del mismo autor: https://huggingface.co/SeniorGrandMaster/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-NVFP4-Basalt
- Motor Basalt: https://github.com/jesdga95/basalt
- PR de arquitectura llama: https://github.com/jesdga95/basalt/pull/2452
- PR de vocabulario pack-aware: https://github.com/jesdga95/basalt/pull/2453
- Tabla de benchmarks de la comunidad: https://github.com/jesdga95/basalt/pull/2478
- Documentación de precisión para Llama: https://github.com/Selim-KESGIN/basalt/blob/pr1-llama/docs/precision/llama.md
- Conjunto de calidad de Basalt: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
