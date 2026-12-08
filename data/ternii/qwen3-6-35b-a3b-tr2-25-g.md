# Ternii/Qwen3.6-35B-A3B-TR2.25-G

## Resumen

Qwen3.6-35B-A3B-TR2.25-G es una cuantización ternaria del modelo Qwen3.6-35B-A3B publicada por el usuario Ternii (Wai Chung) bajo licencia Apache-2.0. El modelo base es un transformer de tipo mezcla de expertos (MoE) desarrollado por el equipo Qwen, y esta versión concreta almacena los pesos como trits (dígitos ternarios) en una rejilla simétrica de 9, 27 o 81 niveles, con una escala de 16 bits por cada grupo de 128 pesos. El resultado es un promedio de 2,25 trits por peso, lo que reduce el tamaño en memoria de los pesos a 16,09 GiB frente a los 19,55 GiB del checkpoint NVFP4 de NVIDIA.

La propuesta del autor no es reentrenar ni afinar el modelo, sino traducir sus pesos a una representación ternaria calibrada con GPTQ (de ahí el sufijo -G) y servirla mediante un plugin de vLLM llamado `tritq-qwen36`, que añade el método de cuantización `trit`. El repositorio contiene únicamente el modelo de texto (sin el codificador de visión), la cabeza de predicción multi-token (MTP) en coma flotante de bloque de 8 bits, y el tokenizador, la plantilla de chat y la configuración originales de Qwen.

Es relevante ahora porque demuestra que una cuantización agresiva a ~2,25 bits por peso puede mantener la precisión en los benchmarks centrales (GSM8K, HumanEval+, MBPP+, IFEval, MMLU-Pro) respecto a NVFP4, al tiempo que mejora el throughput de decodificación (x1,41 a un usuario) y reduce el espacio en memoria en aproximadamente un 18 %. El precio a pagar es un procesamiento de prompt más lento (x0,65) y una caída notable en matemáticas multilingües (MGSM).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) con cabeza MTP; cuantización ternaria TR |
| Parametros totales | 10.233.365.632 (según safetensors); el nombre comercial indica 35B-A3B sobre el modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible en la información proporcionada; el ejemplo de arranque usa `--max-model-len 16384` |
| Tipos de cuantizacion | Ternaria TR a 2,25 trits/peso (rejilla simétrica de 9, 27 o 81 niveles, escala de 16 bits por grupo de 128 pesos); cabeza MTP en coma flotante de bloque de 8 bits |
| Idiomas soportados | en (inglés); el modelo base Qwen es multilingüe, pero la model card declara solo inglés |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (tensores trit empaquetados); existe variante GGUF en `Ternii/Qwen3.6-35B-A3B-TR2.25-G-GGUF` |

## Arquitectura y entrenamiento

El modelo base Qwen3.6-35B-A3B es un transformer de mezcla de expertos con cabeza de predicción multi-token (MTP), lo que permite decodificación especulativa nativa. Esta versión no modifica la arquitectura, el tokenizador ni la plantilla de chat: solo transforma los pesos. La cuantización TR almacena cada peso como un código entero pequeño sobre una rejilla ternaria simétrica, con una escala de 16 bits compartida por cada grupo de 128 pesos; la calibración GPTQ (-G) ajusta esos códigos para minimizar el error de reconstrucción. No hay reentrenamiento ni fine-tuning.

La innovación principal es el runtime: el plugin `tritq-qwen36` para vLLM 0.28.0 implementa el método de cuantización `trit` y activa por defecto el Model Runner V2 de vLLM, la decodificación especulativa MTP con hasta 6 tokens de borrador y una "parada por confianza" (TQ_CSTOP=0.7,3) que detiene el borrador cuando la probabilidad top-1 cae por debajo de 0,7 con una sola petición, y limita a 3 tokens de borrador con dos o más peticiones. La cabeza de borrador es dispersa y cubre todos los idiomas por defecto, con alternativas `english` (primeras 100.000 filas del vocabulario) y `full`. El autor advierte que la cabeza de borrador y la parada por confianza no son neutrales respecto a la salida, ya que alteran el redondeo en coma flotante y pueden cambiar el texto greedy en algunos prompts.

Los datasets listados en las etiquetas del repositorio (nvidia/OpenCodeInstruct, EleutherAI/hendrycks_math, openai/gsm8k) corresponden presumiblemente a la calibración de la cuantización, no a un entrenamiento del modelo.

## Capacidades

