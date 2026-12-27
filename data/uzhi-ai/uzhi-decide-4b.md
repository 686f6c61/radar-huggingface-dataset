# Uzhi-AI/Uzhi-Decide-4B

## Resumen

Uzhi-Decide-4B es un modelo de decisiones calibradas de tipo "System-1" desarrollado por Uzhi AI, ajustado a partir de Qwen/Qwen3.5-4B mediante post-entrenamiento en BF16 sin pérdida (8,8 GB, pesos fusionados en safetensors). Su propósito es sustituir a los LLM generativos en tareas de decisión estructurada: elección entre opciones (choice), clasificación binaria (noul) y puntuación ordinal (score), devolviendo distribuciones de probabilidad calibradas en lugar de texto libre.

El modelo está pensado para despliegue en el borde (edge) y entornos de producción con requisitos estrictos de latencia, como enrutamiento de peticiones, guardarraíles y clasificación con umbrales de confianza. Con 4.659.865.088 parámetros totales y una ventana de contexto no especificada en la información disponible, compite en la categoría de modelos de decisión de 4B, donde el autor reporta resultados en el benchmark JevBench Public-231 superiores a Qoder Decision Lite 1 (82,1 de Composite) incluso con vLLM estándar sin early-exit.

Su relevancia actual radica en dos factores: por un lado, la licencia Apache-2.0 permite uso comercial sin restricciones; por otro, el modelo implementa primitivas de decisión tipadas con calibración explícita (Temperature Scaling híbrido incluido en `calibration.json`) y registro latente en prefill, lo que lo hace adecuado para pipelines donde la fiabilidad probabilística importa más que la generación de texto.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3.5-4B (post-entrenamiento sobre el modelo base), con registros latentes nativos en prefill y salida temprana adaptativa en capas [12, 16, 20, 24, 28, 32] |
| Parámetros totales | 4.659.865.088 |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BF16 (8,8 GB), FP8 (< 5 GB) |
| Idiomas soportados | inglés (en), chino (zh) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-4B y se somete a un post-entrenamiento en BF16 sin pérdida, con pesos fusionados en safetensors de 8,8 GB. Según la información del autor, el checkpoint cumple `visual_keys = 0`, `tie_word_embeddings = true` y `all_finite = true`, lo que indica que se eliminaron las claves correspondientes a visión del modelo base y que los embeddings de entrada y salida están atados. Destaca la inclusión de K = 8 registros latentes nativos en prefill (tokens únicos sin uso previo, IDs 248060..248065 y 248072..248073) dentro de las etiquetas think, lo que permite al modelo mantener estado interno durante el procesamiento.

El entrenamiento y la calibración se protegen con un firewall de cero fugas: descontaminación automática de 8-gramas frente a JevBench (público y sellado), DI-0.3, Route A/B, JudgeBench, RewardBench 2 y Google FACTS, con `final_leaks_in_kept = 0`. El autor declara además `public_split_trained = false` y `public_split_calibrated = false`. No se detalla la composición exacta del dataset de entrenamiento, el número de tokens consumidos ni si hubo RLHF o DPO; esa información es no disponible. La innovación técnica más destacable es el motor opcional Uzhi-Decide Engine, que aplica salida temprana desacoplada a temperatura T=1.0 en las capas antes citadas y una calibración híbrida estrictamente preservadora del orden (incluida en `calibration.json`).

## Capacidades

- Decisiones tipadas con tres primitivas: choice con entre 2 y 255 opciones en una sola pasada mediante anclas de un solo token en mayúsculas (A..Z, AA..JU); noul binario con salida {"no": 1-p, "yes": p}; y score ordinal con distribución 0..K-1 y `ordinal_ev`.
- Probabilidades calibradas: la calibración híbrida OOD y Context Temperature Scaling produce valores ECE reportados de 0,0232 en el perfil EE Strict TV<=0.05.
- Salida temprana adaptativa por capas (12, 16, 20, 24, 28, 32) cuando se sirve con Uzhi-Decide Engine.
- Registros latentes en prefill (K = 8) mediante tokens únicos no usados dentro de las etiquetas think.
- Clasificación de texto (pipeline_tag: text-classification) y enrutamiento.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo está orientado a decisiones de un solo paso (System-1), aunque el perfil de "micro-burst" selectivo `tele_48` permite deliberación acotada de hasta 48 tokens en elementos de alta incertidumbre.
- Capacidades multilingües limitadas a inglés y chino.
- Modo thinking: el modelo reutiliza las etiquetas think del base para alojar los registros latentes.

## Casos de uso

- Enrutamiento de peticiones entre modelos: dado un prompt y un conjunto de candidatos (hasta 255 opciones en una sola pasada), el modelo devuelve la distribución de elección para dirigir la consulta al modelo o servicio adecuado.
- Guardarraíles de contenido: la primitiva noul binaria con probabilidad calibrada permite decidir si una entrada cumple una política ("yes": p), con umbral configurable según el riesgo tolerado.
- Clasificación de tickets y correos: la primitiva score ordinal asigna niveles (0..K-1) con `ordinal_ev`, útil para priorizar incidencias por severidad sin generar texto.
- Sistemas de decisión en el borde: el perfil BF16 (8,8 GB) o FP8 (< 5 GB) y el motor de salida temprana con 18,60 decisiones por segundo en BF16 sobre vLLM permiten desplegar en GPUs de gama alta de consumo o en aceleradores de borde.
- Evaluación de respuestas de modelos: con choice sobre opciones etiquetadas y calibración ECE baja (0,0232 en el perfil EE), el modelo actúa como juez rápido en pipelines de evaluación.
- Moderación y auditoría con umbral de confianza: al exponer probabilidades calibradas, las decisiones pueden derivarse a un sistema System-2 (como el companion Uzhi-Verify-9B) cuando la confianza es baja.
- Enrutamiento en vLLM: el autor indica compatibilidad con vLLM v0.17.1 sin modificaciones, por lo que puede desplegarse como endpoint de clasificación dentro de una infraestructura existente.

