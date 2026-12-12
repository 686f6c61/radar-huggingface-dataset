# SeniorGrandMaster/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0-Basalt

## Resumen

Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0-Basalt es un empaquetado (pack) del motor de inferencia Basalt sobre el checkpoint ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic, que a su vez es una ablación de estilo Heretic sobre los pesos de Lexi Uncensored V2, derivados de Llama 3.1 8B. Lo publica el usuario SeniorGrandMaster y constituye el primer pack de Basalt para la familia Llama-3.1. El modelo subyacente es un transformer denso de tipo LlamaForCausalLM con 32 capas, 32 cabezas de consulta y 8 de clave/valor, dimensión oculta 4096 y un contexto nativo de 131.072 tokens.

El interés del artefacto no reside en el modelo en sí, sino en el formato: Basalt es un motor de inferencia propio (versión 0.7.3) que distribuye los pesos en un contenedor `.basalt` con cuantización Q8_0 en las proyecciones de atención y MLP, `lm_head` en F8_E4M3 con escala por fila, embeddings en BF16 y normas en F32 exactas. El pack pesa 8,398 GiB y está pensado para ejecutarse en una única GPU consumer de 32 GB, en concreto una RTX 5090 con arquitectura Blackwell, CUDA 13.5 y PCIe 5.0 x16.