- Generación de texto conversacional y razonamiento general, heredados del modelo base Qwen3.6-35B-A3B.
- Generación de código: HumanEval+ 88,41 y MBPP+ 76,72 en la evaluación del autor.
- Razonamiento matemático: GSM8K 90,83; matemáticas multilingües (MGSM, 11 idiomas) 81,9.
- Seguimiento de instrucciones: IFEval (prompt strict) 82,62.
- Conocimiento general: MMLU-Pro 77,7.
- Function calling: BFCL v4 con 81,5, superior a NVFP4 (79,2) según el autor, aunque el dato proviene de una sola categoría y de una única sesión de servidor.
- Decodificación especulativa MTP con parada por confianza, configurable por variables de entorno.
- Modo thinking del modelo base: los benchmarks se ejecutaron con thinking desactivado (`enable_thinking: false`); la plantilla de chat de Qwen lo soporta.
- Visión: no incluida en este repositorio (codificador de visión eliminado); el autor menciona que podría publicarse una variante con la torre de visión.
- Multilingüe: limitado en la práctica; la model card declara solo inglés y MGSM es el punto débil medido.

## Casos de uso

- Servicio de generación de texto en DGX Spark con vLLM: el checkpoint ocupa 16,09 GiB de pesos en GPU (17,43 GiB con cabeza MTP y cabeza de borrador), lo que permite servirlo en un único dispositivo con memoria unificada y `--gpu-memory-utilization 0.6`, dejando margen para caché KV en fp8.
- Asistente de código en producción: con HumanEval+ de 88,41 y soporte de function calling (BFCL v4 81,5), puede integrarse en pipelines de revisión o generación de parches mediante un cliente compatible con la API de OpenAI.
- Despliegue con decodificación especulativa: la combinación de MTP y parada por confianza ofrece 180,9 tokens/s a un usuario, adecuada para aplicaciones interactivas de baja latencia en las que el coste por token importa.
- Razonamiento matemático en inglés: GSM8K de 90,83 lo hace apto para tutoría o verificación de problemas aritméticos en inglés, evitando consultas multilingües donde MGSM cae a 81,9.
- Evaluación comparativa de cuantizaciones: sirve como referencia para estudiar el compromiso entre tamaño, velocidad y precisión frente a NVFP4 en el mismo hardware y las mismas condiciones de servidor.
- Serving multi-usuario moderado: con `--max-num-seqs 8` y la configuración multi-usuario recomendada (desactivar TQ_CSTOP y usar 3 tokens de borrador), mantiene 82,4 tokens/s por usuario a 4 usuarios y 54,1 a 8 usuarios.
- Experimentación en Mac y llama.cpp: la variante GGUF del mismo autor permite probar el modelo fuera del stack de vLLM, aunque con prestaciones distintas a las medidas.

## Benchmarks y rendimiento

Datos publicados por el autor, comparando TR2.25-G con el checkpoint NVFP4 de NVIDIA (`nvidia/Qwen3.6-35B-A3B-NVFP4`), mismo DGX Spark, mismo vLLM 0.28.0, solo texto, thinking desactivado:

| Benchmark | TR2.25-G | NVFP4 | Observación |
|---|---|---|---|
| GSM8K | 90,83 | 91,10 | sin diferencia significativa |
| HumanEval+ | 88,41 | 89,02 | sin diferencia significativa |
| MBPP+ | 76,72 | 76,19 | sin diferencia significativa |
| IFEval (prompt strict) | 82,62 | 84,29 | sin diferencia significativa |
| MMLU-Pro | 77,7 | 77,3 | sin diferencia significativa |
| BFCL v4 function calling | 81,5 | 79,2 | TR por delante; una sola sesión de servidor frente a datos agrupados de varias sesiones |
| MGSM (11 idiomas) | 81,9 | 84,2 | TR significativamente peor (mayor caída en bengalí) |

Rendimiento y memoria:

| Métrica | TR2.25-G | NVFP4 | Diferencia |
|---|---|---|---|
| Pesos en GPU | 16,09 GiB | 19,55 GiB | 18 % menor |
| Con cabeza MTP y borrador | 17,43 GiB | 21,13 GiB | ~18 % menor |
| Decodificación, 1 usuario | 180,9 tok/s | 128,0 tok/s | x1,41 |
| Decodificación por usuario a 4 / 8 usuarios | 82,4 / 54,1 tok/s | 70,5 / 49,6 tok/s | x1,17 / x1,09 |
| Procesamiento de prompt (2.048 tokens) | ~3,4k tok/s | ~5,2k tok/s | x0,65 (más lento) |

