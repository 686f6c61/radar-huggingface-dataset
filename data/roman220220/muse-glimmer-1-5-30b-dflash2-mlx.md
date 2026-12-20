# roman220220/Muse-Glimmer-1.5-30B-DFlash2-mlx

## Resumen

Muse Glimmer 1.5 30B DFlash 2 MLX es un modelo borrador (drafter) para decodificación especulativa, publicado por el usuario roman220220 y derivado del drafter DFlash 2 de Meta para Muse Glimmer 1.5 30B. No es un modelo autónomo: es un bloque pequeño de cinco capas que lee los estados ocultos del modelo principal en cinco de sus capas (salidas de las capas 1, 13, 25, 37 y 49) y propone hasta 15 tokens en una sola pasada, que el modelo principal verifica en un único forward. El resultado es una aceleración de la inferencia local sin alterar la distribución de salida, ya que cada token emitido es el elegido por el modelo principal.

El repositorio contiene los pesos convertidos al formato de 4 bits de MLX a partir del modelo base `meta-models/Muse-Glimmer-1.5-30B-INT4-assistant`, con un tamaño de 1,79 GB en safetensors. Está pensado para emparejarse con la versión cuantizada del modelo principal (`roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang`) dentro de la aplicación LLMTray de IPSupport para Apple Silicon, o mediante `mlx_lm.server` con el fork `ipsupport-llc/mlx-lm` (PR #78), necesario para gestionar las ventanas deslizantes de 2048 tokens que usa el modelo principal en 39 de sus 52 capas.

Su relevancia radica en que permite reducir la latencia de decodificación en hardware Apple Silicon y en GPUs sin necesidad de reentrenar el modelo principal, con una licencia Apache 2.0 y una integración directa en el stack local de IPSupport.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con decodificación especulativa (drafter DFlash 2 de 5 capas con ventanas deslizantes de 2048 tokens) |
| Parámetros totales | no disponible (el recuento de parámetros del repo no está verificado; no se infiere del tamaño de pesos) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible para el drafter; el modelo principal usa ventanas deslizantes de 2048 tokens en 39 de sus 52 capas |
| Tipos de cuantización | 4 bits (formato MLX, códigos empaquetados del INT4 original, escalas en bf16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (incluye `USAGE_POLICY.md` de Meta) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El drafter DFlash 2 (z-lab, arXiv 2602.06036) es un modelo auxiliar de cinco capas con ventanas de atención deslizante de 2048 tokens que reutiliza el embedding y la cabeza de salida del modelo principal. En cada paso lee los estados ocultos de las capas 1, 13, 25, 37 y 49 del modelo principal y propone hasta 15 tokens candidatos en una sola pasada; el modelo principal los verifica en un único forward y conserva únicamente aquellos que coinciden con sus propias predicciones. Este esquema garantiza que la salida final sea idéntica a la del modelo principal en decodificación greedy, salvo empates numéricos en bf16.

El modelo base fue entrenado por Meta contra la versión INT4 de Muse Glimmer 1.5 30B (cuantización consciente de cuantización, QAT). Esta conversión de roman220220 mantiene los códigos empaquetados originales y reagrupa las escalas en bf16 para el formato de 4 bits de MLX. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

## Capacidades

- Aceleración de decodificación especulativa para Muse Glimmer 1.5 30B en MLX: propone hasta 15 tokens por pasada que el modelo principal verifica.
- Generación de texto en combinación con el modelo principal (no genera texto de forma autónoma).
- Soporte de tool calling a través del modelo principal: en las mediciones del autor, 91 de 149 tokens de una respuesta de tool calling provinieron del drafter.
- Funcionamiento con prompts largos: en una prueba con un prompt de 3.224 tokens (más allá de la ventana de 2048) el 60 % de los tokens provinieron del drafter.
- Compatibilidad con `mlx_lm.server` mediante el fork `ipsupport-llc/mlx-lm` (PR #78).
- No procesa embeddings de imagen: las peticiones con imágenes se decodifican sin el drafter.

## Casos de uso

- Inferencia local en Apple Silicon: emparejado con `roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang` dentro de LLMTray o `mlx_lm.server`, reduce la latencia de decodificación en Mac sin cambiar la salida del modelo principal.
- Generación de código asistida: en la prueba del autor con una función Python con tests, el 66 % de los tokens provinieron del drafter, lo que acelera tareas de autocompletado y generación de código en entornos locales.
- Respuestas de tool calling en agentes: el drafter participa en la generación de llamadas a herramientas (91 de 149 tokens en la medición del autor), útil en pipelines de agentes que ejecutan múltiples llamadas encadenadas.
- Procesamiento de prompts largos: con un prompt de 3.224 tokens el drafter mantuvo un 60 % de tokens propuestos, adecuado para resúmenes de documentos extensos o análisis de repositorios.
- Servidor OpenAI-compatible local: desplegado con `mlx_lm.server --draft-model`, permite servir Muse Glimmer 1.5 30B con menor latencia a aplicaciones que consumen la API compatible con OpenAI.
- Evaluación de técnicas de decodificación especulativa: útil para investigadores que quieran medir tasas de aceptación del drafter en distintos dominios (código, explicaciones técnicas, prompts largos) sobre hardware Apple Silicon o GPUs.

## Benchmarks y rendimiento

Mediciones del autor en decodificación greedy, 400 tokens, MLX sobre NVIDIA A100 (sin mediciones en Mac):

| Prompt | Tokens propuestos por el drafter aceptados |
|---|---|
| Escribir una función Python con tests | 66 % |
| Explicar colisiones en hash maps | 59 % |
| Prompt de 3.224 tokens (más allá de la ventana) | 60 % |

Además, a través de `mlx_lm.server` con el drafter, 91 de 149 tokens de una respuesta de tool calling provinieron del drafter. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Tamaño del repositorio: 1,8 GB en safetensors (pesos del drafter en 4 bits MLX).
- El drafter se suma al modelo principal Muse Glimmer 1.5 30B INT4, por lo que la VRAM total depende del modelo principal, no solo del drafter.
- Medido por el autor en una NVIDIA A100 con MLX; no hay tiempos publicados en Apple Silicon.
- Opciones de despliegue: `mlx_lm.server` con el fork `ipsupport-llc/mlx-lm` (PR #78) y la aplicación LLMTray para macOS.
- No se dispone de estimaciones de latencia ni throughput absolutos en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre otros drafters DFlash 2 para Muse Glimmer 1.5 30B ni de comparativas publicadas con alternativas de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo autónomo: requiere el modelo principal Muse Glimmer 1.5 30B y el fork `ipsupport-llc/mlx-lm` con el PR #78 para funcionar.
- Las peticiones con imágenes se decodifican sin el drafter, ya que el fork de DFlash no acepta embeddings de imagen.
- En empates numéricos en bf16 (dos candidatos con logits separados por 0,25–0,375), el forward por lotes y el forward de un solo token pueden redondear de forma distinta, lo que puede producir diferencias mínimas respecto a la decodificación greedy sin drafter.
- El autor declara que el repositorio contiene una conversión cuantizada de un modelo de terceros, proporcionada "tal cual", sin garantía, y que IPSupport LLC no entrenó el modelo ni se responsabiliza de sus salidas.
- La licencia Apache 2.0 incluye el `USAGE_POLICY.md` de Meta, que debe cumplirse junto con la licencia del modelo base.
- No hay información sobre sesgos, idiomas soportados ni riesgos de alucinación específicos del drafter; estos dependen del modelo principal.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/roman220220/Muse-Glimmer-1.5-30B-DFlash2-mlx
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-INT4-assistant
- Modelo principal emparejado: https://huggingface.co/roman220220/Muse-Glimmer-1.5-30B-qad-mlx-jang
- Paper DFlash 2 (arXiv 2602.06036): https://arxiv.org/abs/2602.06036
- Fork mlx-lm de IPSupport: https://github.com/ipsupport-llc/mlx-lm
- LLMTray: https://www.ipsupport.us/llmtray/
- Descarga LLMTray para Mac: https://github.com/ipsupport-llc/llmtray/releases/latest/download/LLMTray-Full.dmg
- IPSupport Code: https://ipsupport-llc.github.io/ipsupport-code/