La relevancia es doble: por un lado, demuestra que un modelo de 8B con contexto completo de 131.072 tokens cabe en una sola tarjeta consumer cuando se combinan pesos Q8_0 y caché KV en int8 (unos 4 GiB de KV a esa longitud); por otro, sirve como fixture de regresión y CI para la arquitectura Llama dentro del ecosistema Basalt. El checkpoint base es una variante "uncensored" (sin alineamiento de rechazo) obtenida mediante técnicas de abliteration.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso LlamaForCausalLM (32 capas, 32 cabezas Q / 8 KV, head_dim 128, hidden 4096, RoPE theta 5e5) |
| Parametros totales | 8.000 millones (aproximado, familia Llama 3.1 8B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 131.072 tokens nativo; ampliable con `--rope-scaling yarn --rope-scale F` |
| Tipos de cuantizacion | Q8_0 en atención y MLP (int8 con escala FP32 por bloque de 32 valores); lm_head en F8_E4M3 con escala FP32 por fila; embeddings BF16; normas F32. Caché KV en fp16 o int8 |
| Idiomas soportados | inglés (declarado en la model card); resto no disponible |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | `.basalt` (contenedor propio del motor Basalt, 8,398 GiB, 7 secciones) |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.1 8B sin modificaciones estructurales: 32 capas transformer densas, atención con 32 cabezas de consulta y 8 de clave/valor (GQA), dimensión de cabeza 128, dimensión oculta 4096, RoPE con theta 5e5, `lm_head` no atado (untied) y vocabulario BPE byte-level de 128.256 entradas con pre-tokenizador `Split`+ByteLevel (`tokenizer.ggml.pre = "llama3"`). No hay tensores de normalización q/k, como corresponde a la familia Llama estándar. El checkpoint original está en fp16 (no bf16), un detalle relevante porque el motor Basalt lee los embeddings como filas bf16 y redondea una sola vez los valores no exactos en bf16 (redondeo al más cercano con empates a par).

El entrenamiento del modelo base no se detalla en la información disponible. Lo que sí se documenta es el proceso de empaquetado: el conversor de Basalt mueve un checkpoint NVFP4 bit a bit si ya existe, pero un checkpoint Llama plano que no sea NVFP4 se convierte a Q8_0. Como no existe una exportación NVFP4 de este Heretic, Q8_0 es la opción de mayor fidelidad para un modelo de 8B en una tarjeta de 32 GB y no requiere un paso externo de cuantización. El proceso de construcción del pack tardó 73 segundos y produjo 7 secciones con hash sha256 94cf675663fd57d03cbabfe0e69ab3d60c62de81663c6d6f007e01fb306d36b0. El modelo base es una abliteration de estilo Heretic sobre Lexi Uncensored V2, es decir, una modificación de los pesos orientada a eliminar el comportamiento de rechazo.

## Capacidades

- Generación de texto en inglés con el protocolo de chat `llama3`: turnos delimitados por `<|start_header_id|>{role}<|end_header_id|>` y cierre con `<|eot_id|>`.
- Sin bloque de razonamiento: la plantilla Jinja no escribe etiquetas think y la gramática del motor no encuentra esos tokens en el vocabulario, por lo que la respuesta se trata como respuesta directa.
- Soporte de tool calling / function calling: el modelo abre la llamada con `<|python_tag|>` y escribe un único objeto JSON con la forma `{"name": NAME, "parameters": {...}}`, cerrado por el `<|eot_id|>` del turno.
- Una sola llamada a herramienta por turno: la plantilla lanza error ante una segunda, por lo que `supports_parallel_tool_calls` es falso.
- Contexto largo nativo de 131.072 tokens, adecuado para conversaciones multi-turno extensas y documentos largos.
- Capacidades multilingües: solo inglés declarado; el resto no disponible.
- Sin visión: el modelo no tiene codificador visual y `--vision` no tiene nada que ejecutar.
- Sin decodificación especulativa: el checkpoint no incluye capas MTP ni DFlash, así que `--spec` está desactivado; `--suffix-draft N` no requiere soporte del pack.

## Casos de uso

- Asistente conversacional de contexto largo: con 131.072 tokens nativos y caché KV int8 de unos 4 GiB a plena longitud, puede mantener hilos de conversación muy extensos o procesar documentos completos sin truncar en una sola RTX 5090.
- Automatización de agentes con una herramienta por paso: el soporte de tool calling con `<|python_tag|>` y JSON único por turno encaja en bucles de agente donde cada paso invoca una función y espera el resultado antes de continuar.
- Generación de texto sin filtros de rechazo: al ser una variante abliterated, es adecuada para entornos de investigación que necesitan respuestas sin capas de negativa, como estudios de comportamiento o generación creativa sin restricciones de alineamiento.
- Fixture de CI y regresión para Basalt: el pack se construyó como referencia de la arquitectura Llama y del protocolo de chat `llama3`, por lo que sirve para validar cambios del motor y comparar precisión frente a vLLM.
- Inferencia local en hardware consumer: con 8,5 GiB de pesos y 11 GiB de caché KV con margen, cabe holgadamente en una RTX 5090 de 32 GB y deja espacio para el resto del stack.
- Evaluación de cuantización Q8_0: útil para medir la degradación de un 8B cuantizado a int8 por bloques frente a fp16, con métricas KLD y perplejidad ya publicadas.
- Despliegue de un solo nodo y una sola tarjeta: el camino denso rechaza `peer` y `split`, lo que simplifica el despliegue en estaciones de trabajo con una única GPU.

## Benchmarks y rendimiento

La model card publica una comparación de calidad frente al checkpoint original servido con vLLM (pesos fp16, cómputo bf16), sobre el conjunto completo de la suite de calidad, solo filas de asistente, bootstrap de conversación con 2.000 remuestreos y una RTX 5090. Se omiten las 7 conversaciones de más de 5.120 tokens con el `--quality-max-context` por defecto.

| Métrica | Valor |
|---|---|
| Conversaciones / filas | 410 / 192.402 |
| KLD media | 0,00443 ± 0,00019 |
| KLD mediana | 0,00006 |
| KLD p99 | 0,0661 |
| Top-1 | 98,35 ± 0,05 % |
| Ratio de perplejidad | 1,0030 ± 0,0003 |
| PPL(Q) | 1,170927 ± 0,004432 |
| PPL referencia | 1,167429 ± 0,004313 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: 8,5 GiB de pesos Q8_0 más la caché KV. A 131.072 tokens con `--kv int8`, la KV ocupa unos 4 GiB (unos 11 GiB contando el margen del pool), lo que suma aproximadamente 19,5 GiB en el peor caso.
- Caché KV por posición: 32 capas × 8 cabezas KV × 128 × 2 (K y V) = 65.536 valores, es decir, 64 KiB por token con `--kv int8`.
- GPU recomendada: RTX 5090 de 32 GB (Blackwell, CUDA 13.5, PCIe 5.0 x16), el hardware sobre el que se midió. Cualquier GPU con al menos 20 GB de VRAM podría alojar el pack con contexto completo.
- Cabe en GPU consumer: sí, en RTX 5090 de 32 GB y previsiblemente en RTX 4090 de 24 GB con contexto reducido; no se han publicado medidas en otras tarjetas.
- Opciones de despliegue: exclusivamente el motor Basalt 0.7.3 mediante `basalt serve`, con `--kv int8` o `--kv fp16` y `--max-context` configurable. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI con este formato de pesos.
- Restricciones del motor: la caché KV solo admite fp16 o int8, porque nvfp4 y k8v5 cuantizan la cabeza como una transformación de 256 valores y las cabezas de Llama-3 son de 128. El camino denso solo admite una tarjeta.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato / cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este pack (Lexi Uncensored V2 Heretic Q8_0 Basalt) | 8B denso | 131.072 | `.basalt` Q8_0 | Llama 3.1 Community | Repo propio, 0 descargas |
| ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic | 8B denso | 131.072 | safetensors fp16 | Llama 3.1 Community | Hugging Face |
| Llama 3.1 8B Instruct (Meta) | 8B denso | 131.072 | safetensors, GGUF | Llama 3.1 Community | Amplia, ecosistema estándar |

Frente al checkpoint original, este pack añade la cuantización Q8_0 y el contenedor Basalt, con una pérdida de calidad medida muy baja (ratio de perplejidad 1,0030, Top-1 del 98,35 %). Frente a Llama 3.1 8B Instruct, la diferencia principal es el alineamiento: el modelo base aquí es una variante abliterated sin capas de rechazo, lo que lo hace inadecuado para casos que requieran moderación. No se dispone de datos de benchmarks comparativos entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- Modelo "uncensored": la abliteration elimina el comportamiento de rechazo, por lo que puede generar contenido dañino, ofensivo o inexacto sin advertencia. No apto para producción orientada al público sin filtros externos.
- Riesgo de alucinación: como todo modelo de 8B, tiende a inventar datos; no se han publicado evaluaciones de factualidad.
- Idiomas: solo inglés declarado; el rendimiento en castellano u otros idiomas no está documentado y probablemente sea deficiente.
- Tool calling limitado: una sola llamada por turno y `supports_parallel_tool_calls` en falso, lo que restringe los agentes que necesiten paralelizar herramientas.
- Sin visión ni audio: el modelo es solo texto.
- Caché KV restringida a fp16 o int8; las opciones nvfp4 y k8v5 no son compatibles con cabezas de 128 dimensiones.
- Despliegue atado al motor Basalt: no hay conversión documentada a GGUF ni soporte en vLLM, llama.cpp u Ollama, lo que limita la portabilidad.
- Una sola GPU: el camino denso rechaza `peer` y `split`.
- Licencia: los pesos se rigen por la Llama 3.1 Community License, que impone obligaciones de atribución y redistribución del texto de licencia; el autor del checkpoint afirma conceder permiso para cualquier uso, pero esa declaración no sustituye a la licencia de Meta.
- Repo sin tracción: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/SeniorGrandMaster/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic-Q8_0-Basalt
- Modelo base: https://huggingface.co/ChiKoi7/Llama-3.1-8B-Lexi-Uncensored-V2-Heretic
- Repositorio de Basalt: https://github.com/jesdga95/basalt
- Documentación de precisión (Llama): https://github.com/jesdga95/basalt/blob/main/docs/precision/llama.md
- Suite de calidad: https://github.com/jesdga95/basalt/blob/main/docs/precision/quality-suite.md
