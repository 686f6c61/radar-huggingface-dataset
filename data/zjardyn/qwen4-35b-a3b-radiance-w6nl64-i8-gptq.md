# zjardyn/Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ

## Resumen

Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ es una conversión cuantizada del modelo MoE Qwen/Qwen4-35B-A3B, empaquetada en un único contenedor `.rad` para el motor de inferencia radiance, orientado a GPUs AMD RDNA4 con ROCm. El autor, zjardyn, aplica un esquema de cuantización mixto: los expertos enrutados (256 por capa en 40 capas) usan un codebook de 6 bits `w6nl` con GPTQ contra Hessians por experto, mientras que el tronco de atención, el experto compartido y la cabeza de salida se cuantizan a int8 rotado, y las matrices de hyper-connection y MTP a E4M3. El resultado es un archivo de 46,9 GiB (50.390.990.848 bytes) que reduce sustancialmente el peso en BF16 del modelo base.

La arquitectura subyacente combina 30 capas GatedDeltaNet con 10 capas de atención completa (cada cuarta), 256 expertos enrutados con top-8 más un experto compartido, 16 cabezas de consulta y 2 de KV con head_dim 256, un indexador QSA de 4 cabezas con presupuesto 2048, un drafter PLE de 3-gramas, hyper-connections (hc_count 4) y MTP. El contexto nativo es de 1.048.576 tokens, servido a 262.144. Incluye torre de visión sin cuantizar en bf16 y plantilla de chat Qwen con `reasoning_effort` y soporte de herramientas.

La relevancia de esta ficha radica en que documenta una ruta de despliegue alternativa para hardware AMD, con métricas de calidad medidas frente a la referencia BF16 (KL medio de 0,0205 sobre 721.329 posiciones) que permiten evaluar el coste de la cuantización antes de adoptarla en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen4 MoE híbrida: 40 capas de texto (30 GatedDeltaNet + 10 atención completa cada 4), 256 expertos enrutados de 512 con top-8 más experto compartido, 16 cabezas Q / 2 KV a head_dim 256, indexador QSA (4x128, presupuesto 2048), PLE 3-gram drafter (8 cabezas por token), hyper-connections (hc_count 4), MTP, torre de visión |
| Parametros totales | 35B (denominación del modelo base; desglose exacto no disponible) |
| Parametros activos | A3B, aproximadamente 3B activos por token (según denominación del modelo base) |
| Longitud de contexto | 1.048.576 nativo; servido a 262.144 |
| Tipos de cuantizacion | Mixta: expertos enrutados w6nl 6 bits + GPTQ (group=64); tronco de atención y experto compartido int8 rotado (group=128); cabeza de salida int8 sin rotar; hyper-connections y MTP E4M3; tabla PLE n-gram E4M3 con escala fija; torre de visión, normas, router y embeddings en BF16 |
| Idiomas soportados | No disponible (la model card no enumera idiomas; el conjunto de evaluación incluye fuentes en inglés, código y varios idiomas no latinos) |
| Licencia | qwen-license (etiquetada como `other` en metadatos) |
| Formato de pesos | Contenedor `.rad` único (radiance 2.4.1), 46,9 GiB; SHA-256 `3958110aa6bf5954e97d1f09abbd8b494eaa0234567bb9fe58f5d6cf79c63885` |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura híbrida que alterna capas GatedDeltaNet (un mecanismo de estado lineal) con capas de atención completa cada cuatro capas, lo que permite manejar contextos muy largos (1.048.576 tokens nativos) con un coste computacional menor que una pila transformer pura. El bloque MoE tiene 256 expertos enrutados con activación top-8 sobre 512 candidatos, más un experto compartido siempre activo. Las capas de atención usan 16 cabezas de consulta y 2 de KV con head_dim 256 (GQA), e incorporan un indexador QSA de 4 cabezas por 128 con presupuesto de 2048 para selección de contexto. Se añaden hyper-connections (hc_count 4), un drafter PLE de 3-gramas con 8 cabezas por token y una cabeza MTP para decodificación especulativa. El modelo incluye torre de visión.

