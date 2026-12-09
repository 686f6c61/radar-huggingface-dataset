# nnopt-dev/BEN3-QAIRT

## Resumen

BEN3-QAIRT es un port del modelo de segmentación de imagen BEN3 (de Prama LLC) al hardware NPU del Qualcomm Snapdragon 8 Elite Gen 5 (SM8850), empaquetado junto con un runner de Android para ejecutar eliminación de fondo (background removal) directamente en el dispositivo. El trabajo de portabilidad y optimización lo ha realizado nnopt, una plataforma de agentes de IA que adaptan modelos a hardware específico; los pesos originales pertenecen a PramaLLC/BEN3. El repositorio incluye los binarios de contexto QNN en FP16 compilados para la NPU Hexagon HTP v81 y el código fuente del runner Android.

El modelo resuelve el problema de ejecutar un segmentador de imagen de alta calidad en un teléfono móvil sin depender de la nube: recibe una imagen y devuelve una máscara alfa y un recorte RGBA con el fondo eliminado. La red completa se ejecuta en la NPU (5 grafos QNN), mientras que la CPU se encarga del redimensionado Lanczos, la normalización, la selección de máscara, el redimensionado bilineal y la composición final.

Es relevante porque demuestra la viabilidad de portar modelos de segmentación basados en DINOv3 (el encoder del modelo incluye Meta DINOv3) a NPUs móviles con precisión FP16, con latencias de 422 ms por imagen y un pico de memoria de 420 MB en un dispositivo comercial como el Galaxy S26+. El repositorio ocupa 0,3 GB e incluye los pesos compilados (315 MB) junto con el runtime de nnopt.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Encoder DINOv3 (Meta) + cabecera de segmentación, compilado a 5 grafos QNN (enc0-enc3 + head) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada de imagen) |
| Tipos de cuantización | FP16 en HTP (precisión verificada); pesos en binarios de contexto QNN FP16 |
| Idiomas soportados | no aplica (procesamiento de imagen) |
| Licencia | MIT (pesos y runner); runtime QAIRT de Qualcomm bajo licencia de Qualcomm; encoder DINOv3 bajo DINOV3_LICENSE |
| Formato de pesos | Binarios de contexto QNN (.bin) para HTP v81; no se distribuyen safetensors ni GGUF |

## Arquitectura y entrenamiento

El modelo base PramaLLC/BEN3 combina un encoder DINOv3 de Meta con una cabecera de segmentación para producir máscaras alfa de alta calidad. En este repositorio, nnopt ha compilado el modelo original (ben3.pth) a cinco grafos de contexto QNN mediante qairt-converter y qnn-context-binary-generator, dirigidos a la NPU Hexagon HTP v81 del Snapdragon 8 Elite Gen 5 (SM8850). Los cinco grafos son enc0, enc1, enc2, enc3 y head, cada uno con su fichero .sha256 de verificación.

La inferencia se reparte entre NPU y CPU: la NPU ejecuta el 100% de la red neuronal (los 5 grafos), mientras que la CPU realiza el preprocesado (redimensionado Lanczos, normalización) y el postprocesado (selección de máscara, redimensionado bilineal, composición RGBA). No se dispone de información sobre el dataset de entrenamiento, el número de tokens ni si hubo RLHF/DPO, ya que la model card no detalla el proceso de entrenamiento del modelo base.

## Capacidades

- Segmentación de imagen para eliminación de fondo: genera una máscara alfa y un recorte RGBA a partir de una imagen de entrada.
- Ejecución íntegra en NPU móvil (Hexagon HTP v81) con precisión FP16.
- Preprocesado y postprocesado en CPU (Lanczos, normalización, bilineal, composición).
- Inferencia on-device sin conexión a la nube.
- Verificación de reproducibilidad mediante kit de comprobación contra el código de referencia del modelo.
- No soporta texto, tool calling, agentes ni capacidades multilingües (es un modelo exclusivamente de visión).

## Casos de uso

