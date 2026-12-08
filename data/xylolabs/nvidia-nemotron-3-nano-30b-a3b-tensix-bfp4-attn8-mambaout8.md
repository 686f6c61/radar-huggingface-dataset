# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8 es una cuantización del modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, publicada por Xylolabs y optimizada específicamente para las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original lo desarrolla NVIDIA y es un mixtura de expertos (MoE) híbrido Mamba-Transformer orientado a razonamiento agéntico, con 31.577.940.288 parámetros totales y aproximadamente 3.000 millones de parámetros activos por token (de ahí el sufijo A3B). Esta versión concreta aplica un esquema de cuantización en bloque de coma flotante (block floating point, BFP) pensado para el hardware de Tenstorrent, no para GPU convencionales.

La relevancia de esta ficha está en que demuestra el despliegue de un modelo MoE de 30B en aceleradores de inferencia alternativos a NVIDIA, con un formato de pesos que aprovecha los tipos nativos bfloat4_b y bfloat8_b de la pila tt-metal/ttnn. El checkpoint ocupa 18,985 GB empaquetado, frente a los 63,2 GB del repositorio completo, lo que lo hace viable en dispositivos con memoria DRAM limitada. La cuantización preserva una divergencia KL media de 0,0543 respecto al BF16 sobre 8.188 posiciones de texto en inglés y coreano.

El modelo soporta seis idiomas (inglés, español, francés, alemán, japonés e italiano), se distribuye bajo la NVIDIA Nemotron Open Model License y mantiene el código de modelo original de NVIDIA con cabeceras Apache-2.0. Está pensado para cargas de generación de texto y razonamiento multi-paso, y su interés principal es servir como referencia de cuantización BFP4 para el ecosistema Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido Mamba-2 + Transformer (Nemotron 3 Nano) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | ~3B (sufijo A3B, no confirmado numéricamente en la información) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) en Mamba-2 in y expertos enrutados/compartidos up/down; BFP8 (bfloat8_b) en atención y Mamba-2 out; resto bf16/float32 |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (empaquetado Tensix), indexado con model.safetensors.index.json y quant4.json |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido que combina capas Mamba-2 (modelos de espacio de estados) con capas de atención Transformer, según el informe técnico arXiv:2512.20848 titulado "Nemotron 3 Nano: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning". Esta hibridación busca reducir el coste de atención en contextos largos manteniendo capacidad de razonamiento. El detalle exacto de tokens de entrenamiento, composición del dataset y si hubo RLHF/DPO no está disponible en la información proporcionada.

La innovación de esta ficha no está en el entrenamiento sino en la cuantización: Xylolabs aplica block floating point con granularidad por bloque a matrices seleccionadas, usando los tipos nativos bfloat4_b y bfloat8_b de tt-metal. La asignación es selectiva: las proyecciones de entrada de Mamba-2 y las proyecciones up/down de expertos enrutados y compartidos van a BFP4, mientras que la atención y la salida de Mamba-2 se mantienen en BFP8 para preservar calidad. El resto de tensores permanece en bf16/float32. La herramienta de empaquetado y verificación (pack_tensix.py, verify_grid.py) se publica bajo Apache-2.0 en el repositorio tensix-bfp-gptq v0.1.0.

## Capacidades