## Benchmarks y rendimiento

El autor reporta resultados en el benchmark JevBench Public-231 (sin fuga de datos según su declaración) para varios perfiles de servicio:

| Perfil de servicio | Precisión (Public-231) | Intelligence | Calibration | Capability | Composite (v1.4/v1.8) | Rendimiento |
|---|---|---|---|---|---|---|
| vLLM estándar, 1 pasada, FP8 | 81,82 % (189/231) | 75,38 | no disponible | no disponible | 82,28 (All+TVD) / 83,42 (ECE) | Sin runtime personalizado |
| vLLM estándar, 1 pasada, BF16 | 80,95 % (187/231) | no disponible | no disponible | 81,32 | 82,85 (ECE) | 18,60 dec/s; 12,42 s para 231 elementos |
| Full-32L + calibración híbrida, FP8 | 80,95 % | no disponible | ECE_hard = 0,0440 | no disponible | 82,99 (Hard+TVD) / 85,33 (ECE) | Sin early-exit |
| EE Strict TV<=0.05 + híbrida, BF16 | 80,52 % (186/231) | no disponible | 95,36 (ECE = 0,0232) | 84,52 | 82,45 (All+TVD) / 84,84 (ECE) | L = 27,71 |
| EE Strict TV<=0.05 + híbrida, FP8 | 80,52 % (186/231) | no disponible | 95,36 (ECE = 0,0232) | 84,52 | 83,61 (All+TVD) / 86,06 (ECE) / 82,73 (Hard+TVD) | Media geométrica v13 = 86,58 |
| Micro-burst selectivo tele_48 (14,7 %) | 82,68 % (191/231) | 76,51 | no disponible | no disponible | no disponible | Deliberación <= 48 tokens en alta incertidumbre |

Referencia externa citada: Qoder Decision Lite 1, con Composite 82,1 y Capability 81,0.

## Requisitos de hardware

- VRAM estimada: 8,8 GB en BF16 y menos de 5 GB en FP8.
- GPU recomendadas: no se especifican en la información; por tamaño, el modelo encaja en GPUs de consumo de gama alta (por ejemplo, RTX 4090 de 24 GB) en BF16 y FP8.
- Cabe en GPU de consumo: sí, con holgura en BF16 en tarjetas de 12 GB o más y en FP8 en tarjetas de 8 GB o más; los datos concretos de compatibilidad con modelos específicos son no disponibles.
- Opciones de despliegue: vLLM v0.17.1 estándar (validado por el autor), Uzhi-Decide Engine para early-exit adaptativo y calibración híbrida; otras opciones como llama.cpp, Ollama o TGI no están confirmadas en la información disponible.
- Latencia y throughput: 18,60 decisiones por segundo en BF16 sobre vLLM estándar (12,42 s para 231 elementos); el resto de perfiles no reporta métricas de latencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Composite (JevBench) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Uzhi-Decide-4B | 4.659.865.088 (BF16 8,8 GB) | no disponible | 82,28–86,06 según perfil (ECE) | Apache-2.0 | Hugging Face, vLLM v0.17.1 |
| Qoder Decision Lite 1 (referencia externa) | no disponible | no disponible | 82,1 Composite / 81,0 Capability | no disponible | externo |
| Qwen/Qwen3.5-4B (modelo base) | no disponible | no disponible | no disponible | no disponible | Hugging Face |
| Uzhi-Decide-9B (versión insignia, multimodal) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo está orientado a decisiones tipadas (choice, noul, score) y no a generación de texto abierta; usar fuera de ese contrato puede degradar el comportamiento.
- Idiomas soportados únicamente inglés y chino; no hay evidencia de rendimiento en castellano.
- La longitud de contexto no se declara en la información disponible, por lo que no puede garantizarse el comportamiento con prefill prolongado.
- Riesgo de alucinación no evaluado en la información disponible; al ser un modelo de clasificación, el riesgo se desplaza a decisiones incorrectas con alta confianza, mitigado por la calibración pero no eliminado.
- Sesgos conocidos no documentados en la información disponible.
- El benchmark JevBench Public-231 y los perfiles de servicio son reportados por el propio autor; no se han citado evaluaciones independientes.
- El perfil "micro-burst selectivo" registra una precisión más alta (82,68 %) con deliberación de hasta 48 tokens, pero no reporta Composite ni calibración.
- El uso de las etiquetas think para albergar registros latentes exige que el runtime respete el contrato de tokens (IDs 248060..248065 y 248072..248073); un tokenizer o plantilla incorrectos pueden invalidar el comportamiento.
- Licencia Apache-2.0: permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen/Qwen3.5-4B, no detalladas aquí.

## Enlaces

- Hugging Face: https://huggingface.co/Uzhi-AI/Uzhi-Decide-4B
- Modelo base Qwen/Qwen3.5-4B: https://huggingface.co/Qwen/Qwen3.5-4B
- Versión insignia Uzhi-Decide-9B: https://huggingface.co/Uzhi-AI/Uzhi-Decide-9B
- Dataset de resultados DI-0.3: https://huggingface.co/datasets/Uzhi-AI/Uzhi-Decide-DI03-Runs
- Auditor System-2 complementario Uzhi-Verify-9B: https://huggingface.co/Uzhi-AI/Uzhi-Verify-9B
- Paper, blog, repositorio de código y demos: no disponible en la información proporcionada.
