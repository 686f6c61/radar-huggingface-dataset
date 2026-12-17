# WaveCut/Qwen3.8-27B-MXFP8-CRACK-NInfer-all

## Resumen

Qwen3.8-27B-MXFP8-CRACK-NInfer-all es un artefacto de inferencia publicado por el usuario WaveCut que empaqueta, en formato propietario NInfer v3, el fine-tune comunitario dealignai/Qwen3.8-27B-MXFP8-CRACK, derivado a su vez de la familia Qwen3.8-27B. No es un modelo entrenado desde cero: es una conversión de un checkpoint cuantizado en MXFP8 y MLX affine int8 a un fichero único de 18,2 GB (18.210.749.936 bytes) listo para ejecutarse con NInfer-all, un fork del runtime NInfer mantenido por el propio autor.

El interés del artefacto es práctico: permite ejecutar un modelo multimodal de 27.000 millones de parámetros (texto y visión) en GPUs de consumo como la RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell, con decodificación especulativa mediante MTP (multi-token prediction) y un cabezal de propuesta de 131.072 filas. Incluye componentes de texto, visión y MTP, así como 1.124 objetos (1.118 tensores y 6 recursos de frontend) y 1.422 bindings.

Es relevante ahora porque demuestra una vía de despliegue local de modelos de 27B con visión en tarjetas de 24 GB, aunque con una dependencia fuerte de un runtime no oficial y sin datos publicados de evaluación. La licencia declarada es Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (texto + visión) con capa MTP para decodificación especulativa; detalles internos no disponibles |
| Parámetros totales | 27.000 millones (según el nombre del modelo); desglose no disponible |
| Parámetros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | Hasta 131.072 tokens en el cabezal de propuesta; en los ejemplos de ejecución se configura `--max-context` de 16.384 o 32.768 tokens |
| Tipos de cuantización | MXFP8 (FP8-E4M3 con escala UE8M0 por grupo de 32 elementos) y MLX affine int8 (grupos de 128 con escala y sesgo F16); el artefacto final es groupwise-int en contenedor NInfer v3 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Contenedor propietario `.ninfer` (NInfer v3); no se distribuyen safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

El modelo subyacente es un Qwen3.8-27B multimodal (pipeline `image-text-to-text`), es decir, un transformer con torre de visión y componentes de texto, más una capa MTP (multi-token prediction) que actúa como modelo borrador para decodificación especulativa. El artefacto incluye además un cabezal de propuesta de 131.072 filas para la opción `--lm-head-draft`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el fine-tune de origen.

El proceso de construcción sí está documentado: el checkpoint fuente almacenaba los pesos en dos esquemas empaquetados de 8 bits. Primero se de-cuantizaron a BF16 y se renombraron al layout oficial de tensores de Qwen3.8-27B; después se convirtieron con el conversor estándar de NInfer. Los 582 tensores de texto y visión estaban en MXFP8 (cuatro valores FP8-E4M3 empaquetados por palabra `U32`, con una escala `U8` UE8M0 del tipo `2^(b-127)` por grupo de 32 elementos). Los 8 tensores de la capa MTP estaban en MLX affine int8 (`uint8` con escala y sesgo `F16` por grupo de 128, `w = q*scale + bias`); la fórmula se verificó contra los pesos MTP oficiales de Qwen/Qwen3.8-27B con similitud coseno cercana a 1,0. El artefacto no incluye adaptador DFlash2.

## Capacidades

- Generación de texto y razonamiento conversacional, verificado con respuestas coherentes en pruebas greedy.
- Comprensión de imágenes: el pipeline es `image-text-to-text` y se ha verificado la descripción correcta de un gráfico con la opción `--vision`.
- Decodificación especulativa con MTP: soporta `--spec mtp --draft-tokens 3 --lm-head-draft` para acelerar la generación.
- Servidor compatible con las APIs de OpenAI y Anthropic (`http://localhost:8080/v1`), lo que facilita la integración con clientes existentes.
- Gestión de KV cache con `--kv-capacity auto` y cuantización de caché `rk4v4` o `rk8v4`.
- Soporte de contexto largo configurable (hasta 131.072 tokens en el cabezal de propuesta; 16.384 o 32.768 en los ejemplos).
- No se documentan capacidades de tool calling, uso de agentes, audio ni modo de razonamiento explícito.

## Casos de uso

