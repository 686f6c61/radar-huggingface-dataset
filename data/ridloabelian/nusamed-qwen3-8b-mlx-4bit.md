# ridloabelian/nusamed-qwen3-8b-mlx-4bit

## Resumen

NusaMed-8B v1.0 (MLX 4-bit) es una version cuantizada para Apple Silicon del modelo Qwen/Qwen3-8B, ajustado con LoRA y fusionado por ridloabelian (`ridloabelian/nusamed-qwen3-8b-lora`). El modelo está orientado a casos de uso médicos en indonesio: triaje en urgencias (IGD), administración primaria con BPJS (FKTP) y cálculo de dosis, según se indica en la model card del propio repositorio. El resultado es una distribución en formato MLX 4-bit affine safetensors (`q-bits=4`, `q-group-size=64`) pensada para ejecutarse en Apple Silicon con memoria unificada.

Se distribuye como el parche de quantización (`quantized`) que parte del modelo base Qwen3-8B (Apache-2.0), el adapter PEFT `ridloabelian/nusamed-qwen3-8b-lora` y una variante GGUF+Ollama en paralelo (`ridloabelian/nusamed-qwen3-8b-gguf`). La ficha se encuadra dentro del ecosistema NusaStack / NusaBench 1.0 descrito en el informe técnico arXiv:2612.31735. El tamaño del repo es de 4,6 GB. La model card no detalla arquitectura, número de parámetros ni datos de entrenamiento concretos más allá de la información derivada de Qwen3-8B.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen/Qwen3-8B (no se detalla en la model card más allá de la referencia al modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit affine safetensors (`q-bits=4`, `q-group-size=64`) |
| Idiomas soportados | indonesio (id) e inglés (en) |
| Licencia | apache-2.0 |
| Formato de pesos | MLX 4-bit affine safetensors (formato `mlx`, biblioteca `mlx-lm`); también existe una variante GGUF Q4_K_M publicada en paralelo (`ridloabelian/nusamed-qwen3-8b-gguf`) |

## Arquitectura y entrenamiento

El modelo parte de **Qwen/Qwen3-8B** (Apache-2.0), un transformer de la familia Qwen3, y aplica un ajuste con un adapter PEFT LoRA (`ridloabelian/nusamed-qwen3-8b-lora`) que posteriormente se fusiona (`merge_and_unload`). Posteriormente se quantiza a MLX 4-bit affine safetensors con `mlx_lm.convert` usando `q-bits=4` y `q-group-size=64`. La model card no detalla hiperparámetros de entrenamiento, número de tokens, composición del dataset ni si hubo RLHF/DPO. Se referencia como dataset de benchmark `ridloabelian/nusamed-bench`, pero no se enumeran los datos de entrenamiento.

El foco declarado del ajuste LoRA es médico en indonesio (triaje en IGD, FKTP/BPJS y cálculo de dosis), lo cual indica que el adapter fue entrenado para dominio clínico en indonesio. No se aporta arquitectura adicional, mecanismos de atención especiales ni detalles de tokens de entrenamiento.

## Capacidades

- Generación de texto y conversación multi-turno en indonesio e inglés, según lo indicado por los tags `id`, `en` y `pipeline: text-generation`.
- Tareas orientadas a dominio clínico: identificación de signos de alarma ("red flags"), triaje en urgencias (IGD), flujo de FKTP con BPJS y cálculo de dosis, según la model card.
- Capacidad generalista derivada de Qwen3-8B (razonamiento, código, matemáticas) no documentada explícitamente en la model card, pero heredable del modelo base.
- Compatibilidad con `mlx-lm` en Apple Silicon (Apple Silicon / unified memory), incluyendo modo chat (`mlx_lm.chat`).
- Soporte de etiquetas think heredado del modelo base Qwen3-8B no confirmado explícitamente en la model card.
- No se menciona explícitamente soporte de tool calling, function calling, capacidades de visión, audio ni modo agéntico.

## Casos de uso

- Triaje en urgencias (IGD) en centros de salud primaria: el modelo puede ayudar a enumerar signos de alarma a partir de una descripción textual del cuadro clínico en indonesio, apoyándose en el ajuste LoRA para ese dominio. Adecuado por su orientación explícita a ese caso de uso en la model card.
- Cálculo de dosis asistido en indonesio: el modelo puede proponer cálculos de dosis a partir de parámetros textuales, sirviendo como borrador para revisión humana. Adecuado por el enfoque declarado del ajuste LoRA en "Dosing LLM".
- Flujo FKTP/BPJS: generación de resúmenes y orientaciones conforme a la terminología administrativa y clínica del sistema BPJS en atención primaria.
- Despliegue local en Apple Silicon: ejecución offline en portátiles Mac con 16 GB o más de memoria unificada mediante `mlx-lm`, útil en contextos clínicos con requisitos de privacidad.
- Prototipos de chatbots clínicos en indonesio con contexto conversacional, usando `mlx_lm.chat` como base de integración.
- Evaluación de modelos sanitarios mediante benchmarks: como punto de comparación frente a variantes en GGUF Q4_K_M del mismo ajuste y frente a modelos base Qwen3, usando `ridloabelian/nusamed-bench`.
- Integración en entornos educativos o de formación sanitaria en indonesio, para exponer terminología y flujos de atención primaria en un formato reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Memoria unificada mínima estimada: ~6 GB según la model card (recomendado Mac con 16 GB o más para contextos largos).
- Plataforma objetivo: Apple Silicon (Mac con chip M-series), ejecutando `mlx-lm` (formato MLX 4-bit affine safetensors, `q-group-size=64`).
- GPU: la model card solo documenta ejecución en Apple Silicon con memoria unificada. No se indican requisitos para GPUs NVIDIA/AMD ni configuraciones multi-GPU.
- Cabida en GPU de consumo: las GPUs de consumo convencionales no son objetivo prioritario del repositorio MLX; el autor recomienda Mac con memoria unificada.
- Opciones de despliegue: `mlx-lm` (`mlx_lm.generate`, `mlx_lm.chat`) para Apple Silicon; para otras plataformas existe la variante GGUF Q4_K_M (`ridloabelian/nusamed-qwen3-8b-gguf`), compatible con Ollama y con `llama.cpp`.
- Latencia y throughput: no disponibles. El repositorio incluye un test de humo de inferencia en `mlx_smoke_test.txt` y suma de comprobación en `checksums.sha256`, pero no se reportan medidas de latency.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| ridloabelian/nusamed-qwen3-8b-mlx-4bit (este) | no disponible | no disponible | MLX 4-bit safetensors | Apache-2.0 | Ajuste LoRA médico en indonesio sobre Qwen3-8B, cuantizado para Apple Silicon |
| Qwen/Qwen3-8B (modelo base) | ~8B (según nombre) | no disponible en la información proporcionada | Safetensors (formato BF16/FP16 estándar) | Apache-2.0 | Base generalista, sin ajuste médico ni cuantización MLX específica |
| ridloabelian/nusamed-qwen3-8b-gguf | no disponible | no disponible | GGUF Q4_K_M | Apache-2.0 | Misma familia; orientado a Ollama y `llama.cpp` en lugar de Apple Silicon MLX |
| ridloabelian/nusamed-qwen3-8b-lora | no disponible | no disponible | Adapter PEFT LoRA | Apache-2.0 | Solo el adapter, no un modelo listo para inferencia |

## Limitaciones y advertencias

- El modelo está diseñado para dominio médico y no ha sido validado clínicamente en la información proporcionada. Cualquier salida clínica debe revisarse por profesionales sanitarios.
- Sesgos conocidos: no disponibles en la model card. La cuantización a 4-bit introduce pérdida numérica frente a Qwen3-8B en precisión completa, que puede afectar a tareas sensibles al detalle numérico (como dosificación).
- Riesgo de alucinación: inherente a modelos generativos de este tamaño; el caso de uso médico amplifica la gravedad de errores.
- Limitaciones de idioma: la model card solo declara indonesio e inglés; no se garantiza el comportamiento en castellano ni en otros idiomas.
- Restricción de licencia: Apache-2.0 permite uso comercial, pero el uso clínico real puede requerir cumplimiento de regulaciones sanitarias locales no cubiertas por la licencia.
- La cuantización MLX 4-bit está orientada a Apple Silicon; no es directamente portable a GPUs convencionales sin recuantizar (existe la variante GGUF como alternativa).
- No se ha publicado información sobre entrenamiento, número de tokens ni composición del dataset LoRA, lo que limita la reproducibilidad.
- Los pesos del adaptador LoRA y el base Qwen3-8B deben verificarse con `checksums.sha256` antes de desplegar en entornos sanitarios.
- El recuento de parámetros del repositorio no está verificado; no debe inferirse VRAM a partir del tamaño del repo (4,6 GB).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-mlx-4bit
- Adapter PEFT LoRA: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-lora
- Variante GGUF + Ollama: https://huggingface.co/ridloabelian/nusamed-qwen3-8b-gguf
- Dataset de benchmark: https://huggingface.co/datasets/ridloabelian/nusamed-bench
- Playground interactivo: https://huggingface.co/spaces/ridloabelian/nusamed-playground
- Colección NusaStack - Sovereign Indonesian AI Ecosystem: https://huggingface.co/collections/ridloabelian/nusastack-sovereign-indonesian-ai-ecosystem-6b1a3696a86cd3f073295032
- Colección Local LLM & Edge Quantization: https://huggingface.co/collections/ridloabelian/local-llm-and-edge-quantization-6b122280f52a0da39242f84c
- Informe técnico (arXiv): https://arxiv.org/abs/2612.31735
- DOI del informe: https://doi.org/10.48550/arXiv.2612.31735
- Google Scholar del autor: https://scholar.google.com/citations?user=wuQPeqoAAAAJ
- ORCID del autor: https://orcid.org/0009-0004-6302-5608
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
