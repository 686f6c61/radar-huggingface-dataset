# Rel0aded/Turkish-1B

## Resumen

Turkish-1B es un modelo de lenguaje causal (causal-lm) de 1.014 mil millones de parámetros entrenado desde cero por el desarrollador independiente Rel0aded (Yağız) con el objetivo de adaptarse a la morfología y estructura del turco. Se presenta como un modelo fundacional de pequeño tamaño (SLM) que ha completado tanto la fase de preentrenamiento como una fase de ajuste supervisado (SFT) orientada a razonamiento paso a paso mediante etiquetas think, diálogo natural y soporte académico.

La arquitectura sigue el estándar Llama-3 con atención de consultas agrupadas (GQA) en proporción 16:4, 21 bloques transformer, dimensión oculta de 2048 y MLP con SwiGLU de tamaño intermedio 5632. Emplea un tokenizador BPE propio de 16.384 tokens diseñado para encajar con raíces y sufijos del turco, normalización RMSNorm y codificaciones posicionales rotatorias (RoPE) con frecuencia base 500.000.

El modelo es relevante por su enfoque en un idioma con poca representación en modelos abiertos de este tamaño y por publicarse bajo licencia Apache 2.0, lo que permite uso comercial. No obstante, el volumen de entrenamiento es reducido (unos 450 millones de tokens en preentrenamiento), por lo que debe considerarse un modelo experimental más que una alternativa de producción frente a modelos multilingües consolidados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama-3 con GQA (16 query heads, 4 KV heads), SwiGLU, RMSNorm y RoPE (theta=500000) |
| Parametros totales | 1.014.061.056 (~1.014B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible (la model card no especifica la ventana de contexto) |
| Tipos de cuantizacion | No disponible de forma oficial; los pesos se distribuyen en FP16 (`turkish_1b_final.pt`, 2.03 GB) y en FP32 para el checkpoint base (`checkpoint.pt`, 6.11 GB) |
| Idiomas soportados | Turco (tr) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch `.pt` (no se publican safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de 21 capas con dimensión oculta 2048, MLP SwiGLU de tamaño intermedio 5632, normalización RMSNorm con epsilon 1e-5 aplicada en pre-LayerNorm y embeddings rotatorios RoPE con base 500.000. La atención usa GQA con 16 cabezas de consulta y 4 cabezas de clave/valor, lo que reduce el coste de memoria en inferencia. El tokenizador es un BPE propio de 16.384 entradas, ajustado a la morfología aglutinante del turco.

El preentrenamiento se realizó durante 13.730 pasos sobre aproximadamente 450 millones de tokens procedentes de ocho fuentes de datos literarios, académicos y web, con una pérdida que descendió de 4,43 a aproximadamente 2,85. Posteriormente se aplicó un SFT de 800 pasos sobre datos de chain-of-thought en turco, MetaMathQA, CodeFeedback, diálogo en inglés de nivel preuniversitario y datos de alineación de identidad del desarrollador. El entrenamiento se ejecutó en dos GPU Tesla T4 en la nube con AdamW en 8 bits y Flash Attention. No se menciona uso de RLHF ni DPO.

## Capacidades

- Generación de texto en turco e inglés con soporte de diálogo multiturno.
- Razonamiento paso a paso mediante etiquetas think (estilo DeepSeek-R1) entrenado vía SFT.
- Resolución de problemas matemáticos y de nivel académico (STEM), apoyado en datos tipo MetaMathQA.
- Generación y asistencia de código, con datos de CodeFeedback en el ajuste.
- Resumen de apuntes, diapositivas y material de clase.
- Automatización de documentos ofimáticos (Word, Excel, PDF) a través del SDK `agent.py` incluido en el repositorio.
- Búsqueda web opcional integrada en el SDK (`web_search=True`).
- Generación en streaming token a token mediante el método `stream`.
- No se documenta soporte nativo de tool calling/function calling ni de visión o audio.

## Casos de uso

- Asistencia académica en turco: el modelo puede explicar conceptos de matemáticas, física o programación a nivel de bachillerato y universidad, generando primero un razonamiento interno y luego una respuesta, gracias al SFT sobre datos CoT y MetaMathQA.
- Tutor de idioma turco: al estar entrenado desde cero con tokenizador adaptado a la morfología turca, resulta adecuado para ejercicios de conjugación, análisis de sufijos y corrección de textos breves.
- Generación de resúmenes de apuntes y diapositivas: su SFT incluye tareas de resumen de material docente, por lo que puede condensar documentos de estudio en turco.
- Automatización ofimática básica: mediante el SDK `agent.py` puede leer PDF y Excel y generar informes en Word, útil para pequeñas tareas de back office en entornos turcoparlantes.
- Prototipado e investigación: al ser un modelo de 1B con licencia Apache 2.0 y pesos PyTorch, sirve como base para experimentos de fine-tuning sobre turco en hardware modesto (una sola GPU consumer).
- Chatbot de dominio restringido en turco: con contexto limitado y 1B de parámetros puede desplegarse en local para asistentes de FAQ o atención básica, siempre con validación humana.
- Educación en razonamiento: útil para estudiar cómo se comporta un modelo pequeño entrenado con CoT y detectar sus límites frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente reporta la evolución de la pérdida de preentrenamiento (4,43 a ~2,85) y el número de pasos de entrenamiento, sin métricas estandarizadas como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- VRAM estimada en FP16: aproximadamente 2,2 GB según la model card para `turkish_1b_final.pt` (2,03 GB de pesos).
- El checkpoint base `checkpoint.pt` (6,11 GB) requiere en torno a 6-8 GB de VRAM en FP32.
- Cabe en GPU consumer: RTX 3060 12 GB, RTX 4060 Ti, RTX 4070, RTX 4090, así como en GPUs de portátil con 8 GB o más.
- GPU de datacenter compatibles: T4, A10, L4, A100 y H100, aunque el modelo está sobredimensionado para estas últimas.
- Entrenamiento original realizado en 2x Tesla T4 con AdamW 8 bits y Flash Attention.
- Despliegue: el repositorio solo proporciona el SDK propio `agent.py` basado en PyTorch. No se ofrecen pesos en GGUF ni safetensors, por lo que no hay soporte directo documentado para llama.cpp, Ollama, vLLM ni TGI sin conversión previa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Turkish-1B (Rel0aded) | 1.014B | No disponible | tr, en | Apache 2.0 | .pt (PyTorch) | Entrenado desde cero, ~450M tokens de preentrenamiento, CoT vía SFT |
| Llama 3.2 1B | 1.24B | 128K | Multilingüe (8 oficiales, incluye turco limitado) | Llama 3.2 Community License | safetensors, GGUF | Preentrenamiento masivo, ecosistema amplio de despliegue |
| Qwen2.5 1.5B | 1.54B | 32K | Multilingüe (29 idiomas, incluye turco) | Apache 2.0 | safetensors, GGUF | Buen rendimiento en código y matemáticas, soporte de tool calling |
| Gemma 2 2B | 2.6B | 8K | Multilingüe | Gemma Terms of Use | safetensors, GGUF | Mayor tamaño, requiere más VRAM |

La comparación debe tomarse con cautela: los tres modelos alternativos han sido preentrenados con volúmenes de datos muy superiores (billones de tokens) y disponen de pesos en formatos estándar para despliegue, mientras que Turkish-1B se distribuye únicamente en `.pt` y con un presupuesto de entrenamiento muy inferior.

## Limitaciones y advertencias

- Presupuesto de entrenamiento muy reducido (~450 millones de tokens) frente a los billones habituales en modelos de su tamaño; es previsible un conocimiento del mundo limitado y mayor tasa de alucinación.
- No se han publicado evaluaciones estandarizadas que permitan verificar su calidad real.
- La ventana de contexto no está documentada, lo que dificulta planificar su uso en tareas de contexto largo.
- El soporte de inglés es secundario y probablemente inferior al de turco.
- El SFT incluye "alineación de identidad" del desarrollador, lo que puede introducir sesgos de personalidad o respuestas no neutrales.
- Los pesos solo se distribuyen en formato PyTorch `.pt`, lo que obliga a conversión manual para usarlos con llama.cpp, Ollama, vLLM o TGI.
- El repositorio ocupa 964,4 GB según Hugging Face, un tamaño desproporcionado para un modelo de 1B; conviene revisar qué contiene antes de descargarlo.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantías ni soporte; en producción debe validarse exhaustivamente.
- Riesgo de sesgos derivados de las ocho fuentes de datos de preentrenamiento, no documentadas en detalle.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rel0aded/Turkish-1B
- SDK `agent.py` en el repositorio: https://huggingface.co/Rel0aded/Turkish-1B/blob/main/agent.py
- Perfil del desarrollador en GitHub: https://github.com/Rel0aded
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
