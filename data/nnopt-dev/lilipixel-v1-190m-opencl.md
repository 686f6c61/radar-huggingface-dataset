# nnopt-dev/LiliPixel-V1-190M-OpenCL

## Resumen

LiliPixel-V1-190M-OpenCL es un port nativo para Android del modelo de generacion de pixel art LiliPixel-V1-190M, desarrollado por nnopt-dev sobre el modelo original de Pinkstack. El repositorio no contiene un modelo nuevo en sentido estricto, sino el runtime propio de nnopt (host en C++ y kernels OpenCL C) junto con los pesos convertidos a fp16 (1,07 GB) para ejecutar el pipeline text-to-image en la GPU Adreno 840 del Samsung Galaxy S26+ (Snapdragon 8 Elite Gen 5, SM8850). El pipeline combina dos modelos base: Pinkstack/LiliPixel-V1-190M para la difusion y MongoDB/voyage-4-nano como codificador de texto.

La relevancia de este port es que demuestra inferencia completa de un modelo de difusion de 190M de parametros en un telefono, sin motores externos, con resultados verificados frente al codigo de referencia: 4 imagenes de 16x16 en 42 s con 30 pasos, 176 s a 32x32 y 293 s a 64x64 con 50 pasos, con un pico de memoria de 2.069 MB y una carga de pesos de 398 ms. El objetivo es pixel art con fondo transparente a 16x16 y 32x32, orientado a generacion on-device.

