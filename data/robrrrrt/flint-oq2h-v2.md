# robrrrrt/flint-oQ2h-v2

## Resumen
flint-oQ2h-v2 es un checkpoint cuantizado del modelo base RecursiveSI/flint, publicado por el usuario robrrrrt. Se trata de una cuantización mixta de precisión realizada con la herramienta oQ de oMLX en el formato oQh trellis v2, con un promedio efectivo de 2,785 bits por peso y un total de 39.785B parámetros lógicos almacenados en 12,900 GiB. El modelo está pensado para ejecutarse con oMLX (versión 0.8.6rc2 o posterior) sobre Apple silicon, y no es cargable por mlx-lm ni mlx-vlm estándar.

La relevancia de esta ficha radica en que documenta un formato de cuantización experimental (oQh trellis v2) que almacena la mayoría de los pesos como códigos trellis en lugar de niveles equiespaciados, buscando mayor calidad por bit a 2-3 bits. El checkpoint fue generado en Linux con CUDA sobre una NVIDIA H200, pero solo se ha probado su carga y generación en Apple M5 Max; no hay benchmarks de calidad publicados. Es una build beta, no una release oficial de oMLX.

El modelo base es de tipo MoE (expertos enrutados), a juzgar por el desglose de almacenamiento que separa "routed experts" (85% del tamaño) de atención y expertos compartidos. El contexto máximo del modelo es de 256K tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (expertos enrutados; detalles de capas no disponibles) |
| Parametros totales | 39.785B lógicos (según desglose de cuantización del autor) |
| Parametros activos | no disponible |
| Longitud de contexto | 256K tokens (límite del modelo) |
| Tipos de cuantizacion | oQh v2 trellis 2-bit, 2.5-bit y 3-bit; affine 8-bit (grupo 128 y 64); BF16 residual. Promedio efectivo: 2,785 bits/peso |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX safetensors con layout oQh v2 trellis (no compatible con mlx-lm/mlx-vlm estándar) |

## Arquitectura y entrenamiento
El modelo base RecursiveSI/flint es un transformer de tipo Mixture of Experts, según se desprende del desglose de almacenamiento: los expertos enrutados ocupan 11,780 GB (85,0% del total), la atención y expertos compartidos 1,418 GB (10,2%), y los embeddings y cabeza de salida 0,653 GB (4,7%). No se dispone de información sobre el número de capas, dimensión del modelo, número de expertos ni tokens de entrenamiento.

La cuantización se realizó con el escritor oQh v2 de oMLX (`omlx_oqh` versión 2) ejecutado en Linux con CUDA sobre una NVIDIA H200 (140 GiB), con MLX 0.32.5.dev y matmuls en fp32 completo (`MLX_ENABLE_TF32=0`). Se usó una calibración de 128 muestras de 512 tokens y una imatrix fp32 fresca. Los expertos enrutados se almacenan como códigos trellis v2 (`tq_words`, signos de rotación y escalas por fila por experto), no en el layout v1. No se incluye la cabeza MTP ni torres no textuales. El modelo es solo texto.

