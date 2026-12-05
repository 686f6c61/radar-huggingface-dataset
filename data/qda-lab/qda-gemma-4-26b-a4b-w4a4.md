# qda-lab/QDA-Gemma-4-26B-A4B-W4A4

## Resumen

QDA-Gemma-4-26B-A4B-W4A4 es una cuantizacion NVFP4 (4 bits en pesos y 4 bits en activaciones, con atencion en FP8) del modelo multimodal google/gemma-4-26B-A4B-it, desarrollada por qda-lab. El objetivo es reducir el coste de memoria del modelo base en GPUs NVIDIA Blackwell sin degradar de forma significativa la calidad: el checkpoint ocupa 16,9 GB frente a los 51,6 GB en BF16, una reduccion de 3,1 veces, y conserva el 97,6 % de la precision del modelo original segun la evaluacion del autor.

El modelo base es un transformer de tipo mixture-of-experts (MoE) con capacidades de imagen-texto a texto, es decir, acepta entradas multimodales y genera texto. La cuantizacion mantiene en BF16 los routers, las normalizaciones, las embeddings y la torre de vision, mientras que los expertos y las MLP se almacenan en NVFP4 y las proyecciones de atencion en FP8 W8A8. El resultado es un checkpoint orientado a inferencia de alto rendimiento en hardware Blackwell.

