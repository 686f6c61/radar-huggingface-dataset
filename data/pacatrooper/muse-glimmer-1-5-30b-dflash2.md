# pacatrooper/Muse-Glimmer-1.5-30B-DFlash2

## Resumen

Muse-Glimmer-1.5-30B-DFlash2 es el drafter de decodificación especulativa DFlash-2 (BF16) publicado por el usuario pacatrooper para el modelo base Muse-Glimmer-1.5-30B de Meta Superintelligence Labs. No es un modelo generativo independiente: es un asistente de predicción de tokens que se acopla al modelo objetivo para acelerar la inferencia sin alterar la distribución de salida del modelo principal. El repositorio ocupa 5,5 GB en safetensors y declara 2.772.159.744 parámetros en los metadatos del Hub, coherente con los ~2,8B descritos en la model card del drafter (5 capas, cuantización QAT W4A16 en el modelo original).

El modelo objetivo, Muse Glimmer 1.5, es un transformer causal denso de ~29,6B parámetros con encoder de percepción ViT-G/14 de ~1,8B, contexto de 1M+ tokens, atención híbrida local/global y soporte nativo de imagen y vídeo. Su relevancia radica en que el drafter DFlash-2 permite reducir la latencia en despliegues locales sin cambiar los pesos del modelo base, un punto crítico para flujos agénticos y de generación de código de larga duración.

