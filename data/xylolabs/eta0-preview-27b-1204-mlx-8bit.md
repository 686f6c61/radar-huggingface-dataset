# Xylolabs/ETA0-preview-27B-1204-MLX-8bit

## Resumen

ETA0-preview-27B-1204-MLX-8bit es una cuantizacion en 8 bits (formato MLX, safetensors) del modelo multimodal OpenMOSS-Team/ETA0-preview-27B-1204, publicada por Xylolabs el 9 de diciembre de 2026. El modelo original es un derivado de Qwen3.8-27B mediante un entrenamiento de continuacion de 1.575 pasos adicionales sobre datos de tool calling en formato XML, partiendo del checkpoint step6000 de ETA0-preview-27B. La arquitectura declarada en la configuracion es `Qwen3_5ForConditionalGeneration`, con un limite de contexto configurado de 262.144 tokens.

La relevancia de esta publicacion reside en que ofrece una version cuantizada y lista para ejecutar en MLX (`mlx-lm==0.32.2`) que preserva las 333 tensores de vision `qwen3_5_vision` de 27 capas en BF16 sin perdida, mientras comprime el resto de los pesos a 8 bits. Segun la model card, la cuantizacion mantiene un KL de 0,000521 frente a la referencia BF16 en WikiText-2 y una concordancia top-1 del 98,47%, lo que la convierte en una opcion de despliegue con perdida negligible de precision y un tamano de repo de 29,7 GB (frente a los 18 shards BF16 del modelo original).

El pipeline declarado es `image-text-to-text`, por lo que el modelo combina entrada de imagen y texto con generacion de texto conversacional. La licencia heredada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3_5ForConditionalGeneration (transformer multimodal, componente de vision `qwen3_5_vision` de 27 capas) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; no se infiere del tamano de pesos) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens (limite configurado) |
| Tipos de cuantizacion | 8 bits (MLX, GPTQ/OBS); el autor publica tambien variantes de 3, 4 y 6 bits |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX, 8-bit); repo de 29,7 GB |
| Libreria | mlx (mlx-lm 0.32.2) |
| Modelo base | OpenMOSS-Team/ETA0-preview-27B-1204 (checkpoint `a97e9522d0a1`) |
| Fecha de creacion | 2026-12-09 |
| Descargas | 223 |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal de la familia Qwen3.5, configurado como `Qwen3_5ForConditionalGeneration` con Transformers 5.12.1. Incluye un codificador de vision `qwen3_5_vision` con 333 tensores distribuidos en 27 capas; en esta cuantizacion esos tensores se conservan en BF16 sin perdida, mientras que el resto de los pesos se cuantiza a 8 bits mediante OBS/GPTQ en formato MLX. El limite de contexto configurado es de 262.144 tokens.

El entrenamiento del modelo original proviene de ETA0-preview-27B (checkpoint step6000, a su vez derivado de Qwen3.8-27B) y se extendio con 1.575 pasos adicionales sobre datos de tool calling en XML, dando lugar al checkpoint `hf-step-0001575`. No se detalla el numero de tokens totales, la composicion del dataset ni si hubo fases de RLHF o DPO. La model card advierte explicitamente de que las puntuaciones de evaluacion del step6000 original no deben atribuirse a este checkpoint sin una evaluacion separada. La cuantizacion se evaluo frente a la referencia BF16 con metricas de divergencia KL y concordancia top-1 en WikiText-2, datos de chat y datos held-out, ademas de una comprobacion de respuestas (33/33 y 6/7) y verificacion de tool calling en XML.

## Capacidades

- Generacion de texto conversacional multi-turno con contexto configurado de hasta 262.144 tokens.
- Comprension de imagen y texto (pipeline `image-text-to-text`), con codificador de vision de 27 capas preservado en BF16.
- Tool calling y function calling en formato XML, reforzado mediante 1.575 pasos de entrenamiento especifico.
- Comportamiento de razonamiento previo a la respuesta ("el modelo piensa antes de responder", segun la model card); la generacion necesita `--max-tokens` explicito porque `mlx-lm` corta por defecto a 100 tokens.
- Soporte de agentes y razonamiento multi-paso, segun el uso previsto en la model card (quickstart orientado a agentes de codigo).
- Capacidades multilingues: no disponibles en la informacion.
- Capacidades especiales adicionales (audio, thinking mode explicito): no disponibles.

## Casos de uso

- Atencion al cliente automatizada: el modelo gestiona conversaciones multi-turno con un limite de contexto configurado de 262.144 tokens, lo que permite mantener historial extenso y adjuntar imagenes (capturas, facturas) en la misma sesion.
- Agentes de codigo con tool calling: el entrenamiento adicional en XML tool-call lo hace adecuado para orquestar funciones en entornos de agente, invocando herramientas y encadenando pasos con el chat template suministrado.
- Verificacion visual de documentos: al recibir imagen y texto, puede extraer y razonar sobre contenido de capturas o formularios en flujos de validacion.
- Asistente de analisis sobre imagenes tecnicas: diagramas, esquemas o capturas de pantalla combinados con preguntas en texto dentro de un pipeline `image-text-to-text`.
- Despliegue en macOS con Apple Silicon: la cuantizacion MLX 8-bit (29,7 GB) esta pensada para ejecutarse con `mlx-lm`, reduciendo el requisito de memoria frente al BF16 de 18 shards.
- Evaluacion comparativa de cuantizaciones: el autor publica variantes de 3, 4, 6 y 8 bits con metricas KL y top-1 frente a BF16, utiles para elegir el compromiso memoria/precision en un entorno concreto.
- Fine-tuning o destilacion sobre tool calling: el checkpoint base (Apache 2.0) puede servir como punto de partida para adaptaciones especificas de agentes.

