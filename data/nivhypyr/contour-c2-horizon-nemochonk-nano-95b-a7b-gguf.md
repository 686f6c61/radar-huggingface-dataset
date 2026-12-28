# nivhypyr/Contour-C2-Horizon-NemoChonk-Nano-95B-A7B-GGUF

## Resumen

Contour C2 Horizon es una cuantización GGUF de precisión mixta del modelo NemoChonk Nano 95B-A7B Preview de Mistral AI, publicada por el usuario nivhypyr (Nived Rajendran). Se trata de un modelo MoE (mixture of experts) de 95.192 millones de parámetros totales con aproximadamente 7.000 millones activos por token, distribuido en un único archivo de 45,8 GB pensado para equipos con 64 GB de memoria unificada, como los Apple Silicon de gama alta.

El archivo no es un modelo nuevo, sino una requantización de los pesos MXFP4 originales: más de la mitad de los pesos de expertos conservan el formato 4-bit original y el resto se refutaron tablas de 3-bit para minimizar la divergencia KL respecto al modelo base. El resultado es una fidelidad notablemente superior a la variante C2 Regular, con una deriva un 85% menor en prosa y un 92% menor en código no visto durante la calibración.

Es relevante ahora porque demuestra que es posible ejecutar un modelo MoE de casi 100.000 millones de parámetros en hardware de consumo de 64 GB con llama.cpp, manteniendo un rendimiento competitivo (155/164 en HumanEval+) y velocidades de decodificación de en torno a 68 tokens por segundo tras un prompt de 4.096 tokens en un Apple M5 Max. La licencia es la Mistral 5 Ecosystem Open Weight License, que impone restricciones específicas a revisar antes de un uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mixture of experts) sobre transformer, según etiquetas del repositorio y modelo base Mistral; detalles de atención no disponibles |
| Parametros totales | 95.192.439.439 (95.192 millones) |
| Parametros activos | ~7.000 millones (designación A7B) |
| Longitud de contexto | Hasta 131.024 tokens verificados en la práctica; el autor reporta pruebas con 126.000 tokens y configuración de servidor con -c 32768. Longitud máxima oficial no disponible |
| Tipos de cuantizacion | Mixta: IQ3_XXS (3-bit), MXFP4 (4-bit original), Q4_K, Q6_K, Q8_0, F32 |
| Idiomas soportados | No disponibles en la ficha; la model card está en inglés y no declara lista de idiomas |
| Licencia | mistral-5-ecosystem-open-weight-license (etiqueta license: other) |
| Formato de pesos | GGUF (single file, 45.801.221.568 bytes; SHA-256 d8d046ac464ef185e563acdeb65c66e06d815d59ab199f1520a42c25b5881557) |

## Arquitectura y entrenamiento

Archivo cuantizado de precisión mixta sobre NemoChonk Nano 95B-A7B Preview de Mistral AI. La composición por bits del GGUF es la siguiente: 16,03 GB (46,4% de los expertos) en IQ3_XXS en la cara up de los expertos de 14 capas y down en 12; 26,12 GB (53,6% de los expertos) en 4-bit, de los cuales 25,67 GB son MXFP4 (formato original) en las otras 14 capas up y 16 down, y 0,45 GB en Q4_K para el token embedding; 3,26 GB en Q6_K para la mayor parte de la atención, expertos compartidos, las 4 capas densas y la salida; 0,18 GB en Q8_0 para las proyecciones de entrada y salida de los expertos, keys y values de las 8 capas de atención completa y tablas pequeñas; 0,19 GB en F32 para normas, router y otras tablas menores. Total: 45,78 GB.

No se dispone de datos sobre el entrenamiento original del modelo base (número de tokens, composición del dataset, RLHF/DPO). La cuantización se realizó con calibración sobre texto en prosa (Wiki) y código de llama.cpp y de la biblioteca estándar de Python; la identidad de los tensores del archivo final se verificó frente a la copia de prueba usada para las mediciones de deriva. No incluye decodificación especulativa integrada. Se requiere llama.cpp build b13448 (commit 3ea58b1) o superior, la única build probada por el autor.

## Capacidades

