# Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix es una cuantización del modelo base nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16, adaptada por Xylolabs para su ejecución sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El modelo original es un mixto de expertos (MoE) híbrido Mamba-Transformer de NVIDIA, con 30.000 millones de parámetros totales y 3.000 millones activos por token, orientado a razonamiento agéntico y generación de texto. Esta versión concreta no modifica la arquitectura, sino el formato numérico de los pesos para que encajen en el hardware Tensix mediante block floating point.

La relevancia de esta ficha radica en que permite desplegar un modelo de razonamiento de 30B en aceleradores no-GPU con un consumo de memoria reducido: el checkpoint empaquetado ocupa 18,985 GB frente a los 63,16 GB del BF16 original, con una divergencia media de KL de 0,0543 respecto al modelo de referencia. El autor reporta que esa desviación queda por debajo del límite de 1,5 veces la KL de una cuantización Q4_K_M de llama.cpp (0,0407), lo que sitúa la pérdida de calidad en un rango comparable al de las cuantizaciones de 4 bits convencionales.

El modelo está pensado para desarrolladores que trabajan con el stack tt-metal/ttnn/tt-forge y necesitan ejecutar inferencia de un MoE híbrido en silicio Tenstorrent, manteniendo el soporte multilingüe del original (inglés, español, francés, alemán, japonés e italiano) y la licencia NVIDIA Nemotron Open Model.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE híbrido Mamba-2 + Transformer (Nemotron 3 Nano) |
| Parámetros totales | 30B (30.000 millones) |
| Parámetros activos | 3B (3.000 millones) por token |
| Longitud de contexto | no disponible |
| Tipos de cuantización | BFP4 (bfloat4_b en expertos y Mamba-2 in, bfloat8_b en atención y Mamba-2 out, resto bf16/float32); referencia Q4_K_M y BF16 |
| Idiomas soportados | en, es, fr, de, ja, it |
| Licencia | nvidia-nemotron-open-model-license |
| Formato de pesos | safetensors (empaquetado Tensix, block floating point) |

## Arquitectura y entrenamiento

El modelo base es un MoE híbrido que combina capas Mamba-2 con capas de atención Transformer, según el informe técnico "Nemotron 3 Nano: Open, Efficient Mixture-of-Experts Hybrid Mamba-Transformer Model for Agentic Reasoning" (arXiv:2512.20848). La configuración MoE activa 3.000 millones de parámetros de un total de 30.000 millones por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad del modelo completo. El checkpoint incluye el código de modelo de NVIDIA, que debe revisarse antes de habilitar `trust_remote_code=True`.

Esta versión de Xylolabs aplica una cuantización de punto flotante por bloques (block floating point) específica para Tensix: los expertos enrutados y compartidos (up/down) y la proyección de entrada de Mamba-2 se almacenan en bfloat4_b, mientras que la atención y la salida de Mamba-2 usan bfloat8_b, y el resto de tensores permanecen en bf16 o float32. Los scripts `pack_tensix.py` y `verify_grid.py` (de tensix-bfp-gptq v0.1.0, Apache-2.0) permiten empaquetar y verificar la ida y vuelta de los valores en el dispositivo. No se detallan en la información disponible los datos de entrenamiento originales (número de tokens, composición del dataset ni si hubo RLHF/DPO).

## Capacidades

- Generación de texto y razonamiento multi-paso, orientado a tareas agénticas según el informe técnico del modelo base.
- Generación de código y matemáticas (capacidades propias de un modelo de razonamiento de la familia Nemotron; no se detallan métricas concretas en la información disponible).
- Soporte multilingüe en inglés, español, francés, alemán, japonés e italiano.
- Ejecución sobre NPU Tensix (Wormhole, Blackhole) mediante el stack tt-metal/ttnn/tt-forge.
- Compatibilidad con el pipeline de Transformers para el checkpoint empaquetado (requiere CUDA, Transformers 4.57.6 y mamba-ssm 2.3.2.post1 en el quickstart).
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni modo thinking explícito para esta variante cuantizada.

## Casos de uso

