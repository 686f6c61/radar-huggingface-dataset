# unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit

## Resumen

Qwen4-35B-A3B es un modelo de lenguaje causal con codificador de vision desarrollado por Qwen (Alibaba), publicado como parte de la serie abierta Qwen4. Se trata de un modelo Mixture-of-Experts (MoE) muy disperso: 35.000 millones de parametros totales con solo 3.000 millones activos por token, a los que se suman 20.000 millones de parametros de embeddings n-grama y 2.000 millones de un modulo MTP (multi-token prediction). Su arquitectura hibrida combina atencion lineal (Gated DeltaNet) con atencion dispersa (Qwen Sparse Attention), lo que le permite una ventana de contexto nativa de 1.000.000 de tokens con una huella de cache muy reducida.

La ficha corresponde a la variante cuantizada en 4 bits publicada por Unsloth (`unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit`), pensada para fine-tuning con bitsandbytes y para ejecucion en GPU de consumo. El repositorio ocupa 45,4 GB frente a los 113,7 GB de la version BF16, con una perdida de calidad medida de PPL 8,571 frente a 8,537 en WikiText-2 y un acuerdo top-1 del 89,0 %. Es relevante ahora porque permite afinar y desplegar localmente un modelo de 35B con capacidades de vision y agentes de largo horizonte en hardware modesto (incluso T4).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal con vision encoder: Gated DeltaNet (atencion lineal) + Qwen Sparse Attention, con MoE y embeddings n-grama |
| Parametros totales | 35B en el LM + 20B de embeddings n-grama + 2B de MTP |
| Parametros activos | 3B |
| Longitud de contexto | 1.000.000 de tokens (nativa) |
| Tipos de cuantizacion | bnb-4bit (expertos enrutados en NF4, tabla n-grama en FP8, resto en BF16); disponibles GGUF, NF4, FP8 y BF16 en otros repositorios de Unsloth |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (Transformers); GGUF y FP8 en repositorios separados |
| Dimension oculta | 2048 |
| Numero de capas | 40 |
| Vocabulario | 248.320 tokens (padded) |
| Embeddings n-grama | 10.000.000 (bigramas/trigramas en la capa 2) |
| Cabezas de atencion lineal | 32 para V y 16 para QK, dimension 128 |
| Layout de capas | 10 x (3 x (Gated DeltaNet -> MoE) -> 1 x (Qwen Sparse Attention -> MoE)) |
| Tamano del repositorio | 45,4 GB (frente a 113,7 GB en BF16) |
| Pipeline | image-text-to-text |

## Arquitectura y entrenamiento

El modelo emplea un diseno hibrido de atencion: bloques de Gated DeltaNet (atencion lineal con 32 cabezas para V y 16 para QK, dimension 128) intercalados con bloques de Qwen Sparse Attention, organizados en 10 repeticiones de 3 bloques DeltaNet mas 1 bloque de atencion dispersa. Cada bloque de atencion va seguido de una capa MoE. Ademas incorpora una tabla de embeddings n-grama de 10 millones de entradas (bigramas y trigramas) en la capa 2, que mejora la calidad sin coste adicional de computo ni memoria de acelerador, y un modulo MTP de 2B para decodificacion especulativa. El contexto nativo alcanza 1.000.000 de tokens gracias a la reduccion drastica del cache de atencion.

El modelo se somete a pre-entrenamiento y post-entrenamiento. La model card menciona mejoras en eficiencia de tokens (menos rondas de interaccion y razonamiento mas conciso por nivel de esfuerzo) y en capacidades agenticas de largo horizonte, pero no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon RLHF o DPO. En la variante de Unsloth, los expertos enrutados se almacenan en NF4, la tabla n-grama en FP8 (formato de almacenamiento, por lo que funciona en GPU sin soporte FP8 como la T4) y el resto en BF16.

## Capacidades