## Benchmarks y rendimiento

Datos publicados por el autor frente a la referencia BF16 (entalgumas columnas el valor es una comprobacion de respuestas, no un benchmark estandar):

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| Xylolabs MLX 8-bit | 29,704 GB | 0,000521 | 98,47% | 0,033274 | 97,48% | 0,000532 | 98,68% | 33/33, 6/7 | XML tool-call OK |
| Xylolabs MLX 6-bit | 23,419 GB | 0,001779 | 97,98% | 0,057379 | 96,24% | 0,002524 | 98,19% | 33/33, 6/7 | - |
| Xylolabs MLX 4-bit | 17,382 GB | 0,016096 | 94,54% | 0,216285 | 91,34% | 0,027406 | 93,90% | 32/33, 7/7 | - |
| Xylolabs MLX 3-bit | 14,573 GB | 0,060999 | 89,34% | 0,409673 | 85,56% | 0,093208 | 88,63% | 32/33, 7/7 | por debajo de 4,5 bits por peso; para uso con memoria limitada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- memria estimada para inferencia: el repo pesa 29,7 GB en 8 bits; se necesita al menos esa cantidad de memoria unificada/VRAM mas el overhead de contexto (hasta 262.144 tokens de contexto incrementan mucho el consumo).
- GPU recomendadas: no hay recomendaciones oficiales en la informacion; el autor menciona ejecucion de la variante de 3 bits en una NVIDIA H200 con MLX CUDA 0.33.0.
- Compatibilidad con GPU de consumo: no disponible; la cuantizacion MLX esta orientada a Apple Silicon (memoria unificada), aunque el autor indica ejecucion en CUDA en H200 y que no lo ha probado en Mac.
- Opciones de despliegue: `mlx-lm` (0.32.2), con `mlx_lm.generate`; el pipeline `image-text-to-text` sugiere uso con el processor y chat template incluidos; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.
- Nota: el autor advierte de que el recuento de parametros del repo no esta verificado y no debe usarse para inferir VRAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento (cuantizacion) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ETA0-preview-27B-1204-MLX-8bit (este) | no disponible | 262.144 | KL 0,000521 / top-1 98,47% vs BF16 | Apache 2.0 | Hugging Face, mlx-lm |
| ETA0-preview-27B-1204 (BF16) | no disponible | 262.144 | referencia | Apache 2.0 | Hugging Face (18 shards) |
| Xylolabs MLX 6-bit | no disponible | 262.144 | KL 0,001779 / top-1 97,98%; 23,4 GB | Apache 2.0 | Hugging Face |
| Xylolabs MLX 4-bit | no disponible | 262.144 | KL 0,016096 / top-1 94,54%; 17,4 GB | Apache 2.0 | Hugging Face |
| Xylolabs MLX 3-bit | no disponible | 262.144 | KL 0,060999 / top-1 89,34%; 14,6 GB | Apache 2.0 | Hugging Face |

No se dispone de comparativas con modelos de otra familia en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo "preview": el sufijo del nombre indica una version no final; la model card no garantiza estabilidad.
- Las puntuaciones de evaluacion del step6000 original no son atribuibles a este checkpoint; el propio autor lo advierte.
- El limite de contexto configurado (262.144 tokens) no implica evaluacion de comportamiento a todas las longitudes; la capacidad real depende del runtime, memoria y configuracion de despliegue.
- No se especifican los idioms soportados ni los sesgos conocidos.
- Riesgo de alucinacion no cuantificado en la informacion disponible.
- La cuantizacion introduce divergencia respecto a BF16: KL 0,000521 en WikiText-2, 0,033274 en chat, 0,000532 en held-out, con top-1 del 97,48% en chat (la menor de las columnas).
- El autor no ha probado el modelo en Mac; la variante de 3 bits se ejecuto en CUDA (H200) con MLX 0.33.0.
- El recuento de parametros del repo no esta verificado; no debe inferirse VRAM de el.
- Sin `--max-tokens`, `mlx-lm` corta la generacion a 100 tokens, lo que puede truncar el razonamiento previo a la respuesta.
- Licencia Apache 2.0 heredada del modelo original; se desconoce si el derivative mantiene las mismas obligaciones de atribucion del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit
- Modelo base: https://huggingface.co/OpenMOSS-Team/ETA0-preview-27B-1204
- Variante MLX 3-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-3bit
- Variante MLX 4-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-4bit
- Variante MLX 6-bit: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-6bit
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/eta0-preview-27b-1204-mlx-8bit/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- Benchmarks: https://huggingface.co/Xylolabs/ETA0-preview-27B-1204-MLX-8bit/blob/main/BENCHMARKS.md
- Repositorio del pipeline de cuantizacion (referencia en la card): https://github.com/XylolabsInc/tensix-bfp-gptq
