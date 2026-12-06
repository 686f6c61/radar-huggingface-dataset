# starsaway/Qwen4-35B-A3B-abliterated-FP8

## Resumen

Qwen4-35B-A3B-abliterated-FP8 es un checkpoint derivado de Qwen4-35B-A3B, el modelo multimodal MoE desarrollado por el equipo Qwen de Alibaba. Esta versión, publicada por el usuario starsaway, aplica una técnica de "abliteration" (eliminación de la dirección de rechazo mediante proyección ortogonal de rango 2) sobre los pesos del modelo base y los empaqueta en formato FP8 nativo de Hugging Face con cuantización por bloques de 128×128. El resultado es un modelo sin los mecanismos de alineación y rechazo del original, orientado a investigación en interpretabilidad mecanicista, red-teaming local y flujos creativos sin censura.

El modelo conserva la arquitectura completa del original: un transformer híbrido con mezcla de expertos (MoE) de 35B parámetros totales y 3B activos, atención lineal Gated DeltaNet, atención dispersa QSA, Hyper-Connections, torre de visión de 27 bloques ViT, embedding PLE de n-gramas de 20,5B y cabeza MTP para decodificación especulativa. La ventana de contexto alcanza los 262.144 tokens. El checkpoint es isomorfo en formas y dtypes con Qwen4-35B-A3B-FP8, por lo que funciona directamente en SGLang y vLLM, incluyendo decodificación especulativa DFlash2 con block_size=8.

La relevancia de esta ficha radica en que documenta un caso de modificación de pesos con auditoría matemática explícita (autovalores verificados en 6.708 matrices escritoras) y en que plantea consideraciones de seguridad importantes: al eliminar los guardarraíles de alineación, el modelo puede generar contenido sensible o dañino, y su despliegue en servicios públicos exige moderación externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido MoE con atención lineal Gated DeltaNet, atención dispersa QSA, Hyper-Connections y torre de visión ViT |
| Parametros totales | 35B (aproximado, según nomenclatura del modelo) |
| Parametros activos | 3B (aproximado, según nomenclatura del modelo) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | FP8 (F8_E4M3) con escalas por bloques de 128×128 en expertos enrutados; BF16 en embeddings, lm_head, atención, shared expert, routers, indexadores QSA, Hyper-Connections y normas; FP8 estándar en embedding PLE |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (transformers) |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B emplea una arquitectura MoE con 256 expertos enrutados por capa más un shared expert, distribuidos en 40 capas (L0–L39) más una cabeza MTP. Incorpora atención lineal Gated DeltaNet en las capas que el autor denomina GDN, atención dispersa QSA con indexadores dedicados, Hyper-Connections y una torre de visión de 27 bloques ViT con merger para entradas de imagen y vídeo. El embedding PLE de n-gramas (10M × 2048) se sitúa en la capa 2 y se mantiene idéntico al checkpoint oficial FP8.

El proceso de abliteración aplicado por starsaway consiste en una proyección ortogonal de rango 2 sobre el subespacio residual, con dos modos (off y high) y coeficientes α_off = 1,75 y α_high = 1,50, apuntando a autovalores objetivo de [-0,75, -0,50]. La fusión se realiza en FP32 sobre 26 capas (L8–L33) y afecta a 6.708 matrices escritoras: 52 escritoras densas en BF16 (linear_attn.out_proj, self_attn.o_proj, mlp.shared_expert.down_proj) y 6.656 matrices down_proj de expertos enrutados en FP8. El autor reporta una auditoría de autovalores con desviación máxima de proyección FP8 de 7,03 × 10⁻⁴ y una permutación inversa exacta de cabezas GDN ((2, 16, 128) → (16, 2, 128)) para corregir la transposición que llama.cpp aplica respecto al layout de Hugging Face. Los expertos MoE enrutados se cuantizaron desde BF16 mediante GPTQ con calibración Hessiana y KLD, con una reducción del -5,53 % en divergencia KL de vocabulario completo y del -11,94 % en KL de código frente a round-to-nearest FP8 sobre la base no abliterada.

## Capacidades

- Generación de texto multimodal: acepta entradas de imagen y vídeo además de texto (pipeline image-text-to-text).
- Razonamiento y matemáticas: hereda las capacidades del Qwen4-35B-A3B base, aunque no se detallan evaluaciones específicas en la información disponible.
- Generación de código: el autor reporta métricas de divergencia KL específicas de código en la calibración GPTQ, lo que indica soporte para cargas de trabajo de programación.
- Tool calling y function calling: no se documenta explícitamente en la model card; no disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado explícitamente; no disponible.
- Capacidades multilingües: no disponibles (los idiomas no se listan).
- Decodificación especulativa: compatible con DFlash2 (block_size=8) y con la cabeza MTP integrada (algoritmo NEXTN en SGLang).
- Modo "uncensored": el comportamiento de rechazo se ha eliminado mediante abliteración, por lo que el modelo no aplica guardarraíles de alineación.
- Contexto largo: ventana de 262.144 tokens soportada en SGLang y vLLM.

## Casos de uso