## Capacidades
- Generación de texto conversacional (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento y generación de código: en la prueba del autor, con temperatura 1.0, escribió un parser de duraciones ISO-8601 funcional con cinco tests pasando.
- Contexto largo de hasta 256K tokens (sujeto a memoria disponible en Apple silicon).
- Capacidad multilingüe: no disponible (no se declaran idiomas).
- Tool calling / function calling: no disponible en la información.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información.
- Modo thinking, visión o audio: no disponible; el checkpoint es solo texto.

## Casos de uso
- Asistente conversacional local en Mac: el modelo puede gestionar conversaciones multi-turno con contexto de hasta 256K tokens en equipos con 36 GB o más de RAM unificada, gracias a su ventana de contexto y a un tamaño de 13,9 GB en disco.
- Generación de código en entornos locales: su capacidad demostrada para escribir parsers y tests funcionales lo hace adecuado para autocompletado y generación de utilidades en flujos de desarrollo sin conexión.
- Procesamiento de documentos largos: con 256K tokens de contexto, puede resumir o extraer información de contratos, informes o bases de código extensas en una sola pasada (requiere 36 GB+ de RAM en Apple silicon).
- Evaluación de formatos de cuantización: este checkpoint sirve como caso de estudio para investigadores que comparan oQh trellis v2 frente a oQe u otros esquemas a 2-3 bits.
- Despliegue en Apple silicon con oMLX: integrable en aplicaciones que usen oMLX 0.8.6rc2 o posterior con la rama `feat/standalone-cuda-oqh`, con un rendimiento medido de unos 150 tokens/s en M5 Max.
- Experimentación con modelos MoE de bajo bit: útil para estudiar el comportamiento de expertos enrutados cuantizados a 2-3 bits en tareas de razonamiento y código.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente "No quality benchmarks yet". La única medición disponible es de rendimiento de inferencia: en Apple M5 Max (48 GB), con oMLX en la rama `feat/standalone-cuda-oqh`, el modelo cargó en 13,06 GB y decodificó a unos 150 tokens/s con batch 1.

## Requisitos de hardware
- VRAM/RAM estimada para inferencia: 13,9 GB de archivo (13,06 GB cargado en oMLX) más caché KV de aproximadamente 3,5 GiB por cada 128K tokens en fp16.
- GPU recomendadas: Apple silicon (probado en M5 Max de 48 GB). El checkpoint se generó en NVIDIA H200, pero no se ha probado su inferencia en CUDA.
- Cabe en consumer GPU: en Apple silicon, sí; en 24 GB de RAM unificada el contexto máximo bajo el guard de memoria balanceado es de 23K tokens (2/3 del límite) o 90K al 75%; con 36 GB o más se alcanzan los 256K completos.
- Opciones de despliegue: exclusivamente oMLX 0.8.6rc2 o posterior (o la rama `feat/standalone-cuda-oqh`); no es cargable por mlx-lm ni mlx-vlm estándar, ni por vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: aproximadamente 150 tokens/s en M5 Max con batch 1; la decodificación es "unos pocos por ciento más lenta" que oQe según el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| flint-oQ2h-v2 | 39.785B lógicos (2,785 bits/peso) | 256K | oQh v2 trellis (MLX) | Apache 2.0 | HF, requiere oMLX 0.8.6rc2+ |
| RecursiveSI/flint (base) | no disponible | 256K | BF16 safetensors | Apache 2.0 | HF |
| robrrrrt/flint-oQ2h-tf32 | 39.785B lógicos | 256K | oQh v2 trellis (build TF32 anterior) | Apache 2.0 | HF, referencia |

No se dispone de datos de rendimiento comparativo entre estas variantes; la única diferencia documentada es el modo de precisión de matmul durante la conversión (fp32 completo frente a TF32).

## Limitaciones y advertencias
- Build beta: generada con el conversor CUDA independiente de oMLX, que no es una release oficial; solo se ha probado carga y generación en Apple silicon, no en CUDA.
- Sin benchmarks de calidad: no hay evidencia publicada de que la cuantización a 2,785 bits/peso preserve el rendimiento del modelo base.
- Compatibilidad restringida: requiere oMLX 0.8.6rc2 o superior (o la rama `feat/standalone-cuda-oqh`); mlx-lm, mlx-vlm y el oMLX upstream no pueden cargarlo.
- Solo texto: no incluye torres no textuales ni la cabeza MTP.
- Idiomas no declarados: no se especifica cobertura multilingüe.
- Riesgo de alucinación: no evaluado en la información disponible.
- Sesgos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero el modelo base y el formato experimental deben verificarse antes de producción.
- La decodificación es ligeramente más lenta que en oQe (unos pocos por ciento).
- En Mac de 24 GB, el contexto práctico se limita a 23K-90K tokens según el guard de memoria.

## Enlaces
- Hugging Face: https://huggingface.co/robrrrrt/flint-oQ2h-v2
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Build TF32 de referencia: https://huggingface.co/robrrrrt/flint-oQ2h-tf32
- Repositorio oMLX: https://github.com/jundot/omlx
- Última release de oMLX: https://github.com/jundot/omlx/releases/latest
- PR de oQh trellis: https://github.com/jundot/omlx/pull/6211
- Commit de la rama de cuantización: https://github.com/robrrrrt/omlx/commit/d2e1db5c6dd6b7b35ef8b4e8544eaafd11971aa1
