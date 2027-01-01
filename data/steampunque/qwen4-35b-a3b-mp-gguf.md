# steampunque/Qwen4-35B-A3B-MP-GGUF

## Resumen

Qwen4-35B-A3B-MP-GGUF es una cuantización de precisión mixta (GGUF) del modelo Qwen4-35B-A3B de Qwen, publicada por el usuario steampunque. Se trata de un modelo MoE (Mixture of Experts) multimodal con capacidad de visión, aproximadamente 35B parámetros totales y unos 3B parámetros activos por token, orientado a tareas de razonamiento, conversación, código y procesamiento de imágenes junto a texto. La cuantización emplea un esquema "Extended layer definition" (E_H) en el que cada capa del transformer recibe un nivel de cuantización distinto (entre Q4_K y Q6_K), con atención específica a los tensores de embedding por capa (PLE) y a la capa MTP, de modo que el modelo compite con la eficiencia de un Q4_K_M pero manteniendo calidad de razonamiento cercana a Q5/Q6.

El paquete se publica en formato GGUF y pensado para ejecutarse completamente en 24 GB de VRAM, o bien con offload parcial de expertos a CPU en GPUs de consumo (RTX 4070 de 12 GB) siempre que el sistema tenga suficiente RAM (48 GB recomendados). Incluye adicionalmente el archivo de proyector multimodal (mmproj) para visión, lo que convierte esta cuantización en una de las pocas opciones práctica para usar un modelo MoE de este tamaño con entrada de imagen en hardware doméstico. El repositorio acumula cerca de 14.000 descargas en menos de un mes, lo que indica un interés significativo de la comunidad de inferencia local.

Su relevancia actual reside en dos aspectos: primero, la arquitectura MoE con ~3B activos permite contextos muy grandes (la model card cita 360k tokens en configuraciones de execución con offload) con un coste de cómputo por token bajo; segundo, la cuantización mixta por capa demuestra que se puede reducir drásticamente el tamaño (33,6 GB para Q4_E_H frente a los ~112 GB del repo) sin apenas degradación medida (PPL 7,5). Para desarrolladores e investigadores que quieren evaluar modelos de razonamiento multimodal sin acceso a clusters, es uno de los caminos más directos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con atención, SSM (conv/state-space), FFN y capa de visión (multimodal); patrón de capas híbrido transformer+SSM según la definición E del quant |
| Parámetros totales | ~35B (56.376.690.560 parámetros en los metadatos del Hub; incluye ~20B en embeddings por capa (PLE) y ~0,5B en capa MTP) |
| Parámetros activos | ~3B (indicado en la model card: "3B active moe") |
| Longitud de contexto | 360k+ tokens en la configuración de prueba citada; longitud nativa no especificada en la información disponible |
| Tipos de cuantización | Mixta por capa: Q4_K (mínimo), Q5_K, Q6_K, con Q4_0 o Q8_0 en el tensor PLE, Q5_K en token embeddings, Q6_K en output; variantes Q4_E_H y Q8_E_H |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); incluye mmproj para visión |
| Tamaño del repo | 112,0 GB (incluye múltiples variantes y artefactos) |
| Tamaño de la variante Q4_E_H | ~33,6 GB |
| Tamaño de la variante Q8_E_H | ~43,9 GB |
| PPL (perplejidad) | 7,5 (tanto Q4_E_H como Q8_E_H) |
| Modelo base | Qwen/Qwen4-35B-A3B |
| Pipeline | no disponible |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un Mixture of Experts multimodal con capa de visión añadida mediante un proyector multimedia. La definición de capas usada por la cuantización distingue explícitamente entre componentes de atención (Q, K, V, O), componentes SSM (S), FFN densos (F), y proyecciones de puerta/up/down (G, U, D) del bloque MoE. La cuantización asigna a cada una de las ~41 capas (índices 0 a 40) un nivel distinto: las primeras capas usan Q5_K, las capas intermedias Q4_K_6554 o Q4_K_6665, y las capas altas 36-39 suben a Q5_K y Q6_K, mientras que la capa 40 vuelve a Q4_K_6554. Los embeddings por capa (PLE) se cuantizan aparte (Q4_0 en Q4_E_H, Q8_0 en Q8_E_H) y se mantienen en CPU RAM. El token embedding usa Q5_K y el tensor de salida Q6_K. La capa MTP (~0,5B parámetros) se incluye para habilitar decodificación especulativa nativa con el modelo.

