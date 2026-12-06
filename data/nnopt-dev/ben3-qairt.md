# nnopt-dev/BEN3-QAIRT

## Resumen

BEN3-QAIRT es un port del modelo de segmentación de imágenes BEN3 de Prama LLC al hardware NPU del Samsung Galaxy S26+, realizado por nnopt (job NN-199CC4). No es un modelo nuevo: es una recompilación de los pesos originales de BEN3 a cinco grafos de contexto QNN HTP v81 en FP16, ejecutables sobre el Hexagon NPU del SoC Snapdragon 8 Elite Gen 5 (SM8850) mediante el runtime Qualcomm QAIRT 2.50.0.260828. El objetivo es la eliminación de fondo (background removal) en el propio dispositivo: imagen de entrada, máscara alfa y recorte RGBA de salida.

La relevancia de este repositorio es de ingeniería de despliegue, no de investigación de modelos. Demuestra un pipeline completo de portado a NPU móvil con verificación numérica contra el código de referencia del modelo original: 10 de 10 casos comparados dentro de tolerancia, con un peor coseno de 0,9994 y un peor error relativo del 3,6%. El repositorio incluye los binarios de contexto compilados, scripts de construcción, despliegue por adb y reproducción de métricas.

El modelo base BEN3 es de Prama LLC y conserva su licencia MIT. El trabajo de nnopt se limita al port a QAIRT. El tamaño del repositorio es de 0,3 GB, correspondiente a los cinco binarios de contexto FP16 más los artefactos de soporte.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de segmentación de imágenes BEN3 (arquitectura exacta no disponible), compilada a 5 grafos QNN HTP v81 |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantizacion | FP16 en la NPU (HTP); no se documentan otras precisiones en este repositorio |
| Idiomas soportados | no disponible (modelo de imagen, sin procesamiento de lenguaje) |
| Licencia | MIT (modelo base y port); el runtime QAIRT de Qualcomm se rige por su propia licencia |
| Formato de pesos | 5 binarios de contexto QNN HTP v81 (`enc0-enc3.bin`, `head.bin`) con ficheros `.sha256`; origen `ben3.pth` |
| Dispositivo objetivo | Samsung Galaxy S26+, Android 16, Snapdragon 8 Elite Gen 5 (SM8850), Hexagon HTP v81 |
| Runtime | Qualcomm QAIRT 2.50.0.260828, backend QNN HTP |
| Modalidad | imagen a máscara alfa + recorte RGBA |
| Tamaño del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El repositorio no documenta la arquitectura interna de BEN3 ni su proceso de entrenamiento; esa información corresponde a la model card del modelo base PramaLLC/BEN3, no incluida aquí. Lo que sí se detalla es la descomposición del grafo para el despliegue: la red se reparte en cinco grafos QNN (cuatro codificadores `enc0` a `enc3` y una cabeza `head`), todos ejecutados en la NPU Hexagon HTP v81 en FP16. Las operaciones de preprocesado y postprocesado (redimensionado Lanczos, normalización, selección de máscara, redimensionado bilineal y composición) se ejecutan en CPU.

El proceso de portado se realizó con `qairt-converter` y `qnn-context-binary-generator` a partir de `ben3.pth`, generando binarios de contexto específicos para el SoC SM8850. La verificación se hizo desplegando el artefacto en un dispositivo real y comparando las salidas contra el código de referencia del modelo original sobre entradas ocultas, con un umbral de coseno mínimo de 0,99 y error relativo máximo del 10%. No se dispone de información sobre datos de entrenamiento, número de tokens (no aplica), RLHF/DPO ni innovaciones de atención.

## Capacidades

- Segmentación de imágenes para eliminación de fondo: genera una máscara alfa y un recorte RGBA a partir de una imagen de entrada.
- Inferencia íntegra en NPU del dispositivo (5 grafos, NPU al 100% según la verificación del autor).
- Ejecución local sin conexión ni envío de datos a servidores, al ser un despliegue on-device.
- Preprocesado y postprocesado en CPU: redimensionado Lanczos, normalización, selección de máscara, redimensionado bilineal y composición.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni procesamiento de lenguaje, por ser un modelo de visión.
- No se documentan capacidades multilingües ni modos especiales (thinking, visión adicional, audio).

## Casos de uso

