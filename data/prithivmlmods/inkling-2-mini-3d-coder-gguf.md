# prithivMLmods/Inkling-2-Mini-3D-Coder-GGUF

## Resumen

Inkling-2-Mini-3D-Coder-GGUF es la distribucion cuantizada en formato GGUF del modelo Inkling-2-Mini-3D-Coder, un ajuste fino de Inkling 2 Mini de Thinking Machines Lab desarrollado por el autor independiente CCORE. El modelo esta especializado en generar escenas HTML autocontenidas e interactivas con Three.js r160 a partir de descripciones en lenguaje natural, incluyendo controles de camara integrados. Este repositorio, publicado por prithivMLmods, empaqueta los pesos en multiples cuantizaciones (Q3 a Q8, NVFP4 y MXFP4) junto con un proyector multimodal BF16 para experimentos de vision en llama.cpp.

El ajuste se realizo mediante un LoRA de rango 16 entrenado sobre 7.137 conversaciones de los datasets `ccore/ThreeJS-3D-Scenes` y `ThreeJS-3D-Scenes-v2`. Con 26.070.390.272 parametros totales (aproximadamente 26 mil millones), el modelo base es un transformer multimodal con capacidad de entrada imagen-texto, y esta version GGUF permite su despliegue local en hardware consumer y profesional.