- Inferencia en aceleradores Tenstorrent: despliegue del modelo empaquetado en NPU Wormhole o Blackhole usando ttnn, aprovechando el formato bfloat4_b/bfloat8_b para reducir el uso de DRAM a 18,985 GB.
- Servicio de razonamiento agéntico en entornos sin GPU: el modelo base está diseñado para razonamiento multi-paso, por lo que puede alimentar agentes que ejecutan cadenas de decisiones sobre hardware Tensix.
- Generación de texto multilingüe: atención a usuarios en inglés, español, francés, alemán, japonés e italiano con un único checkpoint, útil para productos con audiencias internacionales.
- Prototipado e investigación en cuantización: los scripts de empaquetado y verificación permiten estudiar el impacto de BFP4 frente a bfloat8_b y BF16 en la calidad de salida (KL media de 0,0543).
- Evaluación de hardware alternativo: equipo de I+D que compara latencia y throughput de un MoE de 30B en Tensix frente a GPU, usando el checkpoint como referencia reproducible.
- Despliegue de bajo consumo en edge o servidores de baja potencia: el tamaño empaquetado de ~19 GB facilita la integración en nodos con memoria limitada que no pueden alojar los 63,16 GB del BF16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. El autor sí reporta métricas de fidelidad de la cuantización:

| Formato | Tamaño empaquetado (GB) | KL media a BF16 |
|---|---|---|
| bfp4 (Tensix) | 18,985 | 0,0543 |
| Q4_K_M (llama.cpp, referencia) | 24,515 | 0,0407 |
| BF16 (original) | 63,16 | 0 |

La KL se calcula sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con texto plano y un límite de KL media de 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware

- VRAM/DRAM estimada: 18,985 GB para el checkpoint bfp4 empaquetado; 63,16 GB para el BF16 original; 24,515 GB para la referencia Q4_K_M.
- Aceleradores soportados: NPU Tenstorrent Tensix (Wormhole y Blackhole) mediante tt-metal/ttnn/tt-forge.
- Para el quickstart con Transformers se requiere CUDA, Transformers 4.57.6 (no Transformers 5) y mamba-ssm 2.3.2.post1.
- No se especifican GPU concretas (A100, H100, RTX 4090) ni si el modelo cabe en GPU de consumo en la información disponible; el tamaño empaquetado de ~19 GB sugiere que un acelerador con al menos esa memoria podría alojarlo, pero no se confirma.
- Opciones de despliegue: ttnn sobre Tensix (flujo principal), Transformers con `trust_remote_code=True` para el checkpoint empaquetado; no se documentan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3-Nano-30B-A3B (esta variante Tensix) | 30B | 3B | no disponible | nvidia-nemotron-open-model-license | Hugging Face (Xylolabs) |
| Nemotron-3-Nano-30B-A3B-BF16 (original) | 30B | 3B | no disponible | nvidia-nemotron-open-model-license | Hugging Face (NVIDIA) |
| Q4_K_M del mismo modelo (llama.cpp) | 30B | 3B | no disponible | nvidia-nemotron-open-model-license | Referencia de cuantización |

No se dispone de datos de rendimiento comparado con otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia de KL de 0,0543 frente a BF16, superior a la de Q4_K_M (0,0407); puede degradar tareas sensibles a precisión numérica.
- El checkpoint está empaquetado para Tensix; no es un formato portable a GPU sin conversión previa.
- El quickstart exige versiones concretas de software (Transformers 4.57.6, mamba-ssm 2.3.2.post1) y CUDA, lo que limita la portabilidad.
- `trust_remote_code=True` es necesario para cargar el modelo; debe auditarse el código incluido antes de usarlo en producción.
- Licencia NVIDIA Nemotron Open Model: es necesario revisar los términos para uso comercial y las obligaciones de atribución; las modificaciones se listan en NOTICE.
- No se documentan sesgos conocidos, tasas de alucinación ni límites de contexto en la información disponible.
- El modelo base está orientado a razonamiento agéntico; no se confirman capacidades de tool calling, visión o audio en esta variante.
- El soporte de idiomas declarado no incluye el coreano, aunque las métricas de KL se calcularon parcialmente sobre texto en coreano.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-30B-A3B-BF16
- Informe técnico: https://arxiv.org/abs/2512.20848
- Repositorio de código: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3-Nano-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
