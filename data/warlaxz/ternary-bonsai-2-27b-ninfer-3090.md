# WarlaxZ/Ternary-Bonsai-2-27B-NInfer-3090

## Resumen

Ternary Bonsai 2.5 27B es un modelo multimodal de tipo imagen-texto-a-texto derivado de Qwen3.8-27B y distribuido por Prism ML en formato ternario. Sus pesos se codifican con valores {-1, 0, +1} acompañados de una escala FP16 por cada 128 pesos, lo que resulta en 2,125 bits por peso. WarlaxZ publica en este repositorio una conversión de ese modelo al formato nativo `.ninfer`, orientada específicamente a su ejecución en GPUs de consumo y de generación anterior, como la RTX 3090 y la Tesla V100.

El artefacto no es un checkpoint de Transformers, ni una distribución de safetensors, ni un fichero GGUF: se trata de un contenedor binario propio que requiere los ejecutables del fork [ashalliants/ninfer-3090](https://github.com/ashalliants/ninfer-3090). Incluye la torre de texto, la torre de visión de Qwen3.8-27B, una cabeza MTP, un adaptador DFlash2 y una cabeza de propuesta de 131.072 tokens. El fichero principal pesa 8,87 GiB, lo que permite mantener en memoria un modelo nominal de 27.000 millones de parámetros en una sola GPU de 24 GB.

La relevancia actual del proyecto radica en la compresión extrema: la cuantización ternaria reduce el peso de los pesos en más de un orden de magnitud respecto a FP16, y el fork añade kernels específicos (prefill ternario sobre cuBLAS FP16 y decodificación con `dp4a` nativo) que recuperan velocidad en hardware sin instrucciones INT8 de tensor core, como Volta. La licencia Apache 2.0 facilita su adopción comercial, aunque el ecosistema de herramientas es todavía muy reducido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal `Qwen3_5ForCausalLM` (torre de texto + torre de visión) |
| Parametros totales | 27B (nominales; el artefacto almacenado pesa 8,87 GiB por la cuantización ternaria) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Ternaria `t2_g128_fp16` (2,125 bits por peso, escala FP16 por cada 128 pesos); adaptador DFlash2 en Q4; cabeza de propuesta en codificación propia sin pérdida |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (contenedor binario nativo, versión 3; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento

El modelo base es Ternary Bonsai 2.5 27B de Prism ML, un build ternario de Qwen3.8-27B. La torre de texto se importa desde el GGUF `PQ2_0` de Prism sin redondeo: todas las proyecciones de texto, salvo los controles A/B de GDN, la cabeza de salida y la tabla de tokens, se almacenan como `t2_g128_fp16`. Los pesos vienen rotados con Hadamard en el checkpoint, de modo que el runtime rota las activaciones correspondientes fusionándolas en las operaciones que las producen. La receta de conversión deshace las convenciones del exportador de llama.cpp (orden de value-head en GDN, normas `1 + w`, `ssm_a`).

El artefacto incorpora además la torre de visión de Qwen3.8-27B con sus recursos de frontend, una cabeza MTP y un adaptador DFlash2 entrenados por ProCreations contra Bonsai 2, y una cabeza de propuesta con las filas de los 131.072 tokens más frecuentes de la cabeza de salida ternaria. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni las fases de RLHF o DPO aplicadas al modelo original.

## Capacidades

- Generación de texto conversacional multi-turno.
- Procesamiento de imagen y texto combinados (pipeline `image-text-to-text`).
- Decodificación especulativa mediante cabeza MTP y adaptador DFlash2, con aceptación medida del 75-78 % y 3,24-3,32 tokens por ronda en Tesla V100.
- Cabeza de propuesta opcional (`--lm-head-draft`) para acelerar la decodificación, aunque en RTX 3090 no mostró diferencia medible.
- Soporte de cuantización de caché KV a INT8 (`--kv-dtype int8`).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Despliegue de un modelo de 27B en una única RTX 3090 de 24 GB: el artefacto de 8,87 GiB deja espacio para caché KV en INT8 y permite ejecutar un modelo de gran tamaño en hardware de consumo, algo inviable con pesos FP16.
- Procesamiento de documentos con imagen y texto: la torre de visión integrada permite tareas de image-text-to-text en el mismo contenedor, útil para extracción de información de capturas, formularios o gráficos.
- Servicio conversacional de baja latencia en V100: con MTP y 3 borradores se alcanzan 112,8 tok/s de decodificación en una V100-PCIE-32GB, adecuado para asistentes interactivos.
- Reutilización de infraestructura Volta: el fork mantiene operativa una GPU de generación anterior (sm_70) mediante prefill ternario sobre cuBLAS FP16 y decodificación `dp4a`, lo que permite alargar la vida útil de clústeres existentes.
- Investigación en cuantización extrema: el par de artefactos (Bonsai 2 y 2.5 con la misma arquitectura y formatos) sirve para estudiar el impacto de la cuantización ternaria en calidad y velocidad con cabezas de borrador comparables.
- Evaluación de decodificación especulativa: las mediciones publicadas de aceptación y tokens por ronda con MTP y DFlash2 permiten comparar estrategias de drafting en hardware sin tensor cores INT8.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la información disponible. Los únicos datos numéricos son de rendimiento en inferencia:

| Medición | Tesla V100 (build nuevo) | Tesla V100 (build anterior) |
|---|---:|---:|
| Prefill 1.024 tokens | 1.095 tok/s | 325 tok/s |
| Prefill 4.096 tokens | 1.068 tok/s | 321 tok/s |
| Prefill 16.384 tokens | 979 tok/s | 311 tok/s |
| Decode MTP 3 borradores | 112,8 tok/s (78 % aceptación, 3,32/ronada) | 85,1 tok/s (75 %, 3,24) |
| Decode simple | 67,6 tok/s | 34,0 tok/s |
| Decode DFlash2 7 borradores | no ejecutado | 56,0 tok/s (22 %, 2,50) |

En RTX 3090 solo hay mediciones del artefacto anterior (Bonsai 2), no de 2.5.

## Requisitos de hardware

- VRAM estimada: 8,87 GiB para los pesos; el resto de los 24 GB de una RTX 3090 queda para caché KV INT8 y buffers de activaciones.
- GPU recomendadas: Tesla V100-PCIE-32GB (sm_70) y RTX 3090 (24 GB), las dos plataformas para las que se publican builds y mediciones.
- Cabe en GPU de consumo: sí, en RTX 3090 de 24 GB; no hay datos para GPUs con menos VRAM.
- Opciones de despliegue: exclusivamente el fork `ashalliants/ninfer-3090` con sus ejecutables (`ninfer_bench`, `download-model`); no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 112,8 tok/s de decodificación con MTP en V100; 67,6 tok/s en decodificación simple; prefill de 979-1.095 tok/s según longitud. En RTX 3090 no hay mediciones de 2.5.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Formato |
|---|---|---|---|---|---|
| Ternary Bonsai 2.5 27B (NInfer) | 27B | no disponible | Ternaria 2,125 bits | Apache 2.0 | `.ninfer` |
| Ternary Bonsai 2 27B (NInfer, revisión anterior) | 27B | no disponible | Ternaria 2,125 bits | Apache 2.0 | `.ninfer` |
| Ternary Bonsai 2.5 27B GGUF (Prism ML) | 27B | no disponible | Ternaria PQ2_0 | Apache 2.0 | GGUF |
| Qwen3.8-27B (modelo original) | 27B | no disponible | FP16/BF16 | no disponible | safetensors |

No se dispone de datos de rendimiento comparables entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El artefacto solo funciona con los ejecutables del fork `ashalliants/ninfer-3090`; builds anteriores lo rechazan al arrancar porque no reconocen el formato `t2_g128_fp16`.
- No es un checkpoint de Transformers ni un GGUF: no se puede cargar con las herramientas habituales del ecosistema.
- Las mediciones de RTX 3090 corresponden al artefacto anterior (Bonsai 2), no a 2.5, y son de una sola tarjeta y pocos prompts; deben tratarse como indicativas.
- El adaptador DFlash2 se entrenó contra Bonsai 2, no contra 2.5; en V100 la cabeza MTP de ProCreations rinde mejor que la incluida por Prism (75 % frente a 48 % de aceptación).
- La cabeza de propuesta no mostró mejora de velocidad en RTX 3090 y es opcional.
- No hay información sobre sesgos, riesgo de alucinación, cobertura idiomática ni longitud de contexto.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.8-27B y del GGUF de Prism ML antes de producción.
- El repositorio se actualizó el 2026-11-30; scripts antiguos de `download-model` fijan la revisión `983a9be2` del artefacto Bonsai 2.

## Enlaces

- [WarlaxZ/Ternary-Bonsai-2-27B-NInfer-3090 en Hugging Face](https://huggingface.co/WarlaxZ/Ternary-Bonsai-2-27B-NInfer-3090)
- [Repositorio del fork NInfer para RTX 3090](https://github.com/ashalliants/ninfer-3090)
- [Modelo base: prism-ml/Ternary-Bonsai-2.5-27B-GGUF](https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF)
- [Qwen3.8-27B](https://huggingface.co/Qwen/Qwen3.8-27B)
- [Cabeza MTP de ProCreations](https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-MTP)
- [Adaptador DFlash2 de ProCreations](https://huggingface.co/ProCreations/Ternary-Bonsai-2-27B-DFlash2)
- [Revisión anterior del artefacto Bonsai 2 (983a9be2)](https://huggingface.co/WarlaxZ/Ternary-Bonsai-2-27B-NInfer-3090/tree/983a9be22f3623f3a2799655741d2a92db86d37d)
