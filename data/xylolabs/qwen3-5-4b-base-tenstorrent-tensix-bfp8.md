# Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8

## Resumen

Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8 es una cuantización del modelo base Qwen/Qwen3.5-4B-Base, publicada por Xylolabs y optimizada para su ejecución sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole, a través del stack tt-metal/ttnn). El modelo original, desarrollado por el equipo Qwen de Alibaba, es un transformer multimodal de tipo image-text-to-text con aproximadamente 5.295 millones de parámetros totales según los pesos en safetensors, y esta variante redistribuye esos pesos en formatos de bloque de coma flotante (BFP4 y BFP8) para aprovechar el soporte nativo de Tensix.

La contribución de Xylolabs no es un nuevo modelo, sino una herramienta de despliegue: convierte los tensores de atención, MLP y DeltaNet a `bfloat8_b` o `bfloat4_b`, manteniendo el resto en bf16/float32, y empaqueta cada formato en su propia carpeta (`bfp4/`, `bfp8/`) junto con scripts de verificación (`pack_tensix.py`, `verify_grid.py`). Se distribuye bajo licencia Apache 2.0, la misma del modelo base.

Es relevante ahora porque el ecosistema de NPUs abiertas (Tenstorrent) necesita pesos pre-cuantizados que respeten las restricciones de layout TILE y los tipos de bloque del hardware; este repositorio ofrece dos niveles de compresión con métricas de divergencia KL publicadas frente a BF16, lo que permite evaluar el compromiso calidad/tamaño antes de desplegar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con atención, MLP y capas DeltaNet; pesos en block floating point para Tensix |
| Parametros totales | 5.295.564.288 (~5,3 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP8 (`bfloat8_b` en atención, DeltaNet y MLP) y BFP4 (`bfloat4_b` en atención, MLP y DeltaNet a/b en bfloat8_b); resto en bf16/float32 |
| Idiomas soportados | no disponible (el cálculo de KL usa texto en inglés y coreano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (empaquetado para ttnn/Tensix), con `quant4.json` y `model.safetensors.index.json` |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.5-4B-Base, un transformer multimodal preentrenado (no instruction-tuned) que combina capas de atención estándar con bloques DeltaNet, una variante de atención lineal/estado recurrente que reduce el coste de contexto largo. La model card upstream menciona avances en aprendizaje multimodal, eficiencia arquitectónica y escalado de reinforcement learning, aunque no detalla el número de tokens de entrenamiento ni la composición del dataset en la información disponible. El tokenizador conserva la plantilla de chat del modelo base y los tokens de control (`<|im_start|>`, `<|im_end|>`) fueron entrenados para permitir PEFT tipo LoRA sin reentrenar embeddings, lo que resulta relevante dada la amplitud del vocabulario.

La variante de Xylolabs no reentrena: aplica cuantización de bloque (block floating point, BFP) con un esquema tipo GPTQ (repo `tensix-bfp-gptq`). En BFP8 se cuantizan a `bfloat8_b` atención, DeltaNet y MLP; en BFP4 se cuantizan a `bfloat4_b` atención y MLP, mientras que las proyecciones a/b de DeltaNet se mantienen en `bfloat8_b` por sensibilidad numérica. La evaluación de calidad usa divergencia KL media sobre 8.188 posiciones de texto en inglés y coreano (WikiText-2 test y Wikipedia en coreano), con un límite de 1,5 veces la referencia Q4_K_M.

## Capacidades

- Generación de texto autoregresiva (modelo base: continúa texto, no sigue instrucciones de forma nativa).
- Procesamiento multimodal image-text-to-text según el pipeline declarado.
- Razonamiento y matemáticas heredados del modelo base (sin datos de benchmark en esta ficha).
- Capacidades multilingües del modelo base (el autor solo valida KL en inglés y coreano).
- Soporte de plantilla de chat y tokens de control para fine-tuning con LoRA/PEFT.
- Ejecución en NPUs Tenstorrent (Wormhole, Blackhole) mediante ttnn, con verificación round-trip de tensores.
- No se documenta tool calling, function calling ni modo thinking en la información proporcionada.

## Casos de uso

- Fine-tuning con LoRA sobre NPU: el modelo base incluye tokens de control entrenados para PEFT, y esta variante permite ajustar directamente sobre Tensix sin reentrenar embeddings.
- Investigación en cuantización de bloque: comparar BFP4 (KL 0,03398) frente a BFP8 (KL 0,00072) para estudiar el impacto de la precisión en capas DeltaNet y MLP.
- Despliegue en hardware Tenstorrent: usar `bfp8/` cuando se requiera fidelidad cercana a BF16 y `bfp4/` cuando el presupuesto de DRAM (3,283 GB empaquetados frente a 5,065 GB) sea el factor limitante.
- Experimentos de aprendizaje en contexto: al ser un modelo base, sirve para evaluar few-shot prompting sin sesgo de alineación.
- Validación de pipelines ttnn: los scripts `pack_tensix.py` y `verify_grid.py` permiten comprobar que el empaquetado de matrices respeta el layout TILE y los tipos `bfloat8_b`/`bfloat4_b`.
- Prototipado multimodal en entornos de investigación: el pipeline image-text-to-text permite explorar tareas visión-lenguaje con un modelo de ~5,3 mil millones de parámetros.
- Evaluación de degradación por cuantización en texto multilingüe: el conjunto de validación KL (inglés y coreano) sirve como referencia reproducible.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 3,283 | 5,065 |
| KL media frente a BF16 | 0,03398 | 0,00072 |
| Cobertura de evaluacion | 8.188 posiciones (WikiText-2 test + Wikipedia coreano) | 8.188 posiciones (WikiText-2 test + Wikipedia coreano) |
| Limite de referencia | 1,5x Q4_K_M | 1,5x Q4_K_M |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor remite a `BENCHMARKS.md` para la comparación completa, no incluida en esta ficha.

## Requisitos de hardware

- VRAM/DRAM: BFP8 ocupa 5,065 GB empaquetados; BFP4 ocupa 3,283 GB. El repo completo pesa 17,7 GB.
- Hardware objetivo: NPUs Tenstorrent Wormhole y Blackhole con soporte tt-metal/ttnn; no está pensado para GPU convencional, aunque los pesos safetensors pueden cargarse con Transformers en bf16.
- GPU de consumo: no aplica como destino principal; en GPU requeriría al menos ~11 GB en bf16 (5,3 mil millones de parámetros) y podría caber en una RTX 4090 de 24 GB, pero sin las ventajas de Tensix.
- Despliegue: ttnn (nativo), Transformers con `device_map="auto"` para pruebas, y potencialmente vLLM/SGLang según la model card upstream del modelo base.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8 (este) | ~5,3 mil millones | no disponible | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face, 194 descargas |
| Qwen/Qwen3.5-4B-Base | ~5,3 mil millones | no disponible | BF16 (original) | Apache 2.0 | Hugging Face (upstream) |
| Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP4 | ~5,3 mil millones | no disponible | BFP4 | Apache 2.0 | Repo fusionado en este mismo repositorio desde 2026-11-27 |

No se dispone de datos de benchmarks comparativos con otros modelos de la misma categoría en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base, no instruction-tuned: no sigue instrucciones de forma fiable y puede producir continuaciones incoherentes en uso conversacional directo.
- La cuantización BFP4 introduce una KL media de 0,03398 frente a BF16, sustancialmente mayor que la de BFP8 (0,00072); puede degradar tareas sensibles a precisión numérica.
- La validación de calidad solo cubre inglés y coreano; el comportamiento en castellano no está verificado por el autor.
- No se documentan sesgos, tasas de alucinación ni evaluaciones de seguridad en la información disponible.
- El destino principal es hardware Tenstorrent; el rendimiento en GPU no está caracterizado y puede diferir del esperado para el modelo base.
- Licencia Apache 2.0 permite uso comercial, pero se debe conservar el aviso `NOTICE` con los cambios realizados por Xylolabs.
- El repositorio fusiona BFP4 y BFP8; descargar la carpeta correcta (`bfp4/` o `bfp8/`) para evitar mezclar formatos.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/Xylolabs/Qwen3.5-4B-Base-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B-Base
- Repositorio de código tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- README upstream (commit fijado): https://huggingface.co/Qwen/Qwen3.5-4B-Base/blob/1001bb4d826a52d1f399e183466143f4da7b741b/README.md
- Qwen Chat: https://chat.qwen.ai
- BENCHMARKS.md (referenciado en la model card, no incluido en esta ficha): ./BENCHMARKS.md
