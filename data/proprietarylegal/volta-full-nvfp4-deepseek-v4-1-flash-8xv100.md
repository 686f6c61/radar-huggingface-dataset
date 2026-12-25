# ProprietaryLegal/Volta-Full-NVFP4-DeepSeek-V4.1-Flash-8xV100

## Resumen

Volta-Full-NVFP4-DeepSeek-V4.1-Flash-8xV100 es un paquete de configuracion, parches de motor y herramientas de conversion —no un conjunto de pesos— publicado por Nick Mermiges (PLI Labs / ProprietaryLegal) para servir el modelo DeepSeek-V4.1-Flash-1017 (arquitectura Mixture-of-Experts) sobre ocho tarjetas NVIDIA V100-SXM2 de 32 GB (arquitectura Volta, sm70) mediante vLLM. El objetivo es ejecutar los expertos enrutados del modelo con los valores exactos del formato NVFP4 de NVIDIA, un formato disenado para arquitecturas mas recientes, sobre hardware Volta sin soporte nativo de FP4.

La solucion tecnica combina cuantizacion MXFP4/NVFP4 de los expertos, un esquema de offloading por frecuencia de uso (los expertos mas activos permanecen en VRAM y el resto se lee desde memoria del host durante la generacion), y decodificacion especulativa con un drafter DSpark de 7,9 GB. El modelo base tiene 40 capas y 384 expertos enrutados por capa, y requiere aproximadamente 101 GB de memoria del host adicional a los 256 GB de VRAM agregada de las ocho V100.

La ficha es relevante porque documenta una via practica y reproducible (en teoria) para aprovechar hardware Volta de segunda mano en modelos MoE de gran escala con cuantizacion de 4 bits, aunque el propio autor indica que esta build ha sido sustituida por Volta 8X AmPLIfy y que la pagina no contiene pesos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE); modelo base DeepSeek-V4.1-Flash-1017 |
| Parametros totales | no disponible (40 capas, 384 expertos enrutados por capa; 44.696.862.720 valores de expertos verificados) |
| Parametros activos | no disponible |
| Longitud de contexto | hasta 498.099 tokens probados en lectura de prompt; rendimiento medido entre 46 y 303.004 tokens |
| Tipos de cuantizacion | NVFP4 y MXFP4 en expertos enrutados; GGUF (IQ4_NL para Engram; GSQ-RCO para el resto); FP4 |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (salida y engranaje), packs propietarios NVFP4/MXFP4 para expertos, safetensors/FP4 del paquete Volta Max uPLIft |

## Arquitectura y entrenamiento

El modelo subyacente es DeepSeek-V4.1-Flash-1017, un transformer MoE con 40 capas y 384 expertos enrutados por capa, del que no se publican en esta ficha detalles sobre el numero total de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO. El autor no ha entrenado ni ajustado el modelo: es una build de inferencia que cuantiza el modelo base en dos etapas (GGUF para todo lo que no son expertos, con un fichero Engram en IQ4_NL, y NVFP4/MXFP4 para los expertos enrutados) y despliega un mecanismo de decodificacion especulativa usando un drafter DSpark (ficheros 44, 45 y 46 del checkpoint base, 7,9 GB).

La innovacion principal es la gestion de memoria fuera del dispositivo: la suma de todos los expertos cuantizados (299,5 GB en packs) supera los 256 GB de VRAM de las ocho V100-SXM2 32 GB. El sistema decide que expertos residen en las tarjetas a partir de una matriz de conteos `p16-tally.npz` de forma [fases, 40 capas, 384 expertos] que mide la frecuencia de activacion; los expertos que no caben se leen desde memoria del host (~101 GB) durante el decodificado. El autor verifica que los 44.696.862.720 valores de los expertos coinciden exactamente con los de NVIDIA.

## Capacidades

- Generacion de texto autoregresiva con el pipeline `text-generation` (vLLM).
- Razonamiento y tareas generales de lenguaje, evaluado en MMLU con un 83,8 % de acierto (513 preguntas, intervalo del 95 %: 80,7–86,7 %).
- Soporte de contexto muy largo: lectura de prompts de hasta 498.099 tokens y generacion tras hasta 303.004 tokens de contexto.
- Decodificacion especulativa mediante drafter DSpark para acelerar la generacion.
- Servido en produccion mediante vLLM (1Cat-vLLM con parches propietarios), con modo "thinking" opcional.
- No se documentan capacidades de vision, audio, tool calling ni multi-agenticidad en la informacion disponible.

