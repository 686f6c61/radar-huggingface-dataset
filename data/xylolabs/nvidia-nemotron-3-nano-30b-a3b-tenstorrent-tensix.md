# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix es una cuantización del modelo nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, desarrollado originalmente por NVIDIA y adaptado por Xylolabs para ejecutarse en aceleradores Tenstorrent Tensix (arquitecturas Wormhole y Blackhole). El modelo base es un Mixture-of-Experts (MoE) híbrido Mamba-Transformer de 30B parámetros totales con 3B activos por token, orientado a razonamiento agéntico. Esta versión concreta aplica cuantización en bloque de coma flotante (block-floating-point, BFP) para reducir el peso del checkpoint a 18,985 GB empaquetados.

La relevancia de esta ficha radica en que permite desplegar un modelo de razonamiento de 30B en hardware no-GPU (NPUs Tenstorrent), algo poco habitual en el ecosistema open source, donde la mayoría de cuantizaciones están optimizadas para CUDA o CPU. La cuantización BFP4 emplea bfloat4_b para las proyecciones de entrada y las proyecciones up/down de expertos enrutados y compartidos, bfloat8_b para atención y la salida de Mamba-2, y mantiene el resto en bf16/float32.

El checkpoint incluye código de modelo de NVIDIA (requiere `trust_remote_code=True`) y herramientas de empaquetado/verificación (`pack_tensix.py`, `verify_grid.py`) del proyecto tensix-bfp-gptq v0.1.0. La licencia es la NVIDIA Nemotron Open Model License, no una licencia permisiva estándar, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido Mamba-Transformer (Nemotron 3 Nano) |
| Parametros totales | 30B (30B-A3B) |
| Parametros activos | 3B por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b + bfloat8_b + bf16/float32 mixto); checkpoint empaquetado de 18,985 GB |
| Idiomas soportados | en, es, fr, de, ja, it (según tags; la model card menciona evaluación KL sobre inglés y coreano) |
| Licencia | nvidia-nemotron-open-model-license (other) |
| Formato de pesos | safetensors (contenedor), con tensores cuantizados BFP4/BFP8 para tt-metal/ttnn |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido que combina capas Mamba-2 (state space model) con capas de atención Transformer, según se desprende del nombre técnico del paper ("Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning", arXiv:2512.20848). La variante Nano 30B-A3B activa 3B parámetros por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad de un modelo de 30B. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO; esos datos corresponden a la model card del modelo base de NVIDIA, no incluida aquí.

La innovación de esta versión concreta es la cuantización BFP (block-floating-point) diseñada por Xylolabs para las NPUs Tensix, con un formato mixto: bfloat4_b para las proyecciones de entrada de Mamba-2 y las proyecciones up/down de expertos (enrutados y compartidos), bfloat8_b para atención y salida de Mamba-2, y bf16/float32 para el resto. El autor reporta una divergencia media de KL de 0,0543 frente al modelo BF16, medida sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de KL medio de 1,5 veces la referencia Q4_K_M. El checkpoint incluye herramientas para empaquetar matrices en ttnn (`pack_tensix.py`) y verificar el round-trip (`verify_grid.py`).

## Capacidades

- Generación de texto y razonamiento multi-paso (el modelo base está descrito como "Agentic Reasoning").
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible; el modelo base de NVIDIA está orientado a uso agéntico, pero la model card de esta cuantización no lo detalla.
- Capacidades multilingües limitadas a los idiomas listados (en, es, fr, de, ja, it).
- Ejecución en NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn, además de inferencia en CUDA con Transformers 4.57.6 y mamba-ssm 2.3.2.post1.
- Modo thinking: no disponible en la información proporcionada.
- Visión y audio: no disponibles.

## Casos de uso

