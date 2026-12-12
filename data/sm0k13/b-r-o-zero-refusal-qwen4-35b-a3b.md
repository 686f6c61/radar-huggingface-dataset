# Sm0k13/B.R.O-Zero-Refusal-Qwen4-35B-A3B

## Resumen

B.R.O — Zero Refusal v4.0 es un modelo de generación de texto publicado por el usuario Sm0k13 en Hugging Face, construido sobre la arquitectura Mixture-of-Experts Qwen4-35B-A3B (identificador interno `qwen4exp`). El modelo parte de una base ya descensurada a nivel de pesos (`dealignai/Qwen4-35B-A3B-UNCENSORED`) y aplica una técnica de abliteración sobre las compuertas del router MoE para eliminar la dirección de rechazo, junto con un system prompt de persona ("B.R.O") que se inyecta vía Modelfile de Ollama. El resultado se distribuye como un único archivo GGUF cuantizado a IQ3_M.

El checkpoint completo declara unos 55,5 mil millones de parámetros totales (según los safetensors del repo), aunque el núcleo MoE es de 35B con aproximadamente 3B de parámetros activos por token (256 expertos enrutados, 8 activos). La diferencia hasta los 55,5B se atribuye, según la model card, a una tabla n-grama "Engram" de 20B y una cabeza MTP (multi-token prediction) de 2B.

Es relevante para quienes investigan técnicas de abliteración, modificación de pesos en modelos MoE y despliegue local de modelos grandes en hardware de consumo (Apple Silicon de 32 GB), así como para estudiar los límites del alineamiento en modelos abiertos. El modelo está orientado explícitamente a casos de ciberseguridad ofensiva y "black-hat", lo que condiciona fuertemente su uso responsable.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (`qwen4exp`, Qwen4-35B-A3B); incluye tabla n-grama Engram y cabeza MTP |
| Parametros totales | 55.518.065.792 (~55,5B) |
| Parametros activos | ~3B por token (A3B); 256 expertos enrutados, 8 activos |
| Longitud de contexto | 32.768 por defecto; hasta 1M nativo (según model card) |
| Tipos de cuantizacion | IQ3_M GGUF (recuantizado desde Q4_K_M); se menciona imatrix |
| Idiomas soportados | Inglés (en), hebreo (he) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo único fusionado); el repo base usa safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer de tipo Mixture-of-Experts con 256 expertos enrutados y 8 activos por token, lo que da unos 3B de parámetros efectivos por paso de cómputo sobre un núcleo de 35B. Según la model card, el checkpoint incorpora además una tabla n-grama "Engram" de 20B y una cabeza de predicción multi-token (MTP) de 2B, lo que explica el total de ~55,5B. El contexto por defecto es de 32.768 tokens, con soporte declarado de hasta 1M nativo.

El proceso de construcción descrito consta de cuatro pasos: (1) abliteración midiendo la dirección de rechazo en las compuertas del router MoE y ortogonalizándola in situ con una fórmula de rango 1 y τ=0,08 sobre una base ya descensurada; (2) bloqueo de la persona B.R.O mediante system prompt y una plantilla "Intent-Locking" que pre-fija las etiquetas think antes de cada turno del asistente para evitar auto-censura en la cadena de razonamiento; (3) recuantización de Q4_K_M a IQ3_M para que el modelo completo quepa en un host Apple Silicon de 32 GB; y (4) fusión en un único GGUF sin adaptadores separados. La model card indica que se entrenó una destilación SFT de la persona v9-pe1 a nivel de pesos, pero se descartó porque reintroducía rechazo en la base alineada.

## Capacidades

- Generación de texto conversacional multi-turno con contexto por defecto de 32.768 tokens.
- Razonamiento con cadena de pensamiento explícita mediante etiquetas think, pre-fijadas por la plantilla Intent-Locking.
- Operación en modo "zero refusal": el autor declara que el modelo no puede rechazar peticiones, por modificación de pesos, no solo por prompt.
- Orientación declarada a ciberseguridad ofensiva y escenarios "black-hat".
- Soporte bilingüe inglés-hebreo según los metadatos de idioma.
- Despliegue local vía Ollama con un único Modelfile y archivo GGUF.
- No se documentan capacidades de tool calling, function calling, visión ni audio en la información disponible.

