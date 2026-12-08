# PaoAI/Qwen4-35B-A3B-PaoAI-STRIX-GGUF

## Resumen

Qwen4-35B-A3B-PaoAI-STRIX-GGUF es una cuantización comunitaria del modelo Qwen4-35B-A3B de Alibaba Qwen, publicada por PaoAI el 5 de diciembre de 2026. Se trata de un modelo de mezcla de expertos (MoE) con capacidades multimodales (image-text-to-text) que ha sido optimizado específicamente para hardware AMD Strix Halo (Ryzen AI Max+ 395, arquitectura gfx1151), una plataforma de cómputo integrado con memoria unificada de hasta 128 GB.

El repositorio empaqueta cuatro niveles de cuantización del tronco principal (Q4, Q5, Q6 y Q8 en formato GGUF propietario "STRIX"), dos shards compartidos de embedding por capa (PLE) y un proyector multimodal F16. La innovación principal es el motor cerrado `paoai-engine:2.1.0`, que según el autor alcanza velocidades de lectura de hasta 2.300 t/s y escritura de 60-127 t/s, con contexto nativo completo de 1.048.576 tokens y decodificación especulativa MTP sin deriva del muestreador.

Es relevante porque demuestra que un MoE de ~20,5 mil millones de parámetros reales puede ejecutarse íntegramente en una APU de consumo con memoria unificada, manteniendo contexto de un millón de tokens, visión y velocidades de decodificación utilizables. La licencia Apache 2.0 heredada del modelo base facilita su uso comercial, aunque el motor de inferencia optimizado permanece cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con atención GQA=8 y decodificación especulativa MTP |
| Parametros totales | 20.480.458.752 (según safetensors del modelo base) |
| Parametros activos | no disponible (el nombre indica 3B activos, sin confirmación en la información) |
| Longitud de contexto | 1.048.576 tokens nativo |
| Tipos de cuantizacion | Q4-1.0 (23,77 GB), Q5-1.0 (26,72 GB), Q6-1.0 (31,36 GB), Q8-1.0 (38,25 GB); shards PLE en Q8_0 (21,77 GB) e IQ4_NL (11,53 GB); proyector visión F16 (0,90 GB) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con shards separados para tronco, PLE y mmproj |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con atención de consultas agrupadas (GQA=8), diseñado para activar solo una fracción de sus parámetros por token. La información disponible indica 911 tensores en el tronco unificado más el shard modular PLE (per-layer embedding), y capacidades multimodales mediante un proyector de visión separado. No se detallan en la documentación proporcionada el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

La contribución técnica de PaoAI es la cuantización con imatrix en cuatro niveles "STRIX" y la separación del embedding por capa en shards independientes que pueden combinarse con cualquier nivel del tronco. El motor `paoai-engine:2.1.0` implementa decodificación especulativa MTP (multi-token prediction) con lista de borradores de 65K y n_max=2, reportando "0,000000 de deriva del muestreador" en modo sin pérdida. Según el autor, este motor reduce el coste cuadrático de la atención en contextos largos, permitiendo operar a 1M de tokens donde llama.cpp estándar agota el tiempo (>1.800 s).

## Capacidades

- Generación de texto conversacional multi-turno con contexto de hasta 1.048.576 tokens.
- Razonamiento con modo "think" (etiquetas think) medido en los benchmarks del autor.
- Generación y edición de código, con velocidades de escritura específicas para tareas de código y edición.
- Procesamiento de imagen y texto (pipeline image-text-to-text) mediante el proyector `mmproj-F16.gguf`.
- Recuperación de aguja en pajar (needle-in-a-haystack) verificada hasta 1M de tokens.
- Compatibilidad con endpoints (tag `endpoints_compatible`) para despliegue como servicio.
- Decodificación especulativa integrada en el motor para acelerar la generación.
- Capacidades multilingües: limitadas a inglés según la model card.

## Casos de uso

- Análisis de repositorios completos: con 1M de tokens de contexto, el modelo puede ingerir bases de código extensas y responder preguntas sobre arquitectura, dependencias o refactorizaciones sin trocear el código. La velocidad de lectura de ~2.300 t/s hace viable procesar prompts masivos.
- Edición de código asistida en local: el tier Q4-1.0 alcanza 127-161 t/s en tareas de edición a 8K, lo que permite iteraciones rápidas en un IDE sobre una APU de consumo sin GPU dedicada.
- Procesamiento de documentos largos con visión: combinando el proyector F16 con contexto de 256K-1M, se pueden analizar informes escaneados, contratos o manuales técnicos con imágenes intercaladas en una sola pasada.
- Asistente conversacional con memoria extensa: el contexto nativo de 1M permite mantener historiales de conversación muy largos o inyectar bases de conocimiento completas como system prompt, útil en atención al cliente especializada.
- Despliegue en estaciones de trabajo sin GPU: en un equipo Strix Halo de 64 GB o 128 GB, el modelo corre íntegramente en memoria unificada, adecuado para entornos con restricciones de hardware o privacidad de datos.
- Investigación sobre cuantización y MoE: los cuatro niveles con métricas KLD frente a BF16 (0,019-0,042) y porcentaje de mismo Top-1 (91,88%-94,46%) permiten estudiar el impacto de la cuantización en calidad para experimentos reproducibles.
- Prototipado de agentes con tool calling: aunque la model card no detalla explícitamente el soporte de function calling, la compatibilidad con endpoints y el contexto largo facilitan integrarlo en pipelines de agentes multi-paso.