El modelo se distribuye bajo licencia OpenMDW 1.1 (la misma que el modelo original de Pinkstack); el codificador de texto voyage-4-nano es Apache 2.0. Existe una variante NPU del mismo port, LiliPixel-V1-190M-QAIRT, que segun el autor es aproximadamente 5 veces mas rapida.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion text-to-image (pipeline con codificador de texto voyage-4-nano) + runtime propio nnopt en C++ y kernels OpenCL C |
| Parametros totales | 190M (segun el nombre del modelo; el desglose exacto por componente no esta disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Pesos y activaciones en fp16, acumulacion en fp32 (unica precision documentada) |
| Idiomas soportados | No disponible (el tokenizador es voyage-4-nano, ejecutado fuera del telefono) |
| Licencia | OpenMDW 1.1 (modelo); Apache 2.0 (codificador de texto MongoDB/voyage-4-nano) |
| Formato de pesos | `build/weights/model.bin` (1,07 GB, fp16) dentro de `sm8850-gpu-fp16/`; no se distribuye en safetensors ni GGUF |
| Tamano del repositorio | 1,1 GB |
| Dispositivo objetivo | Samsung Galaxy S26+, Android 16, Snapdragon 8 Elite Gen 5 (SM8850), GPU Adreno 840 |
| Pipeline | text-to-image (pixel art con fondo transparente a 16x16 y 32x32) |
| Runtime | Custom C++ host + OpenCL C kernels (sin otros motores) |

## Arquitectura y entrenamiento

El modelo subyacente, Pinkstack/LiliPixel-V1-190M, es un modelo de difusion text-to-image de 190M de parametros especializado en pixel art, que utiliza MongoDB/voyage-4-nano como codificador de texto. El port de nnopt mantiene la arquitectura del modelo original pero reimplementa toda la inferencia en un runtime propio: un host en C++ y kernels OpenCL C que ejecutan en la GPU Adreno 840 el codificador de texto, el modelo de difusion, el guidance y los pasos de muestreo. La tokenizacion del prompt se realiza fuera del telefono (en el ordenador), de modo que el dispositivo recibe directamente los token ids.

El repositorio incluye un kit de verificacion bloqueado que compara las salidas del port con el codigo de referencia del modelo original sobre entradas ocultas. Segun el informe incluido (`report.html`), el port paso 7 de 7 casos con un umbral de similitud coseno de al menos 0,999 y un error relativo maximo del 3%. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo original. Tampoco se documentan innovaciones tecnicas del modelo de difusion mas alla de la implementacion OpenCL del port.

## Capacidades

- Generacion de imagenes de pixel art a partir de texto, con fondo transparente a 16x16 y 32x32 (y soporte de 64x64 segun los tiempos medidos).
- Generacion por lotes: 4 imagenes simultaneas en el dispositivo (42 s a 16x16 con 30 pasos).
- Inferencia completamente on-device en la GPU Adreno 840 del Galaxy S26+, sin conexion a servidores externos.
- Control del numero de pasos de muestreo (30 pasos a 16x16 y 32x32; 50 pasos a 64x64 en las mediciones publicadas).
- Entrada por token ids (el prompt se tokeniza en el ordenador con el tokenizador de voyage-4-nano, no en el telefono).
- No dispone de tool calling, function calling, capacidades de agente, modo thinking, vision de entrada ni audio; es exclusivamente text-to-image.

## Casos de uso

- Generacion de sprites para videojuegos en el propio dispositivo: el modelo produce pixel art con fondo transparente a 16x16 y 32x32, adecuado para prototipado rapido de assets en movil sin depender de la nube.
- Herramientas de creacion de arte para juegos indie en Android: un editor en el telefono puede invocar el modelo para generar variaciones de sprites a partir de descripciones textuales, con 4 imagenes por lote en 42 s.
- Aplicaciones de personalizacion de avatares y stickers: la salida a 32x32 con transparencia y la generacion por lotes permiten ofrecer varias opciones al usuario en menos de tres minutos (176 s por lote de 4 a 32x32).
- Demostracion de inferencia on-device para investigacion: el repositorio incluye el runtime, los kernels OpenCL y un kit de reproduccion (`REPRO.md`) para validar el port frente al modelo de referencia, util como caso de estudio de despliegue de difusion en GPU movil.
- Integracion en pipelines de CI para verificar ports de modelos: el esquema de verificacion con umbrales de coseno y error relativo sirve como plantilla para validar conversiones de pesos y kernels en dispositivos reales.
- Generacion de iconos y assets de baja resolucion en entornos sin conectividad: al ejecutarse integramente en el telefono, es apto para escenarios offline donde no se puede enviar el prompt a un servicio externo.
- Evaluacion comparativa GPU frente a NPU: junto con la variante QAIRT (aproximadamente 5 veces mas rapida), permite medir el rendimiento de distintas unidades de computo del mismo SoC para el mismo modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos de rendimiento publicados son las mediciones del port en el Galaxy S26+ (Adreno 840, fp16):

| Metrica | Valor |
|---|---|
| Tiempo para 4 imagenes a 16x16 (30 pasos) | 42,0 s |
| Tiempo para 4 imagenes a 32x32 (30 pasos) | 176 s |
| Tiempo para 4 imagenes a 64x64 (50 pasos) | 293 s |
| Tiempo de carga de pesos | 398 ms |
| Memoria pico | 2.069 MB |
| Verificacion frente a referencia | 7 de 7 casos superados (coseno >= 0,999, error relativo <= 3%) |

No hay datos de MMLU, HumanEval, GSM8K ni de benchmarks de calidad de imagen (FID, CLIP score u otros) en la informacion proporcionada.

## Requisitos de hardware

- VRAM/memoria: aproximadamente 2,2 GB de memoria libre en el dispositivo; el pico medido durante la inferencia es de 2.069 MB.
- GPU recomendada: Adreno 840 (Snapdragon 8 Elite Gen 5, SM8850) en Samsung Galaxy S26+ con Android 16; es el unico dispositivo verificado.
- No cabe en GPU de escritorio consumer con el runtime incluido: el repositorio solo distribuye binario Android y kernels OpenCL para Adreno; no hay builds para RTX 4090, A100 ni H100.
- Opciones de despliegue: runtime propio de nnopt (host C++ + kernels OpenCL C) desplegado via `adb` con `fetch.sh` y `deploy.sh`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4 imagenes en 42 s a 16x16 (aproximadamente 10,5 s por imagen), 176 s a 32x32 (aproximadamente 44 s por imagen) y 293 s a 64x64 (aproximadamente 73 s por imagen); carga de pesos en 398 ms.
- Requisitos adicionales: `adb`, un ordenador para ejecutar el tokenizador de voyage-4-nano (el telefono recibe token ids, no texto) y compilacion de kernels una sola vez durante el despliegue.
- Alternativa mas rapida: la variante NPU LiliPixel-V1-190M-QAIRT, aproximadamente 5 veces mas rapida segun el autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiliPixel-V1-190M-OpenCL (este) | 190M | No disponible | 4 imagenes 16x16 en 42 s en Adreno 840 | OpenMDW 1.1 | Hugging Face, binario Android + fuentes |
| LiliPixel-V1-190M-QAIRT | 190M | No disponible | Aproximadamente 5x mas rapido que la version OpenCL (NPU) | OpenMDW 1.1 | Hugging Face (nnopt-dev) |
| Pinkstack/LiliPixel-V1-190M (original) | 190M | No disponible | No disponible (referencia de correccion del port) | OpenMDW 1.1 | Hugging Face |
| MongoDB/voyage-4-nano (codificador de texto) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos con otros modelos de generacion de pixel art ni con modelos de difusion de tamano similar; la comparativa se limita a las variantes del mismo modelo y a sus componentes.

## Limitaciones y advertencias

- El port esta verificado unicamente en Samsung Galaxy S26+ (Android 16, Adreno 840); el rendimiento y la correccion en otros dispositivos Adreno no estan documentados.
- Requiere aproximadamente 2,2 GB de memoria libre; dispositivos con menos memoria no podran ejecutarlo.
- El telefono no acepta texto directamente: el prompt debe tokenizarse en un ordenador con el tokenizador de voyage-4-nano, lo que anade un paso externo al flujo de uso.
- La precision esta fijada en fp16 con acumulacion fp32; no se documentan opciones de cuantizacion adicionales (int8, int4) para reducir memoria o latencia.
- El modelo esta especializado en pixel art de baja resolucion (16x16 y 32x32 con transparencia; 64x64 medido pero no destacado como caso principal); no es un modelo de proposito general de generacion de imagenes.
- No hay informacion sobre sesgos, idiomas soportados ni calidad de las salidas mas alla de la verificacion numerica frente al codigo de referencia (que mide fidelidad al original, no calidad artistica).
- Riesgo de alucinacion no evaluado en la informacion disponible; al ser un modelo de difusion, el riesgo relevante es la fidelidad al prompt, no documentada con metricas.
- Restricciones de licencia: OpenMDW 1.1 para el modelo y Apache 2.0 para el codificador de texto; deben revisarse los terminos de OpenMDW 1.1 antes de uso comercial.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo dia (17 de diciembre de 2026), por lo que no hay validacion independiente de la comunidad.
- El contenido de la model card incluye avisos del autor y enlaces a terceros; conviene verificar el informe `report.html` y el `LICENSE`/`NOTICE` del repositorio antes de usarlo en produccion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nnopt-dev/LiliPixel-V1-190M-OpenCL
- Carpeta del port OpenCL: https://huggingface.co/nnopt-dev/LiliPixel-V1-190M-OpenCL/tree/main/sm8850-gpu-fp16
- Modelo original: https://huggingface.co/Pinkstack/LiliPixel-V1-190M
- Codificador de texto: https://huggingface.co/MongoDB/voyage-4-nano
- Variante NPU: https://huggingface.co/nnopt-dev/LiliPixel-V1-190M-QAIRT
- Plataforma nnopt: https://nnopt.dev
- Configuracion del repositorio: https://huggingface.co/nnopt-dev/LiliPixel-V1-190M-OpenCL/resolve/main/config.json
