# voodooquant/Qwen4-35B-A3B-DFlash2-INT8-PTQR

## Resumen

Qwen4-35B-A3B-DFlash2-INT8-PTQR es un modelo borrador (draft model) para decodificación especulativa, publicado por el usuario voodooquant como cuantización INT8 de un checkpoint de cinco capas desarrollado originalmente por RadixArk. No es un modelo generativo autónomo: funciona emparejado con el modelo objetivo Qwen4-35B-A3B-INT4-PTQR, que aporta el tokenizador, los embeddings de tokens, la cabeza de salida y los estados ocultos que condicionan la propuesta del borrador. Su función es acelerar la inferencia del modelo grande mediante propuestas de tokens que el objetivo verifica en paralelo.

El modelo base subyacente es un Qwen4-35B-A3B, un transformer de tipo Mixture of Experts con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token (según la nomenclatura A3B). El borrador DFlash2 emplea una arquitectura de difusión por bloques (block diffusion) con una ventana de verificación compuesta por un ancla y hasta siete posiciones de propuesta. Esta ficha cubre la versión cuantizada INT8 W8A8 con grupo de tamaño 128, entrenada mediante PTQR (post-training quantization with rounding-dither retraining) sobre estados ocultos capturados del objetivo INT4 publicado.

La relevancia de esta publicación es doble: por un lado, demuestra una técnica de cuantización con reentrenamiento aplicada a un modelo borrador de decodificación especulativa, un componente habitualmente descuidado en los pipelines de cuantización; por otro, está específicamente orientada a hardware AMD MI100 con ROCm y XGMI, un nicho poco cubierto por las herramientas de despliegue habituales. El repositorio pesa 0,6 GB y contiene 395.158.784 parámetros en safetensors.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer borrador de difusión por bloques (block diffusion), 5 capas, para decodificación especulativa |
| Parametros totales | 395.158.784 (modelo borrador); el modelo objetivo Qwen4-35B-A3B tiene 35.000 millones (aproximado, según nomenclatura) |
| Parametros activos | No aplica al borrador; el objetivo es MoE con ~3.000 millones activos (según nomenclatura A3B) |
| Longitud de contexto | Hasta 32.768 tokens verificado en las pruebas del autor (ventana del objetivo); no se declara un máximo oficial |
| Tipos de cuantizacion | INT8 W8A8, GPTQ con group size 128; proyecciones auxiliares en BF16; codebooks y normalización en precisión original |
| Idiomas soportados | No disponible (el tokenizador lo aporta el modelo objetivo) |
| Licencia | No disponible para el borrador; el modelo objetivo Qwen4-35B-A3B-INT4-PTQR declara Apache 2.0 |
| Formato de pesos | safetensors (35 matrices de proyección GPTQ INT8 empaquetadas, 12 rejillas auxiliares INT8 almacenadas en tensores BF16) |

## Arquitectura y entrenamiento

El borrador DFlash2 es un modelo de cinco capas que implementa difusión por bloques para generar propuestas de tokens en decodificación especulativa. Lee estados ocultos mixtos del modelo objetivo en las capas 19, 23, 27, 31 y 35, y su ventana de verificación contiene un ancla más hasta siete posiciones de propuesta. Esta configuración permite al objetivo verificar varias propuestas en una sola pasada, reduciendo el número de pasos de decodificación secuencial.

La cuantización se realizó mediante PTQR, un procedimiento de cuantización post-entrenamiento con reentrenamiento y dithering de redondeo, ajustando el borrador sobre estados ocultos y trayectorias de tokens capturados del objetivo INT4 publicado. Las 35 matrices de proyección se empaquetaron en GPTQ INT8 con grupo de 128, mientras que 12 proyecciones auxiliares se almacenan como rejillas INT8 entrenadas en tensores BF16. El autor verificó la lectura de las 35 proyecciones y las 12 rejillas auxiliares contra sus valores ajustados, y el manifiesto PTQR registra el hash del manifiesto de entrenamiento del objetivo y el SHA-256 de los pesos exportados. No se especifican en la información disponible el número de tokens de entrenamiento ni la composición del dataset.

## Capacidades

- Generación de propuestas de tokens para decodificación especulativa en conjunción con el modelo objetivo Qwen4-35B-A3B-INT4-PTQR.
- Verificación de hasta siete posiciones de propuesta por ventana, con un ancla por ventana.
- Lectura de estados ocultos intermedios del objetivo en cinco capas (19, 23, 27, 31 y 35).
- No es un modelo autónomo: no genera texto por sí mismo ni dispone de tokenizador, embeddings o cabeza de salida propios.
- Las capacidades multimodales, de tool calling y de razonamiento multi-paso dependen del modelo objetivo, no del borrador.
- Soporte multilingüe heredado del tokenizador del objetivo; no se declaran idiomas específicos para el borrador.

## Casos de uso

