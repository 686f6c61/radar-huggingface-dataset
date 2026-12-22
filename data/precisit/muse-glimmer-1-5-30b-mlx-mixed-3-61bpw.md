# precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw

## Resumen

Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw es una cuantización de precisión mixta del modelo multimodal denso meta-models/Muse-Glimmer-1.5-30B (29,78B parámetros en BF16), preparada por precisit para Apple Silicon mediante la librería MLX. El checkpoint ocupa 12,50 GiB en disco (3,61 bits por peso efectivos) y está diseñado para cargar en Macs de 16 GB de memoria unificada, con un pico medido de 14,58 GiB a 1K de contexto. Mantiene íntegro el codificador visual ViT-G/14 de 50 capas y una ventana de contexto de hasta 1M de tokens.

La cuantización emplea SegKGB v2.5, que combina escalado de canales AWQ absorbido con asignación de sensibilidad minimax de cuatro ejes (Winsorized-VJP). Según la model card, esta versión reduce la KL frente al profesor BF16 en un 39,3% respecto a la v2.0 y permite ejecutar el modelo con mlx-vlm estándar (PR #3022) sin parches privados. Es relevante porque demuestra que un modelo visión-lenguaje de 30B con razonamiento, tool calling y contexto de 1M puede caber en un portátil Apple de gama compacta con pérdida acotada de capacidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (modelo de lenguaje + codificador visual ViT-G/14 de 50 capas); detalles internos no disponibles |
| Parametros totales | 29,78B (modelo base en BF16); parámetros del checkpoint cuantizado no verificados |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M tokens (etiqueta 1m-context); recuperación needle validada a 64K con KV Q8 |
| Tipos de cuantizacion | MLX de precisión mixta a 3,61 bpw efectivos (SegKGB v2.5: AWQ absorbido + asignación minimax de 4 ejes); KV cache en BF16 o Q8 |
| Idiomas soportados | Inglés y multilingüe (sueco aparece en las evaluaciones de perplejidad) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors (librería mlx / mlx-vlm) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 29,78B parámetros con capacidades de visión y lenguaje, equipado con un codificador visual ViT-G/14 de 50 capas y una ventana de contexto declarada de 1M tokens. La model card no detalla la composición del dataset de entrenamiento, el número de tokens vistos ni si hubo fases de RLHF o DPO; esos datos figuran como no disponibles. El checkpoint aquí descrito no es un entrenamiento nuevo, sino una cuantización del modelo base de meta-models.

La innovación técnica principal está en el método de cuantización SegKGB v2.5, que asigna bits de forma no uniforme según la sensibilidad de cada capa y canal, con escalado AWQ absorbido (act_ABC α=0,25) y asignación minimax Winsorized-VJP en cuatro ejes. Según el autor, la v2.5 reduce la KL held-out a 16k de 0,17660 a 0,10712 (-39,3%) y eleva el Top-1 del 85,07% al 88,07% sin coste adicional de disco, RAM ni tiempo de ejecución. El modelo admite además decodificación especulativa DFlash-2 mediante un modelo asistente companion de 1,59 GiB (precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit), con aceleraciones declaradas de 1,59× a 2,55×.

## Capacidades

- Generación de texto y razonamiento conversacional multi-turno.
- Comprensión de imágenes y entrada image-text-to-text (pipeline declarado).
- Generación de código y resolución de problemas matemáticos (evaluado en HumanEval y GSM8K).
- Tool calling / function calling.
- Flujos de agente y razonamiento multi-paso.
- Contexto largo: ventana declarada de 1M tokens, con recuperación needle verificada a 64K.
- Multilingüe, con inglés como idioma principal.
- Decodificación especulativa DFlash-2 opcional con modelo asistente.
- Compatibilidad directa con mlx-vlm estándar en Apple Silicon.

## Casos de uso

- Asistente local en Mac de 16 GB: el checkpoint carga en 12,51 GiB y pica a 14,58 GiB a 1K de contexto, por lo que permite ejecutar un modelo de 30B con visión y tool calling completamente en local sin GPU dedicada.
- Análisis de documentos e imágenes en escritorio: al conservar el ViT-G/14 completo (4/4 sondas superadas según el autor), es adecuado para tareas de extracción y descripción de imágenes integradas en aplicaciones macOS.
- Programación asistida offline: con un 93,8% en HumanEval-48 y soporte de tool calling, puede integrarse en editores o pipelines locales de revisión de código sin enviar datos a la nube.
- Razonamiento matemático en entornos educativos o de análisis: el 98,0% en GSM8K-100 lo hace viable para tutores o calculadoras razonadas ejecutadas en portátil.
- Procesamiento de contexto largo en local: con KV Q8 y 64K de contexto cabe en Macs de 32 GB (pico de 24,62 GiB) y supera la prueba needle, útil para resúmenes y preguntas sobre documentos extensos.
- Agentes autónomos con latencia mejorada: combinado con el asistente DFlash-2 alcanza 61,02 tok/s en M5 Max y 20,80 tok/s en M6 base, suficiente para bucles de agente interactivos.
- Prototipado de investigación multimodal sin infraestructura: permite evaluar un VLM de 30B en un MacBook antes de escalar a servidores.

## Benchmarks y rendimiento

Datos publicados por el autor en la model card:

| Prueba | Resultado |
|---|---|
| GSM8K-100 | 98,0% (98/100) |
| HumanEval-64 | 93,8% (45/48 en evaluación live; 59/64 = 92,2% en la puerta de capacidad) |
| KL held-out 16k vs BF16 (v2.5) | 0,10712 (Top-1 88,07%) |
| KL held-out 32k vs BF16 | 0,17730 (Top-1 84,35%, Code Top-1 89,38%) |
| Perplejidad inglés (BF16 → 3.61bpw) | 9,562 → 11,221 |
| Perplejidad sueco | 5,865 → 6,700 |
| Perplejidad código | 3,253 → 3,678 |
| Perplejidad recent-2026 | 4,978 → 5,865 |
| Needle 64K con KV Q8 | PASS |

| Hardware | Contexto / KV | Prompt (tok/s) | Decode (tok/s) | RAM pico (GiB) |
|---|---|---:|---:|---:|
| Apple M5 Max (128 GB) | 1K, BF16 KV | 1.063,4 | 38,27 | 14,58 |
| Apple M5 Max | 1K + DFlash-2 | — | 61,02 | 16,40 |
| Apple M5 Max | 16K, BF16 KV | 1.052,2 | 36,66 | 15,28 |
| Apple M5 Max | 16K, Q8 KV | 985,2 | 36,20 | 17,13 |
| Apple M5 Max | 64K, Q8 KV | 716,2 | 31,96 | 24,62 |
| Apple M6 (32 GB) | 1K, BF16 KV | 277,7 | 11,90 | 14,38 |
| Apple M6 (32 GB) | 1K + DFlash-2 | — | 20,80 | 16,21 |

Referencia BF16 en M5 Max a 1K: 10,29 tok/s (26,24 con DFlash-2).

## Requisitos de hardware

- Memoria: 12,50 GiB en disco; carga en 12,51 GiB y pico de 14,58 GiB a 1K de contexto con KV BF16, por lo que encaja en Macs de 16 GB.
- Contexto 16K: pico de 15,28 GiB con KV BF16 (cerca del límite de 16 GB); con KV Q8 sube a 17,13 GiB y requiere 24 GB.
- Contexto 64K: pico de 24,62 GiB con KV Q8; cabe en Macs de 32 GB.
- Con DFlash-2: pico de 16,40 GiB, apto para Macs de 24 GB con contexto largo.
- GPU recomendadas: Apple Silicon exclusivamente (M5 Max y M6 medidos); no hay soporte CUDA ni despliegue en A100/H100/RTX documentado.
- Despliegue: mlx-vlm estándar (PR #3022) con mlx 0.33.0; no se mencionan vLLM, llama.cpp ni Ollama.
- Rendimiento: 38,27 tok/s en M5 Max y 11,90 tok/s en M6 base a 1K; 61,02 y 20,80 tok/s respectivamente con decodificación especulativa DFlash-2.

## Comparativa con modelos similares

Variantes de la misma familia SegKGB sobre el mismo modelo base:

| Modelo | Mac objetivo | Disco (GiB) | bpw | KL 32k | Top-1 | GSM8K-100 | HumanEval |
|---|---|---:|---:|---:|---:|---:|---:|
| BF16 (referencia) | 96-128 GB | 55,46 | 16,00 | 0,00000 | 100% | 98,0% | 95,3% |
| 6.35bpw | 32 GB+ | 22,00 | 6,35 | 0,00465 | 97,48% | 97,0% | 96,9% |
| 4.67bpw | 24 GB | 16,20 | 4,67 | 0,04095 | 92,19% | 99,0% | 98,4% |
| 3.61bpw (este) | 16 GB | 12,50 | 3,61 | 0,10712 (16k) | 88,07% | 98,0% | 93,8% |
| 3.17bpw (glimmer-air) | 16 GB Air/Mini | 11,00 | 3,17 | 0,22180 (16k) | 82,82% | 98,0% | 95,8% |

No se dispone de comparativas con modelos de otros fabricantes en la información proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: inherente a un modelo cuantizado a 3,61 bpw; la perplejidad en inglés sube de 9,562 a 11,221 y la KL held-out es de 0,17730 a 32k, con pérdida de capacidad respecto al BF16.
- Idiomas: el modelo declara multilingüe, pero las evaluaciones publicadas se centran en inglés, sueco y código; el rendimiento en otros idiomas no está medido.
- Contexto: la ventana declarada es de 1M, pero la recuperación needle solo se ha verificado a 64K; a 16K con KV BF16 el pico de RAM (15,28 GiB) queda muy cerca del límite de 16 GB.
- Licencia: Apache 2.0 con LICENSE y USAGE_POLICY.md del upstream incluidos; conviene revisar la política de uso del modelo base antes de producción.
- Plataforma: exclusivo de Apple Silicon vía MLX; no hay pesos GGUF ni soporte CUDA, lo que limita su despliegue en servidores convencionales.
- Dependencia de versión: requiere mlx-vlm con el soporte del PR #3022 y mlx 0.33.0; versiones anteriores pueden no cargar el checkpoint.
- Madurez: el repositorio tiene 219 descargas y 2 likes; la evidencia de benchmarks procede del propio autor, no de evaluaciones independientes.
- El recuento de parámetros del checkpoint no está verificado; no debe inferirse tamaño de pesos ni VRAM a partir de la etiqueta 30B.

## Enlaces

- Checkpoint: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Tag v2.0: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw/tree/v2.0
- Variante 3.17bpw (glimmer-air): https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.17bpw
- Variante 6.35bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-6.35bpw
- Variante 4.67bpw: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-4.67bpw
- Modelo asistente DFlash-2: https://huggingface.co/precisit/Muse-Glimmer-1.5-30B-assistant-MLX-4bit
- Visualización de asignación de bits: https://tensorlens.dev/precisit/Muse-Glimmer-1.5-30B-MLX-Mixed-3.61bpw
- Papers referenciados en las etiquetas: arXiv:2504.13181 y arXiv:2609.19969
