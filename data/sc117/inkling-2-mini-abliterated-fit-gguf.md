# SC117/Inkling-2-Mini-abliterated-FIT-GGUF

## Resumen

Inkling-2-Mini-abliterated-FIT-GGUF es una distribución cuantizada en formato GGUF del modelo multimodal Inkling-2-Mini, desarrollado originalmente por Thinking Machines. El autor de esta ficha, SC117, aplica dos transformaciones sobre el modelo base: un proceso de *abliteration* (eliminación de direcciones de rechazo en las capas de atención) y una cuantización planificada a nivel de tensor mediante la herramienta FIT-GGUF, que selecciona el artefacto más pequeño que cumple un contrato de fidelidad medido en divergencia KL.

El modelo base es un transformer de mezcla de expertos (MoE) con 128 expertos, 26.070 millones de parámetros totales y aproximadamente 3.400 millones de parámetros base, con un bucle de tres pasadas que eleva los parámetros efectivos activos a unos 5.400 millones. Incorpora visión mediante un proyector multimodal (mmproj) y está orientado a razonamiento, contexto largo y uso como agente. Los idiomas declarados son inglés, chino y multilingüe.

La relevancia de esta ficha radica en que ofrece varias "tiers" de cuantización verificadas (desde 9,12 GiB en el nivel BALANCED hasta 48,64 GiB en BF16), lo que permite desplegar un MoE multimodal de 26B en hardware de consumo con llama.cpp, a cambio de asumir los riesgos de una versión *abliterated* sin las salvaguardas del modelo original.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucle de 3 pasadas (inkling2_loop) y proyector de visión |
| Parámetros totales | 26.070.385.152 (26,07B) |
| Parámetros activos | ~3,4B base; ~5,4B efectivos en 3 pasadas de bucle |
| Longitud de contexto | no disponible (etiqueta long-context, sin cifra concreta) |
| Tipos de cuantización | FIT tiers planificadas (mínimo 9,12 GiB BALANCED), Q6_K nativo y BF16 de referencia (48,64 GiB) |
| Idiomas soportados | en, zh, multilingual |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (con mmproj para visión) |

## Arquitectura y entrenamiento

El modelo base Inkling-2-Mini emplea una arquitectura de mezcla de expertos con 128 expertos y un mecanismo de bucle (*looped*) que reutiliza el mismo bloque de capas tres veces, de modo que el cómputo efectivo por token supera al de los parámetros base (~3,4B) y alcanza unos 5,4B activos. Esta configuración busca un equilibrio entre capacidad total (26B) y coste de inferencia. Incluye un proyector multimodal para entrada image-text-to-text.

Sobre el entrenamiento del modelo base no se proporciona información en la documentación disponible: no se detallan el número de tokens, la composición del dataset ni si hubo fases de RLHF o DPO. La model card del autor se centra en el proceso de cuantización y *abliteration* más que en el entrenamiento original. La innovación técnica destacable de esta distribución es el pipeline FIT-GGUF: una capa de planificación determinista a nivel de tensor sobre la cuantización de llama.cpp, que resuelve el GGUF más pequeño que cumple un contrato de fidelidad (KL macro en cinco dominios ≤ ancla de la tier frente al BF16 del repositorio) y lo re-verifica sobre los bytes entregados con *behavior probes* para descartar tiers que colapsan en generación libre. La *abliteration* se aplica solo en atención (ATTN-ONLY).

## Capacidades

- Generación de texto y razonamiento multi-paso, con etiquetas think según la model card.
- Comprensión de imágenes (pipeline image-text-to-text) mediante mmproj.
- Generación de código y matemáticas (capacidad esperable del modelo base, no verificada con benchmarks en la información disponible).
- Soporte de tool calling / function calling y uso como agente (etiqueta agent).
- Contexto largo (etiqueta long-context, longitud exacta no disponible).
- Multilingüe, con foco declarado en inglés y chino.
- Modo *uncensored*: la variante abliterated reduce los rechazos del modelo original.

## Casos de uso

- Asistencia técnica con imágenes: el modelo puede recibir capturas de pantalla o diagramas junto con texto y responder preguntas sobre ellos, gracias al proyector de visión y a la ventana de contexto largo.
- Agente de automatización de tareas: con soporte de tool calling, puede encadenar llamadas a APIs y razonamiento multi-paso en pipelines de agentes.
- Generación de código en local: desplegado con llama.cpp en una estación de trabajo, sirve para autocompletado y revisión de código sin enviar datos a la nube.
- Procesamiento de documentación larga: resumen y extracción de información de contratos o informes extensos aprovechando la etiqueta long-context.
- Atención al cliente multilingüe: conversaciones multi-turno en inglés y chino, con la advertencia de que la variante abliterated elimina filtros de rechazo.
- Investigación sobre alineación y seguridad: la versión abliterated es útil para estudiar el comportamiento de un MoE sin salvaguardas, comparándolo con el modelo base.
- Despliegue en hardware de consumo: la tier BALANCED de 9,12 GiB permite ejecutar un MoE multimodal de 26B en GPU consumer con llama.cpp.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas internas del pipeline de cuantización (divergencia KL macro en cinco dominios frente al BF16 del repositorio y *behavior probes* sobre los bytes entregados), sin cifras concretas de MMLU, HumanEval, GSM8K u otros.

## Requisitos de hardware

- VRAM estimada: desde ~9,12 GiB para la tier BALANCED hasta ~48,64 GiB para BF16; Q6_K se sitúa entre ambos extremos.
- GPU recomendadas: RTX 4090 (24 GB) para tiers intermedias; A100 40/80 GB o H100 para BF16 y Q6_K con contexto largo.
- Cabe en GPU consumer: sí, la tier BALANCED (9,12 GiB) entra en tarjetas de 12 GB o más; las tiers superiores requieren 16-24 GB.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y servidores compatibles con endpoints (etiqueta endpoints_compatible).
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Inkling-2-Mini-abliterated-FIT-GGUF | 26,07B totales / ~5,4B activos | no disponible | apache-2.0 | GGUF | Multimodal, abliterated, tiers verificadas |
| thinkingmachines/Inkling-2-Mini (base) | 26,07B totales / ~5,4B activos | no disponible | apache-2.0 | safetensors | Modelo original con salvaguardas |
| Alternativas de mismo tamaño | no disponible | no disponible | no disponible | no disponible | Sin datos en la información proporcionada |

## Limitaciones y advertencias

- La variante abliterated elimina los mecanismos de rechazo del modelo base; puede generar contenido que el original bloquearía y no es apta para despliegues públicos sin moderación externa.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- Idiomas declarados limitados a inglés, chino y multilingüe genérico; el rendimiento en castellano no está verificado.
- La longitud de contexto exacta no está documentada; la etiqueta long-context no sustituye una cifra verificable.
- Las métricas de fidelidad de la cuantización son internas del autor (KL y probes) y no equivalen a evaluaciones de capacidad aguas abajo.
- Aunque la licencia es apache-2.0, conviene revisar las condiciones del modelo base y el uso comercial de una versión modificada sin salvaguardas.
- El repositorio ocupa 111,5 GB; la descarga completa de todas las tiers no es necesaria, pero exige seleccionar el archivo adecuado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SC117/Inkling-2-Mini-abliterated-FIT-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Herramienta FIT-GGUF: https://github.com/Scorp1o117/FIT-GGUF
- README en chino: https://huggingface.co/SC117/Inkling-2-Mini-abliterated-FIT-GGUF/blob/main/README.zh-CN.md
