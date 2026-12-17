# Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ

## Resumen

Inkling-2-Mini 8Q RCO-GPTQ es una cuantización de 8 bits del modelo base thinkingmachines/Inkling-2-Mini, publicada por el usuario Wa1k3r. El modelo original es un transformer con mezcla de expertos (MoE) "looped": 24 capas, de las cuales las 12 centrales se ejecutan tres veces con pesos compartidos, de modo que cada token atraviesa 48 aplicaciones de capa y el runtime mantiene 48 cachés. Cuenta con 128 expertos por capa y 8 activos por token, y una ventana de contexto de 524.288 tokens.

El interés de esta versión reside en la estrategia de cuantización: en lugar de decodificar los expertos (que el fabricante distribuye en formato NVFP4) y recuantizarlos, se copian bit a bit y solo se cuantizan a Q8_0 las matrices de atención (con redondeo calibrado GPTQ) y el resto de pesos. El resultado es un único archivo GGUF de 18,26 GB que permite ejecutar el modelo completo con contexto de 524.288 tokens en una GPU de 24 GB, algo imposible con una conversión estándar de 8 bits (27,8 GB). Incluye además el draft head propio del modelo empaquetado en el archivo para decodificación especulativa.

La ficha está dirigida a desarrolladores que necesitan evaluar si este archivo es adecuado para despliegue local de contexto largo. Es importante señalar que no es un archivo compatible con llama.cpp estándar: está pensado para LexiEngine (Vulkan), el motor de inferencia en Rust de la suite LexiSuite.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE) looped; 24 capas, 12 centrales repetidas 3 veces (48 aplicaciones de capa), 128 expertos por capa, 8 activos por token |
| Parametros totales | 26.388.288.144 (metadatos del Hub) |
| Parametros activos | No disponible (8 de 128 expertos por capa; no se publica la cifra exacta) |
| Longitud de contexto | 524.288 tokens (20 capas con ventana local de 1.024 tokens y 4 capas con contexto completo) |
| Tipos de cuantizacion | Expertos en NVFP4 (4 bits, copiados del checkpoint original); matrices de atención en Q8_0 con redondeo calibrado GPTQ; resto en Q8_0 o formato original |
| Idiomas soportados | inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único de 18.263.767.520 bytes, SHA-256 e2033b2d8b54335f22c1cbe3bbb4cfa5da642c70750443958ef4d65e064b37fa) |

## Arquitectura y entrenamiento

El modelo base es un MoE looped de 24 capas donde las 12 capas centrales se aplican tres veces compartiendo pesos, lo que da 48 aplicaciones de capa por token y obliga al runtime a mantener 48 cachés de atención. Cada capa tiene 128 expertos y activa 8 por token. La atención es híbrida: 20 capas operan con una ventana local de 1.024 tokens y 4 capas ven el contexto completo, lo que reduce el coste del contexto largo. El modelo base incluye un draft head propio para decodificación especulativa.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO en el modelo original. Respecto a la cuantización, el proceso con Quant Forge de LexiPanel consistió en calibrar con 16 ventanas de 512 tokens a través del modelo en precisión completa, registrar las entradas de cada matriz de atención y ajustar las 176 matrices de atención con GPTQ. Los expertos NVFP4 se copiaron bit a bit para no perder precisión ni inflar el tamaño. El draft head (54 tensores, 0,64 GB) se empaqueta en el mismo archivo.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento de contexto largo: recuperación verificada de 10 de 10 hechos plantados a lo largo de 523.264 tokens (desde el 1% hasta el 99% de la longitud del prompt).
- Decodificación especulativa con el draft head integrado en el archivo, sin checkpoint separado.
- Capacidad de mezcla de expertos con 8 expertos activos de 128 por capa.
- Atención híbrida local/global para gestionar contextos de medio millón de tokens.
- No se documentan capacidades de visión, audio, tool calling ni agentes en la información disponible.
- No se documenta modo de razonamiento extendido ni etiquetas think.

## Casos de uso

- Análisis de repositorios y documentación extensa: con 524.288 tokens de contexto y recuperación verificada a lo largo de todo el prompt, el modelo puede cargar un codebase o un conjunto de documentos completo y responder preguntas sobre cualquier sección sin fragmentación.
- Asistente local de contexto largo en una estación de trabajo con GPU de 24 GB: el archivo completo (pesos 17,62 GB, cachés 5,02 GB, scratch 0,58 GB) cabe en una Radeon RX 7900 XTX sin servir nada desde memoria del sistema, lo que permite uso offline con datos sensibles.
- Auditoría y revisión de contratos o expedientes largos: el modelo puede procesar documentos de cientos de miles de tokens en una sola pasada y localizar cláusulas concretas, gracias a la ventana global de 4 capas y la ventana local de 1.024 tokens en el resto.
- Generación interactiva con baja latencia en prompts cortos: con 2.417 tok/s de procesamiento de prompt a 4.096 tokens y 66,3 tok/s de generación, es adecuado para chat local en inglés con respuestas en streaming.
- Decodificación especulativa para acelerar generación en profundidades medias: a 16.384 tokens el draft head alcanza 105,7 tok/s frente a 56,1 tok/s en decodificación plana (1,9x), útil en tareas de resumen o extracción sobre prompts de decenas de miles de tokens.
- Despliegue en entornos con GPU AMD y Vulkan: al ejecutarse sobre LexiEngine (Rust, Vulkan), encaja en estaciones con Radeon donde las pilas CUDA no están disponibles.
- Evaluación de cuantizaciones y reproducibilidad: el archivo incluye hash SHA-256 y métricas de divergencia KL frente a la referencia, lo que facilita comparar variantes (fitted frente a plain-rounded) en pipelines de investigación.