La licencia es Apache 2.0 y el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que sugiere una publicación reciente (creado y actualizado el 2026-12-28).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DFlash-2 drafter (causal transformer de 5 capas) para decodificacion especulativa |
| Parametros totales | 2.772.159.744 segun metadatos del Hub (~2,8B segun model card) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Depende del modelo objetivo; Muse Glimmer 1.5 soporta 1M+ tokens |
| Tipos de cuantizacion | BF16 en este repo; el drafter se describe como QAT W4A16 (NVFP4 1x16 o INT4 grupo 256) en las variantes cuantizadas |
| Idiomas soportados | No disponible (la model card del modelo base no lista idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El drafter DFlash-2 es un modelo auxiliar de decodificación especulativa que propone varios tokens candidatos por paso, los cuales son verificados en paralelo por el modelo objetivo Muse-Glimmer-1.5-30B. Según la model card, el drafter tiene ~2,8B parámetros de 5 capas y se distribuye en dos variantes cuantizadas con QAT W4A16: NVFP4 (bloques 1x16) e INT4 (grupo 256), aplicadas a atención, MLP y proyección de features, sin cuantizar activaciones ni KV-cache. El repositorio aquí analizado contiene la versión BF16, por lo que su tamaño en disco (5,5 GB) es mayor que el de las variantes cuantizadas.

La model card del modelo base describe la arquitectura de Muse Glimmer 1.5 (no del drafter): transformer causal denso de 29,6B parámetros, hidden dimension 6656, 52 capas, patrón de atención local/global repetido con ventana deslizante de 2048, atención con compuerta, GQA 32 cabezas Q / 2 KV (ratio 16:1), cabeza de 128 dimensiones, FFN SwiGLU con dimensión intermedia 19.968 y RoPE con theta=500.000 aplicado solo en capas locales. El encoder de percepción es un ViT-G/14 de ~1,8B parámetros, 50 capas, ancho 1536, patch 14, con hasta 4096 tokens visuales por imagen. El vocabulario es de 202.048 tokens (200.000 BPE + 2.048 especiales) y la fecha de corte de conocimiento es 2026-02-28. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO. Los tags incluyen los identificadores arXiv 2504.13181 y 2609.19969, pero el contenido de esos papers no se ha aportado.

## Capacidades

- Predicción de tokens candidatos para decodificación especulativa junto a Muse-Glimmer-1.5-30B.
- Verificación paralela en el modelo objetivo, reduciendo la latencia manteniendo la distribución de salida.
- Soporte de las capacidades del modelo objetivo: razonamiento, código, matemáticas, tareas agénticas y uso de herramientas (tool calling), delegadas al modelo base.
- Multimodalidad heredada del modelo base: entrada de texto, imagen y vídeo; salida solo texto (encoder de percepción ViT-G/14 independiente).
- Contexto largo heredado: 1M+ tokens en el modelo base, útil para flujos agénticos y de código prolongados.
- No dispone de capacidades propias independientes: es un componente de optimización, no un modelo de propósito general.

## Casos de uso

- Servicio local de generación de código con latencia reducida: al emparejar el drafter con Muse-Glimmer-1.5-30B, la verificación paralela de tokens candidatos acelera la generación en GPUs de consumo, escenario donde cada milisegundo cuenta en editores y asistentes de IDE.
- Agentes de larga duración: los flujos agénticos multi-paso del modelo base, con contexto de 1M+ tokens, se benefician de decodificación especulativa para no penalizar la latencia en sesiones extensas.
- Despliegue en NVIDIA Blackwell: la variante NVFP4 del ecosistema DFlash-2 aprovecha los Tensor Cores nativos de NVFP4, con una pérdida media de precisión del 1,3% frente al modelo completo.
- Despliegue en hardware con INT8 nativo: la variante INT4 (INT4w/INT8a) está pensada para Apple M5+ Neural Accelerators, NVIDIA pre-Blackwell, GPUs AMD/Intel y CPUs, ampliando el alcance del drafter a equipos sin aceleración NVFP4.
- Integración en el motor muse-inference: el ecosistema incluye un servidor HTTP local con soporte de tool calling y multi-sesión, de modo que el drafter puede servirse junto al modelo base detrás de una API compatible con aplicaciones de IA existentes.
- Evaluación comparativa de decodificación especulativa: el repositorio resulta útil para medir el trade-off entre calidad (pérdida del 1,3% NVFP4 vs 2,0% INT4) y velocidad en pipelines de investigación sobre técnicas de inferencia acelerada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card del modelo base únicamente cuantifica la degradación media de precisión de las variantes cuantizadas: 1,3% para NVFP4 y 2,0% para INT4 frente al modelo BF16. No se aportan cifras de MMLU, HumanEval, GSM8K ni de throughput o latencia.

## Requisitos de hardware

- VRAM estimada para el drafter BF16: ~5,5 GB en disco y ~5,5 GB de VRAM si se carga en BF16 sin cuantizar.
- VRAM estimada para el ecosistema completo (modelo base 29,6B + encoder 1,8B + drafter 2,8B): no disponible con cifras exactas; según la model card, ambas variantes cuantizadas tienen consumo de memoria similar.
- GPUs recomendadas para NVFP4: NVIDIA Blackwell (Tensor Cores NVFP4 nativos).
- GPUs compatibles con INT4/INT8: NVIDIA pre-Blackwell, AMD, Intel, Apple M5+ Neural Accelerators y CPUs.
- Ejecución W4A16: los runtimes sin NVFP4 ni INT8 nativo pueden servir cualquiera de los dos formatos de pesos con activaciones BF16/FP16.
- Despliegue: motor muse-inference (basado en PyTorch, ExecuTorch y Helion) con servidor HTTP local; no se ha confirmado soporte nativo en vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables en la misma categoría (drafters de decodificación especulativa de ~2,8B acoplados a un modelo objetivo de ~30B), ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- El repositorio no es un modelo completo: requiere Muse-Glimmer-1.5-30B como modelo objetivo y el soporte específico de decodificación especulativa para funcionar.
- Model card ambigua: el encabezado aviso del README llama al repositorio "Muse-Glimmer-1.5-30B-assistant", lo que puede generar confusión sobre su naturaleza (drafter vs asistente).
- La guía de inicio está marcada como "temporary getting started guide" hasta que los motores upstream soporten nativamente Muse Glimmer 1.5; la integración puede requerir pasos manuales.
- Sin datos de idiomas soportados ni de número de tokens o composición del entrenamiento: la evaluación de calidad y sesgos queda pendiente.
- Riesgo de alucinación y sesgos inherentes al modelo base y a los datos multimodales de terceros y productos de Meta; la decodificación especulativa no corrige estos comportamientos.
- Uso comercial permitido por Apache 2.0, pero verificar la licencia del modelo base y de los papers citados por el ecosistema.
- Repositorio sin descargas ni likes en el momento de la consulta: conviene validar la reproducibilidad antes de adoptarlo en producción.

## Enlaces

- Hugging Face: https://huggingface.co/pacatrooper/Muse-Glimmer-1.5-30B-DFlash2
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guía de inicio de Muse Glimmer 1.5: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/blob/main/GETTING_STARTED.md
- Colección Muse Glimmer 1.5: https://huggingface.co/collections/meta-models/muse-glimmer-15
- Paper arXiv 2504.13181: https://arxiv.org/abs/2504.13181
- Paper arXiv 2609.19969: https://arxiv.org/abs/2609.19969
- Blog DFlash-2: https://inco.ai/blog/dflash2/
- Blog de NVIDIA sobre quantization-aware training: https://developer.nvidia.com/blog/how-quantization-aware-training-enables-low-precision-accuracy-recovery/
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