No se ha publicado en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF/DPO (aunque la model card describe el modelo base como "RL model", lo que sugiere post-entrenamiento con refuerzo). Tampoco se detalla la innovación de atención específica más allá de señalar que el esquema de atención exige capacidades de rollback en el contexto para especulación eficiente; el modelo base incluye una capa SSM, lo que apunta a un diseño híbrido transformer+SSM. El autor advierte de un bug corregido en llama.cpp (PR #33853) que hacía caer (SEGV) la carga si se fusionaba qkv durante la conversión.

## Capacidades

- Generación de texto y razonamiento multi-paso, especialmente en tareas con etiquetas think (el autor menciona un "thinking mode" implícito en su validación con prompts de razonamiento).
- Procesamiento de imágenes junto a texto mediante el proyector multimedia (mmproj incluido en el repositorio).
- Generación y revisión de código (el autor valida la cuantización con el benchmark HumanEval).
- Capacidad de tool calling / function calling a nivel de modelo base (inferida del pipeline conversacional; no hay confirmación explícita en la model card sobre el formato).
- Soporte de agentes y razonamiento multi-paso con decodificación especulativa vía la capa MTP embebida.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Decodificación especulativa nativa (MTP, bloque "ND") para acelerar la generación.
- Ejecución con contextos muy grandes (pruebas con 360k+ tokens) gracias al patrón MoE con solo ~3B activos.

## Casos de uso

- Asistencia con visión en local: el modelo recibe imágenes y texto gracias al mmproj incluido. Se puede desplegar en un portátil o estación con 24 GB de VRAM (p. ej. RTX 4090 o 3090) para análisis de capturas, OCR ligero, descripción de fotos o tickets, sin enviar datos a la nube.
- Generación de código en pipelines de CI/CD: la validación con HumanEval y el soporte conversacional permiten integrar el modelo como revisor o generador de código en pull requests, con la ventaja de ejecutarse en hardware local y no exponer el código.
- Chat multi-turno con contexto muy largo: los 360k+ tokens de ventana efectiva permiten resumir o consultar documentación extensa, expedientes o logs en una sola pasada, manteniendo el estado en memoria.
- Razonamiento con modo "think" y verificación: la decodificación especulativa vía MTP y el muestreo greedy determinista sugerido por el autor son adecuados para flujos de razonamiento donde se necesita reproducibilidad.
- Servidores de agentes personales en estaciones de trabajo: con `-ot exps=CPU` y ~3B parámetros activos, se puede servir un modelo multimodal con tool calling para un asistente de escritorio o un API interno, manteniendo latencia aceptable.
- Investigación en cuantización mixta: el repositorio y la definición de capas ("Extended layer definition") sirven como referencia reproducible para estudiar el impacto de cuantizar tensores PLE y MTP a distintos niveles, y para experimentar con speculación usando la capa MTP embebida.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks comparativos en la información disponible más allá de la PPL y las pruebas de velocidad del autor.

| Métrica | Q4_E_H | Q8_E_H | Q4_K_M (referencia ggml.org) |
|---|---|---|---|
| Tamaño | 33,6e9 (33,6 GB) | 43,9e9 (43,9 GB) | 32,9e9 (32,9 GB) |
| PPL | 7,5 | 7,5 | no disponible |
| Velocidad gen (4070 + 9900K, CPU offload experts) | 30 tps | no disponible | no disponible |
| Velocidad prompt processing (4070 + 9900K) | 110 tps | no disponible | no disponible |
| Éxito en razonamiento (muestreo greedy determinista, set curado) | ~100% | ~100% | no disponible |

Puedes mezclar la información anterior con la de la model card sin inventar números: la tabla refleja exactamente lo publicado.

## Requisitos de hardware

- VRAM estimada: la model card indica que la cuantización Q4_E_H está dimensionada para ejecutarse completamente en 24 GB de VRAM (incluyendo proyector de visión y contexto). La variante Q8_E_H añade unos 10 GB más.
- GPU recomendadas: RTX 4090, RTX 3090 o RTX A6000 para ejecución 100% en GPU; RTX 4070 de 12 GB con offload de expertos a CPU (`-ot exps=CPU -ngl 99`) y 48 GB de RAM del sistema; configuraciones 2× RTX 4070 con 1 RPC también probadas.
- En GPU de consumo: sí, en 4070 con offload parcial, aunque con contexto reducido y latencia mayor; en 4090/3090 cabe completamente.
- RAM del sistema: 48 GB recomendados para mmap del modelo sin presión de RAM; el tensor PLE (~20B parámetros, ~10 GB) debe residir en RAM. Con 32 GB de RAM y GPU de 8-12 GB puede arrancar, pero no está probado según el autor.
- Opciones de despliegue: llama.cpp (recomendado por el autor, con `--lazy-mode off` y `--load mode mmap+mlock`), Ollama (formato GGUF compatible), vLLM (compatibilidad con GGUF no verificada en la información), TGI (no verificada).
- Latencia/throughput: ~30 tps de generación y ~110 tps de prompt processing en configuración 4070 + 9900K con offload de expertos a CPU, sin MTP y qkv en F16.
- Advertencias de carga: se requiere `--lazy-mode off` y `--load mode mmap+mlock` para evitar paging aleatorio del tensor PLE; es esperable un error de `mlock alloc failed` que puede ignorarse.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen4-35B-A3B-MP-GGUF (Q4_E_H) | ~35B | ~3B | 360k+ (efectivo en prueba) | Apache-2.0 | GGUF | HF, 14k descargas |
| Qwen4-35B-A3B (original) | ~35B | ~3B | no disponible | Apache-2.0 | safetensors | HF oficial |
| Q4_K_M del mismo modelo (ggml.org) | ~35B | ~3B | no disponible | Apache-2.0 | GGUF | disponible |
| Q8_E_H (misma repo) | ~35B | ~3B | 360k+ | Apache-2.0 | GGUF | disponible |

Las diferencias entre Q4_E_H, Q8_E_H y Q4_K_M son fundamentalmente de tamaño y calidad: Q4_E_H y Q8_E_H logran PPL 7,5 con tamaños de 33,6 GB y 43,9 GB respectivamente, mientras que Q4_K_M se queda en 32,9 GB sin PPL reportada en la información disponible. El resto de modelos comparables (por tamaño y familia) no está documentado en la información proporcionada, por lo que no es posible comparar contra, por ejemplo, Llama o Mixtral sin datos.

## Limitaciones y advertencias

- Sesgos: no disponibles en la información proporcionada; heredados del modelo base Qwen4-35B-A3B.
- Alucinación: el autor reporta ~100% de éxito en un conjunto curado con greedy, lo que no garantiza generalización a otros prompts; el muestreo determinista puede ocultar fallos.
- Idioma: no se especifica la lista de idiomas; en producción conviene validar en los idiomas de destino.
- Licencia: Apache-2.0, lo que permite uso comercial, pero la model card no detalla restricciones adicionales respecto al modelo base (p. ej., sobre capacidades de visión o datos del mmproj).
- Bug de carga: la conversión de qkv puede provocar SEGV si no se aplica el parche del PR #33853; usar conversiones actualizadas.
- Dependencia de la RAM del sistema: el tensor PLE (~20B parámetros, ~10 GB) debe residir en RAM; sin 48 GB el modelo puede paginar en exceso.
- Requiere configuración específica de llama.cpp (`--lazy-mode off`, `--load mode mmap+mlock`); otros backends no están verificados.
- El contexto de 360k+ se cita en una configuración concreta con decodificación especulativa y rollback, que aumenta la VRAM; sin MTP el rendimiento puede ser inferior.
- La capa MTP embebida está pensada para especulación; el uso de draft convencional no se recomienda.
- No se proporcionan datos de benchmarks estandarizados (MMLU, GSM8K, etc.) más allá de PPL y velocidad: la evaluación de calidad frente a otros modelos queda pendiente.

## Enlaces

- Repositorio del modelo cuantizado: https://huggingface.co/steampunque/Qwen4-35B-A3B-MP-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- PR de llama.cpp para el bug de fusión qkv: https://github.com/ggml-org/llama.cpp/pull/33853
- Prompt de prueba "goldcoin": https://huggingface.co/datasets/steampunque/benchlm/blob/main/goldcoin.txt
- Prompt de prueba "humaneval": https://huggingface.co/datasets/steampunque/benchlm/blob/main/humaneval.txt
