# Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix

## Resumen

Gemma-4-26B-A4B-Tenstorrent-Tensix es una cuantización del modelo multimodal google/gemma-4-26B-A4B, adaptada específicamente para su ejecución sobre las NPU Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). El trabajo lo firma Xylolabs, que aplica su pipeline de cuantización por bloques en coma flotante (block-floating-point, BFP) mediante GPTQ, distribuyendo cada formato en su propia carpeta dentro del repositorio.

El modelo base es un transformer MoE de 26 000 millones de parámetros totales con 4 000 millones activos por token (de ahí el sufijo A4B), orientado a tareas image-text-to-text. Esta versión no modifica la arquitectura: reemplaza los pesos de atención, MLP y expertos enrutados por representaciones bfloat4_b o bfloat8_b, manteniendo el resto en bf16, y añade scripts de empaquetado y verificación para tt-metal/ttnn.

Su relevancia radica en que permite desplegar un modelo multimodal de gran tamaño sobre hardware de inferencia no-GPU con un coste de memoria muy reducido (15,3 GB en BFP4 y 27,5 GB en BFP8 empaquetados) y con una degradación de calidad medida en términos de divergencia KL frente a BF16 (0,04541 y 0,00268 respectivamente). Es una pieza pensada para entornos de producción sobre aceleradores Tenstorrent, no para inferencia estándar en GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (modelo base google/gemma-4-26B-A4B) |
| Parametros totales | 26 000 millones (según nomenclatura del modelo base) |
| Parametros activos | 4 000 millones por token (MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (bfloat4_b) y BFP8 (bfloat8_b) sobre atención, MLP y expertos enrutados; resto en bf16 |
| Idiomas soportados | no disponibles (la evaluación KL cubre inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetados para ttnn; incluye quant4.json, model.safetensors.index.json, pack_tensix.py, verify_grid.py) |

## Arquitectura y entrenamiento

El modelo base es un transformer con mezcla de expertos (MoE) de 26 000 millones de parámetros totales y 4 000 millones activos, según la nomenclatura del repositorio. La model card no detalla la composición del dataset de entrenamiento original, el número de tokens ni si hubo fases de RLHF o DPO; esa información corresponde al informe técnico Gemma 4 (arXiv:2607.02770), referenciado pero no reproducido en la ficha.

La innovación de esta versión es el pipeline de cuantización de Xylolabs (tensix-bfp-gptq), que aplica GPTQ con formatos block-floating-point nativos del hardware Tensix: bfloat4_b y bfloat8_b. Cada carpeta del repositorio contiene un fichero quant4.json que describe el formato aplicado a cada capa, un índice de safetensors y scripts para empaquetar las matrices en ttnn (pack_tensix.py) y verificar la reconstrucción (verify_grid.py, con opción --device para round-trip sobre el acelerador). La calidad se mide con divergencia KL sobre 8 184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto autoregresiva: el modelo es la versión preentrenada, continúa texto y no incluye plantilla de chat.
- Procesamiento image-text-to-text (pipeline declarado), heredado del modelo base multimodal.
- Razonamiento y matemáticas: capacidades propias de Gemma 4, no verificadas en esta ficha.
- Generación de código: no documentada explícitamente en la model card.
- Tool calling / function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: la evaluación KL incluye inglés y coreano; el resto de idiomas no está documentado.
- Modo thinking: no disponible en la información proporcionada.
- Ejecución sobre NPU Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.

## Casos de uso

- Despliegue en infraestructura Tenstorrent: cargar la carpeta bfp8 o bfp4 en un acelerador Wormhole o Blackhole usando tt-metal/ttnn, con el entry de configuración de formato indicado en la model card, para servir inferencia sin GPU.
- Prototipado de modelos multimodales en hardware no-CUDA: usar el pipeline image-text-to-text sobre NPU para experimentar con entrada de imagen y texto en entornos con restricciones de suministro de GPU.
- Evaluación de cuantización BFP: comparar la degradación KL de BFP4 (0,04541) frente a BFP8 (0,00268) sobre textos en inglés y coreano para decidir el formato según el presupuesto de memoria (15,3 GB frente a 27,5 GB).
- Investigación en eficiencia de memoria: estudiar cómo se comporta un MoE de 26B con 4B activos cuando atención, MLP y expertos enrutados se almacenan en bfloat4_b/bfloat8_b y el resto en bf16.
- Generación de texto en lote sobre NPU: usar el modelo preentrenado para continuación de texto en pipelines internos, sin necesidad de plantilla de chat.
- Validación de pipelines de empaquetado: ejecutar pack_tensix.py y verify_grid.py (con --device) para verificar la integridad de los pesos antes de desplegar en producción.
- Benchmarking de hardware: medir latencia y throughput de un MoE multimodal sobre Tensix frente a alternativas en GPU, usando la métrica KL como control de calidad.

## Benchmarks y rendimiento

| Formato | Tamano empaquetado (GB) | KL media vs BF16 |
|---|---|---|
| Xylolabs BFP4 | 15,271 | 0,04541 |
| Xylolabs BFP8 | 27,513 | 0,00268 |

La KL se calcula sobre 8 184 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de 1,5 veces la referencia Q4_K_M. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent (Wormhole, Blackhole), no GPU.
- Memoria: 15,3 GB para BFP4 y 27,5 GB para BFP8 (tamaños empaquetados); el repo completo ocupa 102,1 GB.
- GPU consumer: no aplica; el modelo está empaquetado para ttnn y no está pensado para inferencia CUDA.
- Despliegue: tt-metal/ttnn con el entry de configuración `{"default": {"attention": "bfp8", "shared_mlp": "bfp8", "experts": "bfp8"}}` (o el formato correspondiente).
- Herramientas incluidas: pack_tensix.py, verify_grid.py, quant4.json, model.safetensors.index.json.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B-Tenstorrent-Tensix (BFP4/BFP8) | 26B totales / 4B activos | no disponible | safetensors empaquetado para ttnn | Apache 2.0 | Hugging Face, 251 descargas |
| google/gemma-4-26B-A4B (base) | 26B totales / 4B activos | no disponible | safetensors bf16 | Apache 2.0 | Hugging Face |
| Referencia Q4_K_M (mencionada en la model card) | no disponible | no disponible | cuantización GGUF | no disponible | no disponible |

No se dispone de datos de rendimiento comparativo con otras alternativas en la información proporcionada.

## Limitaciones y advertencias

- Es un modelo preentrenado: no incluye plantilla de chat ni ajuste por instrucciones; no debe usarse directamente como asistente conversacional.
- Degradación de calidad medible: BFP4 presenta una KL media de 0,04541 frente a BF16, notablemente superior a la de BFP8 (0,00268); elegir BFP4 implica asumir mayor pérdida de fidelidad.
- La evaluación de calidad solo cubre inglés y coreano; el comportamiento en otros idiomas no está documentado.
- Dependencia de hardware específico: requiere NPU Tensix y el stack tt-metal/ttnn; no es ejecutable en GPU estándar sin reconversión.
- Riesgo de alucinación: no evaluado en la información proporcionada.
- Sesgos: no documentados en la model card.
- Licencia Apache 2.0, compatible con uso comercial, pero conviene revisar el fichero NOTICE por los cambios respecto al modelo base.
- El repositorio es grande (102,1 GB) porque incluye ambos formatos; descargar solo la carpeta necesaria con `--include`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Informe técnico Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos: BENCHMARKS.md dentro del repositorio de Hugging Face
