# nnopt-dev/LiliPixel-V1-190M-QAIRT

## Resumen

LiliPixel-V1-190M-QAIRT es un port optimizado de LiliPixel-V1-190M, un modelo de difusion texto-a-imagen especializado en pixel art, compilado para ejecutarse en la NPU Hexagon HTP v81 del Snapdragon 8 Elite Gen 5 (SM8850) mediante el runtime Qualcomm QAIRT. Lo desarrolla nnopt-dev (job NN-D2551C) a partir del modelo original de Pinkstack, combinando un codificador de texto MongoDB/voyage-4-nano con un modelo de difusion de 190M de parametros.

El repositorio no contiene pesos en formato generico (safetensors o GGUF), sino cuatro binarios de contexto QNN (te.bin, dit16.bin, dit32.bin y dit64.bin) listos para el backend HTP de Qualcomm, junto con un runner en C++ para Android. El modelo genera imagenes pixel art de 16x16, 32x32 y 64x64 (con fondo transparente en 16x16 y 32x32), cuatro imagenes simultaneas en 5,1 s (16x16, 30 pasos, telefono frio) o 7,3 s (telefono caliente).

Su relevancia radica en demostrar inferencia de difusion completamente en NPU de movil con precision fp16, con un pico de memoria de 685 MB y un tiempo de carga de 1,55 s, verificado en un Samsung Galaxy S26+ real frente al codigo de referencia del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (DiT) para texto-a-imagen con codificador de texto voyage-4-nano; compilado a binarios de contexto QNN para NPU Hexagon HTP v81 |
| Parametros totales | 190M (segun el nombre del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (pesos y activaciones); sin cuantizacion int8/int4 publicada |
| Idiomas soportados | no disponible |
| Licencia | OpenMDW 1.1 (modelo); Apache 2.0 (codificador de texto MongoDB/voyage-4-nano); runtime QAIRT bajo licencia de Qualcomm |
| Formato de pesos | Binarios de contexto QNN (te.bin, dit16.bin, dit32.bin, dit64.bin); no safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura de difusion con un codificador de texto (MongoDB/voyage-4-nano, Apache 2.0) y un modelo de difusion de 190M de parametros (denominado DiT en los nombres de los binarios dit16/dit32/dit64). En el port, el codificador de texto, el modelo de difusion, la guia (guidance) y los pasos de muestreo se ejecutan en la NPU; la CPU tokeniza y ejecuta el bucle de pasos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La innovacion tecnica destacable de este repositorio es la compilacion a binarios de contexto QNN con precision fp16 para el backend HTP de Qualcomm, con un runner C++ propio, verificado contra el codigo de referencia del modelo original con un umbral de coseno >= 0,99 y error relativo <= 10%.

## Capacidades

- Generacion de imagenes pixel art a partir de texto en resoluciones de 16x16, 32x32 y 64x64.
- Fondo transparente en las salidas de 16x16 y 32x32.
- Generacion por lotes de cuatro imagenes simultaneas.
- Inferencia on-device en NPU de movil (Snapdragon 8 Elite Gen 5, Hexagon HTP v81) con Android 16.
- Ejecucion con precision fp16 en pesos y activaciones.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision de entrada ni audio.

## Casos de uso

- Generacion de sprites para videojuegos retro: el modelo produce pixel art de 16x16 y 32x32 con fondo transparente, directamente utilizable como sprite en motores 2D, y puede ejecutarse en el propio telefono sin conexion.
- Prototipado rapido de assets en movil: un desarrollador puede escribir un prompt en el dispositivo y obtener cuatro variantes en 5-7 s (16x16) para iterar sobre disenos antes de exportarlos.
- Aplicaciones Android offline de creacion de arte: integracion del runner C++ y los binarios QNN en una app que genere iconos o avatares pixel art sin depender de la nube.
- Demostracion de inferencia en NPU: caso de referencia para evaluar el rendimiento de difusion fp16 en Hexagon HTP v81 con 685 MB de pico de memoria.
- Generacion de avatares o emoticonos: las salidas de 32x32 con transparencia encajan en iconos de perfil o stickers de mensajeria.
- Pruebas de portabilidad de modelos: el repositorio sirve como plantilla (fetch.sh, build.sh, deploy.sh) para portar otros modelos de difusion a QAIRT y validarlos con el kit de verificacion de nnopt.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (FID, CLIP score, MMLU, etc.) en la informacion disponible. Los unicos datos de rendimiento publicados son mediciones de inferencia verificadas en un Samsung Galaxy S26+:

| Metrica | Valor |
|---|---|
| Tiempo para 4 imagenes, 16x16 (30 pasos), telefono caliente | 7,3 s |
| Tiempo para 4 imagenes, 16x16 (30 pasos), telefono frio | 5,1 s |
| Tiempo para 4 imagenes, 32x32 (30 pasos), telefono caliente | 33,5 s |
| Tiempo para 4 imagenes, 32x32 (30 pasos), telefono frio | 26,7 s |
| Tiempo para 4 imagenes, 64x64 (50 pasos), telefono caliente | 57,2 s |
| Tiempo para 4 imagenes, 64x64 (50 pasos), telefono frio | 46,6 s |
| Tiempo de carga | 1,55 s |
| Memoria pico | 685 MB |
| Verificacion de fidelidad | Coseno >= 0,99, error relativo <= 10% frente al codigo de referencia |

## Requisitos de hardware

- Dispositivo obligatorio: telefono con Snapdragon SM8850 (probado en Samsung Galaxy S26+, Android 16); no funciona en otras NPU ni en GPU generica con este repositorio.
- Memoria: pico de 685 MB en el dispositivo durante la inferencia.
- Host de compilacion: Linux x86-64 o macOS arm64 con bash, curl, git, python3 y unzip; NDK r27d y QAIRT 2.50.0.260828 (2,6 GB) descargados por build.sh.
- Despliegue: adb sobre el telefono; runner C++ propio con backend QNN HTP y binarios de contexto.
- Opciones alternativas: existe una version GPU OpenCL del mismo modelo (LiliPixel-V1-190M-OpenCL) mas cercana al original; para el modelo original sin port, consultar Pinkstack/LiliPixel-V1-190M.
- No cabe en GPU de consumo mediante este repositorio, ya que los pesos solo se distribuyen como binarios QNN para Hexagon; no hay versiones GGUF, vLLM, llama.cpp, Ollama ni TGI publicadas.
- Latencia y throughput: 4 imagenes en 5,1-7,3 s a 16x16, 26,7-33,5 s a 32x32 y 46,6-57,2 s a 64x64, segun temperatura del telefono y numero de pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Resolucion / tarea | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiliPixel-V1-190M-QAIRT | 190M | Pixel art 16x16, 32x32, 64x64; NPU SM8850 | no disponible | OpenMDW 1.1 | Binarios QNN + runner Android |
| LiliPixel-V1-190M (original, Pinkstack) | 190M | Pixel art texto-a-imagen | no disponible | OpenMDW 1.1 | Pesos del modelo original en Hugging Face |
| LiliPixel-V1-190M-OpenCL (nnopt-dev) | 190M | Pixel art; GPU via OpenCL | no disponible | OpenMDW 1.1 | Port GPU OpenCL |
| MongoDB/voyage-4-nano | no disponible | Codificador de texto (componente) | no disponible | Apache 2.0 | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- El repositorio solo funciona en telefonos con Snapdragon SM8850 (Hexagon HTP v81); no es portable a otras NPU, GPU o CPU sin recompilar.
- Los pesos solo se distribuyen como binarios de contexto QNN en fp16; no hay safetensors, GGUF ni versiones cuantizadas para otros runtimes.
- El runtime QAIRT de Qualcomm no se incluye en el repositorio; build.sh lo descarga bajo la licencia de Qualcomm, con las restricciones que esta imponga.
- La licencia OpenMDW 1.1 del modelo y la Apache 2.0 del codificador de texto deben respetarse por separado; revisar LICENSE y NOTICE antes de uso comercial.
- El rendimiento depende de la temperatura del dispositivo: los tiempos en telefono caliente son entre un 20% y un 43% superiores a los de telefono frio.
- No se documentan sesgos, idiomas soportados ni calidad de generacion mas alla de la verificacion de fidelidad frente al modelo original.
- La resolucion maxima es 64x64, insuficiente para aplicaciones que requieran imagenes de mayor tamano.
- No hay informacion sobre el dataset de entrenamiento ni sobre riesgos de alucinacion o contenido inapropiado generado.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion por terceros.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/nnopt-dev/LiliPixel-V1-190M-QAIRT
- Modelo original: https://huggingface.co/Pinkstack/LiliPixel-V1-190M
- Version GPU OpenCL: https://huggingface.co/nnopt-dev/LiliPixel-V1-190M-OpenCL
- Codificador de texto: https://huggingface.co/MongoDB/voyage-4-nano
- Plataforma nnopt: https://nnopt.dev
- Carpeta del port: https://huggingface.co/nnopt-dev/LiliPixel-V1-190M-QAIRT/tree/main/sm8850-npu-fp16
