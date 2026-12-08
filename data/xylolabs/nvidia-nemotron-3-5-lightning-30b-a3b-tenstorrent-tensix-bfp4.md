# Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4

## Resumen

NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4 es una cuantización del modelo base nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16, publicada por Xylolabs y optimizada específicamente para su ejecución sobre aceleradores NPU de Tenstorrent con arquitectura Tensix. El modelo conserva la topología Mixture-of-Experts (MoE) del original, con 31.577.940.288 parámetros totales y 3.000 millones de parámetros activos por token, lo que lo sitúa en la categoría de modelos de razonamiento eficientes en cómputo.

La contribución principal de esta ficha no es el modelo en sí, sino el pipeline de cuantización block-floating-point (BFP) desarrollado por Xylolabs a través de su herramienta tensix-bfp-gptq v0.1.0. Los pesos se empaquetan en formatos nativos de Tenstorrent (bfloat4_b para expertos enrutados y bfloat8_b para atención, Mamba-2 y experto compartido), lo que reduce el tamaño del repositorio a 19.533 GB empaquetados frente a los 63,2 GB del repo completo, manteniendo una divergencia KL media de 0,0328 respecto al modelo BF16 de referencia.

El modelo es relevante para desarrolladores que despliegan inferencia en hardware Tenstorrent (Grayskull, Wormhole, Blackhole) y necesitan un LLM de 30B con ventana de contexto amplia y capacidades multilingües (inglés, español, francés, alemán, italiano y japonés) sin depender de GPUs NVIDIA. La licencia OpenMDW-1.1 permite uso comercial bajo los términos del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido con Mixture-of-Experts (MoE) y capas Mamba-2 (NemotronHForCausalLM) |
| Parametros totales | 31.577.940.288 |
| Parametros activos | 3.000 millones (aproximado, según nomenclatura A3B) |
| Longitud de contexto | no disponible en la información proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b para expertos enrutados), BFP8 (bfloat8_b para atención, Mamba-2 in/out y experto compartido), resto bf16/float32 |
| Idiomas soportados | en, es, fr, de, it, ja |
| Licencia | openmdw-1.1 |
| Formato de pesos | safetensors (carpeta `bfp4/`), empaquetado para ttnn/Tensix |
| Tamano empaquetado | 19.533 GB (carpeta bfp4) |
| Modelo base | nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 |
| Version de transformers | 5.23.0 (con NemotronHForCausalLM) |
| Hardware objetivo | Tenstorrent Tensix NPU (tt-metal, ttnn, tt-forge) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura híbrida NemotronH que combina capas de atención con capas de espacio de estados (Mamba-2), organizadas en un esquema Mixture-of-Experts con 30B parámetros totales y aproximadamente 3B activos por token. Esta combinación busca reducir el coste computacional de la inferencia manteniendo la calidad de un modelo denso de mayor tamaño. La model card del autor de la cuantización no detalla la composición del dataset de entrenamiento ni las fases de RLHF/DPO del modelo original; esa información correspondería a la ficha de nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16.

La innovación técnica de esta publicación es el pipeline de cuantización block-floating-point específico para Tensix. Los expertos enrutados se cuantizan a bfloat4_b (4 bits con exponente compartido por bloque), mientras que las proyecciones de atención, las entradas/salidas de Mamba-2 y el experto compartido se mantienen en bfloat8_b; el resto de tensores permanece en bf16 o float32. Los tensores MTP (multi-token prediction) opcionales se excluyen y `num_nextn_predict_layers` se fija a cero. El autor reporta una KL media de 0,0328 frente al BF16 sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano).

## Capacidades