## Benchmarks y rendimiento

Mediciones del autor sobre una Radeon RX 7900 XTX (24 GB), Intel i7-9700, Linux, Vulkan, filas de caché de 4 bits, decodificación greedy, 22 de noviembre de 2026:

| Longitud de prompt | Velocidad de prompt | Generación plana | Generación con draft head |
|---:|---:|---:|---:|
| 4.096 | 2.417 tok/s | 66,3 tok/s | no medido |
| 16.384 | 2.300 tok/s | 64,9 tok/s | 105,7 tok/s (5,7 tokens por paso) |
| 523.264 | 787,6 tok/s (11 min 4 s) | 40,1 tok/s | 39,6 tok/s frente a 37,0 plana (3,0 tokens por paso) |

Divergencia frente a una ejecución de referencia de los pesos publicados (1.024 posiciones, dos textos de 512 tokens; menor es mejor):

| Archivo | Cachés sin redondear: KL / mismo token top | Cachés de 4 bits: KL / mismo token top |
|---|---|---|
| Este archivo (fitted) | 0,00141 / 99,02% | 0,00549 / 97,56% |
| Plain-rounded | 0,00175 / 99,22% | 0,00499 / 97,56% |

El test de aceptación de la herramienta de cuantización sobre una ventana reservada dio KL 0,00214 (límite 0,02) y mismo token top 99,02% (mínimo 95%). Con cachés de 4 bits, la diferencia entre fitted y plain-rounded está dentro del ruido y la caché de 4 bits es la mayor fuente de error (≈0,005 frente a ≈0,002 con caché de 8 bits). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada a 524.288 tokens: 17,62 GB de pesos + 5,02 GB de cachés (524.288 posiciones, 48 slots) + 0,58 GB de scratch = 23,22 GB. Cabe en 24 GB con el modelo completo en la tarjeta.
- GPU recomendada: Radeon RX 7900 XTX (24 GB) es la plataforma medida y objetivo del proyecto. No se documentan mediciones en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo de 24 GB (RX 7900 XTX). En tarjetas de 16 GB o menos no cabe el contexto completo; no se publican cifras para contextos reducidos.
- Motor de despliegue: LexiEngine (Vulkan, Rust). No es compatible con llama.cpp estándar; se requiere la imagen LexiSuite Developer d85535a (14/12/2026) o posterior para leer el draft head del archivo (imágenes anteriores como b753bf3 cargan y generan a 53 tok/s en prompt corto, pero no leen el draft head).
- Throughput medido: 2.417 tok/s de prompt y 66,3 tok/s de generación a 4.096 tokens; 787,6 tok/s de prompt y 40,1 tok/s de generación a 523.264 tokens.
- Latencia de prompt a 523.264 tokens: 11 minutos y 4 segundos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Inkling-2-Mini 8Q RCO-GPTQ (este) | 26,39 B totales, MoE 8/128 | 524.288 tokens | Apache-2.0 | GGUF en HF, requiere LexiEngine (Vulkan) |
| thinkingmachines/Inkling-2-Mini (base) | 26,39 B totales, MoE 8/128 | 524.288 tokens | Apache-2.0 | Checkpoint original, expertos NVFP4 |
| Conversión estándar a 8 bits | 26,39 B totales | 524.288 tokens (no cabe en 24 GB) | Apache-2.0 | 27,8 GB, no cabe en 24 GB |

No se dispone de datos de rendimiento de modelos comparables de terceros en la información proporcionada; la comparativa se limita a variantes del mismo modelo base. No disponible para alternativas de otros fabricantes.

## Limitaciones y advertencias

- Solo inglés: el modelo no está entrenado ni evaluado para castellano u otros idiomas.
- No es un archivo compatible con llama.cpp estándar; requiere LexiEngine (Vulkan) y la imagen LexiSuite Developer d85535a o posterior para aprovechar el draft head.
- La cuantización de 4 bits de las cachés introduce un error mayor que la cuantización de pesos (KL ≈0,005 frente a ≈0,002 con caché de 8 bits); con cachés de 4 bits el archivo fitted no supera al plain-rounded.
- El draft head pierde eficacia en contextos muy profundos (39,6 tok/s frente a 37,0 tok/s a 523.264 tokens, frente a 1,9x a 16.384 tokens) porque su propia atención sobre el contexto consume parte del beneficio.
- Riesgo de alucinación no cuantificado en la información disponible; no hay benchmarks estándar publicados.
- El modelo base es Apache-2.0, lo que permite uso comercial, pero la cuantización no incluye garantías adicionales del autor de la ficha.
- Las mediciones son ejecuciones únicas (single runs) con decodificación greedy en una plataforma concreta (RX 7900 XTX, i7-9700, Vulkan); no se documenta variabilidad entre ejecuciones.
- El archivo tiene 18,26 GB y el repo 25,0 GB; la descarga y el almacenamiento requieren espacio considerable.
- No se documentan sesgos conocidos del modelo base en la información disponible.

## Enlaces

- Hugging Face (este archivo): https://huggingface.co/Wa1k3r/Inkling-2-Mini-8Q-RCO-GPTQ
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- LexiSuite: https://huggingface.co/Wa1k3r/LexiSuite
- Imagen LexiSuite AIO: https://huggingface.co/Wa1k3r/Inkling-2-Mini-LexiSuite-AIO-Image