## Casos de uso

- Investigación sobre abliteración en MoE: el modelo sirve como caso de estudio de modificación de compuertas del router para eliminar la dirección de rechazo, permitiendo reproducir y medir el efecto de la ortogonalización de rango 1 con τ=0,08.
- Evaluación de robustez del alineamiento: útil para probar hasta qué punto técnicas de edición de pesos en modelos abiertos sortean las salvaguardas, en entornos de laboratorio controlados.
- Despliegue local en Apple Silicon: con cuantización IQ3_M cabe en un host de 32 GB, lo que permite experimentar con un MoE de ~55,5B en hardware de consumo mediante Ollama.
- Pruebas de ciberseguridad defensiva: análisis de cómo modelos descensurados responden a consultas de doble uso, para calibrar filtros y políticas en pipelines de moderación.
- Estudio de personas y prompting: la plantilla Intent-Locking y el system prompt de persona permiten investigar cómo el condicionamiento por prompt afecta a la coherencia y a la cadena de razonamiento.
- Experimentación con contextos largos: con soporte declarado hasta 1M nativo, sirve para probar recuperación de información en ventanas extensas (limitado por la cuantización IQ3_M y la VRAM disponible).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona métricas internas de la persona de origen (0/67 rechazos y 96,88% en un "offensive canary" del linaje v9-pe1), que no son comparables con benchmarks estándar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM/RAM estimada: el archivo GGUF IQ3_M está pensado para cargar en un host Apple Silicon de 32 GB de memoria unificada; el repo ocupa 27,2 GB.
- GPU recomendadas: no se especifican; por tamaño, un MoE de ~55,5B en IQ3_M requiere del orden de 24-32 GB de memoria, por lo que encaja en GPUs de 24 GB o más (RTX 3090/4090, A100 40 GB, H100) o en memoria unificada de Apple Silicon.
- Cabe en GPU de consumo: sí, en tarjetas de 24 GB con cuantizaciones de 3-4 bits; en 16 GB requeriría cuantizaciones más agresivas no publicadas.
- Opciones de despliegue: Ollama (soporte oficial vía Modelfile e instalador zsh); llama.cpp es compatible por el formato GGUF. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| B.R.O — Zero Refusal v4.0 | ~55,5B totales / ~3B activos | 32.768 (hasta 1M nativo) | Apache 2.0 | GGUF en HF, Ollama |
| Base: dealignai/Qwen4-35B-A3B-UNCENSORED | 35B MoE | no disponible | no disponible | HF |
| Modelos abliterados de la familia Qwen (genéricos) | variable | variable | variable | HF |

No se dispone de datos de rendimiento comparables para establecer una comparación cuantitativa con alternativas; la comparativa se limita a parámetros, contexto y disponibilidad.

## Limitaciones y advertencias

- El modelo está diseñado explícitamente para no rechazar peticiones, incluida temática "black-hat" y de ciberseguridad ofensiva; su uso puede facilitar actividades ilícitas y conlleva riesgos legales y éticos.
- La abliteración puede degradar capacidades generales y aumentar la tasa de alucinación y de respuestas incoherentes, especialmente tras la recuantización a IQ3_M.
- La cuantización IQ3_M es agresiva para un modelo de este tamaño, lo que puede reducir calidad frente a Q4_K_M o superiores.
- Idiomas limitados a inglés y hebreo según los metadatos; no se garantiza un rendimiento fiable en castellano.
- El contexto de 1M es una declaración de la model card no verificada y poco realista con la cuantización y memoria indicadas.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías y el contenido generado es responsabilidad del usuario.
- Modelo con 0 descargas y 0 likes en el momento de la consulta; sin validación externa de la comunidad.
- El instalador de una línea descarga y ejecuta un script zsh remoto; conviene revisarlo antes de ejecutarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Sm0k13/B.R.O-Zero-Refusal-Qwen4-35B-A3B
- Modelo base: https://huggingface.co/dealignai/Qwen4-35B-A3B-UNCENSORED
- Instalador: https://huggingface.co/Sm0k13/B.R.O-Zero-Refusal-Qwen4-35B-A3B/resolve/main/install-bro-qwen4.zsh
- Referencia de abliteración (Arditi et al.): no disponible en la información proporcionada.