- Investigación en interpretabilidad mecanicista: el checkpoint permite estudiar la dirección de rechazo y su representación en el espacio residual, ya que el autor documenta los autovalores y las matrices modificadas, lo que facilita análisis reproducibles de subspaces de seguridad.
- Red-teaming local y auditorías de alineación: al carecer de guardarraíles, sirve para generar prompts adversarios y evaluar la robustez de clasificadores de moderación externos en pipelines de seguridad.
- Flujos creativos sin censura: escritura de ficción, guiones o contenido narrativo donde el modelo base rechazaría ciertas temáticas, con la advertencia de que el despliegue público requiere moderación externa.
- Servicio de inferencia de alto rendimiento: con SGLang o vLLM, usando tensor parallelism de 2 GPUs y decodificación especulativa DFlash2 o MTP, adecuado para entornos que ya operan Qwen4-35B-A3B-FP8 y quieren sustituir el checkpoint sin cambiar la infraestructura.
- Procesamiento de documentos largos con imagen: gracias a los 262.144 tokens de contexto y a la torre de visión intacta, puede emplearse en análisis de informes escaneados, tablas e infografías en un solo pase.
- Evaluación comparativa de técnicas de abliteración: permite contrastar la variante rank-2 dual-mode de SC117 frente a otras aproximaciones (por ejemplo, LoRA de rango 1) midiendo deriva de autovalores y calidad downstream.
- Investigación sobre cuantización FP8 en MoE: el checkpoint sirve como referencia para estudiar el impacto de GPTQ con calibración KLD en expertos enrutados frente a round-to-nearest, con métricas de KL reportadas por el autor.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta métricas internas del proceso de cuantización y abliteración: reducción del -5,53 % en KL de vocabulario completo y del -11,94 % en KL de código frente a round-to-nearest FP8, autovalores en [-0,7502, -0,7498] y [-0,5002, -0,4998] para escritoras densas BF16, y en [-0,7497, -0,7493] y [-0,4998, -0,4995] para expertos FP8, con deriva máxima de proyección de 7,03 × 10⁻⁴.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 19,2 GB en FP8, por lo que la inferencia requiere al menos ~20 GB de VRAM para pesos, más overhead de activaciones y caché KV. Con contexto de 262.144 tokens la caché KV crece de forma significativa y exige GPUs de mayor capacidad o tensor parallelism.
- GPU recomendadas: el autor proporciona comandos con --tp-size 2 y --tensor-parallel-size 2, lo que sugiere un mínimo de 2 GPUs. Configuraciones típicas: 2× A100 40 GB, 2× H100 80 GB o 2× L40S. Para contexto máximo se recomienda H100 80 GB o A100 80 GB.
- ¿Cabe en GPU consumer? Con 19,2 GB de pesos FP8, una RTX 4090 (24 GB) podría cargar los pesos, pero el contexto máximo y las activaciones del MoE dificultan su uso práctico; sería viable con contexto reducido y cuantización adicional, aunque no está documentado por el autor.
- Opciones de despliegue: SGLang (recomendado, con DFlash2 o MTP/NEXTN), vLLM, y presumiblemente llama.cpp/GGUF no aplica a este checkpoint FP8 nativo (el autor indica que la variante GGUF existe por separado en SC117).
- Latencia y throughput estimados: no disponibles. El uso de decodificación especulativa DFlash2 (block_size=8) y MTP (NEXTN con 3 pasos, topk 1, 4 draft tokens) está orientado a mejorar el throughput, pero no se publican cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| starsaway/Qwen4-35B-A3B-abliterated-FP8 | 35B totales / 3B activos | 262.144 | Apache-2.0 | safetensors FP8 | Sin alineación, auditoría de autovalores, compatible DFlash2/MTP |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | 262.144 | Apache-2.0 | safetensors BF16 | Modelo base con alineación intacta |
| Qwen/Qwen4-35B-A3B-FP8 | 35B totales / 3B activos | 262.144 | Apache-2.0 | safetensors FP8 | Cuantización oficial FP8, con alineación |
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 35B totales / 3B activos | 262.144 (según base) | Apache-2.0 | GGUF | Variante abliterada para llama.cpp, sin FP8 nativo |

## Limitaciones y advertencias

- Eliminación de guardarraíles: la abliteración suprime el comportamiento de rechazo, por lo que el modelo puede generar contenido sensible, dañino o ilegal según la jurisdicción. El autor lo restringe a investigación, red-teaming y flujos creativos legales.
- Despliegue público: requiere moderación externa obligatoria; no debe exponerse como servicio sin filtros adicionales.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones específicas de fidelidad factual en esta variante.
- Sesgos: no documentados en la información disponible; se heredan los del modelo base, pero la abliteración puede alterar la distribución de respuestas en temas sensibles.
- Idiomas: no se especifican los idiomas soportados; no disponible.
- Licencia: Apache-2.0 permite uso comercial, pero la ausencia de alineación traslada al operador la responsabilidad legal y ética del contenido generado.
- Contexto: aunque se anuncian 262.144 tokens, el rendimiento real en contextos muy largos no está evaluado en la model card.
- Compatibilidad: el checkpoint está pensado para SGLang y vLLM; no se garantiza su funcionamiento en otros motores sin validación previa.

## Enlaces

- Hugging Face: https://huggingface.co/starsaway/Qwen4-35B-A3B-abliterated-FP8
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Modelo base FP8: https://huggingface.co/Qwen/Qwen4-35B-A3B-FP8
- Adaptador de abliteración (GGUF): https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo de decodificación especulativa DFlash2: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2