- Generacion de texto y razonamiento en modo "think" (etiquetas think) con niveles de esfuerzo diferenciados.
- Codigo, matematicas y tareas de conocimiento general.
- Vision: pipeline image-text-to-text, con codificador de vision integrado.
- Tool calling y function calling, con herramientas integradas en el servicio oficial Qwen Cloud.
- Agentes de largo horizonte y razonamiento multi-paso, orientado a tareas de conocimiento prolongadas.
- Desarrollo frontend, modelado 3D y desarrollo de videojuegos con herramientas profesionales.
- Contexto de hasta 1.000.000 de tokens para documentos extensos y conversaciones largas.
- Compatibilidad con Transformers, vLLM, SGLang y TokenSpeed.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Atencion al cliente automatizada: con 1.000.000 de tokens de contexto puede mantener conversaciones multi-turno con historial extenso y documentacion de producto sin truncar.
- Agentes autonomos de largo horizonte: tareas de conocimiento que requieren decenas de pasos, con tool calling y razonamiento multi-paso, aprovechando el bajo coste por token de los 3B activos.
- Generacion de codigo en produccion: integracion en pipelines de CI/CD mediante function calling para revision de codigo, generacion de tests y refactorizacion.
- Analisis de documentos e imagenes: al ser image-text-to-text, permite extraer informacion de capturas, diagramas y PDF renderizados junto con texto largo.
- Fine-tuning local en GPU de consumo: la cuantizacion bnb-4bit de Unsloth permite afinar el modelo en una T4 de Colab o en 2x T4 de Kaggle con offload automatico de capas.
- Asistente de desarrollo de interfaces y 3D: generacion de codigo frontend y de herramientas de modelado o videojuegos, escenario destacado en la model card.
- Despliegue self-hosted con vLLM o SGLang: inferencia compatible con endpoints OpenAI para entornos con requisitos de privacidad.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Perplejidad WikiText-2 (bnb-4bit) | 8,571 |
| Perplejidad WikiText-2 (BF16) | 8,537 |
| KLD medio frente a BF16 | 0,078 |
| Acuerdo top-1 frente a BF16 | 89,0 % |

La model card indica que la KLD es aproximadamente la mitad que la obtenida cuantizando todas las capas lineales al vuelo. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio bnb-4bit ocupa 45,4 GB, por lo que la inferencia completa requiere en torno a 48-50 GB de VRAM; con `offload_layers="auto"` se pueden descargar capas a RAM del host para ajustar en GPU menores.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para carga completa; configuraciones multi-GPU para despliegue en produccion.
- GPU de consumo: no cabe completo en una RTX 4090 (24 GB); es viable con offload a RAM o con cuantizaciones GGUF de menor bit (repositorio `unsloth/Qwen4-35B-A3B-GGUF`).
- Fine-tuning: documentado para Colab T4 High-RAM y Kaggle 2x T4 con bnb-4bit.
- Opciones de despliegue: Transformers, vLLM, SGLang, TokenSpeed, Unsloth; GGUF para llama.cpp/Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B (bnb-4bit) | 35B + 20B n-grama + 2B MTP | 3B | 1.000.000 | Apache 2.0 | Hugging Face (unsloth) |
| Qwen4-35B-A3B (BF16) | 35B + 20B n-grama + 2B MTP | 3B | 1.000.000 | Apache 2.0 | Hugging Face (Qwen) |
| Qwen4-35B-A3B (FP8) | 35B + 20B n-grama + 2B MTP | 3B | 1.000.000 | Apache 2.0 | Hugging Face (unsloth) |
| Qwen4-35B-A3B (GGUF) | 35B + 20B n-grama + 2B MTP | 3B | 1.000.000 | Apache 2.0 | Hugging Face (unsloth) |

No se dispone de datos de rendimiento comparado con modelos de otros fabricantes en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de factualidad.
- La cuantizacion bnb-4bit introduce una degradacion medible (PPL 8,571 frente a 8,537 y 89,0 % de acuerdo top-1), relevante si se requiere maxima precision.
- El contexto de 1.000.000 de tokens es nativo, pero el rendimiento efectivo en ventanas extremas no esta documentado.
- Idiomas soportados no disponibles; no asumir cobertura multilingue sin verificacion.
- Licencia Apache 2.0: permite uso comercial, pero los componentes opcionales de Unsloth (como la UI de Unsloth Studio) tienen licencias distintas.
- El recuento de parametros de la plataforma Hugging Face no esta verificado; el tamano de 35B proviene de la model card.
- El modelo es de fecha 2026-12-17 segun la plataforma; verificar compatibilidad de versiones de Transformers y vLLM antes de desplegar.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/unsloth/Qwen4-35B-A3B-unsloth-bnb-4bit
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Guia de fine-tuning Qwen4-35B-A3B de Unsloth: https://unsloth.ai/docs/models/qwen4/train
- Notebook Colab T4: https://colab.research.google.com/github/unslothai/notebooks/blob/main/nb/Qwen4_(35B_A3B)-Conversational_bnb_4bit.ipynb
- Notebook Kaggle 2x T4: https://github.com/unslothai/notebooks/blob/main/nb/Kaggle-Qwen4_(35B_A3B)-Conversational_bnb_4bit.ipynb
- Tabla de precision bnb-4bit: https://unsloth.ai/docs/models/qwen4/train#bnb-4bit-accuracy
- Repositorio GitHub de Unsloth: https://github.com/unslothai/unsloth/
- Web de Unsloth: https://unsloth.ai/
- Documentacion de Unsloth Desktop: https://unsloth.ai/docs/desktop
- Modelos de Unsloth en Hugging Face: https://huggingface.co/unsloth/models
- Qwen Cloud (API oficial): https://www.qwencloud.com
- Blog de Qwen4-Max: https://qwen.ai/blog?id=qwen4-max