- Aceleración de inferencia en producción: emparejado con el objetivo INT4, el borrador reduce el número de pasos de decodificación secuencial al proponer varios tokens por ventana, lo que aumenta el throughput en despliegues de alta concurrencia.
- Despliegue en clústeres AMD MI100: la receta de servicio (`scripts/mi100-serve.sh`) con `MI100_CARDS=4` y `MI100_XGMI=on` está diseñada específicamente para este hardware, cubriendo un nicho con escaso soporte en herramientas convencionales.
- Servicio con vLLM personalizado: requiere un checkout de `curvedinf/int8-vllm` con el checkout hermano `int8-aiter`; útil para equipos que ya operan esta pila y quieren añadir decodificación especulativa sin cambiar de framework.
- Investigación en cuantización de borradores: el manifiesto PTQR y la comparación de calidad retenida (BF16 frente a INT8 one-shot frente a PTQR) sirven como referencia reproducible para estudiar el impacto de la cuantización en modelos borradores.
- Evaluación de decodificación especulativa en contextos largos: las pruebas del autor cubren contextos de 4.096 y 32.768 tokens, útiles para validar el comportamiento del par objetivo-borrador en cargas de trabajo de contexto extendido.
- Reproducción de pipelines de cuantización con reentrenamiento: el procedimiento PTQR documentado puede adaptarse a otros borradores u objetivos con arquitecturas similares.

## Benchmarks y rendimiento

El autor publica una comparación de coincidencia de tokens entre el borrador y el objetivo INT4 en posiciones de propuesta retenidas. La coincidencia se cuenta sobre todas las posiciones de propuesta (siete por ancla).

| Borrador | Corto, 168 posiciones | Largo, 84 posiciones |
|---|---:|---:|
| BF16 original | 86/168 | 34/84 |
| INT8 one-shot | 87/168 | 34/84 |
| INT8 PTQR publicado | 88/168 | 34/84 |

Además, el par de servicio coincidió con el primer token del objetivo BF16 en 42/52 prompts y con su elección greedy en 23/24 posiciones de texto retenidas. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible, ya que el borrador no es un modelo generativo evaluable de forma independiente.

## Requisitos de hardware

- VRAM estimada para el borrador: aproximadamente 0,6 GB en INT8, según el tamaño del repositorio; el consumo total depende del objetivo INT4 emparejado.
- GPU recomendadas: AMD MI100 (arquitectura objetivo de la receta), con configuración de cuatro tarjetas y XGMI activado según el ejemplo del autor.
- No se documenta compatibilidad con GPU de consumo (RTX 4090, etc.) ni con hardware NVIDIA en la información disponible.
- Opciones de despliegue: vLLM personalizado (`curvedinf/int8-vllm`) con `int8-aiter`; no se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica cifras de aceleración ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-DFlash2-INT8-PTQR (este) | 395 M (borrador) | 32.768 verificado | safetensors INT8 GPTQ | No disponible | AMD MI100 / ROCm |
| Qwen4-35B-A3B-DFlash2 (RadixArk, BF16) | 395 M (borrador) | No disponible | safetensors BF16 | No declarada | No disponible |
| Qwen4-35B-A3B-INT4-PTQR (objetivo) | 35.000 M (~3.000 M activos) | No disponible | safetensors INT4 | Apache 2.0 | AMD MI100 / ROCm |

No se dispone de información sobre otros borradores de decodificación especulativa comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El borrador no es utilizable de forma autónoma: requiere el objetivo Qwen4-35B-A3B-INT4-PTQR para tokenizador, embeddings, cabeza de salida y estados ocultos condicionantes.
- La licencia del borrador no está declarada por el autor original (RadixArk); el uso comercial debe evaluarse con cautela, ya que solo el objetivo declara Apache 2.0.
- La calidad retenida es modesta: 88/168 coincidencias en contexto corto y 34/84 en contexto largo, lo que implica que una fracción significativa de propuestas será rechazada por el objetivo.
- El autor reporta una limitación en la selección automática de herramientas observada en cuatro tarjetas con transferencias peer-to-peer de GPU deshabilitadas; conviene verificar la configuración de XGMI en producción.
- La receta de servicio depende de un fork específico de vLLM (`curvedinf/int8-vllm`) y de un checkout hermano (`int8-aiter`), lo que limita la portabilidad y aumenta el coste de mantenimiento.
- No se documentan sesgos, riesgos de alucinación ni comportamiento multilingüe del borrador; estos dependen del objetivo y no están cubiertos en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no existe validación comunitaria independiente de los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voodooquant/Qwen4-35B-A3B-DFlash2-INT8-PTQR
- Modelo objetivo emparejado: https://huggingface.co/voodooquant/Qwen4-35B-A3B-INT4-PTQR
- Checkpoint original de RadixArk: https://huggingface.co/RadixArk/Qwen4-35B-A3B-Dflash2/tree/cb9d9b21871526620506c9a6fb4d3f5ffff1bdc7
- Manifiesto PTQR: https://huggingface.co/voodooquant/Qwen4-35B-A3B-DFlash2-INT8-PTQR/blob/main/ptqr.json
- Resultados de calidad del objetivo: https://huggingface.co/voodooquant/Qwen4-35B-A3B-INT4-PTQR#quality-checks
- Receta de entrenamiento y servicio (repositorio int8-vllm): https://github.com/curvedinf/int8-vllm/blob/7f81d0bb3392ed1ff5ee7d7404f341d63ae6f572/docs/recipes/qwen4-35b.md#build-dflash2-and-the-native-mtp
