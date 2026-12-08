# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix es una distribución cuantizada del modelo nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, adaptada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent Tensix (arquitectura NPU). No se trata de un modelo nuevo: es una conversión de pesos que preserva la arquitectura original (híbrida transformer + Mamba-2, con mezcla de expertos y 30B parámetros totales con 3B activos) y la recodifica en formatos de coma flotante en bloque propios del hardware Tensix.

El problema que resuelve es la portabilidad del modelo base a un stack hardware distinto del de NVIDIA: los pesos se empaquetan en `bfloat4_b` para los expertos enrutados y `bfloat8_b` para atención, entradas/salidas de Mamba-2 y el experto compartido, dejando el resto en bf16/float32. El resultado ocupa 19,533 GB empaquetado (frente a los 63,2 GB del repo completo) y mantiene una divergencia media de KL de 0,0328 respecto al BF16 original sobre 8.188 posiciones de texto en inglés y coreano.

Es relevante ahora porque permite desplegar un modelo MoE de 30B en NPUs Tenstorrent con una pérdida de fidelidad medida y publicada, algo poco habitual en cuantizaciones para hardware no convencional. La ficha se centra en esta distribución; los detalles de entrenamiento y benchmarks del modelo original no se incluyen en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida transformer + Mamba-2 con mezcla de expertos (MoE); implementación `NemotronHForCausalLM` en Transformers |
| Parametros totales | 30B (según denominación del modelo base) |
| Parametros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`) para expertos enrutados; BFP8 (`bfloat8_b`) para atención, entradas/salidas de Mamba-2 y experto compartido; resto en bf16/float32 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | OpenMDW-1.1 |
| Formato de pesos | safetensors (empaquetados para Tensix; scripts `pack_tensix.py` y `verify_grid.py`) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del modelo base Nemotron 3.5 Lightning 30B-A3B: un diseño híbrido que combina capas de atención con capas Mamba-2 y una mezcla de expertos con 30B parámetros totales y 3B activos por token. La model card de esta distribución menciona explícitamente capas `mixer.in_proj` (Mamba) y un experto compartido, coherente con un MoE con experto denso compartido. No se dispone de información sobre el número de tokens de entrenamiento, composición del dataset ni si hubo RLHF/DPO; esos datos corresponden al modelo base y no se incluyen aquí.

La innovación de esta distribución es el esquema de cuantización en coma flotante en bloque (block floating point) orientado al hardware Tensix: los expertos enrutados se almacenan en `bfloat4_b` (4 bits por valor con exponente compartido por bloque) y las partes más sensibles (atención, proyecciones de entrada/salida de Mamba-2 y experto compartido) en `bfloat8_b`. Los tensores MTP (multi-token prediction) opcionales se excluyen y `num_nextn_predict_layers` se fija a cero. Se incluye un mapa de cuantización (`quant4.json`) y un índice de safetensors que permite empaquetar matriz a matriz en `ttnn` con `ttnn.as_tensor`, verificando la ida y vuelta con `torch.equal`.

## Capacidades

- Generación de texto en seis idiomas (en, es, fr, de, it, ja) según los metadatos del modelo.
- Razonamiento y generación de código heredados del modelo base (no verificados en esta distribución).
- Ejecución sobre NPUs Tenstorrent Tensix mediante `tt-metal`/`ttnn` y `tt-forge`.
- Compatibilidad con Transformers 5.23.0 y su implementación nativa `NemotronHForCausalLM`.
- Empaquetado y verificación de pesos por matriz con las herramientas incluidas.
- No se documenta en la información disponible soporte de tool calling, agentes, visión ni audio para esta distribución.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: cargar los pesos `bfp4/` en una NPU Tensix para servir generación de texto sin depender de GPUs NVIDIA, usando `ttnn.as_tensor` con `ttnn.bfloat4_b` para los expertos.
- Validación de fidelidad de cuantización: comparar la salida del modelo empaquetado con el BF16 original usando la métrica KL publicada (0,0328) como referencia de aceptación en pipelines de QA de modelos.
- Investigación en cuantización de bajo bit: usar el mapa `quant4.json` y los scripts `pack_tensix.py`/`verify_grid.py` como base para estudiar el impacto de BFP4 en expertos frente a BFP8 en capas sensibles.
- Servicio multilingüe ligero: atender consultas en inglés, español, francés, alemán, italiano y japonés con un MoE de 3B activos, reduciendo coste de cómputo por token frente a un modelo denso de 30B.
- Prototipado en Transformers: usar la ruta `AutoModelForCausalLM` con `dtype="bfloat16"` y `device_map="auto"` para evaluar el modelo antes de portarlo al hardware Tensix.
- Benchmarking de hardware: medir latencia y throughput de un MoE de 30B en Tensix y compararlo con despliegues en GPU, usando el tamaño empaquetado (19,533 GB) como referencia de huella de memoria.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL respecto al BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| KL media a BF16 (Xylolabs BFP4) | 0,0328 |
| Posiciones evaluadas | 8.188 (WikiText-2 test y Wikipedia en coreano) |
| Tamano empaquetado | 19,533 GB |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Tensix (stack `tt-metal`, `ttnn`, `tt-forge`); no está pensado para GPU convencional en su forma empaquetada.
- Huella de pesos empaquetados: 19,533 GB en `bfp4/`; el repo completo ocupa 63,2 GB.
- Para la ruta Transformers se requiere cargar en bf16 (aproximadamente 60 GB de pesos), lo que exige GPU de gran memoria o `device_map="auto"` con offload.
- GPU recomendadas para la ruta Transformers: no disponible de forma explícita; por tamaño, A100/H100 de 80 GB o configuraciones multi-GPU.
- En consumer GPU: no cabe en bf16 en tarjetas de 24 GB; no se documenta una variante GGUF para llama.cpp/Ollama.
- Opciones de despliegue: Transformers 5.23.0 (`NemotronHForCausalLM`) y runtime Tensix (`ttnn`); no se mencionan vLLM, TGI ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este modelo (Xylolabs, Tensix) | 30B totales / 3B activos | no disponible | BFP4/BFP8 | OpenMDW-1.1 | Hugging Face, 149 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 | 30B totales / 3B activos | no disponible | BF16 | OpenMDW-1.1 | Hugging Face (modelo base) |
| Alternativas de mismo tamano | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La cuantización introduce degradación medible: KL media de 0,0328 frente a BF16; no es una copia exacta del modelo original.
- Los tensores MTP se eliminan y `num_nextn_predict_layers` se fija a cero, por lo que se pierde la capacidad de predicción multi-token del base.
- El modelo está orientado a Tensix; fuera de ese hardware la ruta práctica es Transformers en bf16, con el coste de memoria asociado.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad para esta distribución.
- Licencia OpenMDW-1.1: conviene revisar sus términos para uso comercial; las herramientas `pack_tensix.py` y `verify_grid.py` están bajo Apache 2.0.
- El repo tiene 0 likes y 149 descargas, lo que sugiere poca validación comunitaria; la fecha de creación (2026-11-13) y actualización (2026-12-06) son recientes.
- No hay información sobre longitud de contexto efectiva ni sobre rendimiento en tareas downstream.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de herramientas: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas (Apache 2.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix/blob/main/LICENSE
