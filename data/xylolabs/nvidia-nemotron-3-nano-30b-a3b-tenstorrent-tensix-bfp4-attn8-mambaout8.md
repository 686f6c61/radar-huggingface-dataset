# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8 es una cuantización del modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, desarrollado por NVIDIA y adaptado por Xylolabs para su ejecución sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo original es un mixto de expertos (MoE) híbrido Mamba-Transformer orientado a razonamiento agéntico, con 31.577.940.288 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B).

La aportación de esta ficha no es un modelo nuevo, sino un artefacto de cuantización en formato block floating point (BFP) propietario del hardware Tenstorrent: matrices Mamba-2 de entrada y expertos enrutados/compartidos en bfloat4_b, atención y salida Mamba-2 en bfloat8_b, y el resto en bf16/float32. El paquete pesa 18,985 GB frente a los 63,2 GB del repositorio completo, con una divergencia media de KL de 0,0543 respecto al BF16 sobre 8.188 posiciones de texto inglés y coreano.

Es relevante porque demuestra la viabilidad de servir un MoE de 30B con activación de 3B en NPUs Tenstorrent con una degradación de calidad medida y acotada, lo que abre la puerta a despliegues de inferencia de bajo consumo fuera del ecosistema CUDA. La licencia es la NVIDIA Nemotron Open Model License, no una licencia de código abierto estándar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido Mamba-2 + Transformer (Nemotron 3 Nano) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | ~3B (denominación A3B; cifra exacta no disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en Mamba-2 in y expertos up/down; bfloat8_b en atención y Mamba-2 out; bf16/float32 en el resto |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (empaquetado Tensix BFP), más scripts pack_tensix.py y verify_grid.py |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido que combina capas Mamba-2 (modelo de espacio de estados) con capas de atención Transformer, según el informe técnico arXiv:2512.20848 de NVIDIA. La nomenclatura del checkpoint de Xylolabs revela la estructura interna: capas `mixer` con proyecciones `in_proj` (Mamba-2) y bloques de atención separados, además de expertos enrutados y compartidos con proyecciones up/down. Los detalles de composición del dataset, número de tokens de entrenamiento y etapas de RLHF/DPO no están disponibles en la información proporcionada.

La innovación de esta variante es el pipeline de cuantización tensix-bfp-gptq (v0.1.0, Apache-2.0), que convierte los pesos a formatos block floating point nativos de Tensix (`ttnn.bfloat4_b`, `ttnn.bfloat8_b`) y los empaqueta en layouts de tile compatibles con tt-metal/ttnn. La asignación de precisión es selectiva: se preserva mayor rango dinámico en atención y en la salida de Mamba-2 (bfloat8_b), mientras que las proyecciones de entrada y los expertos se comprimen a bfloat4_b. El checkpoint incluye código de modelo de NVIDIA y requiere `trust_remote_code=True`.

## Capacidades

- Generación de texto y razonamiento multi-paso, orientado por diseño a flujos agénticos (el informe técnico lo describe como modelo para *agentic reasoning*).
- Mezcla de expertos con ~3B parámetros activos, lo que reduce el coste computacional por token frente a un denso de 30B.
- Capacidades multilingües declaradas en inglés, español, francés, alemán, japonés e italiano.
- Ejecución sobre NPUs Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn y tt-forge.
- Compatibilidad con Transformers 4.57.6 y mamba-ssm 2.3.2.post1 para ejecución de referencia en CUDA.
- Soporte de tool calling, function calling y modo thinking: no disponible en la información proporcionada.
- Capacidades de visión o audio: no disponible (el pipeline declarado es text-generation).

## Casos de uso

- Inferencia de bajo consumo en aceleradores Tenstorrent: desplegar un MoE de 30B con 3B activos en Wormhole o Blackhole aprovechando los formatos bfloat4_b/bfloat8_b para reducir el footprint a 18,985 GB y evitar dependencia de CUDA.
- Servicio de generación de texto multilingüe: atender consultas en inglés, español, francés, alemán, japonés e italiano con un único checkpoint, útil para plataformas con audiencia europea y japonesa.
- Razonamiento agéntico por lotes: usar el modelo como motor de agentes en pipelines internos donde el coste por token importa y la activación de 3B mantiene la latencia contenida.
- Evaluación de cuantización BFP: servir como referencia para medir el impacto de bfloat4_b frente a BF16 en tareas propias, usando el KL reportado (0,0543) como línea base.
- Prototipado en hardware no NVIDIA: validar cargas de trabajo de LLM en entornos Tenstorrent antes de migrar a producción, con scripts de empaquetado y verificación incluidos.
- Investigación en arquitecturas híbridas Mamba-Transformer: estudiar el comportamiento de un MoE híbrido cuantizado en precisión mixta sobre textos largos, aprovechando la ventana de contexto del modelo base (longitud no disponible).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (BFP4) | 18,985 GB |
| Divergencia KL media vs BF16 | 0,0543 |
| Cobertura de la evaluacion KL | 8.188 posiciones (WikiText-2 test + Wikipedia coreano) |
| Limite de KL aceptado | 1,5x la referencia Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la información disponible. El autor remite a BENCHMARKS.md del repositorio para la comparación completa con variantes rivales.

## Requisitos de hardware

- VRAM/DRAM estimada: 18,985 GB para los pesos BFP4 empaquetados; la ejecución de referencia en CUDA con `device_map="auto"` requiere al menos ~19 GB más overhead de activaciones y caché.
- GPU recomendadas para la ruta CUDA de referencia: A100 40/80 GB, H100, o consumer de 24 GB (RTX 4090) con margen ajustado.
- NPUs objetivo: Tenstorrent Wormhole y Blackhole (Tensix), con tt-metal/ttnn y tt-forge.
- Cabe en consumer GPU: sí, en RTX 4090 (24 GB) para los pesos; el margen para contexto largo es limitado.
- Opciones de despliegue: Transformers 4.57.6 + mamba-ssm 2.3.2.post1 (CUDA), ttnn/tt-metal (Tensix). Compatibilidad con vLLM, llama.cpp, Ollama o TGI: no disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Nemotron 3 Nano 30B-A3B BFP4 Tensix) | 31,6B | ~3B | no disponible | Nemotron Open Model | Hugging Face, 161 descargas |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 31,6B | ~3B | no disponible | Nemotron Open Model | Hugging Face (modelo base) |
| Alternativas densas de ~30B | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparación con modelos de la misma categoría (MoE de ~30B con ~3B activos) no está disponible en la información proporcionada; el autor remite a BENCHMARKS.md para rivales de cuantización.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos y alucinaciones del Nemotron 3 Nano base, no evaluados en esta ficha.
- La pérdida de calidad es medible (KL 0,0543) y se evaluó solo sobre inglés y coreano; el comportamiento en español, francés, alemán, japonés e italiano no está verificado.
- La licencia NVIDIA Nemotron Open Model License no es una licencia de código abierto estándar; revisar condiciones de uso comercial antes de producción.
- Requiere `trust_remote_code=True` y ejecuta código de modelo de NVIDIA; auditar antes de habilitarlo en entornos sensibles.
- Dependencia de versiones concretas: Transformers 4.57.6 (no 5) y mamba-ssm 2.3.2.post1; incompatibilidades con otras versiones pueden romper la carga.
- El formato BFP es específico de Tensix; fuera de tt-metal/ttnn los pesos no son directamente utilizables sin conversión.
- Longitud de contexto y comportamiento en contextos largos: no disponibles.
- El repositorio se renombró el 2026-11-27 y los archivos se movieron a `bfp4/`; enlaces antiguos pueden fallar.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix-BFP4-Attn8-MambaOut8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Informe técnico: https://arxiv.org/abs/2512.20848
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks: BENCHMARKS.md en el repositorio de Hugging Face
- Licencia: LICENSE en el repositorio de Hugging Face