## Casos de uso

- Procesamiento de documentos legales extensos: el modelo esta calibrado con una matriz de conteos de expertos entrenada sobre trabajo legal privado, por lo que los expertos mas activos residen en VRAM y se reduce el coste de offloading en el decodificado (28,2–30,2 tok/s en prompts legales).
- Analisis de corpus longos (hasta ~500.000 tokens): lectura de prompts de 30.795 a 303.004 tokens a 1.419–1.595 tok/s permite digerir manuales tecnicos o expedientes completos en una sola peticion.
- Despliegue de modelos MoE de gran escala en infraestructura Volta existente: aprovecha ocho V100-SXM2 32 GB con NVLink (dos tableros de cuatro) en topologia PP2xTP4 sin necesidad de GPU Hopper o Blackwell.
- Evaluacion de cuantizacion NVFP4/MXFP4 sobre hardware sin soporte nativo FP4: sirve como referencia reproducible para medir el impacto de FP4 en la calidad (MMLU 83,8 %) y la velocidad (30,2–33,7 tok/s).
- Investigacion en offloading de expertos: los scripts de conversion (`build_packs.py`) y las herramientas de medicion permiten estudiar politicas de colocacion de expertos en memoria segun frecuencia de uso.
- Inferencia de un solo flujo con baja latencia inicial: tiempo al primer token de 0,69 s en prompts cortos, adecuado para asistentes interactivos en entornos controlados.

## Benchmarks y rendimiento

