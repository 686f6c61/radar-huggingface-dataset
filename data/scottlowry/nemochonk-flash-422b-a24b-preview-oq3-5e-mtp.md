# scottlowry/NemoChonk-Flash-422B-A24B-Preview-oQ3.5e-mtp

## Resumen

NemoChonk-Flash-422B-A24B-Preview-oQ3.5e-mtp es una cuantización mixta de precisión del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview, publicada por el usuario scottlowry en Hugging Face. La cuantización se ha realizado con la herramienta oQ (oMLX v0.8.7) y está empaquetada en formato MLX, pensado para ejecución en hardware Apple Silicon. El checkpoint resultante ocupa 223,9 GB en disco (208,5 GiB) y combina distintos formatos de almacenamiento según la sensibilidad de cada tensor.

El modelo base es un modelo Mistral de gran escala con arquitectura MoE (422B parámetros totales, 24B activos según la nomenclatura A24B) y una cabeza MTP (multi-token prediction) de 11,54B parámetros, además de un módulo de visión de 1,697B parámetros. La cuantización reduce el peso efectivo a 4,112 bits por parámetro de media, lo que permite desplegar un modelo de este tamaño en equipos con memoria unificada de gama alta, algo inviable en BF16 (que requeriría más de 800 GB).

La relevancia de esta ficha radica en que muestra una estrategia de cuantización mixta real sobre un modelo MoE de frontera: mezcla capas en 3 bits afines (46,6% de los pesos), MXFP4 (49,2%), 8 bits (3,8%) y BF16/FP32 para las capas más críticas. Es un ejemplo útil para evaluar compromisos entre tamaño, calidad y requisitos de memoria en despliegues locales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con cabeza MTP y módulo de visión (según nomenclatura del modelo base Mistral) |
| Parametros totales | 435,472B en el checkpoint cuantizado (422,235B lenguaje + 1,697B visión + 11,540B cabeza MTP) |
| Parametros activos | 24B (según nomenclatura A24B del modelo base; no verificado en la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Mixta: affine 3-bit grupo 64 (46,6%), MXFP4 grupo 32 (49,2%), affine 8-bit grupo 64 (3,8%), BF16 (0,44%); media efectiva 4,112 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | MLX safetensors (librería mlx) |

## Arquitectura y entrenamiento

El modelo base es un transformer de tipo mixture-of-experts (MoE) de la familia Mistral, con 422,2B parámetros en el modelo de lenguaje y 24B parámetros activos por token según la nomenclatura A24B. Incluye un módulo de visión de 1,697B parámetros, lo que indica capacidades multimodales, y una cabeza MTP (multi-token prediction) de 11,54B parámetros, técnica que permite predecir varios tokens por paso y acelerar la decodificación especulativa. El checkpoint cuantizado suma 435,472B parámetros lógicos.

La cuantización aplicada por oQ (oMLX v0.8.7) es mixta y asigna precisión según el componente: los tensores más numerosos se almacenan en affine 3-bit con grupo 64 (3,50 bits efectivos, 82,7 GiB) y en MXFP4 con grupo 32 (4,25 bits efectivos, 106,0 GiB), mientras que un 3,8% de los pesos se mantiene en affine 8-bit con grupo 64 (8,50 bits efectivos, 16,2 GiB) y un 0,44% en BF16 (3,57 GiB). No se dispone de información sobre el dataset de entrenamiento, el número de tokens, ni si hubo RLHF, DPO u otras etapas de alineamiento en el modelo base.

## Capacidades

- Generación de texto y razonamiento de gran escala, dado el tamaño del modelo base (422B parámetros totales, 24B activos).
- Capacidades multimodales de visión, gracias al módulo de visión de 1,697B parámetros incluido en el checkpoint.
- Decodificación acelerada mediante la cabeza MTP (multi-token prediction), que permite generar varios tokens por paso.
- Ejecución en Apple Silicon mediante la librería MLX, con cuantización mixta optimizada para memoria unificada.
- Capacidades de código, matemáticas y tool calling: no disponible en la información proporcionada (se infieren del modelo base, pero no se confirman).
- Soporte multilingüe: no disponible.

## Casos de uso

- Inferencia local en equipos Apple Silicon de gama alta (Mac Studio o Mac Pro con 256 GB o más de memoria unificada): el checkpoint de 208,5 GiB cabe en estos sistemas y permite ejecutar un modelo MoE de 422B parámetros totales sin GPU dedicada, aprovechando MLX y la cuantización mixta.
- Investigación sobre cuantización mixta: el checkpoint sirve como referencia reproducible para estudiar el impacto de asignar 3 bits, MXFP4, 8 bits y BF16 a distintos tensores de un MoE de gran escala, comparando calidad frente al modelo base.
- Evaluación de decodificación especulativa con MTP: la cabeza MTP de 11,54B parámetros permite medir ganancias de throughput en generación autoregresiva frente a decodificación estándar.
- Prototipado de asistentes multimodales en local: el módulo de visión de 1,697B parámetros habilita tareas de comprensión de imagen y texto sin enviar datos a la nube, útil en entornos con requisitos de privacidad.
- Benchmarking de hardware Apple: con un modelo de 208,5 GiB se pueden caracterizar límites de ancho de banda de memoria y latencia por token en chips M-series de gama alta.
- Docencia y experimentación en sistemas MoE: el desglose por componentes (lenguaje, visión, MTP) y por formatos de cuantización facilita explicar cómo se distribuye el presupuesto de memoria en un modelo de frontera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Almacenamiento: 223,9 GB en disco para el checkpoint completo (208,5 GiB).
- Memoria para inferencia: al menos ~210-230 GB de memoria unificada o VRAM para cargar los pesos en memoria; el margen adicional depende de la longitud de contexto y del tamaño del KV cache.
- GPU recomendadas: no aplica de forma nativa, ya que el formato es MLX (Apple Silicon). Para hardware NVIDIA sería necesario reconvertir los pesos a otro formato, no disponible en esta publicación.
- Cabe en consumer GPU: no. El tamaño del checkpoint (208,5 GiB) excede la VRAM de cualquier GPU de consumo (RTX 4090 con 24 GB, por ejemplo).
- Opciones de despliegue: MLX (librería nativa del checkpoint). No se indica compatibilidad con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros totales | Parametros activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| NemoChonk-Flash-422B-A24B-Preview-oQ3.5e-mtp (este) | 435,472B (cuantizado) | 24B (según nomenclatura) | no disponible | no disponible | MLX safetensors | Hugging Face, 148 descargas |
| mistralai/NemoChonk-Flash-422B-A24B-Preview (base) | 422,235B lenguaje + visión + MTP | 24B (según nomenclatura) | no disponible | no disponible | safetensors (BF16 presumiblemente) | Hugging Face (modelo base referenciado) |

No se dispone de información suficiente sobre otros modelos comparables de la misma categoría (MoE de ~400B parámetros con cuantización MLX) en la documentación proporcionada, por lo que la comparativa se limita al modelo base.

## Limitaciones y advertencias

- La cuantización a una media de 4,112 bits/peso introduce pérdida de calidad frente al modelo base en BF16; el impacto exacto no está cuantificado en la información disponible.
- El checkpoint está en formato MLX, por lo que no es directamente utilizable en GPUs NVIDIA ni en stacks como vLLM o TGI sin reconversión.
- La licencia no está indicada en la ficha; antes de cualquier uso comercial es imprescindible verificar la licencia del modelo base mistralai/NemoChonk-Flash-422B-A24B-Preview.
- No se especifican los idiomas soportados ni la longitud de contexto, datos críticos para planificar despliegues en producción.
- El recuento de parámetros no está verificado según la propia ficha de Hugging Face; no deben inferirse tamaños de pesos ni requisitos de VRAM a partir de él de forma automática.
- Riesgo de alucinación: no evaluado en la información disponible; al tratarse de un modelo de gran escala cuantizado, se recomienda validación en dominios sensibles.
- Sesgos conocidos: no disponible.
- El modelo tiene solo 148 descargas y 1 like, por lo que la validación comunitaria es muy limitada; conviene tratar el checkpoint como experimental.
- La cabeza MTP añade 11,54B parámetros (6,3 GB) que solo son útiles si el runtime de MLX explota la decodificación especulativa; en caso contrario, representan sobrecoste de memoria.

## Enlaces

- Hugging Face (checkpoint cuantizado): https://huggingface.co/scottlowry/NemoChonk-Flash-422B-A24B-Preview-oQ3.5e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Flash-422B-A24B-Preview
- Herramienta de cuantización oQ (oMLX): https://github.com/jundot/omlx