Esta versión concreta no es un reentrenamiento: es una conversión de pesos del checkpoint BF16 de Qwen/Qwen4-35B-A3B al formato radiance mediante `rad-convert` 2.4.1. El checkpoint original trae expertos en block-fp8 que el motor rechaza al cargar, por lo que todas las reglas se re-codifican: los expertos enrutados pasan a un codebook `w6nl` de 6 bits con GPTQ calculado contra Hessians por experto (group=64, escala E4M3 más scale2 en f32, transformada `fwht128`); el tronco de atención y el experto compartido se rotan y cuantizan a int8 (group=128, escala por fila en bf16, clamp simétrico y búsqueda de escala); la cabeza de salida queda en int8 sin rotar; las matrices de hyper-connection y MTP se codifican en E4M3; la tabla PLE n-gram (19,07 GiB) usa E4M3 con una escala fija de 8,72802734375e-3 y se mantiene en RAM de host durante el servicio. La torre de visión (333 tensores) permanece en bf16 sin cuantizar. La librería de kernels `libr4d` aporta la atención gqa8 con head_dim 256 y páginas de 4 tokens que requieren las capas QSA.

## Capacidades

- Generación de texto y razonamiento en modo extendido mediante `reasoning_effort` en la plantilla de chat.
- Soporte de herramientas y function calling a través de la plantilla Qwen chat template con tools.
- Razonamiento multi-paso y uso como agente, apoyado en el contexto servido de 262.144 tokens.
- Capacidades de visión gracias a la torre de visión incluida en el contenedor (sin cuantizar, bf16).
- Decodificación especulativa mediante cabeza MTP y drafter PLE de 3-gramas (8 cabezas por token).
- Atención de contexto largo con indexador QSA (4 cabezas x 128, presupuesto 2048) y capas GatedDeltaNet.
- Capacidades multilingües: la evaluación cubre fuentes en inglés, código y varios idiomas (ruso, húngaro, danés, hebreo, finés, chino, tailandés, bengalí, neerlandés, polaco, sueco, alemán, turco, checo, vietnamita, indonesio, francés, japonés, hindi, griego, español, italiano, árabe, ucraniano), aunque el listado oficial de idiomas soportados no está disponible.
- Cuantización compatible con GPUs AMD RDNA4 mediante ROCm.

## Casos de uso

- Atención al cliente automatizada: el modelo puede gestionar conversaciones multi-turno con contexto largo gracias a su ventana servida de 262.144 tokens, manteniendo el historial completo de la interacción sin truncar y usando tool calling para consultar sistemas internos de pedidos o facturación.
- Generación de código en producción: soporta tool calling y plantilla de chat con herramientas, por lo que puede integrarse en pipelines de CI/CD para revisión de cambios, generación de tests o resolución de incidencias con acceso a repositorio y ejecución de comandos.
- Análisis de documentos extensos: con 262.144 tokens de contexto servido y capas GatedDeltaNet, es adecuado para resumir contratos, expedientes o informes técnicos de cientos de páginas en una sola pasada, sin troceado agresivo.
- Asistente de razonamiento con modo extendido: el parámetro `reasoning_effort` permite activar cadenas de razonamiento más largas para problemas matemáticos o de planificación, útil en entornos donde la precisión prima sobre la latencia.
- Procesamiento multimodal de documentos: la torre de visión en bf16 permite extraer información de capturas, diagramas o formularios escaneados y combinarla con el texto del contexto largo para tareas de extracción estructurada.
- Despliegue en infraestructura AMD: al estar empaquetado como contenedor `.rad` para radiance sobre ROCm y RDNA4, es una opción para equipos con GPUs AMD que no pueden usar stacks CUDA, con un peso de 46,9 GiB que cabe en aceleradores de gama alta con 64 GiB o más.
- Evaluación de cuantización en investigación: las métricas KL por fuente publicadas en la model card permiten estudiar el impacto de esquemas mixtos (w6nl + int8 + E4M3) sobre modelos MoE híbridos, comparando por categoría de texto y por idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. La model card sí publica métricas de calidad de cuantización frente a la referencia BF16, medidas con el modo KL de radiance sobre 462 documentos de texto plano y 721.329 posiciones evaluadas (teacher-forced, fuera de calibración):