## Benchmarks y rendimiento

Los datos publicados por el autor son de rendimiento de inferencia (no de calidad en tareas estándar como MMLU o HumanEval). Se presentan a continuación los valores clave en Strix Halo de 128 GB:

| Métrica | Q4-1.0 + PLE-Q8_0 | Q8-1.0 + PLE-Q8_0 |
|---|---|---|
| KLD vs BF16 (4×4096) | 0,040448 | 0,019371 |
| Mismo Top-1 | 91,88% | 94,46% |
| 8K prosa (pp/tg, t/s) | 2.293,2 / 74,9 | 2.328,2 / 65,9 |
| 8K edición (pp/tg, t/s) | 2.299,1 / 127,9 | 2.361,9 / 141,1 |
| 64K needle (pp/tg, t/s) | 2.286,1 / 68,8 | 2.335,4 / 61,8 |
| 256K needle (pp/tg, t/s) | 2.071,9 / 68,3 | 2.095,4 / 53,8 |
| 1M contexto (pp/tg, t/s) | 1.550,4 / 46,9 | 1.579,4 / 43,7 |

Comparativa del motor PaoAI frente a llama.cpp estándar (Q4-1.0 + PLE-Q8_0):

| Profundidad | llama.cpp (pp/tg) | PaoAI (pp/tg) | Aceleración |
|---|---|---|---|
| 8K | 1.162,2 / 51,8 | 2.290,9 / 74,1 | 1,97× / 1,43× |
| 64K | 836,5 / 37,6 | 2.286,1 / 68,8 | 2,73× / 1,83× |
| 256K | 383,7 / 18,4 | 2.071,9 / 68,3 | 5,40× / 3,71× |
| 512K | timeout (>1.800 s) | 1.806,3 / 58,6 | desbloqueado |
| 1M | timeout (>1.800 s) | 1.550,4 / 46,9 | desbloqueado |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo (Ryzen AI Max+ 395, gfx1151) con memoria unificada. No se mencionan GPU discretas.
- 32 GB de memoria unificada: Q4-1.0 + PLE-IQ4_NL (35,30 GB total, con swap desactivado a 30 GB de tope); contexto por defecto 131.072.
- 64 GB: Q4-1.0 o Q5-1.0 + PLE-Q8_0 (45,54-48,49 GB); contexto por defecto 262.144.
- 128 GB: cualquier tier Q4-Q8 + PLE-Q8_0 + mmproj-F16, con 1M de tokens nativo; consumo de 39,6-53,0 GiB.
- Despliegue: contenedor `ghcr.io/guevae2/paoai-engine:2.1.0` (motor cerrado). Compatible con llama.cpp como librería declarada, pero las optimizaciones de contexto largo dependen del motor propietario.
- No se documenta compatibilidad con vLLM, TGI, Ollama ni GPU NVIDIA/AMD discretas.
- Throughput medido: 2.286-2.299 t/s de prefill y 68-127 t/s de decodificación a 64K; 1.550 t/s de prefill y 46,9 t/s de decodificación a 1M.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-PaoAI-STRIX (este) | 20,5B reales (MoE) | 1.048.576 | Apache 2.0 | GGUF + motor cerrado |
| Qwen/Qwen4-35B-A3B (base) | 20,5B reales (MoE) | no disponible | Apache 2.0 | Pesos originales |
| llama.cpp estándar sobre el mismo GGUF | 20,5B reales | limitado por timeout a 512K+ | Apache 2.0 | Código abierto |

No se dispone de información sobre otros modelos comparables de la misma categoría en la documentación proporcionada.

## Limitaciones y advertencias

- El motor de inferencia `paoai-engine:2.1.0` es de código cerrado; las ganancias de rendimiento en contexto largo no son reproducibles sin él.
- Solo se declara soporte de inglés; el rendimiento en castellano u otros idiomas no está verificado.
- Los benchmarks publicados son de velocidad, no de calidad; no hay datos de MMLU, HumanEval, GSM8K ni evaluaciones de alucinación.
- El modelo está optimizado exclusivamente para AMD Strix Halo (gfx1151); no hay garantías de funcionamiento en otras GPU o plataformas.
- El shard PLE debe emparejarse correctamente con el tier del tronco; una combinación incorrecta puede degradar la calidad sin aviso evidente.
- La cuantización Q4 introduce una divergencia medible (KLD 0,040, ~92% de mismo Top-1); para tareas sensibles a la precisión conviene usar Q8.
- El autor no está afiliado al equipo Qwen; se trata de una cuantización comunitaria sin validación oficial.
- Aunque la licencia es Apache 2.0, conviene revisar los términos del contenedor del motor, que es un componente separado.
- El repositorio ocupa 154,3 GB; la descarga selectiva de tier + PLE es imprescindible para un uso práctico.

## Enlaces

- Hugging Face: https://huggingface.co/PaoAI/Qwen4-35B-A3B-PaoAI-STRIX-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Contenedor del motor: ghcr.io/guevae2/paoai-engine:2.1.0
- No se han encontrado en la información disponible otros enlaces a papers, blogs, repositorios o demos.