- Eliminación de fondo en apps de fotografía móvil: el modelo procesa la imagen en la NPU del teléfono en 422 ms, permitiendo recortes de sujeto sin subir la foto a un servidor.
- Edición de imágenes en tiempo real en Android: con 420 MB de pico de memoria y 501 ms de carga, encaja en flujos de edición que requieren respuesta inmediata en el dispositivo.
- Generación de stickers y avatares: el recorte RGBA con máscara alfa se puede componer directamente sobre fondos personalizados en la app.
- Procesamiento por lotes en el dispositivo: la inferencia local evita costes de API y preserva la privacidad de las imágenes del usuario.
- Integración en pipelines de cámaras o galerías: el runner de Android y el script run.sh permiten automatizar el procesado mediante adb para pruebas o flujos de producción.
- Prototipado de modelos de segmentación en hardware móvil: sirve como referencia para portar otros modelos DINOv3 a NPUs Qualcomm mediante QAIRT.
- Aplicaciones de realidad aumentada: la máscara alfa permite separar al sujeto del fondo para composición en tiempo real sobre vídeo o cámara.

## Benchmarks y rendimiento

Los datos de verificación publicados en la model card son los siguientes (medidos en un Samsung Galaxy S26+ real):

| Métrica | Resultado |
|---|---|
| Casos comparados | 10 de 10 superados |
| Peor similitud coseno | 0,9994 (umbral ≥ 0,99) |
| Peor error relativo | 3,6% (umbral ≤ 10%) |
| Tiempo por imagen | 422 ms |
| Tiempo de carga | 501 ms |
| Memoria pico | 420 MB |
| Grafos ejecutados en NPU | 5 (NPU 100%) |
| Precisión | FP16 en HTP |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al tratarse de un modelo de segmentación de imagen.

## Requisitos de hardware

- Dispositivo: teléfono con Snapdragon SM8850 (Galaxy S26+, Hexagon v81); deploy.sh comprueba el SoC y rechaza otros.
- Sistema: Android 16; adb para despliegue.
- Host de compilación: Linux x86-64 o macOS arm64 con bash, curl, git, python3 y unzip; el NDK r27d se descarga automáticamente.
- Runtime: Qualcomm QAIRT 2.50.0.260828 (SDK de 2,6 GB, descargado por fetch.sh desde el centro de software de Qualcomm).
- Memoria en dispositivo: pico de 420 MB durante la inferencia.
- Regeneración de binarios de contexto: requiere Linux x86-64, unos 16 GB de RAM y el ben3.pth original (REBUILD_MODEL=1).
- No cabe en GPU de consumo tipo RTX 4090 ni A100: está compilado exclusivamente para la NPU Hexagon v81 del SM8850.
- Opciones de despliegue: runner propio de nnopt vía adb; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este formato QNN).

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| BEN3-QAIRT (este) | Segmentación de imagen, port QNN para NPU SM8850 | Imagen | MIT (runtime Qualcomm aparte) | Hugging Face, requiere dispositivo SM8850 |
| PramaLLC/BEN3 | Segmentación de imagen, modelo original | Imagen | MIT | Hugging Face |
| Meta DINOv3 | Encoder visual (base del encoder) | Imagen | DINOV3_LICENSE | Hugging Face / Meta |

No se dispone de datos de rendimiento comparables de otros ports de segmentación a NPU móvil en la información proporcionada.

## Limitaciones y advertencias

- Solo funciona en dispositivos con Snapdragon SM8850 (Galaxy S26+, Hexagon v81); no es portable a otras NPUs sin recompilar.
- Requiere el runtime QAIRT de Qualcomm, que no se incluye en el repositorio y se descarga bajo licencia de Qualcomm.
- El encoder DINOv3 incluido está sujeto a DINOV3_LICENSE, adicional a la licencia MIT del conjunto.
- El modelo base y los pesos pertenecen a Prama LLC; el port es trabajo de nnopt, por lo que la responsabilidad sobre el modelo original recae en su autor.
- No procesa texto ni otros idiomas; es exclusivamente de visión.
- Riesgo de alucinación no aplica en el sentido textual, pero la segmentación puede fallar en imágenes con fondos complejos, sujetos múltiples o bordes poco definidos; no se documentan sesgos específicos.
- La verificación se realizó con 10 casos y umbrales de tolerancia (coseno ≥ 0,99, error relativo ≤ 10%), no con una validación exhaustiva de calidad perceptual.
- El tiempo de 422 ms por imagen está medido en un dispositivo concreto; puede variar según carga térmica y versión de firmware.

## Enlaces

- Hugging Face: https://huggingface.co/nnopt-dev/BEN3-QAIRT
- Carpeta del port: https://huggingface.co/nnopt-dev/BEN3-QAIRT/tree/main/sm8850-npu-fp16
- Modelo base: https://huggingface.co/PramaLLC/BEN3
- nnopt: https://nnopt.dev
