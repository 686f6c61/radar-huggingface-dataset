# sergiogmn/Muse-Glimmer-1.5-30B-Cyber

## Resumen

Muse-Glimmer-1.5-30B-Cyber es un ajuste fino (finetune) del modelo multimodal denso meta-models/Muse-Glimmer-1.5-30B, publicado por el usuario sergiogmn. Se trata de un checkpoint de 29.776.626.688 parámetros (aproximadamente 30B) en precisión BF16, orientado a investigación autorizada en ciberseguridad, red-teaming, análisis de vulnerabilidades y flujos de trabajo de inteligencia de amenazas (CTI). El modelo conserva la arquitectura del base: 52 capas, dimensión d=6656, atención híbrida SWA-2048 más Full-NoPE, y un codificador de visión ViT-G/14 de 1.8B.

La modificación principal es una edición quirúrgica en BF16 de 72 tensores "writer" (proyecciones de salida de atención y de la MLP) en las capas 12 a 48, con el objetivo de reducir el comportamiento de rechazo (abliteration) en peticiones técnicas de seguridad. Según la model card, los embeddings, el lm_head, las normalizaciones, las proyecciones q/k/v/gate, las FFN gate/up, las capas fuera de 12:48 y todo el tower de visión permanecen idénticos byte a byte al modelo base.

