# Xylolabs/Ministral-3-14B-Instruct-2512-GGUF

## Resumen

Ministral-3-14B-Instruct-2512-GGUF es una versión cuantizada en formato GGUF del modelo Ministral-3-14B-Instruct-2512-BF16 de Mistral AI, publicada por Xylolabs. El modelo base es un transformer de 13.506.073.600 parámetros orientado a generación de texto e instrucciones conversacionales, distribuido bajo licencia Apache 2.0. Esta variante GGUF está pensada para su ejecución en llama.cpp sobre CUDA, Metal o CPU, lo que permite desplegarlo en hardware de consumo sin necesidad de GPUs de centro de datos.

La relevancia de esta publicación radica en que ofrece una cuantización IQ4_XS con calibración mediante imatrix (fichero `.imatrix` de 14,84 MB) que reduce el peso a 7,411 GB manteniendo una divergencia KL media de 0,011683 frente al modelo BF16 y una coincidencia top-1 del 94,529% en WikiText-2. Según la model card, cabe en GPUs de 12 GB o más y en Apple Silicon con hasta 64K de contexto.

El modelo es text-only, con soporte declarado de inglés y coreano, y su repositorio ocupa 7,4 GB. La conversión y cuantización han sido realizadas por Xylolabs; los pesos originales son de Mistral AI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Ministral-3-14B-Instruct-2512) |
| Parametros totales | 13.506.073.600 (13,5B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 64K según la model card (requiere `-c` configurado en llama.cpp) |
| Tipos de cuantizacion | IQ4_XS-imat (7,411 GB); el repositorio incluye otros ficheros GGUF en BENCHMARKS.md |
| Idiomas soportados | Inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (destinado a llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer de 13,5B parámetros de la familia Ministral-3 de Mistral AI, en su variante Instruct con fecha de corte 2512. No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO u otras fases de alineamiento. Tampoco se han publicado en esta ficha innovaciones técnicas específicas del modelo base.

La contribución de esta publicación es la cuantización: Xylolabs ha convertido los pesos BF16 a GGUF y ha generado una cuantización IQ4_XS calibrada con imatrix. La model card reporta métricas de fidelidad frente al BF16 original (KL y top-1 en WikiText-2 y en un conjunto held-out), lo que permite evaluar la degradación introducida por la cuantización. El fichero imatrix se distribuye como sidecar (14,84 MB) para reproducir o ajustar la calibración.

## Capacidades

- Generación de texto conversacional e instrucciones (pipeline text-generation, etiqueta conversational).
- Razonamiento y respuesta a prompts de instrucción en inglés y coreano.
- Ejecución en llama.cpp mediante `llama-cli` o `llama-server` con soporte de plantilla Jinja (`--jinja`).
- Compatible con endpoints (etiqueta endpoints_compatible).
- Inferencia en CUDA, Metal y CPU.
- Modelo text-only: no se declaran capacidades de visión, audio ni multimodalidad.
- No se documenta en la información disponible soporte explícito de tool calling, function calling ni modo thinking.

## Casos de uso

- Asistente conversacional local en estación de trabajo: ejecutando `llama-server` con el GGUF IQ4_XS en una GPU de 12 GB, se puede servir un chatbot multi-turno con contexto de hasta 64K tokens sin depender de la nube.
- Generación de texto en portátiles Apple Silicon: el modelo cabe en Macs con memoria unificada suficiente (7,4 GB de pesos) usando Metal, lo que permite prototipar aplicaciones de texto en local.
- Procesamiento de documentos largos en inglés o coreano: la ventana de hasta 64K tokens permite resumir o extraer información de documentos extensos en esos idiomas.
- Inferencia en CPU para entornos sin GPU: llama.cpp permite ejecutar el GGUF en CPU, útil para pruebas, desarrollo o despliegues de bajo presupuesto.
- Evaluación de cuantizaciones: el repositorio incluye BENCHMARKS.md con métricas KL y top-1 frente a BF16, lo que lo convierte en un punto de partida para comparar cuantizaciones alternativas en tareas propias.
- Integración en pipelines de generación de texto con endpoints compatibles: la etiqueta endpoints_compatible facilita exponer el modelo tras una API compatible con servidores de inferencia estándar.
- Fine-tuning o adaptación posterior no aplica directamente al GGUF; para ello habría que partir del BF16 original de Mistral AI.

## Benchmarks y rendimiento

La model card proporciona métricas de fidelidad de la cuantización frente al BF16 original:

| Cuantizacion | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| Xylolabs IQ4_XS-imat | 7,411 GB | 0,011683 | 94,529% | 0,011220 | 94,784% |

No se han publicado en la información disponible resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) para este modelo.

## Requisitos de hardware

- VRAM estimada: aproximadamente 7,4 GB de pesos para la cuantización IQ4_XS-imat, más overhead de contexto KV; la model card indica que cabe en GPUs de 12 GB o más.
- GPU recomendadas: cualquier GPU con 12 GB o más de VRAM (por ejemplo, RTX 3060 12 GB, RTX 4070 Ti, RTX 4090, A100, H100). No se especifican modelos concretos en la información disponible.
- Cabe en GPU de consumo: sí, en GPUs de 12 GB o más según la model card.
- Apple Silicon: soportado vía Metal, con hasta 64K de contexto según la model card.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`) en versión `cd959bae99ff4bed22bef2604f45241c09bbb8c8` o superior; CUDA, Metal o CPU.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Ministral-3-14B-Instruct-2512-GGUF | 13,5B | hasta 64K | GGUF (IQ4_XS-imat, 7,4 GB) | Apache 2.0 | Cuantización de Ministral-3-14B-Instruct-2512 |
| mistralai/Ministral-3-14B-Instruct-2512-BF16 | 13,5B | no disponible en esta ficha | BF16 (safetensors) | Apache 2.0 | Modelo base original de Mistral AI |
| Otras cuantizaciones GGUF de Ministral-3-14B | 13,5B | hasta 64K | GGUF | Apache 2.0 | Referenciadas en BENCHMARKS.md del repositorio |

No se dispone en la información proporcionada de comparativas con modelos de otras familias (por ejemplo, Llama o Qwen de tamaño similar); se indica como no disponible.

## Limitaciones y advertencias

- Idiomas: solo se declaran inglés y coreano; el rendimiento en castellano no está garantizado ni documentado.
- Modalidad: text-only; no soporta visión ni audio.
- Cuantización: la cuantización IQ4_XS introduce una degradación medible frente al BF16 (KL de 0,011683 en WikiText-2, top-1 del 94,529%); para tareas sensibles a la precisión conviene validar con el BF16 original.
- Contexto: aunque la model card indica hasta 64K, el ejemplo de ejecución usa `-c 8192`; el contexto efectivo depende de la configuración y de la VRAM disponible.
- Alucinaciones y sesgos: no se documentan en la información disponible; como cualquier modelo de lenguaje, existe riesgo de alucinación y sesgos, especialmente fuera de los idiomas declarados.
- Licencia: Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y la atribución correspondiente; los pesos originales son de Mistral AI.
- Producción: no se han publicado benchmarks de tareas ni métricas de latencia/throughput; se recomienda evaluar antes de desplegar en producción.
- Versión de llama.cpp: se requiere una versión concreta (`cd959bae99ff4bed22bef2604f45241c09bbb8c8`) o superior; versiones anteriores pueden no cargar correctamente el GGUF.

## Enlaces

- Hugging Face (este repositorio): https://huggingface.co/Xylolabs/Ministral-3-14B-Instruct-2512-GGUF
- Modelo base BF16: https://huggingface.co/mistralai/Ministral-3-14B-Instruct-2512-BF16
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/ministral-3-14b-instruct-2512-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Repositorio de herramientas de Xylolabs (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
