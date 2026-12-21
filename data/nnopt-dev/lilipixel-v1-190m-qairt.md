# nnopt-dev/LiliPixel-V1-190M-QAIRT

## Resumen

LiliPixel-V1-190M-QAIRT es un port optimizado de LiliPixel-V1-190M, un modelo de generacion de pixel art (texto a imagen) de 190 millones de parametros desarrollado originalmente por Pinkstack y adaptado por nnopt-dev para ejecutarse en la NPU Hexagon v81 del Snapdragon 8 Elite Gen 5 (SM8850), el chip del Samsung Galaxy S26+. El modelo genera imagenes pixel art de 16x16, 32x32 y 64x64 con fondo transparente a partir de un prompt de texto, y este repositorio incluye los cuatro binarios de contexto QNN (text encoder y un modelo de difusion por tamano de imagen) junto con un runner en C++ para Android.

El port combina el modelo base Pinkstack/LiliPixel-V1-190M con el text encoder MongoDB/voyage-4-nano (Apache 2.0) y se distribuye bajo licencia OpenMDW 1.1. La relevancia principal es la ejecucion completamente on-device en un movil de consumo: 4 imagenes de 32x32 en 28,7 s (30 pasos), con un pico de memoria de 1.159 MB y precision fp16, verificado contra el codigo de referencia con una similitud coseno minima de 0,996.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (DiT) para texto a imagen con text encoder MongoDB/voyage-4-nano |
| Parametros totales | 190M (modelo base LiliPixel-V1-190M) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (pesos y activaciones); binarios de contexto QNN para HTP |
| Idiomas soportados | no disponible (prompts en ingles en los ejemplos) |
| Licencia | OpenMDW 1.1 (modelo base); text encoder Apache 2.0; runtime QAIRT bajo licencia de Qualcomm |
| Formato de pesos | Binarios de contexto QNN (te.bin, dit16.bin, dit32.bin, dit64.bin) |

## Arquitectura y entrenamiento

El modelo base LiliPixel-V1-190M es un modelo de difusion con arquitectura DiT (Diffusion Transformer) especializado en pixel art, con 190 millones de parametros. El text encoder es MongoDB/voyage-4-nano. Este repositorio no contiene los pesos originales en safetensors, sino los binarios compilados por nnopt para el backend QNN HTP de Qualcomm (QAIRT 2.50.0.260828), en precision fp16.

La optimizacion realizada por nnopt sobre el port inicial (job NN-D2551C) consiste en fusionar los pesos de atencion (proyecciones query, key y value y rotary embedding plegados en los pesos, con una transposicion de cabezas) para los tres tamanos de imagen, y cargar los grafos en paralelo, lo que reduce el tiempo de generacion de 4 imagenes de 32x32 de 34,6 s a 28,7 s a costa de un mayor pico de memoria (1.159 MB frente a 684 MB). No hay informacion disponible sobre el dataset de entrenamiento, numero de tokens ni si se uso RLHF o DPO.

## Capacidades

- Generacion de imagenes pixel art a partir de prompts de texto en tres resoluciones: 16x16, 32x32 y 64x64.
- Fondo transparente en las resoluciones 16x16 y 32x32.
- Ejecucion completa on-device en NPU Hexagon HTP v81 (text encoder, difusion, guidance y pasos de muestreo en NPU; tokenizacion y bucle de pasos en CPU).
- Inferencia por lotes: 4 imagenes simultaneas.
- No dispone de soporte de tool calling, agentes, vision de entrada ni capacidades multilingues documentadas.

## Casos de uso