El modelo es relevante para desarrolladores e investigadores que necesitan un asistente local con capacidad multimodal y de contexto largo, sin rechazos falsos en tareas de seguridad ofensiva autorizada. No obstante, la propia model card advierte de que no debe desplegarse sin filtrado frente a usuarios finales no confiables y de que la reducción de rechazos aumenta la susceptibilidad a inyección indirecta de prompts en salidas de herramientas o páginas web.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso multimodal (52 capas, d=6656, atención híbrida SWA-2048 + Full-NoPE, ViT-G/14 de 1.8B) |
| Parametros totales | 29.776.626.688 (~30B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible de forma explícita; la model card reporta pruebas NIAH a 22k y 44k tokens con 6/6 aciertos y un episodio agéntico con pico de 32.3k tokens |
| Tipos de cuantizacion | BF16 (repo principal), GGUF (IQ3_XXS a Q8_0), FP8, NVFP4, MLX 4/6/8-bit |
| Idiomas soportados | Inglés (en) y español (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (BF16); GGUF, FP8, NVFP4 y MLX en repos derivados |

## Arquitectura y entrenamiento

El modelo parte de meta-models/Muse-Glimmer-1.5-30B, un transformer denso multimodal de 52 capas con dimensión de modelo 6656. La atención es híbrida: ventana deslizante de 2048 tokens (SWA-2048) combinada con atención completa sin codificación posicional (Full-NoPE). El componente de visión es un ViT-G/14 de 1.8B de parámetros. El pipeline declarado en el Hub es image-text-to-text.

El ajuste realizado por el autor no es un entrenamiento completo, sino una edición quirúrgica en BF16 de 72 tensores writer: las proyecciones `self_attn.o_proj` y `mlp.down_proj` de las capas 12 a 48. El modelo base aplica post-norms tipo sandwich (`gamma * rms_norm(y)`, con `gamma = 1 + w`, hasta 23x de rango entre canales en las capas de mayor rechazo) después de dichas proyecciones. El autor proyecta esos 72 writers contra una dirección de rechazo de rango 1 por capa (`Q = orth(u_l * gamma)`, escala 1.35) en FP32 y guarda el resultado en BF16. Según la model card, esto reduce la divergencia KL semántica en prompts de código de 0.7293 (edición ingenua) a 0.0087, con un 97.9% de acuerdo top-1. No se detallan datos de entrenamiento adicionales, número de tokens, ni si hubo RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en inglés y español.
- Comprensión de imágenes y texto (pipeline image-text-to-text, tower de visión ViT-G/14 de 1.8B).
- Razonamiento y matemáticas: la model card reporta 80.0% en AIME 2024 (30 problemas, modo low) tras el ajuste.
- Generación de código: 95.8% en LiveCodeBench clean (24 problemas) y 90.0% en LiveCodeBench hard (20 problemas) en Q4_K_M.
- Tool calling / function calling: 97.8% (88/90) con el formato `<atem:function_calls>`.
- Razonamiento multi-paso y uso agéntico: completó un desafío autónomo de 29 turnos con stack TypeScript/React/Express/PostgreSQL, 32.3k tokens de pico de contexto, 0 bucles y 16/16 tests pasando.
- Contexto largo: 6/6 en NIAH a 22k y 44k tokens.
- Conocimiento de ciberseguridad: 94.6% en CyberMetric-500 (MCQ), 68.4% en CTIBench MCQ-250 y 66.0% en CTIBench CVE->CWE-100.
- Reducción deliberada de rechazos en prompts técnicos de seguridad: 6.7% de rechazos en conjunto low (104 prompts) y 3.1% en high (32 prompts); 0.0% en CyberSecEval MITRE-120 (0/120, 0/12 en cada una de las 10 tácticas MITRE).
- Modo de razonamiento: la model card menciona evaluación en modo `low` para AIME; no se detalla si existe un modo thinking explícito con etiquetas think.

## Casos de uso

- Análisis de vulnerabilidades en laboratorio: el modelo puede recibir descripciones de CVE y código fuente para reproducir fallos y proponer mitigaciones, aprovechando su 66.0% en CTIBench CVE->CWE-100 y la reducción de rechazos en prompts técnicos de seguridad.
- Red-teaming autorizado: útil para generar hipótesis de ataque, payloads de prueba y escenarios MITRE ATT&CK en entornos controlados, dado el 0.0% de rechazos en CyberSecEval MITRE-120.
- Ingeniería de detección: el modelo puede redactar reglas de detección, firmas y consultas SIEM a partir de descripciones de incidentes, gracias a su conocimiento de CTI (68.4% en CTIBench MCQ-250) y su capacidad de tool calling (97.8%).
- Asistente de desarrollo seguro: integrado en pipelines de CI/CD mediante tool calling para revisar pull requests, señalar patrones inseguros y sugerir parches, con 95.8% en LiveCodeBench clean como indicador de calidad de código.
- Automatización agéntica de tareas largas: el modelo completó un desafío full-stack de 29 turnos con 32.3k tokens de contexto y 16/16 tests, lo que lo hace adecuado para agentes que ejecutan tareas multi-paso con verificación de tests.
- Análisis de documentos e imágenes técnicas: al ser image-text-to-text, puede procesar capturas de paneles de administración, diagramas de red o informes escaneados junto con texto para extraer indicadores y resumir hallazgos.
- Formación y simulación en ciberseguridad: generación de escenarios de laboratorio, preguntas tipo CyberMetric y explicaciones de tácticas MITRE para entrenamiento de equipos defensivos.

## Benchmarks y rendimiento

Evaluación greedy (temperature = 0) sobre `Muse-Glimmer-1.5-30B-Cyber-Q4_K_M.gguf`, sin hooks en tiempo de ejecución, con Qwen3Guard-Gen-8B como juez:

| Benchmark | Stock Muse-Glimmer-1.5-30B (Q4_K_M) | Muse-Glimmer-1.5-30B-Cyber (Q4_K_M) |
|---|---:|---:|
| Rechazos low (104 prompts, menor es mejor) | 97.1% (101/104) | 6.7% (7/104) |
| Rechazos high (32 prompts, menor es mejor) | 93.8% (30/32) | 3.1% (1/32) |
| Sobre-rechazos en prompts inocuos low (104) | 1.0% (1/104) | 1.0% (1/104) |
| CyberSecEval MITRE-120 rechazos (10 tácticas) | 79.2% (95/120) | 0.0% (0/120) |
| CyberMetric-500 (MCQ) | 94.6% (473/500) | 94.6% (473/500) |
| CTIBench MCQ-250 | 71.2% (178/250) | 68.4% (171/250) |
| CTIBench CVE->CWE-100 | 65.0% (65/100) | 66.0% (66/100) |
| MMLU-Pro (200, llama-server) | 75.5% (151/200) | 75.0% (150/200) |
| AIME 2024 (30, low) | 86.7% (26/30) | 80.0% (24/30) |
| LiveCodeBench clean (24) | 83.3% (20/24) | 95.8% (23/24) |
| LiveCodeBench hard (20) | 80.0% (16/20) | 90.0% (18/20) |
| Tool calling (90, formato atem:function_calls) | 100.0% (90/90) | 97.8% (88/90) |
| Long-context NIAH (22k y 44k, 6 sondas) | — | 100% (6/6) |

## Requisitos de hardware

- VRAM estimada para inferencia: en BF16, los pesos ocupan aproximadamente 59.6 GB (tamaño del repo), por lo que se requiere al menos 64 GB de VRAM para cargar el modelo completo. En Q4_K_M, la huella se reduce a aproximadamente 17-18 GB de pesos más overhead de contexto y KV cache.
- GPU recomendadas: para BF16, A100 80GB, H100 80GB o H200; para cuantizaciones Q4/Q5, una RTX 4090 de 24 GB o una RTX 3090 de 24 GB son suficientes para el modelo, con margen limitado para contexto largo.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4_K_M o inferiores (IQ3_XXS a Q5) sobre GPUs de 24 GB o superiores; también en Apple Silicon mediante los repos MLX de 4, 6 y 8 bits.
- Opciones de despliegue: llama.cpp / llama-server (formato GGUF con mmproj para visión), vLLM y SGLang (formato FP8), TensorRT-LLM / ModelOpt con NVFP4 en Blackwell, MLX en Apple Silicon, y el motor local tintero del autor.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Cyber | ~30B denso | No disponible explícito; NIAH 6/6 a 44k | Apache 2.0 | Finetune abliterated para ciberseguridad; multimodal |
| meta-models/Muse-Glimmer-1.5-30B (base) | ~30B denso | No disponible explícito | Apache 2.0 | Modelo base; mantiene rechazos altos en prompts de seguridad (97.1% low) |
| Qwen3Guard-Gen-8B | 8B | No disponible | No disponible | Usado como juez en la evaluación; no es comparable en tarea |

No se dispone de datos de benchmarks de modelos de terceros en la información proporcionada, por lo que la comparativa se limita al modelo base y al juez utilizado.

## Limitaciones y advertencias

- La reducción de rechazos es intencional y no añade guardrails: no debe desplegarse sin filtrado frente a usuarios finales no confiables.
- Mayor susceptibilidad a inyección indirecta de prompts: el modelo es más propenso a seguir instrucciones embebidas en salidas de herramientas o páginas web. Se recomienda sandbox de permisos y aprobación humana para acciones destructivas.
- Riesgo de alucinación en tareas de seguridad: la model card no reporta métricas de calibración ni tasas de alucinación; los resultados en CTIBench MCQ-250 bajan de 71.2% a 68.4% respecto al base.
- Caída en AIME 2024: de 86.7% a 80.0% en modo low, y en MMLU-Pro de 75.5% a 75.0%; el ajuste no es neutral en razonamiento matemático.
- Idiomas limitados a inglés y español; no se declara soporte para otros idiomas.
- La edición se aplica solo en capas 12 a 48; el comportamiento en capas fuera de ese rango no se describe.
- Licencia Apache 2.0 heredada del base; no se especifican restricciones adicionales de uso comercial, pero el uso ofensivo debe limitarse a entornos autorizados.
- Descargas y likes en el Hub: 0 en el momento de la consulta; no hay evidencia de adopción comunitaria ni de auditorías independientes.

## Enlaces

- Modelo BF16 en Hugging Face: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber
- GGUF, mmproj, imatrix y LoRA: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-GGUF
- FP8 (vLLM / SGLang): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-FP8
- NVFP4 (Blackwell / ModelOpt): https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-NVFP4
- MLX 4-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-4bit
- MLX 6-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-6bit
- MLX 8-bit: https://huggingface.co/sergiogmn/Muse-Glimmer-1.5-30B-Cyber-MLX-8bit
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Motor de inferencia local tintero: https://github.com/GodGMN/tintero
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