- Generación de texto conversacional con pipeline text-generation.
- Razonamiento de alta intensidad: los benchmarks se ejecutaron con "high reasoning effort"; existen etiquetas think en la variante base según la referencia del autor.
- Generación y finalización de código: 155/164 en HumanEval+ completo, con soporte observado en C (Redis), Python (Django) y C++ (llama.cpp).
- Matemáticas: 98,4% en GSM8K (subconjunto de 250 preguntas).
- Razonamiento científico: 80,0% en GPQA Diamond (subconjunto de 50 preguntas).
- Seguimiento de instrucciones: 94,5% estricto en IFEval (subconjunto de 200).
- Capacidades de visión: el autor probó el modelo con un proyector de visión BF16 y una imagen simple; el alcance completo de visión no está detallado.
- Manejo de contextos extensos: mediciones reales con prompts de 126.000 tokens sin swap en un M5 Max de 64 GB.
- Soporte de tool calling y agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Asistente de código en local para equipos Mac de 64 GB: el modelo completa código en C, Python y C++ con alta fidelidad al original (98,60% top-1 en código de llama.cpp) y 68 tokens/s tras prompt de 4.096 tokens, suficiente para autocompletado interactivo sin depender de la nube.
- Revisión y refactorización de repositorios extensos: la ventana de 131.000 tokens permite cargar archivos completos o múltiples módulos y razonar sobre ellos, con 58 tokens/s sostenidos a 126.000 tokens de contexto.
- Resolución de problemas de matemáticas y razonamiento cuantitativo: el 98,4% en GSM8K lo hace adecuado para tutores o verificadores aritméticos en entornos escolares o de análisis financiero, ejecutándose localmente.
- Preguntas de dominio científico: con 80% en GPQA Diamond, puede emplearse como primer filtro en pipelines de respuesta a preguntas técnicas de física, química o biología, siempre con verificación humana.
- Atención al cliente multi-turno: la combinación de contexto largo y MoE de alta eficiencia permite mantener conversaciones extensas con historial completo sin degradar el rendimiento en hardware de consumo.
- Evaluación de instrucciones y generación estructurada: el 94,5% de IFEval estricto lo hace viable para pipelines que requieren formato y reglas severas, como extracción de datos o generación de informes con plantillas.
- Investigación en cuantización: sirve como referencia comparativa de deriva KL entre esquemas de bits mixtos (IQ3_XXS + MXFP4) para desarrolladores que diseñan sus propias cuantizaciones GGUF.

## Benchmarks y rendimiento

| Tarea | Alcance | C2 Horizon | Intervalo 95% | C2 Regular |
|---|---|---:|---:|---:|
| HumanEval+ | Completo | 155/164 (94,5%) | 89,9–97,1% | 153/164 |
| HumanEval base | Misma ejecución | 162/164 | — | 161/164 |
| GPQA Diamond | Subconjunto | 40/50 (80,0%) | 67,0–88,8% | 41/50 |
| GSM8K | Subconjunto | 246/250 (98,4%) | 96,0–99,4% | 246/250 |
| IFEval estricto | Subconjunto | 189/200 (94,5%) | 90,4–96,9% | 187/200 |

| Texto de calibración | KL Horizon ↓ | KL Regular ↓ | Reducción | Top-1 Horizon | Top-1 Regular |
|---|---:|---:|---:|---:|---:|
| Wiki prose | 0,008651 | 0,059452 | 85% | 95,82% | 91,51% |
| Código llama.cpp | 0,005628 | 0,023232 | 76% | 98,60% | 97,26% |
| Código Redis (C) | 0,018160 | 0,222042 | 92% | 97,45% | 89,77% |
| Código Django (Python) | 0,015481 | 0,221435 | 93% | 97,59% | 89,92% |

Las diferencias en benchmarks entre Horizon y Regular no son estadísticamente significativas; la ventaja principal de Horizon es la menor divergencia KL respecto al modelo original. Las filas de Redis y Django son las más representativas de código fuera del texto de calibración.

## Requisitos de hardware

