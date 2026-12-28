# wzy2786/Agent-Venus-125BA6B-NVFP4

## Resumen

Agent-Venus-125BA6B-NVFP4 es una cuantización de precisión mixta NVFP4 del modelo inclusionAI/Agent-Venus-125BA6B, desarrollado por Ant Group. Se trata de un modelo MoE multimodal orientado a tareas de agente (tool calling, function calling, uso de ordenador y GUI) con 125B parámetros totales y 6B activos, más una tabla PLE de n-gramas de 51B parámetros y MTP, con una ventana de contexto nativa de 262.144 tokens. La arquitectura se corresponde con `Qwen4ExpForConditionalGeneration` (`Qwen3.8-Flash-Next`).

Esta versión, publicada por el usuario wzy2786, reduce el tamaño del checkpoint original en BF16 de 360,02 GB a 132,64 GB (-63,2%) mediante cuantización NVFP4 para los expertos MoE enrutados, FP8 para la tabla PLE de n-gramas y FP8 con escalas en bloques 128×128 para los expertos MTP. Las capas de atención, el router, los expertos compartidos, la torre de visión, `embed_tokens` y `lm_head` se mantienen en BF16 completo para preservar la precisión en tool calling de largo horizonte, grounding de GUI y razonamiento.

Es relevante porque permite ejecutar un modelo de agente multimodal de 125B parámetros con contexto de 256K en hardware Blackwell (incluso en una tarjeta de 96 GB si se descarga la tabla PLE a RAM), manteniendo compatibilidad total de esquema con la versión oficial cuantizada de NVIDIA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE multimodal basada en `Qwen4ExpForConditionalGeneration` (`Qwen3.8-Flash-Next`), con Gated DeltaNet, Qwen Sparse Attention, HyperConnections, PLE n-gram table y MTP |
| Parámetros totales | 125B (más 51B de tabla PLE n-gramas; dato declarado en la model card) |
| Parámetros activos | 6B |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantización | NVFP4 (E2M1 con escalas F8_E4M3 en bloques de 16) para expertos MoE enrutados; FP8 (E4M3) para tabla PLE; FP8 con escalas en bloques 128×128 para expertos MTP; BF16 para atención, router, expertos compartidos, visión, embeddings y `lm_head` |
| Idiomas soportados | en, zh |
| Licencia | qwen-community-1.0 (etiquetada como "other" con nombre qwen-community-1.0) |
| Formato de pesos | safetensors (66 shards, 132,7 GB) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Ant Group con 125B parámetros totales, 6B activos, 48 capas y 512 expertos enrutados por capa (24.576 expertos en total). Incluye mecanismos de atención Gated DeltaNet y Qwen Sparse Attention, conexiones HyperConnections, una tabla PLE de n-gramas de 51B parámetros y módulos MTP para decodificación especulativa. Soporta entrada de imagen y vídeo junto con texto (`image-text-to-text`).

Esta versión NVFP4 no ha sido reentrenada: es una cuantización post-entrenamiento realizada con NVIDIA ModelOpt 0.49 en formato `MIXED_PRECISION`. La calibración usó 262.144 tokens (256 × 1.024) equilibrados entre function calling multiturno, trazas de razonamiento, Python/código, instrucciones en chino y prosa en inglés. La inyección FP8 de la capa 1 de la tabla PLE se propagó de extremo a extremo en las 48 capas. El checkpoint mantiene paridad exacta de claves con la versión oficial de NVIDIA (`nvidia/Qwen3.8-Flash-Next-NVFP4`): 299.545 de 299.545 claves.

## Capacidades

- Generación de texto y razonamiento multimodal (texto, imagen y vídeo).
- Tool calling y function calling, con parsers `qwen3_coder` y `qwen3` para tool calling y razonamiento.
- Comportamiento de agente con razonamiento de múltiples pasos.
- Uso de ordenador y grounding de GUI (computer-use, agente GUI).
- Generación de código y trazas de razonamiento inducidas por la calibración del dominio.
- Capacidades multilingües en inglés y chino.
- Decodificación especulativa mediante módulos MTP (mantenidos en FP8).
- Compatibilidad directa con endpoints OpenAI-compatible servidos mediante vLLM.
- Exportación a vLLM y SGLang (etiquetas `vllm`, `sglang`).

## Casos de uso

