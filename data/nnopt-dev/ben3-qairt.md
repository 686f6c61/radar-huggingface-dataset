# nnopt-dev/BEN3-QAIRT

## Resumen

BEN3-QAIRT es un port optimizado del modelo de segmentación de imágenes BEN3 (PramaLLC/BEN3) para la NPU Hexagon del Qualcomm Snapdragon 8 Elite Gen 5 (SM8850), el chip que equipa el Samsung Galaxy S26+. Lo desarrolla nnopt-dev mediante su plataforma de agentes de IA que adaptan y optimizan modelos para hardware concreto. El resultado es un conjunto de cinco binarios de contexto QNN (encoder en FP16 y cabeza en INT8) más un runner de Android en C++ que ejecuta la eliminación de fondos íntegramente en la NPU del teléfono.

El modelo resuelve una tarea concreta: dada una imagen, genera una máscara alfa y un recorte RGBA con el fondo eliminado. La relevancia está en el rendimiento en dispositivo: 287 ms por imagen de 1200x1200, 285 ms de carga y 390 MB de memoria pico, con una precisión verificada frente al código de referencia del modelo original (coseno mínimo de 0,9987 e IoU de 0,966 en la foto de demostración). El repositorio ocupa 0,6 GB e incluye los pesos compilados (295 MB).

No se trata de un modelo de lenguaje ni de un transformer generativo: es un pipeline de segmentación basado en el encoder DINOv3 de Meta (bajo licencia DINOv3, incluida en el repositorio) combinado con la cabeza de segmentación de BEN3. La licencia del port es MIT, igual que la del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder DINOv3 (ViT) + cabeza de segmentación de BEN3, compilado a 5 grafos QNN HTP |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantizacion | FP16 (encoder) + INT8 A8W8 (cabeza) en la NPU HTP |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | MIT (runtime QAIRT de Qualcomm bajo licencia propia) |
| Formato de pesos | binarios de contexto QNN (`.bin`) para Hexagon v81, SM8850 |
| Entrada / salida | imagen -> máscara alfa + recorte RGBA |
| Resolución de referencia | 768x1024 y 1200x1200 en las pruebas |
| Tamaño del repositorio | 0,6 GB (pesos: 295 MB) |

## Arquitectura y entrenamiento

El modelo base BEN3 combina el encoder de visión DINOv3 de Meta con una cabeza de segmentación propia de Prama LLC, orientada a la eliminación de fondos. El port de nnopt no reentrena nada: toma el checkpoint `ben3.pth` original y lo convierte a binarios de contexto QNN mediante `qairt-converter` y `qnn-context-binary-generator` (QAIRT 2.50.0.260828), dividiendo la red en cinco grafos HTP: cuatro para el encoder (`enc0`-`enc3`) y uno para la cabeza (`head`).

La optimización clave respecto al primer port es la cuantización mixta: el encoder se mantiene en FP16 y la cabeza pasa a INT8 (A8W8), lo que reduce el tiempo por imagen de 412 ms a 287 ms y el tiempo de carga de 529 ms a 285 ms, con una pérdida de precisión aceptada dentro del umbral "small-drop-OK" del kit de verificación de nnopt. El preprocesado (redimensionado Lanczos, normalización) y el postprocesado (selección de máscara, redimensionado bilineal y composición) se ejecutan en CPU; el resto de la red, al 100 % en la NPU. No se dispone de información sobre el dataset de entrenamiento original de BEN3 en la documentación proporcionada.

## Capacidades

- Segmentación de imágenes para eliminación de fondos: genera máscara alfa y recorte RGBA.
- Ejecución íntegra en NPU Hexagon v81 del Snapdragon 8 Elite Gen 5 (5 grafos QNN, NPU al 100 %).
- Precisión verificada frente al código de referencia del modelo original: coseno mínimo 0,9987 y error relativo máximo del 5,2 %.
- Procesamiento por lotes dentro de un mismo proceso (varias fotos de 768x1024 por ejecución).
- Runner de Android en C++ con scripts de compilación (`build.sh`), despliegue (`deploy.sh`) y ejecución (`run.sh`).
- No soporta tool calling, agentes, texto, audio ni razonamiento multi-paso: es exclusivamente un modelo de visión para segmentación.

## Casos de uso