- Asistente local con visión en estación de trabajo: ejecutar el modelo en una RTX 4090 o RTX 5090 para describir gráficos, capturas o diagramas mediante `--vision`, sin depender de APIs externas.
- Servidor interno compatible con OpenAI: desplegar `ninfer-serve` en Docker y exponer un endpoint `/v1` que los equipos puedan consumir con SDKs estándar, con contexto de 32.768 tokens.
- Procesamiento de documentación técnica con imágenes: analizar manuales o informes que combinen texto y figuras, aprovechando el contexto largo configurable.
- Aceleración de inferencia en producción: usar MTP con 3 tokens borrador para reducir la latencia por token en cargas interactivas, siempre que el hardware sea compatible con NInfer-all.
- Evaluación de fine-tunes comunitarios: comparar el comportamiento del fine-tune dealignai frente al Qwen3.8-27B oficial en tareas concretas antes de adoptarlo.
- Prototipado de pipelines multimodales en I+D: validar arquitecturas de agentes o cadenas de razonamiento sobre un modelo de 27B cuantizado antes de escalar a hardware mayor.
- Despliegue en entornos con requisitos de licencia permisiva: al ser Apache 2.0, puede integrarse en productos comerciales sujeto a las obligaciones de atribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única verificación reportada es cualitativa: una prueba greedy en NInfer-all `master` sobre RTX 5090 con respuestas coherentes sin especulación y con MTP (3 borradores), y una descripción correcta de una imagen de gráfico con `--vision`.

## Requisitos de hardware

- VRAM estimada: el fichero de pesos ocupa 18,2 GB; en tarjetas de 24 GB cabe con una KV cache larga en `rk4v4` o `rk8v4`, según el autor.
- GPUs soportadas por NInfer-all: RTX 3090, RTX 4090, RTX 5090 y RTX PRO 6000 Blackwell. El NInfer original solo compila para RTX 5090.
- Arquitecturas CUDA al compilar: `CMAKE_CUDA_ARCHITECTURES` a `86`, `89` o `120a`.
- Requisitos de software: driver NVIDIA de la rama CUDA 13 (580 o superior) y NVIDIA Container Toolkit para la imagen Docker `ghcr.io/iamwavecut/ninfer-all`.
- Opciones de despliegue: binario `ninfer` (CLI), `ninfer-serve` (servidor compatible OpenAI/Anthropic) o la imagen Docker con `--gpus all` y `--ulimit memlock=-1`.
- Latencia y throughput: no disponibles; el autor no publica cifras de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-MXFP8-CRACK-NInfer-all | 27B | Hasta 131.072 en cabezal de propuesta; 16.384-32.768 en ejemplos | `.ninfer` (NInfer v3) | Apache 2.0 | Hugging Face, requiere NInfer-all |
| dealignai/Qwen3.8-27B-MXFP8-CRACK | 27B | No disponible | Checkpoint MXFP8/MLX int8 | No disponible | Hugging Face (modelo base) |
| Qwen/Qwen3.8-27B | 27B | No disponible | Pesos oficiales | No disponible | Hugging Face (modelo de referencia) |

No se dispone de datos de rendimiento comparativo entre estas variantes.

## Limitaciones y advertencias

- Dependencia de runtime: el artefacto solo funciona en NInfer-all, el fork de WaveCut; el NInfer upstream no lo soporta. Esto implica un riesgo de mantenimiento y de compatibilidad futura.
- Formato propietario: no hay safetensors ni GGUF, por lo que no puede cargarse en vLLM, llama.cpp, Ollama ni TGI sin una conversión adicional no documentada.
- Origen comunitario: el modelo base es un fine-tune de terceros ("CRACK"), sin evaluación publicada; el comportamiento real frente al Qwen3.8-27B oficial no está cuantificado.
- Riesgo de alucinación: no se han publicado métricas de fidelidad ni de tasas de error; la única verificación es una prueba cualitativa.
- Idiomas: no se especifica la cobertura lingüística del fine-tune.
- Sesgos: no hay información sobre sesgos conocidos del fine-tune.
- Licencia: Apache 2.0 declarada, pero el modelo base y el fine-tune intermedio tienen licencias no detalladas en la información disponible; conviene verificar la cadena completa antes de uso comercial.
- Hardware: requiere driver CUDA 13 (580+) y no funciona en GPUs fuera de las arquitecturas indicadas (86, 89, 120a).
- El autor solicita patrocinio para mantener las rentas de GPU del proyecto, lo que sugiere que el soporte continuado del runtime no está garantizado.