La relevancia actual del modelo radica en su eficiencia de tokens: segun la model card, el checkpoint de la epoca 5 reduce el consumo de tokens de salida un 34,7% de media (hasta un 86,8% en layouts complejos) frente al modelo base, elimina los cortes por limite de 64K tokens (70/70 salidas HTML completas frente a 57/70) y mejora los renders WebGL validos de 44/70 a 56/70. Todo ello bajo licencia Apache 2.0, lo que facilita su uso comercial y su integracion en pipelines de generacion de contenido 3D.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), ajuste fino LoRA rango 16 sobre Inkling 2 Mini |
| Parametros totales | 26.070.390.272 (~26 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 64K tokens (limite de evaluacion); 16.384 tokens en la prueba de rendimiento NVFP4 |
| Tipos de cuantizacion | NVFP4, MXFP4_MOE, Q3_K_L, Q3_K_M, Q4_K_M, Q5_K_M, Q5_K_S, Q8_0, F16, mmproj-bf16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (tambien disponible el modelo base en Safetensors BF16 y LoRA independiente) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino del Inkling 2 Mini de Thinking Machines Lab, un transformer multimodal con pipeline image-text-to-text. El ajuste se realizo con un LoRA de rango 16 entrenado mediante Tinker sobre 7.137 conversaciones provenientes de los datasets `ccore/ThreeJS-3D-Scenes` y `ccore/ThreeJS-3D-Scenes-v2`. El objetivo del entrenamiento es la generacion de escenas Three.js r160 autocontenidas en HTML, con controles de camara incorporados, a partir de descripciones textuales.

La innovacion principal documentada es la eficiencia de tokens: el checkpoint de la epoca 5 reduce el consumo de tokens de salida un 34,7% de media (hasta un 86,8% en layouts complejos como cortes de casas de varios niveles), elimina los cortes por limite de contexto de 64K (70/70 salidas HTML completas frente a 57/70 del base) y mejora los renders WebGL validos de 44/70 a 56/70, con un encuadre espacial y proporciones mas limpios. No se detalla en la informacion disponible la composicion completa del dataset de preentrenamiento del modelo base, ni si se aplicaron fases de RLHF o DPO adicionales.

## Capacidades

- Generacion de codigo especializado en Three.js r160: produce escenas HTML autocontenidas e interactivas con controles de camara integrados a partir de descripciones en lenguaje natural.
- Generacion de escenas 3D web: layouts, geometrias, iluminacion y composicion espacial orientados a render WebGL valido.
- Capacidades multimodales: el repositorio incluye un proyector de vision BF16 (642 MB) para experimentos image-text-to-text en llama.cpp.
- Razonamiento con modo thinking: la prueba de rendimiento se ejecuto con `--reasoning on`, lo que indica soporte de modo de razonamiento activable.
- Generacion de texto y resolucion de problemas: las pruebas documentadas incluyen problemas de logica y matematicas (listas enlazadas, cinematica, problemas de tanques, edades), ademas de generacion de escenas.
- Conversacional multi-turno: el pipeline es conversacional y el entrenamiento se baso en conversaciones.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo ingles documentado.
- Capacidades de audio: no disponibles.

## Casos de uso

- Generacion automatica de escenas 3D web para prototipado: un desarrollador describe una escena ("casa de dos plantas con corte transversal") y el modelo genera un HTML autocontenido con Three.js r160 listo para abrir en el navegador, gracias a su entrenamiento especifico sobre 7.137 conversaciones de escenas Three.js.
- Creacion de demos interactivas para presentaciones de producto: el modelo produce escenas con controles de camara integrados, adecuadas para maquetas navegables sin escribir codigo WebGL manualmente.
- Educacion y visualizacion de conceptos: las pruebas documentadas incluyen problemas de fisica y matematicas (cinematica de un corredor y un tren, dos tuberias llenando un tanque), por lo que puede generar visualizaciones 3D explicativas de enunciados.
- Integracion en pipelines de generacion de contenido: al distribuirse en GGUF con cuantizaciones desde 13,7 GB (Q3_K_M) hasta 27,8 GB (Q8_0), puede desplegarse en llama.cpp o llama-cli dentro de flujos automatizados de produccion de assets 3D.
- Experimentos multimodales locales: con el proyector `mmproj-bf16.gguf` (642 MB) se pueden probar entradas de imagen junto a texto en llama.cpp, por ejemplo para describir una referencia visual y generar la escena correspondiente.
- Despliegue en hardware Blackwell con FP4: la cuantizacion NVFP4 (22,9 GB) aprovecha los Tensor Cores FP4 nativos de GPUs como RTX PRO 6000, RTX 50-series, B200 y B300, con un rendimiento medido de 93,52 tokens/s de generacion y 178,76 tokens/s de procesamiento de prompt.
- Generacion eficiente de codigo en entornos con VRAM limitada: la variante MXFP4_MOE (14,8 GB) equilibra tamano y calidad para GPUs de gama alta consumer.

## Benchmarks y rendimiento

La model card documenta una evaluacion comparativa frente al modelo base sobre 75 escenas emparejadas con limite de contexto de 64K:

| Metrica | Modelo base | Checkpoint epoca 5 (fine-tune) |
|---|---|---|
| Reduccion media de tokens de salida | referencia | -34,7% (hasta -86,8% en layouts complejos) |
| Salidas HTML completas (sin corte a 64K) | 57/70 | 70/70 |
| Renders WebGL validos | 44/70 | 56/70 |

Prueba de rendimiento de la cuantizacion NVFP4 en NVIDIA RTX PRO 6000 Blackwell Server Edition (96 GB VRAM), llama-cli, 5 ejecuciones:

| Metrica | Valor |
|---|---|
| Velocidad media de procesamiento de prompt | 178,76 tokens/s |
| Velocidad media de generacion | 93,52 tokens/s |
| Tiempo total de ejecucion | 72,5 segundos |
| Longitud de contexto | 16.384 tokens |
| Flash Attention | Activado |
| KV Cache (K) | q8_0 |
| Razonamiento | Activado |
| VRAM pico | 21,99 GiB |
| Utilizacion pico de GPU | 96% |
| Capas offloaded a GPU | 99 (`-ngl 99`) |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia segun cuantizacion: Q3_K_M 13,7 GB, Q3_K_L 14,2 GB, MXFP4_MOE 14,8 GB, Q4_K_M 17,5 GB, Q5_K_S 18,6 GB, Q5_K_M 19,9 GB, NVFP4 22,9 GB, Q8_0 27,8 GB. El proyector de vision anade 642 MB.
- VRAM pico medida en la prueba NVFP4: 21,99 GiB con contexto de 16.384 tokens, Flash Attention y KV cache q8_0.
- GPUs recomendadas: NVIDIA RTX PRO 6000 Blackwell Server Edition (probada), B200, B300 y RTX 50-series para las variantes NVFP4 y MXFP4 (Tensor Cores FP4 nativos). Para cuantizaciones Q4_K_M o inferiores, GPUs consumer de 24 GB como la RTX 4090 son suficientes.
- Cabe en GPU consumer: si, en modelos con 24 GB de VRAM o mas usando cuantizaciones Q4_K_M, Q5 o MXFP4_MOE; las variantes Q8_0 y NVFP4 requieren 28-32 GB o mas.
- Opciones de despliegue: llama.cpp (llama-cli documentado), llama-cpp, text-generation-inference (tag del repositorio), transformers.
- Latencia y throughput medidos: 93,52 tokens/s de generacion y 178,76 tokens/s de prompt en RTX PRO 6000 con NVFP4, contexto de 16K, Flash Attention y razonamiento activado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Formato |
|---|---|---|---|---|---|
| Inkling-2-Mini-3D-Coder | ~26B | 64K (evaluacion) | Generacion de escenas Three.js | Apache 2.0 | GGUF, Safetensors BF16, LoRA |
| Inkling 2 Mini (base) | no disponible | no disponible | Modelo multimodal generalista | no disponible | no disponible |
| Alternativas de generacion de codigo 3D | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos sobre modelos alternativos comparables en la misma categoria (generacion de escenas 3D web o codigo Three.js).

## Limitaciones y advertencias

- Idioma: el modelo solo esta documentado para ingles; el rendimiento en castellano u otros idiomas no esta verificado.
- Especializacion estrecha: el ajuste esta orientado a Three.js r160 y escenas 3D web; su rendimiento en otras tareas de codigo no esta evaluado en la informacion disponible.
- Alucinacion: como modelo generativo de codigo, puede producir APIs de Three.js inexistentes o geometrias invalidas; la propia evaluacion reporta 56/70 renders WebGL validos, es decir, un 20% de renders no validos incluso en el checkpoint mejorado.
- Corte de contexto: aunque el fine-tune elimina los cortes a 64K en la evaluacion, contextos superiores no estan documentados.
- Sesgos: no se documentan evaluaciones de sesgo en la informacion proporcionada.
- Licencia: Apache 2.0 permite uso comercial, pero el modelo base es de Thinking Machines Lab y el fine-tune de CCORE; conviene verificar las condiciones del modelo base.
- Dependencia de hardware para FP4: las variantes NVFP4 y MXFP4_MOE requieren GPUs Blackwell para aprovechar la aceleracion nativa; en otro hardware funcionaran con menor eficiencia.
- Proyector de vision opcional: las capacidades multimodales requieren el archivo `mmproj-bf16.gguf` adicional y estan descritas como experimentales.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/prithivMLmods/Inkling-2-Mini-3D-Coder-GGUF
- Modelo base del fine-tune: https://huggingface.co/ccore/Inkling-2-Mini-3D-Coder
- Dataset de escenas Three.js: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes
- Dataset de escenas Three.js v2: https://huggingface.co/datasets/ccore/ThreeJS-3D-Scenes-v2
- Log de la prueba NVFP4 (bucket HF): https://huggingface.co/buckets/prithivMLmods/inkling-2-mini-3d-coder-nvfp4-12-02-2026/tree/session_20261202_002450_IST
- Tarjeta de benchmarks (imagen): https://cdn-uploads.huggingface.co/production/uploads/65bb837dbfb878f46c77de4c/u-YB9Tia06OOdnpYLqzfM.png