- Generacion de sprites para videojuegos indie: el modelo produce pixel art de 16x16 y 32x32 con fondo transparente directamente en el movil, adecuado para prototipado rapido de assets sin depender de un servidor.
- Creacion de iconos y avatares en aplicaciones Android: la ejecucion en NPU con 28,7 s para 4 imagenes de 32x32 permite generar iconos personalizados on-device sin enviar prompts a la nube.
- Prototipado de assets en dispositivos sin conectividad: al no requerir red, es util en entornos offline o con requisitos de privacidad donde el prompt no debe salir del dispositivo.
- Demostraciones de inferencia en NPU para desarrolladores: el repositorio incluye runner C++, scripts de build y verificacion, util como referencia para portar otros modelos a QAIRT.
- Generacion de arte pixelado para redes sociales o mensajeria: imagenes de 64x64 en 51,6 s (50 pasos) para stickers o emojis personalizados.
- Evaluacion de rendimiento de hardware movil: los benchmarks incluidos (latencia, memoria pico, estabilidad tras 13 minutos de uso continuo al 99,6%) sirven para comparar la NPU del SM8850 frente a otras plataformas.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| 4 imagenes 16x16 (30 pasos) | 7,1 s |
| 4 imagenes 32x32 (30 pasos) | 28,3 s (28,7 s en comparativa lado a lado) |
| 4 imagenes 64x64 (50 pasos) | 51,6 s |
| Tiempo de carga | 1,33 s |
| Memoria pico | 1.222 MB (1.159 MB en la comparativa) |
| Similitud coseno minima vs. referencia | 0,996 |
| Error relativo maximo | 10% |
| Estabilidad tras 13 min de uso continuo | 99,6% de la velocidad inicial |

No se han publicado resultados de benchmarks de calidad de imagen (FID, CLIP score, etc.) en la informacion disponible.

## Requisitos de hardware

- Dispositivo obligatorio: movil con Snapdragon SM8850 (probado en Samsung Galaxy S26+, Android 16, NPU Hexagon HTP v81).
- Memoria: pico de 1.222 MB durante la inferencia.
- Runtime: Qualcomm QAIRT 2.50.0.260828 (backend QNN HTP, binarios de contexto) y runner C++ propio.
- Host de compilacion: Linux x86-64 o macOS arm64 con bash, curl, git, python3, unzip, NDK r27d y adb.
- No es ejecutable en GPU consumer (RTX 4090, etc.) ni en A100/H100: los binarios estan compilados especificamente para la NPU Hexagon. Existe una version GPU OpenCL separada (LiliPixel-V1-190M-OpenCL).
- Opciones de despliegue: scripts fetch.sh, build.sh y deploy.sh con adb; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LiliPixel-V1-190M-QAIRT | 190M | no disponible | 28,7 s / 4 img 32x32 en NPU SM8850 | OpenMDW 1.1 | Hugging Face (port nnopt) |
| LiliPixel-V1-190M (base) | 190M | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (Pinkstack) |
| LiliPixel-V1-190M-OpenCL | 190M | no disponible | no disponible | OpenMDW 1.1 | Hugging Face (port GPU nnopt) |

No se dispone de datos de otros modelos de pixel art comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo funciona en hardware Snapdragon SM8850 con NPU Hexagon v81; no es portable a otras plataformas sin recompilar.
- La licencia OpenMDW 1.1 impone condiciones que deben revisarse antes de uso comercial; el runtime QAIRT de Qualcomm tiene licencia propia y no se incluye en el repositorio.
- El text encoder MongoDB/voyage-4-nano es Apache 2.0, con obligaciones de atribucion.
- No hay informacion sobre sesgos, riesgo de alucinacion visual ni calidad percibida de las imagenes generadas.
- El pico de memoria de la version optimizada (1.159-1.222 MB) es mayor que el del port inicial (684 MB) por la carga paralela de grafos.
- La resolucion maxima es 64x64 y solo hay fondo transparente en 16x16 y 32x32.
- Los prompts de ejemplo estan en ingles; no se documenta soporte multilingue.
- El repositorio tiene 42 descargas y 0 likes, por lo que la validacion comunitaria es minima.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/LiliPixel-V1-190M-QAIRT
- Modelo base: https://huggingface.co/Pinkstack/LiliPixel-V1-190M
- Text encoder: https://huggingface.co/MongoDB/voyage-4-nano
- Version GPU OpenCL: https://huggingface.co/nnopt-dev/LiliPixel-V1-190M-OpenCL
- Carpeta del port: https://huggingface.co/nnopt-dev/LiliPixel-V1-190M-QAIRT/tree/main/sm8850-npu-fp16
- Plataforma nnopt: https://nnopt.dev