- Despliegue en hardware Tenstorrent: el caso principal de esta ficha es ejecutar un MoE de 30B en NPUs Wormhole o Blackhole, aprovechando el empaquetado BFP4 y las herramientas incluidas (`pack_tensix.py`, `verify_grid.py`) para validar la integridad de los tensores en ttnn.
- Investigación en cuantización BFP: sirve como referencia para estudiar el impacto de bfloat4_b/bfloat8_b en un MoE híbrido Mamba-Transformer, con una métrica de KL publicada (0,0543) frente a BF16.
- Razonamiento agéntico en entornos con restricciones de GPU: al ser un modelo de 3B activos, puede integrarse en pipelines de agentes que requieran múltiples pasos de razonamiento con un coste por token reducido.
- Generación de texto multilingüe en inglés, español, francés, alemán, japonés e italiano, útil para asistentes o herramientas de documentación en esos idiomas.
- Prototipado en CUDA antes de portar a Tensix: la model card incluye un quickstart con Transformers y device_map="auto", lo que permite validar prompts y plantillas de chat antes de empaquetar para la NPU.
- Evaluación comparativa de hardware: permite medir latencia y throughput de un mismo modelo en GPU (CUDA) frente a NPU (Tensix) con el mismo checkpoint cuantizado.
- Fine-tuning o destilación sobre el modelo base: al estar disponible el BF16 original (nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16), esta versión sirve como referencia de inferencia cuantizada para comparar con adaptaciones posteriores.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (bfp4/) | 18,985 GB |
| KL medio a BF16 | 0,0543 |
| Posiciones evaluadas para KL | 8.188 (WikiText-2 test + Wikipedia coreano) |
| Limite de KL aceptado | 1,5 × referencia Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor remite a BENCHMARKS.md del repositorio para la comparación completa con rivales, no incluida aquí.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el checkpoint empaquetado ocupa 18,985 GB, por lo que se necesita al menos esa cantidad de memoria más overhead de activaciones y caché.
- GPU recomendadas: la model card no especifica GPU concretas; el quickstart usa CUDA con `device_map="auto"` y requiere Transformers 4.57.6 (no Transformers 5) y mamba-ssm 2.3.2.post1.
- NPUs objetivo: Tenstorrent Wormhole y Blackhole (Tensix), con tt-metal/ttnn.
- ¿Cabe en GPU consumer? No confirmado; con 18,985 GB empaquetados, una RTX 4090 (24 GB) quedaría muy justa y probablemente requeriría offload. No hay datos oficiales.
- Opciones de despliegue: Transformers con `trust_remote_code=True` (CUDA), tt-metal/ttnn para Tensix. No se mencionan vLLM, llama.cpp, Ollama ni TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix (esta ficha) | 30B totales / 3B activos | no disponible | nvidia-nemotron-open-model-license | Hugging Face (Xylolabs) |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 (base) | 30B totales / 3B activos | no disponible | nvidia-nemotron-open-model-license | Hugging Face (NVIDIA) |
| Otras cuantizaciones del mismo base (Q4_K_M, etc.) | 30B totales / 3B activos | no disponible | según autor | no disponible en esta búsqueda |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada; el autor remite a BENCHMARKS.md para la comparación completa.

## Limitaciones y advertencias

- La licencia NVIDIA Nemotron Open Model License no es permisiva estándar; revisar los términos antes de uso comercial.
- El checkpoint requiere `trust_remote_code=True`, lo que implica ejecutar código de modelo de NVIDIA incluido en el repositorio; la model card recomienda leerlo antes de habilitarlo.
- La cuantización BFP4 introduce una divergencia de KL de 0,0543 frente a BF16; puede degradar tareas sensibles a precisión numérica.
- El quickstart exige Transformers 4.57.6 (no Transformers 5) y mamba-ssm 2.3.2.post1; incompatibilidades de versión son un riesgo real en producción.
- Idiomas soportados limitados a en, es, fr, de, ja, it; la evaluación de KL se hizo sobre inglés y coreano, pero el coreano no figura en la lista de idiomas del tag.
- No hay datos publicados de benchmarks de tareas ni de latencia/throughput, lo que dificulta estimar rendimiento en producción.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; aplican los del modelo base de NVIDIA.
- El repositorio ocupa 63,2 GB, aunque el subconjunto bfp4/ empaquetado son 18,985 GB; la descarga selectiva con `--include "bfp4/*"` es necesaria para evitar bajar todo.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Paper técnico: https://arxiv.org/abs/2512.20848
- Repositorio de herramientas tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Herramientas v0.1.0: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- BENCHMARKS.md: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
- NOTICE: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix/blob/main/NOTICE