- Eliminación de fondos en apps de fotografía móvil: el modelo procesa una imagen de 1200x1200 en 287 ms en la NPU del Galaxy S26+, lo que permite edición interactiva sin enviar la foto a la nube.
- Recorte automático para catálogos de producto: el pipeline devuelve máscara alfa y RGBA listos para composición sobre fondos blancos o transparentes, apto para lotes por proceso.
- Videollamadas y captura de vídeo con fondo virtual: al ejecutarse en NPU con 390 MB de memoria pico, deja CPU y GPU libres para el resto de la aplicación.
- Preprocesado en apps de diseño y collage: separar el sujeto del fondo antes de aplicar plantillas o filtros, con latencia inferior a 300 ms por imagen.
- Privacidad en aplicaciones de mensajería: el procesado es local, sin salida de datos a servidores externos.
- Integración en pipelines de generación aumentada: usar el recorte RGBA como entrada para modelos de imagen o vídeo que necesiten el sujeto aislado.
- Prototipado de modelos de segmentación en hardware Qualcomm: el repositorio sirve como referencia reproducible (REPRO.md) para portar otros modelos a QAIRT.

## Benchmarks y rendimiento

| Metrica | Port inicial (FP16) | Port optimizado (FP16 + INT8) |
|---|---|---|
| Tiempo por imagen (1200x1200) | 412 ms | 287 ms |
| Tiempo de carga | 529 ms | 285 ms |
| Comando completo (inicio a fin) | 1.183 ms | 794 ms |
| Tiempo por imagen en benchmark interno (768x1024) | no disponible | 264 ms |
| Memoria pico | no disponible | 390 MB |
| Grafos en NPU | 5 | 5 (NPU al 100 %) |
| Coseno mínimo vs. referencia | no disponible | 0,9987 |
| Error relativo máximo vs. referencia | no disponible | 5,2 % |
| IoU de máscara vs. modelo original | no disponible | 0,966 |

Medido en un Samsung Galaxy S26+ (Android 16, SM8850), alternando ambas compilaciones, mediana de 5 ejecuciones. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, etc.) en la información disponible, ya que no aplican a este tipo de modelo.

## Requisitos de hardware

- Dispositivo objetivo: teléfono con Snapdragon SM8850 (Samsung Galaxy S26+, Hexagon v81); `deploy.sh` comprueba el SoC.
- Memoria pico en dispositivo: 390 MB.
- Runtime: Qualcomm QAIRT 2.50.0.260828 con backend QNN HTP; `fetch.sh` descarga el SDK (2,6 GB).
- Host de compilación: Linux x86-64 o macOS arm64 con bash, curl, git, python3 y unzip; el NDK r27d se descarga automáticamente.
- Regenerar los binarios de contexto: requiere Linux x86-64, unos 16 GB de RAM y el `ben3.pth` original.
- Despliegue: adb sobre Android; no se contemplan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- No cabe en GPU de consumo convencional: depende de la NPU Hexagon del chip Qualcomm concreto.

## Comparativa con modelos similares

| Modelo | Tipo | Ejecución | Licencia | Disponibilidad |
|---|---|---|---|---|
| BEN3-QAIRT (este) | Segmentación / eliminación de fondos | NPU Hexagon v81, SM8850 | MIT | Hugging Face, requiere Galaxy S26+ |
| PramaLLC/BEN3 | Segmentación / eliminación de fondos | GPU/CPU genérica (PyTorch) | MIT | Hugging Face |
| DINOv3 (Meta) | Encoder de visión de propósito general | GPU/CPU | Licencia DINOv3 | Hugging Face / Meta |

No se dispone de datos de rendimiento de los modelos comparables en la información proporcionada, por lo que no se incluye comparación cuantitativa.

## Limitaciones y advertencias

- Solo funciona en teléfonos con Snapdragon SM8850 (Hexagon v81); los binarios de contexto no son portables a otros SoC.
- El recorte no es idéntico al del modelo original: IoU de 0,966 con diferencias en bordes finos.
- La cuantización INT8 de la cabeza introduce un error relativo de hasta el 5,2 % frente a la referencia.
- El preprocesado y postprocesado en CPU pueden dominar la latencia en imágenes muy grandes.
- Riesgo de sesgos y alucinaciones del modelo base BEN3 no documentado en la información disponible; la calidad de la máscara depende de la foto de entrada.
- El runtime QAIRT de Qualcomm no se incluye en el repositorio y está sujeto a la licencia de Qualcomm, distinta de la MIT del port.
- El uso comercial del encoder DINOv3 está sujeto a los términos de la licencia DINOv3 incluida en el repositorio.
- No apto para tareas de texto, razonamiento, código ni agentes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/BEN3-QAIRT
- Carpeta del port optimizado: https://huggingface.co/nnopt-dev/BEN3-QAIRT/tree/main/sm8850-npu-fp16
- Modelo base: https://huggingface.co/PramaLLC/BEN3
- Plataforma nnopt: https://nnopt.dev