- VRAM/memoria unificada: 46,75 GiB de pico en 32K de contexto con preguntas cortas; 47,89 GiB con 131K de contexto rellenado a 126.000 tokens; 50,46 GiB con proyector de visión BF16, medidos en un Apple M5 Max de 64 GB, incluyendo el resto del sistema y sin swap.
- GPU recomendadas: no hay pruebas publicadas para GPU dedicadas; el autor menciona cálculos con -ncmoe (offload de expertos) para tarjetas gráficas, pero no están verificados.
- Consumo: concebido para máquinas de 64 GB de memoria unificada (Mac Studio o MacBook Pro con Apple Silicon M-series de gama alta). No cabe en GPU de consumo convencionales de 24 GB sin offload intensivo a RAM, no verificado.
- Despliegue: llama.cpp build b13448 o superior (única build probada), con ejemplo de servidor: llama-server -m <archivo>.gguf -c 32768 -ngl 999 -np 1 -fa on -ctk f16 -ctv f16 --no-context-shift --cache-ram 0. Ollama, vLLM, TGI y otros: no disponibles o no probados.
- Latencia y throughput: aproximadamente 68 tokens/s tras un prompt de 4.096 tokens en un M5 Max de 64 GB; 58 tokens/s tras 126.000 tokens. El servidor requiere --cache-ram 0 en Mac de 64 GB para evitar agotar memoria en ejecuciones largas.

## Comparativa con modelos similares

| Modelo | Parámetros | Cuantización | Tamaño | Benchmarks destacados | Licencia |
|---|---|---:|---:|---|---|
| Contour C2 Horizon 95B-A7B | 95B totales / 7B activos | Mixta 3/4-bit (IQ3_XXS + MXFP4) | 45,8 GB | HumanEval+ 94,5%, GSM8K 98,4%, GPQA 80,0% | mistral-5-ecosystem-open-weight-license |
| Contour C2 Regular 95B-A7B | 95B totales / 7B activos | Mixta | 38,8 GB | HumanEval+ 153/164, GSM8K 246/250 | misma |
| Contour C2 Lite 95B-A7B | 95B totales / 7B activos | Mixta | 29,4 GB | no disponible | misma |
| NemoChonk Nano 95B-A7B Preview (base) | 95B totales / 7B activos | MXFP4 original | no disponible | no disponible | mistral-5-ecosystem-open-weight-license |

No se dispone de datos de otros modelos comparables de Mistral o de terceros en la información proporcionada.

## Limitaciones y advertencias

- Es una cuantización, no un modelo reentrenado: la pérdida de fidelidad frente al original existe aunque sea menor que en C2 Regular; la deriva KL puede traducirse en degradación en tareas no evaluadas.
- Los benchmarks están en subconjuntos pequeños (50 preguntas en GPQA, 250 en GSM8K, 200 en IFEval), con intervalos de confianza amplios; no son concluyentes.
- La calibración incluyó código de llama.cpp y librería estándar de Python, lo que puede sesgar la evaluación hacia esos dominios; los datos de Redis y Django reflejan una deriva mayor, más realista.
- El modelo de visión BF16 solo se probó con una imagen simple; capacidades de visión multipágina o documentales no verificadas.
- Longitud máxima de contexto oficial no disponible; aunque se han probado 126.000 tokens, no hay confirmación de la ventana máxima soportada.
- Restricciones de licencia: Mistral 5 Ecosystem Open Weight License (license: other) puede imponer condiciones al uso comercial, redistribución o adaptación; revisar LICENSE.md antes de desplegar.
- Riesgo de alucinación: inherente a todo modelo de lenguaje; los benchmarks de matemáticas y código no miden fiabilidad factual.
- Uso de early warnings de memoria: sin --cache-ram 0 en Mac de 64 GB, el servidor puede consumir varios GB adicionales y agotar la memoria en ejecuciones prolongadas.
- La build de llama.cpp probada es única (b13448); otras versiones pueden añadir incompatibilidades no detectadas.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nivhypyr/Contour-C2-Horizon-NemoChonk-Nano-95B-A7B-GGUF
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Variante C2 Regular: https://huggingface.co/nivhypyr/Contour-C2-NemoChonk-Nano-95B-A7B-GGUF
- Variante C2 Lite: https://huggingface.co/nivhypyr/Contour-C2-Lite-NemoChonk-Nano-95B-A7B-GGUF