- Eliminación de fondo en aplicaciones móviles: el modelo produce máscara alfa y recorte RGBA en 422 ms por imagen en el propio Galaxy S26+, lo que permite edición fotográfica interactiva sin subir imágenes a la nube.
- Editor de fotos integrado en el sistema: con 420 MB de memoria pico y 501 ms de carga, encaja en un flujo de edición que debe responder con fluidez y liberar memoria al cerrar la herramienta.
- Generación de avatares y fotos de perfil: el recorte RGBA se puede componer directamente sobre fondos nuevos en la app, reutilizando la máscara alfa generada.
- Procesado por lotes en el dispositivo: al ejecutarse en NPU con 422 ms por imagen, es viable procesar lotes pequeños de fotos en segundo plano sin consumir la CPU principal.
- Catálogos de producto y comercio electrónico: eliminación de fondo homogéneo para fotos de producto capturadas con el móvil, con salida RGBA lista para publicar.
- Privacidad en aplicaciones sensibles: al no requerir red, es adecuado para apps que procesan documentos de identidad, fotos médicas o imágenes personales bajo requisitos de residencia de datos.
- Prototipado de pipelines de segmentación en Android: los scripts `fetch.sh`, `build.sh`, `deploy.sh` y `run.sh` permiten reproducir el despliegue y servir como base para integrar otros modelos en QAIRT.

## Benchmarks y rendimiento

Los datos disponibles son métricas de verificación del port, no benchmarks de calidad de segmentación frente a otros modelos. Se presentan tal cual los publica el autor.

| Metrica | Valor |
|---|---|
| Casos comparados | 10 de 10 dentro de tolerancia |
| Peor similitud coseno | 0,9994 (umbral mínimo 0,99) |
| Peor error relativo | 3,6% (umbral máximo 10%) |
| Tiempo por imagen | 422 ms |
| Tiempo de carga | 501 ms |
| Memoria pico | 420 MB |
| Grafos ejecutados | 5 (NPU al 100%) |

No se han publicado resultados de benchmarks de calidad (IoU, mAP u otras métricas de segmentación) en la información disponible.

## Requisitos de hardware

- Dispositivo: Samsung Galaxy S26+ con Snapdragon 8 Elite Gen 5 (SM8850) y Hexagon HTP v81; `deploy.sh` comprueba el SoC y rechaza otros.
- Sistema: Android 16 en el dispositivo; host Linux x86-64 o macOS arm64 con bash, curl, git, python3 y unzip.
- Almacenamiento: 0,3 GB de pesos más 2,6 GB del SDK QAIRT 2.50.0.260828 descargado por `fetch.sh`.
- Memoria en dispositivo: 420 MB de pico durante la inferencia.
- Regeneración de binarios de contexto: requiere Linux x86-64, unos 16 GB de RAM y el `ben3.pth` original (`REBUILD_MODEL=1 INPUTS_DIR=... bash build.sh`).
- Despliegue: adb para copiar runner, librerías QNN, los 5 binarios de contexto, `run.sh` y `port.json` a `/data/local/tmp/ben3`.
- No se documenta soporte para GPU de escritorio, vLLM, llama.cpp, Ollama ni TGI; el artefacto es específico de QAIRT y del SoC SM8850.
- Throughput y latencia en otros dispositivos: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La comparación natural sería con el propio PramaLLC/BEN3 en su formato original (PyTorch) y con otros ports de eliminación de fondo a NPU móvil, pero no se han incluido datos de rendimiento ni de calidad de esos artefactos.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| BEN3-QAIRT (este) | no disponible | no aplica | MIT (runtime QAIRT aparte) | Hugging Face, específico SM8850 |
| PramaLLC/BEN3 | no disponible | no aplica | MIT | Hugging Face |
| Otros ports NPU móvil | no disponible | no aplica | no disponible | no disponible |

## Limitaciones y advertencias

- El artefacto está compilado exclusivamente para el SoC SM8850 (Hexagon HTP v81); no funciona en otros chips ni en GPU de escritorio.
- Requiere el runtime QAIRT de Qualcomm, que no se incluye en el repositorio y se rige por la licencia de Qualcomm, distinta de la MIT del modelo.
- La verificación se limita a 10 casos con tolerancias de coseno 0,99 y error relativo del 10%; no se publican métricas de calidad de segmentación (IoU, mAP) ni evaluación sobre datasets estándar.
- No hay información sobre sesgos del modelo base ni sobre su comportamiento en pieles, géneros, edades o tipos de imagen diversos.
- Riesgo de alucinación no aplica en el sentido de texto; en segmentación el riesgo equivalente es una máscara incorrecta en bordes finos, pelo o imágenes de baja calidad, no cuantificado en la información disponible.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado y actualizado el mismo día; no hay evidencia de uso en producción por terceros.
- El proceso de regeneración de binarios exige 16 GB de RAM en Linux x86-64 y el `ben3.pth` original, lo que limita la reproducibilidad en equipos modestos.
- No se documentan idiomas ni capacidades de lenguaje; no debe emplearse como modelo de texto.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/nnopt-dev/BEN3-QAIRT
- Carpeta del port: https://huggingface.co/nnopt-dev/BEN3-QAIRT/tree/main/sm8850-npu-fp16
- Modelo base: https://huggingface.co/PramaLLC/BEN3
- Plataforma nnopt: https://nnopt.dev