La relevancia actual es practica: permite desplegar un modelo MoE multimodal de gran tamano en una sola GPU Blackwell con vLLM, manteniendo un rendimiento cercano al BF16 en benchmarks de razonamiento, matematicas, codigo e instrucciones. La receta de cuantizacion es reproducible con la herramienta QDA 0.1.0 y esta documentada en el paper asociado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (image-text-to-text) |
| Parametros totales | 14.113.543.758 (segun safetensors); el nombre comercial indica 26B-A4B |
| Parametros activos | no disponible (el nombre sugiere ~4B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | NVFP4 (W4A4) en expertos y MLP; FP8 W8A8 en atencion; BF16 en routers, normas, embeddings y torre de vision |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 (Gemma 4 license) |
| Formato de pesos | safetensors (compressed-tensors) |

## Arquitectura y entrenamiento

El modelo base es un transformer con arquitectura mixture-of-experts y capacidad multimodal de entrada de imagen y texto. La cuantizacion aplicada por qda-lab sigue un esquema hibrido: los expertos y las MLP usan NVFP4 con pesos E2M1, una escala E4M3 por cada 16 entradas y una escala tensorial FP32, con activaciones cuantizadas del mismo modo en tiempo de ejecucion. Todas las proyecciones de atencion usan FP8 W8A8 con pesos por canal y activaciones dinamicas por token: q/k/v de todas las capas y o_proj de todas las capas excepto la 15. Los routers, las normas, las embeddings y la torre de vision permanecen en BF16, y lm_head esta atada a las embeddings.

Los pesos se cuantizaron con GPTQ usando recorte MSE consciente de FP4 y Hessianos de expertos ponderados por router. La receta se selecciono mediante busqueda automatizada de QDA bajo un presupuesto de tamano igual al checkpoint de unsloth. El autor indica que una reconstruccion desde la receta en una GB300 fue byte a byte identica a este checkpoint, con un tiempo de reconstruccion de unos 10 minutos. No se dispone de informacion sobre el numero de tokens de entrenamiento ni sobre el proceso de RLHF/DPO del modelo base en la informacion proporcionada.

## Capacidades

- Generacion de texto y razonamiento en modo thinking, con marcador de fin de razonamiento channel.
- Razonamiento matematico avanzado (evaluado en AIME 2025 y HMMT Feb 2026).
- Resolucion de preguntas de nivel experto (GPQA-Diamond).
- Generacion de codigo (LiveCodeBench).
- Seguimiento de instrucciones (IFBench) y conocimiento general (MMLU-Pro).
- Entrada multimodal de imagen y texto (pipeline image-text-to-text).
- Compatibilidad con endpoints y despliegue en vLLM.
- Soporte de tool calling y agentes: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento matematico asistido: el modelo mantiene 82,7 en AIME 2025 frente a 85,5 en BF16, por lo que es adecuado para tutoria o verificacion de problemas matematicos en produccion con una sola GPU Blackwell.
- Generacion de codigo en pipelines: con 80,2 en LiveCodeBench, puede integrarse en herramientas de autocompletado o revision de codigo, desplegado con vLLM y cuantizacion FP4 para reducir VRAM.
- Analisis de documentos con imagenes: al ser image-text-to-text, permite extraer y razonar sobre contenido de capturas, diagramas o formularios en flujos de automatizacion documental.
- Evaluacion de conocimiento experto: util para asistentes de dominio cientifico o tecnico que requieran responder preguntas de nivel GPQA-Diamond con latencia contenida.
- Seguimiento de instrucciones complejas: con 79,9 en IFBench, sirve para agentes que deban respetar formatos y restricciones estrictas en la salida.
- Despliegue en una sola GPU: al ocupar 16,9 GB, permite servir el modelo en una B200, GB300 o RTX PRO 6000 sin necesidad de multi-GPU, lo que simplifica la infraestructura.
- Prototipado e investigacion: la receta reproducible con QDA 0.1.0 permite regenerar el checkpoint y experimentar con variantes de cuantizacion.

## Benchmarks y rendimiento

Resultados del autor en modo thinking, pass@1 promediado sobre las repeticiones indicadas, con los mismos problemas, semillas, muestreo y limite de salida para todos los modelos.

| Benchmark | Problemas x repeticiones | BF16 (51,6 GB) | QDA W4A4 (16,9 GB) | NVIDIA NVFP4 (18,8 GB) | RedHatAI NVFP4 (16,4 GB) | unsloth NVFP4 (16,9 GB) |
|---|---:|---:|---:|---:|---:|---:|
| AIME 2025 | 30 x 32 | 85,5 | 82,7 | 84,1 | 70,1 | 82,1 |
| HMMT Feb 2026 | 33 x 32 | 71,6 | 67,2 | 68,7 | 54,4 | 64,0 |
| GPQA-Diamond | 198 x 16 | 80,6 | 78,6 | 79,2 | 75,2 | 77,9 |
| IFBench | 300 x 16 | 80,6 | 79,9 | 80,9 | 78,1 | 79,3 |
| MMLU-Pro | 12.032 x 1 | 84,1 | 83,4 | 83,4 | 80,2 | 83,2 |
| LiveCodeBench | 454 x 4 | 81,3 | 80,2 | 79,5 | 70,9 | 77,5 |
| Promedio | | 80,6 | 78,7 | 79,3 | 71,5 | 77,3 |

## Requisitos de hardware

- VRAM estimada para inferencia: 16,9 GB de pesos; se requiere margen adicional para cache KV y activaciones.
- GPU recomendadas: NVIDIA Blackwell, concretamente B200, GB300 y RTX PRO 6000, unicas compatibles con FP4 nativo.
- Cabe en GPU consumer: no disponible; las RTX consumer con soporte FP4 nativo no se detallan en la informacion.
- Opciones de despliegue: vLLM (evaluado con vLLM 0.33.0 en GB300); el autor indica `vllm serve qda-lab/QDA-Gemma-4-26B-A4B-W4A4`.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Reconstruccion de la receta: requiere QDA 0.1.0, Linux, una GPU Blackwell y uv; unos 10 minutos en una GB300.

## Comparativa con modelos similares

| Modelo | Tamano | Cuantizacion | Promedio benchmarks | Licencia |
|---|---:|---|---:|---|
| QDA-Gemma-4-26B-A4B-W4A4 | 16,9 GB | NVFP4 W4A4 + FP8 atencion | 78,7 | Apache-2.0 |
| NVIDIA NVFP4 (Gemma 4 26B-A4B) | 18,8 GB | NVFP4 | 79,3 | no disponible |
| RedHatAI NVFP4 (Gemma 4 26B-A4B) | 16,4 GB | NVFP4 | 71,5 | no disponible |
| unsloth NVFP4 (Gemma 4 26B-A4B) | 16,9 GB | NVFP4 | 77,3 | no disponible |
| google/gemma-4-26B-A4B-it (BF16) | 51,6 GB | BF16 | 80,6 | Apache-2.0 / Gemma 4 license |

## Limitaciones y advertencias

- Requiere hardware NVIDIA Blackwell con soporte FP4 nativo; no funciona de forma nativa en GPUs anteriores.
- La cuantizacion introduce una perdida de precision medible: el promedio baja de 80,6 a 78,7 y la caida es mayor en HMMT Feb 2026 (71,6 a 67,2).
- El checkpoint RedHatAI NVFP4, con menor tamano, muestra una degradacion mucho mayor (promedio 71,5), lo que ilustra la sensibilidad de la receta de cuantizacion.
- No se dispone de informacion sobre sesgos, riesgo de alucinacion ni limitaciones de contexto o idioma del modelo base en la informacion proporcionada.
- La licencia Apache-2.0 se comparte con el modelo base, pero el enlace de licencia apunta a la Gemma 4 license; conviene revisar las condiciones de uso comercial del modelo base de Google.
- El modelo tiene 172 descargas y 0 likes en el momento de la consulta, por lo que la validacion externa es limitada.
- La informacion sobre tool calling, agentes y soporte multilingue no esta disponible y debe verificarse contra la model card del modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/qda-lab/QDA-Gemma-4-26B-A4B-W4A4
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B-it
- Paper: https://arxiv.org/abs/2611.23388
- Repositorio QDA: https://github.com/humanfia/qda
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Dataset de entrada de la receta: https://huggingface.co/datasets/qda-lab/qda-recipe-inputs