El autor advierte que "sin diferencia significativa" no implica igualdad: con estos tamaños de test solo se detectarían brechas de unos 2 puntos en GSM8K y 4 puntos en HumanEval+. La comparación de MGSM se ejecutó con la ruta de motor propia del autor (Model Runner V2, overlay y parada por confianza) en ambos modelos, no con vLLM estándar.

## Requisitos de hardware

- VRAM estimada: 16,09 GiB solo para los pesos del modelo de texto; 16,99 GiB con cabeza MTP y cabeza de borrador en inglés y código; 17,43 GiB con la cabeza de borrador dispersa. Hay que añadir la caché KV (configurada en fp8 en el ejemplo) y el margen de `--gpu-memory-utilization`.
- GPU recomendadas: el autor valida el despliegue en NVIDIA DGX Spark con memoria unificada. No se proporcionan medidas para A100, H100 ni RTX 4090.
- GPU de consumo: no confirmado en la información disponible; el tamaño de pesos (~17 GiB con cabezas) excede la VRAM de una RTX 4090 de 24 GB solo si se deja margen suficiente para caché KV, por lo que no puede afirmarse que quepa con holgura.
- Opciones de despliegue: vLLM 0.28.0 con el plugin `tritq-qwen36` (imagen Docker `ghcr.io/ternii-ai/tritq-qwen36:0.2` o compilación desde `github.com/ternii-ai/tritq-vllm`); cliente compatible con la API de OpenAI en `http://localhost:8000/v1`. Para Mac y llama.cpp existe la variante GGUF.
- Latencia y throughput: 180,9 tokens/s de decodificación a un usuario; ~3,4k tokens/s de procesamiento de prompt con 2.048 tokens; 82,4 y 54,1 tokens/s por usuario a 4 y 8 usuarios respectivamente (respuestas largas).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Precisión clave | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.6-35B-A3B-TR2.25-G | 10,23B en safetensors (nominal 35B-A3B) | no disponible | GSM8K 90,83; HumanEval+ 88,41; MMLU-Pro 77,7 | Apache-2.0 | Hugging Face, vLLM con plugin, GGUF |
| nvidia/Qwen3.6-35B-A3B-NVFP4 | mismo modelo base | no disponible | GSM8K 91,10; HumanEval+ 89,02; MMLU-Pro 77,3 | Apache-2.0 (modelo base) | Hugging Face, vLLM estándar |
| Qwen/Qwen3.6-35B-A3B (BF16) | 35B-A3B | no disponible | no disponible en esta información | Apache-2.0 | Hugging Face |

La comparación directa solo es posible frente a NVFP4, que es el checkpoint con el que el autor midió. Frente al modelo base en BF16 no hay datos de benchmarks ni de memoria en la información proporcionada.

## Limitaciones y advertencias

- La cuantización ternaria introduce pérdida de precisión: MGSM cae de 84,2 a 81,9, con la mayor degradación en bengalí; el resto de benchmarks muestra diferencias dentro del margen de detección del test, no igualdad.
- El procesamiento de prompt es un 35 % más lento que NVFP4 (x0,65), lo que penaliza cargas con prompts largos o RAG intensivo.
- La cabeza de borrador y la parada por confianza alteran el redondeo en coma flotante y pueden cambiar el texto greedy en algunos prompts; no son neutrales respecto a la salida.
- El repositorio no incluye visión: el codificador de visión fue eliminado; solo hay modelo de texto.
- Idioma declarado: inglés. El rendimiento multilingüe es el punto débil medido y la cabeza de borrador `english` empeora aún más otros idiomas.
- Requiere un runtime específico (vLLM 0.28.0 + plugin `tritq-qwen36`); no es servible con vLLM estándar ni con TGI sin soporte del método `trit`.
- El autor reconoce que la comparación de BFCL v4 procede de una sola sesión de servidor y de una única categoría, frente a datos NVFP4 agrupados de varias sesiones en días distintos; tómese con cautela.
- Riesgo de alucinación inherente al modelo base; no se han publicado evaluaciones de sesgo en la información disponible.
- Licencia Apache-2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base Qwen3.6-35B-A3B y del plugin de runtime por separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.25-G
- Variante GGUF: https://huggingface.co/Ternii/Qwen3.6-35B-A3B-TR2.25-G-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint NVFP4 de NVIDIA: https://huggingface.co/nvidia/Qwen3.6-35B-A3B-NVFP4
- Runtime y plugin vLLM: https://github.com/ternii-ai/tritq-vllm
- Imagen Docker: ghcr.io/ternii-ai/tritq-qwen36:0.2