| Split | Posiciones | KL medio | KL mediano | KL P99 | Acuerdo top-1 | PPL (cand / ref) |
|---|---|---|---|---|---|---|
| Todos | 721.329 | 0,0205 | 0,0054 | 0,236 | 94,5% | 5,770 / 5,768 (1,000x) |

Por fuente, las peores cifras corresponden a fineweb2-hq/rus_Cyrl (KL medio 0,0706, top-1 87,8%), fineweb2-hq/hun_Latn (0,0530) y fineweb2-hq/dan_Latn (0,0518); las mejores a the-stack-smol-xl (0,0090, top-1 97,8%), arxiv (0,0108) y pubmed (0,0127). Inglés y código se sitúan en KL medio <= 0,024. La cola de peor rendimiento son scripts no latinos con cobertura de calibración escasa.

## Requisitos de hardware

- VRAM estimada para inferencia: el contenedor pesa 46,9 GiB; la tabla PLE n-gram (19,07 GiB) se mantiene en RAM de host durante el servicio, por lo que la VRAM necesaria es inferior al tamaño total del archivo, aunque el valor exacto no está disponible.
- GPU recomendadas: GPUs AMD RDNA4 con ROCm (requisito del motor radiance y de la librería `libr4d`); el modelo no está pensado para CUDA en este formato.
- Cabe en consumer GPU: no disponible; el tamaño del contenedor (46,9 GiB) excede la VRAM de las GPUs de consumo habituales, aunque el reparto entre VRAM y RAM de host para la tabla PLE no está detallado.
- Opciones de despliegue: motor radiance 2.4.1 con el plugin `qwen4exp`; no se mencionan otras opciones (vLLM, llama.cpp, Ollama, TGI) para este formato `.rad`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de benchmarks del modelo base Qwen4-35B-A3B ni de alternativas comparables en la información proporcionada, por lo que la comparativa cuantitativa no está disponible. A nivel estructural, las alternativas de la misma categoría serían otros modelos MoE de aproximadamente 35B totales con unos 3B activos, pero no se han aportado cifras de parámetros, contexto, rendimiento ni licencia de esos modelos en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ | 35B totales / ~3B activos | 1.048.576 nativo, 262.144 servido | qwen-license | Contenedor `.rad` para radiance (AMD ROCm) |
| Alternativas MoE ~35B | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL medio de 0,0205 y P99 de 0,236 sobre el conjunto de evaluación, con caídas notables en scripts no latinos (ruso, húngaro, danés, hebreo, finés, chino) donde el acuerdo top-1 baja hasta el 87,2-87,8%.
- El formato `.rad` solo es compatible con el motor radiance sobre ROCm/RDNA4; no es un checkpoint portable a vLLM, llama.cpp, Ollama o TGI sin reconversión.
- La licencia qwen-license (etiquetada como `other`) impone restricciones de uso comercial que deben revisarse antes de desplegar en producción; los términos exactos no están detallados en la información disponible.
- La tabla PLE n-gram (19,07 GiB) reside en RAM de host durante el servicio, lo que exige memoria de sistema adicional y puede afectar a la latencia si el ancho de banda host-dispositivo es limitado.
- El modelo base se distribuye con expertos en block-fp8 que este motor rechaza al cargar; cualquier conversión debe aplicar las reglas de re-codificación descritas, lo que añade complejidad operativa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no se han publicado evaluaciones específicas de fidelidad factual para esta versión cuantizada.
- La lista oficial de idiomas soportados no está disponible, por lo que el soporte multilingüe debe validarse empíricamente por idioma.
- El repositorio registra 0 descargas y 0 likes, sin señales de adopción comunitaria ni validación externa del contenedor.
- No se han publicado benchmarks de capacidad (razonamiento, código, matemáticas) para esta versión, solo métricas de fidelidad de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/zjardyn/Qwen4-35B-A3B-Radiance-W6NL64-I8-GPTQ
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor radiance: https://codeberg.org/StillDeadcode/radiance
