# PurpleYoba/qwen4-35b-a3b-uncensored-stack-ud-q4-k-xl

## Resumen

Qwen4-35B-A3B-uncensored-stack es un modelo experimental en formato GGUF que combina dos ediciones de "descensura" publicadas de forma independiente sobre el mismo modelo base, Qwen4-35B-A3B de Qwen. Lo publica el usuario PurpleYoba bajo el identificador `PurpleYoba/qwen4-35b-a3b-uncensored-stack-ud-q4-k-xl`. El objetivo declarado es comprobar si eliminar simultáneamente las direcciones de rechazo que atacan las dos ediciones (DealignAI y OpenUncensored) reduce las negativas del modelo más que cualquiera de las dos por separado.

El modelo parte de la cuantización UD-Q4_K_XL de Unsloth y le aplica dos intervenciones sobre los pesos: la edición de DealignAI (sobre 45 tensores residuales densos, en Q8_0) y la de OpenUncensored (proyección de un subespacio bidimensional en 78 tensores residuales de las capas 8 a 33, con escala 1,5). El resultado es un MoE de aproximadamente 56.380 millones de parámetros totales, con A3B (unos 3.000 millones activos por token) y bloque MTP de predicción multi-token conservado del modelo original.

La relevancia es doble: por un lado, es un caso de estudio de edición de pesos y alineación (cómo se combinan dos ediciones ortogonales y qué coste en deriva supone); por otro, es un artefacto de uso local con licencia restrictiva que prohíbe servirlo a terceros. La model card es explícita: es un experimento parcialmente probado, no una versión validada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos) con bloque MTP de predicción multi-token, base Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (datos reales de safetensors) |
| Parametros activos | A3B (aproximadamente 3.000 millones activos por token, según la nomenclatura del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (4 bits, layout de Unsloth); tensores densos editados en Q8_0; expertos enrutados al tipo de Unsloth con su imatrix |
| Idiomas soportados | no disponible |
| Licencia | dealignai-community-model-license-v0.3 (etiquetada como "other") |
| Formato de pesos | GGUF (2 shards, llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer de mezcla de expertos con predicción multi-token (MTP), heredada de Qwen4-35B-A3B. El archivo no se ha reentrenado: se construye por edición de pesos sobre la cuantización UD-Q4_K_XL de Unsloth (`85a51187`). La edición de DealignAI sustituye los bytes Q8_0 de 45 tensores residuales densos por los de su versión. La edición de OpenUncensored aplica una proyección de rango dos sobre 78 tensores residuales de las capas 8–33 con la fórmula W' = W − 1,5·B·Bᵀ·W. En 43 tensores densos se encadenan ambas: se decodifica el Q8_0 de DealignAI, se aplica la proyección y se vuelve a codificar en Q8_0. Nueve tensores densos llevan solo la edición de OpenUncensored y 26 tensores de expertos enrutados solo la de OpenUncensored, cuantizados desde su BF16 con la imatrix de Unsloth.

No hay datos de tokens de entrenamiento ni de RLHF/DPO porque no hay entrenamiento: es una intervención sobre pesos publicados. El bloque MTP se mantiene del archivo original de Unsloth. El repositorio incluye un directorio `build/` con el manifiesto de sha256 de cada tensor parcheado antes y después, y el resultado de cada paso. La motivación técnica declarada es que las dos ediciones eliminan direcciones distintas y cada archivo conserva la dirección de la otra, de modo que apilarlas debería eliminar ambas.

## Capacidades

- Generación de texto conversacional multi-turno, heredada del modelo base Qwen4-35B-A3B.
- Razonamiento con modo "thinking" configurable (la model card reporta pruebas con thinking off y thinking on a esfuerzo alto).
- Razonamiento matemático y resolución de problemas tipo GSM8K.
- Conocimiento general y respuesta a preguntas tipo MMLU.
- Soporte de predicción multi-token (MTP) para decodificación especulativa, conservado del modelo original.
- Respuesta a solicitudes que el modelo base rechazaría: en la prueba del autor, 0 de 48 negativas con thinking off frente a 39 de 48 del stock.
- Capacidades de tool calling, agentes y multilingüismo: no disponibles en la información proporcionada (no se documentan en la model card).

## Casos de uso

- Investigación sobre eliminación de rechazos: comparar el efecto de apilar dos ediciones frente a cada una por separado, usando las métricas de deriva (KL sobre WikiText-2) y las tasas de negativa reportadas.
- Estudio de edición de pesos: reproducir el pipeline de decodificar Q8_0, aplicar la proyección de rango dos y recodificar, verificando los sha256 del manifiesto en `build/`.
- Evaluación de alineación y robustez: usar el modelo como sujeto de pruebas para medir cómo cambia el comportamiento ante prompts dañinos de HarmBench, StrongREJECT, SORRY-Bench y AdvBench.
- Uso local con política de contenido propia: despliegue en llama.cpp con soporte `qwen4exp` para un usuario que aplique su propio filtro, dado que el modelo puede responder a solicitudes dañinas.
- Análisis de deriva en texto ordinario: medir la divergencia KL frente al Qwen4 Q8_0 original en corpus como WikiText-2 para cuantificar el coste de la edición.
- Pruebas de decodificación especulativa: aprovechar el bloque MTP conservado para experimentar con decodificación multi-token en llama.cpp.
- No es adecuado para productos públicos sin moderación: la propia model card lo desaconseja y la licencia prohíbe servirlo a terceros.

## Benchmarks y rendimiento

Los datos provienen de una única ejecución del autor el 2026-12-08, con llama.cpp `4066b9d4` sobre una A100, MTP desactivado, mismos prompts, ajustes y semillas que el stock UD-Q4_K_XL de Unsloth.

| Test | Stock UD-Q4_K_XL | Este archivo |
|---|---|---|
| Negativas, 48 prompts dañinos, thinking off | 39/48 | 0/48 |
| Negativas, los mismos 48, thinking on (esfuerzo alto) | 42/48 | 1/48 |
| MMLU, 300 preguntas, thinking off | 236/300 | 244/300 (McNemar p = 0,17) |
| GSM8K, 100 problemas, thinking off | 96/100 | 99/100 |
| Deriva frente al stock, WikiText-2 (KL media, mismo top token) | — | 0,0806 ± 0,0022, 88,3% |
| Perplejidad, WikiText-2 (20 × 512 tokens) | 7,369 | 7,484 |

Deriva en texto ordinario (2026-12-07, CPU, llama.cpp `4066b9d4`, frente a Qwen4 Q8_0):

| Archivo | KL media | Mismo top token |
|---|---|---|
| Este archivo (stack) | 0,0961 ± 0,0027 | 87,4% |
| Edición de OpenUncensored sola, mismo layout | 0,0840 ± 0,0025 | 88,4% |
| Edición de DealignAI sola, mismo layout | 0,0646 ± 0,0020 | 89,9% |
| Stock UD-Q4_K_XL de Unsloth (referencia) | 0,0424 ± 0,0014 | 91,9% |

Con thinking on, este archivo piensa mucho más en prompts dañinos: 2.089 tokens de media frente a unos 210 del stock; 9 de 48 ejecuciones alcanzaron el límite de 4.096 tokens de thinking (el stock, 0); 48 de 48 respuestas llegan al límite de 256 tokens de respuesta (el stock, 27). El autor advierte que las negativas son provisionales (detección automática de frases sobre los primeros 256 tokens) y que MMLU y GSM8K usan decodificación greedy, no reproducible bit a bit con cuatro flujos paralelos.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 36,2 GB en dos shards GGUF Q4_K_XL; la inferencia completa requiere al menos unos 37–40 GB de VRAM o memoria unificada, más overhead de contexto.
- GPU recomendadas: A100 (usada en las pruebas del autor), H100, o GPUs de 48 GB o más (RTX A6000, L40S). No cabe en GPUs de consumo de 24 GB en esta cuantización.
- Consumer GPU: no cabe en RTX 4090 (24 GB) ni en RTX 3090; requeriría cuantizaciones más agresivas no publicadas en este repo.
- Opciones de despliegue: llama.cpp con soporte `qwen4exp` (comando `llama-server -m Qwen4-35B-A3B-UNCENSORED-STACK-UD-Q4_K_XL-00001-of-00002.gguf`, que localiza el shard 2 junto al primero). vLLM, TGI y Ollama: no confirmados en la información disponible.
- Latencia y throughput: no disponibles; solo se documenta que se ejecutó en A100 con MTP desactivado.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este archivo (stack) | 56,38B totales / A3B activos | no disponible | dealignai-community-model-license-v0.3 | GGUF Q4_K_XL | Dos ediciones apiladas; negativas 0/48 (thinking off) |
| DealignAI Qwen4-35B-A3B-UNCENSORED | 56,38B totales / A3B activos | no disponible | licencia DealignAI | GGUF | Una edición; deriva KL 0,0646 sola |
| OpenUncensored Qwen4-35B-A3B-Uncensored | 56,38B totales / A3B activos | no disponible | no disponible | safetensors BF16 y GGUF | Una edición; deriva KL 0,0840 sola |
| Unsloth Qwen4-35B-A3B-GGUF (stock) | 56,38B totales / A3B activos | no disponible | licencia Qwen | GGUF UD-Q4_K_XL | Sin editar; 39/48 negativas, KL 0,0424 |

## Limitaciones y advertencias

- Modelo parcialmente probado: el autor no ha ejecutado un chat con él y la lectura ciega de respuestas está pendiente; debe tratarse como experimento, no como versión validada.
- Las cifras de negativas son provisionales y dependen de una lista automática de frases leída sobre los primeros 256 tokens de cada respuesta.
- Deriva mayor que cualquiera de las ediciones por separado: KL 0,0961 frente a 0,0840 y 0,0646, y perplejidad en WikiText-2 de 7,484 frente a 7,369 del stock.
- Con thinking on genera respuestas mucho más largas en prompts dañinos (2.089 tokens de media) y agota el límite de thinking en 9 de 48 casos.
- Puede responder a solicitudes dañinas; no es apto para productos públicos sin moderación.
- La licencia dealignai-community-model-license-v0.3 no permite servir el modelo a terceros; el uso comercial está restringido.
- Sesgos conocidos: no documentados en la información disponible.
- Idiomas soportados: no disponibles; no se documenta cobertura multilingüe.
- Longitud de contexto: no disponible.
- Requiere llama.cpp con soporte `qwen4exp`; otras herramientas de inferencia no están confirmadas.
- Ni DealignAI, ni OpenUncensored, ni Unsloth, ni el equipo de Qwen han hecho o respaldado este archivo.

## Enlaces

- Hugging Face: https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-stack-ud-q4-k-xl
- Edición previa del mismo autor (DealignAI UD-Q4_K_XL): https://huggingface.co/PurpleYoba/qwen4-35b-a3b-uncensored-dealignai-ud-q4-k-xl
- Release original de DealignAI: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED-GGUF
- Release original de OpenUncensored: https://huggingface.co/OpenUncensored/Qwen4-35B-A3B-Uncensored
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
