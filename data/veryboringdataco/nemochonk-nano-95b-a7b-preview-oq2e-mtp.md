# VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp

## Resumen

NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp es una cuantización MLX del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicada por VeryBoringDataCo. Se trata de un checkpoint cuantizado con el cuantizador de precisión mixta oQ de oMLX en nivel oQ2e (nivel 2 en modo enhanced, con matriz de importancia), manteniendo la cabeza de predicción multi-token (MTP) y la torre de visión del modelo base. El resultado es un checkpoint de 38,7 GB en disco con una media efectiva de 3,091 bits por peso.

El modelo base es un modelo multimodal de tipo MoE con aproximadamente 95,2B parámetros en el modelo de lenguaje y 7B activos (según la nomenclatura A7B), orientado a tareas de image-text-to-text, conversación y razonamiento. La cuantización está pensada para ejecutarse en Apple Silicon mediante MLX y oMLX, y conserva la mayor parte de la calidad del modelo original: en LiveCodeBench v6 obtiene un 69,1%, frente al 73,7% del nivel oQ4e.

Su relevancia radica en que permite ejecutar un modelo MoE multimodal de gran tamaño en hardware Apple con memoria unificada, a costa de una pérdida moderada de rendimiento en tareas de código, y con licencia Mistral 5 Ecosystem Open-Weight.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (image-text-to-text), transformer con torre de visión y cabeza MTP; detalles internos no disponibles |
| Parametros totales | 100,162B (95,192B LM + 1,670B visión + 3,300B MTP) |
| Parametros activos | 7B (según nomenclatura A7B del modelo base; no verificado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | oQ2e (precisión mixta: affine 2-bit grupo 64, MXFP4 grupo 32, affine 8-bit grupo 64, BF16); media efectiva 3,091 bits/peso |
| Idiomas soportados | 50 idiomas: en, fr, de, es, pt, it, ja, ko, ru, zh, ar, fa, id, ms, ne, pl, ro, sr, sv, tr, uk, vi, hi, bn, bg, hr, cs, da, nl, et, fi, el, hu, ga, lv, lt, mt, sk, sl, th, he, ta, te, kn, ml, mr, gu, ur, or |
| Licencia | mistral-5-ecosystem-open-weight-license |
| Formato de pesos | MLX safetensors (para Apple Silicon) |

## Arquitectura y entrenamiento

El modelo base es un MoE multimodal de Mistral con aproximadamente 95,2B parámetros en el modelo de lenguaje y 7B activos, más una torre de visión de 1,67B parámetros y una cabeza de predicción multi-token (MTP) de 3,3B parámetros. La arquitectura exacta del transformer, los datos de entrenamiento, el número de tokens y si hubo RLHF o DPO no están disponibles en la información proporcionada.

La innovación destacable de este checkpoint es la cuantización. Se aplicó el cuantizador oQ de oMLX v0.8.6rc2 en nivel oQ2e (modo enhanced con matriz de importancia), con un conjunto de calibración `oqe_code_multilingual` de 128 muestras de 512 tokens y grupo de 64. La asignación de bits por tensor es heterogénea: el 90,05% de los pesos lógicos quedan en affine 2-bit (grupo 64), un 3,2% en MXFP4 (grupo 32, heredado del formato original del modelo base), un 5,0% en affine 8-bit y un 1,7% en BF16. La cuantización es determinista: reconstruir el nivel oQ2.7e-mtp con los mismos ajustes produjo pesos idénticos bit a bit. La cabeza MTP se conserva, lo que permite decodificación especulativa, y la torre de visión está incluida.

## Capacidades

- Generación de texto y conversación multi-turno.
- Razonamiento con modo thinking (la evaluación se realizó con thinking activado).
- Generación de código: el modelo obtiene un 69,1% en LiveCodeBench v6 con esta cuantización.
- Capacidades multimodales image-text-to-text mediante la torre de visión incluida.
- Decodificación especulativa gracias a la cabeza MTP preservada.
- Soporte multilingüe en 50 idiomas, incluyendo español, inglés, francés, alemán, portugués, italiano, chino, japonés, coreano, árabe, hindi y tailandés.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades de audio: no disponibles.

## Casos de uso

- Asistente de código en local para Apple Silicon: el modelo puede integrarse en flujos de desarrollo con oMLX para autocompletar, explicar y refactorizar código, aprovechando su rendimiento en LiveCodeBench y la decodificación especulativa de la cabeza MTP para reducir latencia.
- Atención al cliente multilingüe: con 50 idiomas soportados, puede gestionar conversaciones multi-turno en español, inglés, francés, alemán y otros idiomas sin cambiar de modelo, desplegado en un Mac Studio con memoria unificada.
- Procesamiento de documentos con imágenes: al ser un modelo image-text-to-text con torre de visión, puede extraer información de capturas, diagramas y documentos escaneados y responder preguntas sobre ellos.
- Generación de código en pipelines de integración continua: puede ejecutarse como servicio local en oMLX para revisar parches, generar tests o resumir cambios, con la ventaja de no enviar código a servicios externos.
- Asistente de razonamiento con modo thinking: para tareas que requieren cadenas de razonamiento largas, el modo thinking permite generar hasta 32.768 tokens de salida (límite usado en la evaluación) antes de dar la respuesta final.
- Desarrollo y evaluación de cuantizaciones: investigadores pueden usar este checkpoint como referencia para comparar niveles de cuantización oQ (oQ2e frente a oQ2.5e, oQ3e, oQ4e) con el mismo harness de evaluación.
- Despliegue en entornos con memoria unificada de 64 GB o superior: con un pico de 45 GB en inferencia según la evaluación, es adecuado para Mac Studio y equipos Apple con 64 GB o más.

## Benchmarks y rendimiento

Evaluación en LiveCodeBench v6 (175 problemas, ejecutando cada programa contra tests públicos y ocultos, harness local independiente, thinking activado, muestreo determinista, 32.768 tokens máximos de salida, 4 peticiones en paralelo, servido por oMLX, mediana de 3 ejecuciones):

| Nivel | Tamaño | LiveCodeBench v6 | Cortes por límite | Minutos/ejecución | Memoria pico |
|---|---|---|---|---|---|
| oQ2e-mtp (este repo) | 38,7 GB | 69,1% | 46 de 175 | 184 | 45,0 GB |
| oQ2.5e-mtp | 42,4 GB | 72,6% | 35 de 175 | 162 | 48,0 GB |
| oQ2.7e-mtp | 44,0 GB | 72,0% | 35 de 175 | 159 | 49,4 GB |
| oQ3e-mtp | 50,0 GB | 73,7% | 35 de 175 | 152 | 55,2 GB |
| oQ3.5e-mtp | 52,4 GB | 72,6% | 39 de 175 | 151 | 55,1 GB |
| oQ4e-mtp | 58,5 GB | 73,7% | 35 de 175 | 152 | 60,5 GB |

Las tres ejecuciones de este repositorio dieron 69,1%, 69,7% y 69,1%. El autor advierte que la puntuación es sensible a las muestras de calibración: reconstruir oQ2.7e-mtp con otras semillas dio 76,0% y 73,1% frente al 72,0% publicado, por lo que diferencias de pocos puntos entre niveles están dentro de la variación entre builds; solo oQ2e-mtp es claramente inferior.

Rendimiento medido en Mac Studio (M5 Ultra, 256 GB) con oMLX v0.8.6rc2, prompt de 8K u 16K y 1.024 tokens generados:

| Prompt | Peticiones en paralelo | Prefill tok/s | Salida tok/s | Tiempo total | Memoria pico |
|---|---|---|---|---|---|
| 8K | 1 | 4.508 | 107 | 9,6 s | 42,4 GB |
| 8K | 2 | 4.075 | 119 | 17,2 s | 44,9 GB |
| 8K | 4 | 4.114 | 174 | 23,5 s | 49,6 GB |
| 8K | 8 | 4.010 | 225 | 36,4 s | 55,8 GB |
| 16K | 1 | 4.546 | 91 | 11,2 s | 42,8 GB |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la información disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: pico de 42,4 GB para un prompt de 8K y una petición; 55,8 GB con 8 peticiones en paralelo (medido en Mac Studio M5 Ultra).
- GPU recomendadas: Apple Silicon con memoria unificada de 64 GB o superior (Mac Studio M5 Ultra de 256 GB es el equipo de referencia); no es compatible con GPU NVIDIA en su formato actual, ya que los pesos son MLX safetensors.
- ¿Cabe en GPU de consumo? En Apple Silicon de 64 GB o más, sí; no está pensado para GPUs de consumo NVIDIA.
- Opciones de despliegue: oMLX (v0.8.6rc2 o superior) y MLX como librería. No se ofrece GGUF ni safetensors estándar en este repositorio.
- Latencia y throughput: 107 tok/s de salida con 1 petición y prompt de 8K; 225 tok/s con 8 peticiones en paralelo; prefill de unos 4.000-4.500 tok/s.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | LiveCodeBench v6 | Formato | Licencia |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp (este) | 100,162B totales / 7B activos | No disponible | 69,1% | MLX safetensors | mistral-5-ecosystem-open-weight-license |
| NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp | 100,162B totales / 7B activos | No disponible | 73,7% | MLX safetensors | mistral-5-ecosystem-open-weight-license |
| NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp | 100,162B totales / 7B activos | No disponible | 73,7% | MLX safetensors | mistral-5-ecosystem-open-weight-license |
| mistralai/NemoChonk-Nano-95B-A7B-Preview (base) | 100,162B totales / 7B activos | No disponible | No disponible | No disponible | mistral-5-ecosystem-open-weight-license |

No se dispone de datos de benchmarks del modelo base ni de modelos comparables de otras familias en la información proporcionada, por lo que la comparativa se limita a los distintos niveles de cuantización oQ del mismo modelo.

## Limitaciones y advertencias

- La cuantización oQ2e es el nivel con peor rendimiento de la familia: 69,1% en LiveCodeBench v6 frente a 73,7% de oQ4e, con 46 de 175 problemas cortados por límite de tokens.
- La puntuación en benchmarks es sensible a las muestras de calibración de la cuantización; diferencias de pocos puntos entre builds pueden deberse a la semilla de calibración, no al nivel.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no disponible en la información proporcionada; como cualquier modelo de lenguaje, existe riesgo en tareas de código y factuales.
- Longitud de contexto máxima: no disponible; las pruebas se realizaron con prompts de 8K y 16K.
- La licencia mistral-5-ecosystem-open-weight-license impone restricciones de uso comercial; es necesario revisar LICENSE.md antes de desplegar en producción.
- El formato es exclusivamente MLX safetensors para Apple Silicon; no hay GGUF ni safetensors estándar en este repositorio, lo que limita el despliegue a hardware Apple.
- Los pesos enrutados del modelo base ya estaban en MXFP4, por lo que oQ no ofrece niveles superiores a 4 para este modelo.
- El repositorio tiene solo 78 descargas y 0 likes en el momento de la consulta, y la cuantización es una contribución de terceros (VeryBoringDataCo), no oficial de Mistral.
- El recuento de parámetros no está verificado por la plataforma y no debe usarse para inferir el tamaño de los pesos ni la VRAM.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/VeryBoringDataCo/NemoChonk-Nano-95B-A7B-Preview-oQ2e-mtp
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Cuantizador oMLX: https://github.com/jundot/omlx
- Niveles alternativos de cuantización (enlaces citados en la model card): https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.5e-mtp, https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ2.7e-mtp, https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3e-mtp, https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ3.5e-mtp, https://huggingface.co/allenfp20/NemoChonk-Nano-95B-A7B-Preview-oQ4e-mtp
- Licencia: LICENSE.md en el repositorio del modelo