- Agente de automatización de GUI: el modelo puede recibir capturas de pantalla y emitir acciones estructuradas (clics, escritura, navegación) gracias a su torre de visión en BF16 y a su entrenamiento orientado a computer-use, útil en flujos de pruebas end-to-end y RPA.
- Atención al cliente agéntica: con 262.144 tokens de contexto puede mantener conversaciones multiturno largas y ejecutar tool calling para consultar APIs internas antes de responder.
- Copiloto de desarrollo con acceso a herramientas: el soporte de function calling compatible con vLLM permite integrarlo en pipelines de CI/CD para generar parches, ejecutar linters o consultar documentación mediante herramientas.
- Análisis de documentos con imágenes: extracción y razonamiento sobre PDFs e informes escaneados, combinando la entrada de imagen con razonamiento textual de largo contexto.
- Investigación sobre agentes multimodales con diferentes estrategias de cuantización: la paridad de claves con la versión oficial de NVIDIA permite estudiar el impacto de NVFP4 y FP8 en tareas de agente respecto al BF16 original.
- Enrutado y clasificación de flujos con contexto muy largo: su ventana de 262K y la decodificación especulativa MTP lo hacen adecuado para tareas de resumen o recuperación de evidencia sobre contextos extensos con latencia reducida.
- Evaluación de grounding de GUIs en entornos automatizados: útil para probar agentes que deban localizar elementos en interfaces heterogéneas.
- Despliegue en una workstation Blackwell de 96 GB: al descargar la tabla PLE a RAM queda en GPU:~81,4 GB, lo que permite servir el modelo con vLLM en un solo equipo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta una fidelidad de cosine de 0,9955 para los expertos MoE enrutados en NVFP4, pero no incluye métricas comparative sobre MMLU, HumanEval, GSM8K u otras tareas.

## Requisitos de hardware

- VRAM estimada para inferencia completa: el checkpoint pesa 132,64 GB; en una sola GPU con tabla PLE en host RAM quedan≈81,4 GB de pesos en GPU. La tabla PLE FP8 ocupa 51,2 GB y es de acceso disperso, por lo que puede descargarse a RAM.
- GPU recomendadas: Blackwell (RTX 5090, B200, RTX PRO 6000, DGX Spark) por el soporte nativo de NVFP4.
- Configuraciones de referencia indicadas en la model card: 4× RTX 5090, 2× B200 o 2× RTX PRO 6000 con tensor-parallel y expert-parallel; o una única RTX PRO 6000 Blackwell de 96 GB o DGX Spark de 128 GB con descarga de PLE a RAM.
- En GPUs consumer: sí, con las configuraciones anteriores; las RTX 5090 con 4 unidades cubren el modelo con EP.
- Opciones de despliegue: vLLM con soporte `qwen4_exp` y `modelopt`, y SGLang. llama.cpp/Ollama no aparecen en la información disponible.
- Latencia y throughput: no disponibles; la decodificación especulativa MTP puede reducir la latencia de generación, pero no se dan cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| inclusionAI/Agent-Venus-125BA6B (BF16) | 125B totales / 6B activos + 51B PLE | 262.144 | sin cuantizar (BF16) | qwen-community-1.0 | Hugging Face |
| nvidia/Qwen3.8-Flash-Next-NVFP4 | no disponible en la información | no disponible | NVFP4 (oficial NVIDIA) | no disponible | Hugging Face |
| wzy2786/Agent-Venus-125BA6B-NVFP4 | 125B totales / 6B activos + 51B PLE | 262.144 | NVFP4 + FP8 + BF16 | qwen-community-1.0 | Hugging Face |

Frente al base BF16, esta versión ocupa un 36,8% del tamaño (132,6 GB frente a 360,02 GB) con paridad exacta de esquema respecto a la versión NVFP4 oficial de NVIDIA.

## Limitaciones y advertencias

- Solo cubre inglés y chino; no se declaran otros idiomas.
- Requiere hardware Blackwell para aprovechar NVFP4; en GPUs anteriores el uso de FP4 no es nativo y el soporte puede no estar disponible.
- La licencia qwen-community-1.0 debe revisarse antes de uso comercial; la model card etiqueta la licencia como "other".
- La fidelidad de cuantización de 0,9955 (cosine) no garantiza ausencia de degradación en tareas de agente de largo horizonte; conviene validar con evaluaciones propias.
- La tabla PLE de 51B no se cuantiza a NVFP4 sino a FP8 y se descarga a RAM en configuraciones de una GPU, lo que introduce una penalización de latencia en acceso de ancho de banda.
- Es una cuantización decayente derivada de un modelo base y no ha sido reentrenado, por lo que hereda los sesgos y el riesgo de alucinación del original.
- La descarga del modelo son 66 shards y 132,7 GB; requiere planificación de almacenamiento.
- El estado de la cuantización y del soporte en vLLM depende de una versión concreta del runtime; las instrucciones remiten a la receta externa de vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wzy2786/Agent-Venus-125BA6B-NVFP4
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- NVIDIA Model-Optimizer: https://github.com/NVIDIA/Model-Optimizer
- vLLM Recipe: https://recipes.vllm.ai/Qwen/Qwen3.8-Flash-Next
- Licencia: https://huggingface.co/wzy2786/Agent-Venus-125BA6B-NVFP4/blob/main/LICENSE
- Versión oficial NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.8-Flash-Next-NVFP4