| Prueba | Resultado | Condiciones |
|---|---|---|
| MMLU (513 preguntas) | 83,8 % (IC 95 %: 80,7–86,7 %) | 11-11-2026, 1.475 MHz, 38 sin respuesta contadas como incorrectas |
| Generacion tras contexto largo | 30,2 a 33,7 tok/s | 46 a 303.004 tokens de contexto, 512 tokens generados |
| Generacion en prompts legales (#3) | 28,2 a 30,2 tok/s | 1.024 tokens generados, incluye espera del primer token |
| Generacion en prompts generales (#3) | 18,8 a 20,1 tok/s | 1.024 tokens generados, mas offloading al host |
| Lectura de prompt | 1.419 a 1.595 tok/s | 30.795 a 303.004 tokens |
| Tiempo al primer token | 0,69 s | Prompt corto |
| Lectura de prompt maximo | 498.099 tokens en 326,6 s | — |
| Exactitud de cuantizacion | 44.696.862.720 valores iguales | Comparados con NVIDIA NVFP4 |

No se han publicado otros benchmarks (HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM: ocho NVIDIA V100-SXM2 de 32 GB (256 GB agregados), conectadas en dos tableros NVLink de cuatro (topologia PP2xTP4).
- Memoria del host: ~101 GB libres para los expertos enrutados que no caben en las tarjetas.
- Almacenamiento: ~138,2 GB (GGUF no-expertos) + 110,6 GB (Engram) + 299,5 GB (packs NVFP4) o alternativamente el paquete Volta Max uPLIft de 556 GB.
- No cabe en GPU consumer: requiere V100 (sm70) y 256 GB de VRAM.
- Opciones de despliegue: vLLM (1Cat-vLLM con parches propietarios del autor), decodificacion especulativa DSpark integrada. No se documentan llama.cpp, Ollama ni TGI para estos packs.
- Latencia y throughput: ver tabla de benchmarks (30,2–33,7 tok/s en contexto largo; 1.419–1.595 tok/s de lectura de prompt; 0,69 s al primer token).
- El autor declara que esta build (noviembre de 2026) esta sustituida y no es ejecutable por si sola desde el repositorio; se recomienda Volta 8X AmPLIfy.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Volta-Full-NVFP4 (esta build) | MoE, 40 capas x 384 expertos (total no disponible) | hasta ~498k tokens probados | MMLU 83,8 %; 30,2–33,7 tok/s en 8xV100 | Apache-2.0 | Paquete de configuracion/parches; requiere pesos publicos externos |
| Volta 8X AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100 | mismo modelo base, cuantizacion EXL3 | no disponible | no disponible | Apache-2.0 (presumible, no confirmado) | Reemplazo recomendado por el autor |
| nvidia/DeepSeek-V4.1-Flash-1017-NVFP4 | mismo modelo base en NVFP4 (429,0 GB) | no disponible | no disponible | no disponible | Publico en Hugging Face, orientado a GPUs con FP4 nativo |
| ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF | mismo modelo base en GGUF | no disponible | no disponible | no disponible | Publico en Hugging Face (138,2 GB) |

## Limitaciones y advertencias

- Build obsoleta: el autor indica que esta version de noviembre de 2026 esta sustituida por Volta 8X AmPLIfy y no se puede ejecutar desde este repositorio por si sola.
- La pagina no contiene pesos: solo cambios de motor, convertidor, configuracion y herramientas; los pesos se leen de repositorios publicos externos (ISTA-DASLab, deepseek-ai, nvidia y el paquete Volta Max uPLIft).
- El fichero de conteos `engine/private/p16-tally.npz` no es publico (se calculo sobre trabajo privado); sin el, la politiqua de colocacion de expertos en VRAM no se reproduce y el rendimiento puede degradarse.
- Las instrucciones de ejecucion no han sido repetidas por terceros desde los ficheros publicos ("nobody has repeated them"); el autor solo verifico doce registros de expertos y la lectura por el lector de packs, pero no un arranque completo.
- Rendimiento muy dependiente de la distribucion de expertos activos: prompts generales (18,8–20,1 tok/s) son notablemente mas lentos que prompts legales (28,2–30,2 tok/s), lo que supone un sesgo de rendimiento hacia el dominio de calibracion.
- Riesgo de alucinacion no medido: solo se reporta MMLU, sin evaluaciones de fidelidad ni humanas.
- Idiomas soportados no documentados; la evaluacion (MMLU) es en ingles.
- Licencia Apache-2.0 declarada en la ficha, pero los ficheros de terceros (ISTA-DASLab, nvidia, deepseek-ai) tienen sus propias licencias que deben verificarse antes de uso comercial.
- Dependencia de hardware especifico (V100-SXM2 sm70 con NVLink) y de ~101 GB de RAM del host; no apta para despliegue generalista.

## Enlaces

- Hugging Face: https://huggingface.co/ProprietaryLegal/Volta-Full-NVFP4-DeepSeek-V4.1-Flash-8xV100
- Repositorio GitHub: https://github.com/ProprietaryLegal/Volta-Full-NVFP4-DeepSeek-V4.1-Flash-8xV100
- Reemplazo recomendado (Volta 8X AmPLIfy): https://github.com/ProprietaryLegal/Volta-8X-AmPLIfy-DeepSeek-V4.1-Flash-1214-EXL3-8xV100-SXM2-PP2xTP4
- Motor base (Volta sPLIt): https://github.com/ProprietaryLegal/Volta-sPLIt-DeepSeek-V4.1-Flash-1017-8xV100-SXM2-PP2xTP4/tree/cac515ef14fcc05c8351f7e071a5239bc96d5f8a
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017/tree/1bae0e1088993b9b82de08f59de5be5a34e42170
- GGUF externo: https://huggingface.co/ISTA-DASLab/DeepSeek-V4.1-Flash-1017-GSQ-RCO-GGUF/tree/ad1e899190574bee6c66d0112afc00a945737869
- Experts NVFP4 NVIDIA: https://huggingface.co/nvidia/DeepSeek-V4.1-Flash-1017-NVFP4/tree/480550d349ede47a048eb65a276c5c01a06256e2
- Paquete Volta Max uPLIft: https://huggingface.co/ProprietaryLegal/Volta-Max-uPLIft-FP4-DeepSeek-V4.1-Flash-1017-hot_iq-8xV100-SXM2-PP2xTP4/tree/d274dc970fc408245be5d3db51c74003583f8cbb
- Web del autor: https://proprietarylegal.ai/labs.html y https://proprietarylegal.ai