- Generación de texto en seis idiomas: inglés, español, francés, alemán, japonés e italiano.
- Razonamiento multi-paso y modo agéntico, según el enfoque declarado del modelo base (agentic reasoning).
- Razonamiento matemático y generación de código, capacidades esperables del modelo base Nemotron 3 Nano (no verificadas en la información disponible para esta cuantización).
- Soporte de tool calling / function calling: no confirmado explícitamente en la información disponible.
- Capacidades multimodales (visión, audio): no disponibles en esta variante.
- Ejecución sobre NPU Tensix (Wormhole, Blackhole) mediante ttnn, con tipos bfloat4_b y bfloat8_b.
- Compatibilidad con Transformers 4.57.6 y mamba-ssm 2.3.2.post1 para ejecución en CUDA (quickstart del autor).

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue del modelo en NPU Wormhole o Blackhole usando ttnn, aprovechando el empaquetado BFP4 para reducir la huella de memoria a 18,985 GB y liberar DRAM.
- Evaluación de cuantización BFP4: uso del checkpoint como referencia para medir la degradación (KL media 0,0543) frente al BF16 en tareas de texto en inglés y coreano.
- Generación de texto multilingüe en producción: atención al cliente o asistentes en español, francés, alemán, italiano y japonés, aprovechando el soporte declarado de esos idiomas.
- Razonamiento agéntico en entornos con hardware no NVIDIA: pipelines de agentes que requieran un MoE de 30B pero deban ejecutarse sobre NPU Tensix por restricciones de suministro o coste.
- Investigación en formatos de pesos: reproducción del pipeline de empaquetado y verificación (pack_tensix.py, verify_grid.py) para estudiar el impacto de BFP4/BFP8 en la calidad del modelo.
- Prototipado de asistentes de código y matemáticas: uso del modelo base subyacente para tareas de generación de código, con la salvedad de que esta variante está optimizada para Tensix y no para GPU.
- Benchmarking de hardware: comparación de latencia y throughput entre Tensix y GPU usando el mismo checkpoint cuantizado como carga de trabajo representativa.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano empaquetado (bfp4/) | 18,985 GB |
| KL media vs BF16 | 0,0543 |
| Cobertura de la evaluacion KL | 8.188 posiciones (WikiText-2 test + Wikipedia coreano) |
| Limite de KL aceptado | 1,5x la referencia Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor remite a BENCHMARKS.md para la comparación completa con rivales, no incluida en los datos proporcionados.

## Requisitos de hardware

- VRAM/RAM estimada: 18,985 GB para los pesos empaquetados en BFP4; el repositorio completo ocupa 63,2 GB.
- Hardware objetivo: NPU Tenstorrent Tensix (Wormhole, Blackhole) mediante tt-metal/ttnn.
- GPU: el quickstart del autor requiere CUDA, Transformers 4.57.6 (no Transformers 5) y mamba-ssm 2.3.2.post1; no se especifican GPU concretas (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: no confirmado; el tamaño de 19 GB empaquetado sugiere que podría caber en GPUs con 24 GB o más, pero el formato BFP4 está pensado para Tensix y no para CUDA.
- Opciones de despliegue: ttnn (Tensix), Transformers con trust_remote_code=True para CUDA; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Xylolabs BFP4) | 31,58B totales, ~3B activos | no disponible | safetensors BFP4/BFP8 Tensix | nvidia-nemotron-open-model-license | Hugging Face |
| nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16 | 31,58B totales, ~3B activos | no disponible | safetensors BF16 | nvidia-nemotron-open-model-license | Hugging Face |
| Referencia Q4_K_M (mencionada por el autor) | no disponible | no disponible | cuantización Q4_K_M | no disponible | no disponible |

La comparación con alternativas de la misma categoría (otros MoE de ~30B con ~3B activos) no está disponible en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,0543 frente al BF16; la degradación en tareas concretas no está cuantificada en los datos disponibles.
- El checkpoint está optimizado para NPU Tensix; ejecutarlo en CUDA requiere el quickstart del autor y no aprovecha el formato BFP4.
- Requiere trust_remote_code=True, lo que implica ejecutar código de modelo de NVIDIA incluido en el checkpoint; el autor recomienda revisarlo antes de habilitarlo.
- Dependencias estrictas: Transformers 4.57.6 (no Transformers 5) y mamba-ssm 2.3.2.post1.
- Licencia nvidia-nemotron-open-model-license: no es una licencia OSI estándar; revisar restricciones de uso comercial antes de producción.
- Idiomas soportados limitados a seis; el rendimiento fuera de ellos no está garantizado.
- Riesgo de alucinación y sesgos del modelo base: no documentados específicamente en la información disponible.
- Longitud de contexto no disponible en la información proporcionada.
- El repositorio tiene 161 descargas y 0 likes en el momento de la consulta, lo que indica adopción muy temprana y poca validación comunitaria.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tensix-BFP4-Attn8-MambaOut8
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado y verificación: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Informe técnico (arXiv): https://arxiv.org/abs/2512.20848
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