- Generación de texto autoregresiva con plantilla de chat (`apply_chat_template`).
- Razonamiento y respuesta a preguntas en seis idiomas: inglés, español, francés, alemán, italiano y japonés.
- Capacidades heredadas del modelo base Nemotron 3.5 Lightning (razonamiento, código, matemáticas), aunque la model card de esta cuantización no las detalla explícitamente.
- Ejecución nativa en NPU Tenstorrent mediante ttnn, con empaquetado de matrices en `bfloat4_b` y `bfloat8_b`.
- Compatibilidad con Transformers 5.23.0 y su implementación `NemotronHForCausalLM`.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la información proporcionada.
- Modo thinking explícito, visión o audio: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: despliegue del modelo en aceleradores Grayskull, Wormhole o Blackhole usando tt-metal y ttnn, aprovechando el empaquetado BFP4 para reducir el uso de DRAM del dispositivo.
- Servicio multilingüe en producción: atención al cliente en español, francés, alemán, italiano o japonés con un único modelo, sin necesidad de instanciar variantes por idioma.
- Generación de texto en entornos con restricciones de memoria: el formato BFP4 (19,5 GB empaquetados frente a 63,2 GB del repo completo) permite cargar el modelo en NPUs con DRAM limitada donde un BF16 no cabría.
- Investigación en cuantización block-floating-point: uso del pipeline tensix-bfp-gptq como referencia para reproducir la metodología y comparar la divergencia KL con otras técnicas (GPTQ, AWQ, RTN).
- Prototipado de asistentes conversacionales: integración vía `AutoModelForCausalLM` de Transformers con plantilla de chat, adecuada para pruebas de concepto antes de migrar al backend ttnn.
- Validación de portabilidad de modelos NVIDIA a Tenstorrent: el repo incluye `pack_tensix.py` y `verify_grid.py` para verificar el round-trip de los pesos empaquetados, útil en pipelines de CI de hardware heterogéneo.
- Evaluación de degradación por cuantización: la métrica KL de 0,0328 sobre WikiText-2 y Wikipedia coreana sirve como referencia para decidir si el modelo es apto para tareas sensibles a la fidelidad.

## Benchmarks y rendimiento

La model card solo publica la divergencia KL respecto al BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.).

| Metrica | Valor |
|---|---|
| KL media vs BF16 | 0,0328 |
| Posiciones evaluadas | 8.188 |
| Corpus de evaluacion | WikiText-2 test (inglés) + Wikipedia coreana |
| Tamano empaquetado (bfp4) | 19.533 GB |
| Tamano repo completo | 63,2 GB |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tenstorrent con arquitectura Tensix (Grayskull, Wormhole o Blackhole), no GPUs convencionales.
- VRAM/DRAM estimada: los pesos empaquetados ocupan 19.533 GB, por lo que se necesita un dispositivo Tensix con al menos ~20 GB de DRAM libre, más espacio para caché KV y activaciones.
- GPU consumer: no aplica; el formato bfloat4_b/bfloat8_b es específico de ttnn y no se ejecuta en CUDA sin conversión previa.
- Despliegue en GPU: es posible cargar la carpeta `bfp4/` con Transformers en `dtype="bfloat16"` y `device_map="auto"`, pero en ese caso se pierde la ventaja del formato empaquetado y se requiere memoria equivalente a un modelo de 30B en bf16 (~63 GB).
- Opciones de despliegue: Transformers 5.23.0 (con NemotronHForCausalLM), tt-metal/ttnn, tt-forge. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4 (esta ficha) | 31,58B | ~3B | no disponible | openmdw-1.1 | Hugging Face, 149 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16 (base) | 31,58B | ~3B | no disponible | openmdw-1.1 | Hugging Face (oficial NVIDIA) |
| Alternativas MoE de ~30B con ~3B activos | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento frente a alternativas de la misma categoría.

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia KL media de 0,0328 frente al BF16; en tareas de alta precisión (código, matemáticas, extracción estructurada) puede degradar la calidad respecto al modelo original.
- El formato bfloat4_b/bfloat8_b es propietario de Tenstorrent (ttnn); no es portable a GPUs NVIDIA/AMD sin conversión y reempaquetado.
- Los tensores MTP están excluidos y `num_nextn_predict_layers` es cero, por lo que no se puede usar decodificación multi-token especulativa con este checkpoint.
- La model card no documenta sesgos, alineación ni filtros de seguridad del modelo base; se heredan los del original Nemotron 3.5 Lightning.
- Riesgo de alucinación: inherente al modelo base; no se han publicado evaluaciones de factualidad en esta ficha.
- Idiomas: solo se declaran seis (en, es, fr, de, it, ja); el resto no está soportado oficialmente.
- Licencia OpenMDW-1.1: permite uso comercial bajo los términos del modelo base, pero es necesario revisar `LICENSE` y `NOTICE` para obligaciones de atribución.
- El repo tiene 0 likes y 149 descargas en el momento de la consulta; no hay evidencia de adopción en producción.
- La fecha de creación (2026-11-13) y actualización (2026-12-08) son futuras respecto a la fecha habitual de referencia; verificar la vigencia de los enlaces.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-BF16
- Repositorio de código (tensix-bfp-gptq v0.1.0): https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0
- Herramientas de empaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq/tree/v0.1.0/tools
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks detallados: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/NVIDIA-Nemotron-3.5-Lightning-30B-A3B-Tenstorrent-Tensix-BFP4/blob/main/LICENSE
