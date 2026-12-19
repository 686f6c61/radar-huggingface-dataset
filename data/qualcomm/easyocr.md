# qualcomm/EasyOCR

## Resumen

EasyOCR es un sistema de reconocimiento óptico de caracteres (OCR) publicado en Hugging Face por Qualcomm, que empaqueta la implementación original de EasyOCR (JaidedAI) en formato optimizado para dispositivos con chipsets Qualcomm. El repositorio contiene un pipeline de dos etapas —un detector de texto de 20,8 M de parámetros y un reconocedor de 3,84 M— que convierte imágenes en texto y cubre más de 80 idiomas y los principales sistemas de escritura.

El valor diferencial no es el algoritmo, sino el empaquetado: los pesos se exportan a ONNX, QNN_DLC y TFLITE, con cuantización float y w8a8, y se compilan con Qualcomm AI Hub Workbench para ejecutarse en la NPU de Snapdragon y Dragonwing. Con 4,9 GB de tamaño de repositorio, incluye múltiples variantes por runtime y precisión, y ofrece tiempos de inferencia de entre 4,8 ms y 77 ms para el detector según chipset y cuantización.

Es relevante ahora porque permite desplegar OCR en el borde (móviles, PC con Snapdragon X, IoT industrial) sin depender de la nube, con licencia Apache 2.0 y un flujo de exportación reproducible mediante la librería `ai-hub-models`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline OCR de dos etapas: detector de texto (CRAFT-like) + reconocedor CRNN; pesos exportados a ONNX, QNN_DLC y TFLITE |
| Parametros totales | 24,64 M (20,8 M detector + 3,84 M reconocedor) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrada de imagen de 608x800) |
| Tipos de cuantizacion | float y w8a8 (activaciones y pesos a 8 bits) |
| Idiomas soportados | Más de 80 idiomas y principales sistemas de escritura (según model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX, QNN_DLC, TFLITE (también checkpoints PyTorch en el repo) |

## Arquitectura y entrenamiento

El modelo sigue el diseño clásico de EasyOCR: un detector de texto que localiza regiones candidatas sobre la imagen de entrada (resolución 608x800) y un reconocedor que transcribe cada recorte. El checkpoint declarado es `easyocr-small-stage1`, con 20,8 M de parámetros en el detector (79,2 MB en float) y 3,84 M en el reconocedor (14,7 MB en float). No se detalla en la información disponible si la arquitectura concreta es CRAFT, DBNet u otra variante, ni el número de tokens o composición del dataset de entrenamiento original.

La innovación técnica relevante está en la capa de despliegue: Qualcomm AI Hub Workbench compila y perfila el modelo para la NPU de cada chipset, y la librería `ai-hub-models` permite reexportar con pesos personalizados (por ejemplo, checkpoints fine-tuneados), formas de entrada a medida y configuraciones de dispositivo y runtime. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de decodificación especulativa, algo esperable en un modelo discriminativo de OCR.

## Capacidades

- Reconocimiento de texto en imágenes (image-to-text) con detección y transcripción en dos etapas.
- Soporte de más de 80 idiomas y principales sistemas de escritura, según la model card.
- Ejecución en NPU de chipsets Qualcomm (Snapdragon 8 Gen 1, 8 Elite, 8 Elite Gen 5/6, X Elite, X2 Elite, Dragonwing IQ-8275, IQ-9075, IQ-X7181, Q-8750, QCS8550, QCS8450).
- Exportación a tres runtimes: ONNX Runtime, QNN_DLC (Qualcomm AI Engine Direct) y TFLITE.
- Dos niveles de precisión: float y w8a8 para reducir latencia y memoria.
- Personalización mediante reexportación con pesos propios y formas de entrada arbitrarias.
- No dispone de tool calling, modo de razonamiento, capacidades de agente, visión general ni audio: es un modelo específico de OCR.

## Casos de uso

- Digitalización de documentos en móvil: el detector y el reconocedor corren en la NPU de un Snapdragon 8 Elite en torno a 5-16 ms por etapa con w8a8, lo que permite escanear facturas o DNI en tiempo real sin enviar imágenes a la nube.
- Lectura de matrículas y señalética en automoción o logística: el pipeline cabe en 166-230 MB de memoria pico en los chipsets perfilados, adecuado para dispositivos embebidos con NPU.
- Accesibilidad en dispositivos: transcripción de texto de carteles, menús o pantallas para usuarios con discapacidad visual, ejecutándose íntegramente en el terminal.
- Procesamiento de formularios en kioscos o PDAs industriales (Dragonwing IQ-8275, QCS8550): OCR local con latencias de 12-77 ms según chipset y precisión, sin conectividad obligatoria.
- Extracción de texto en PC con Snapdragon X Elite/X2 Elite: integración en aplicaciones de escritorio Windows on ARM para indexar capturas o PDF escaneados.
- Pipelines de visión en el borde con requisitos de privacidad: al no requerir salida a red, encaja en entornos sanitarios o financieros donde el texto de la imagen no puede salir del dispositivo.
- Fine-tuning y despliegue a medida: la librería `ai-hub-models` permite reexportar con checkpoints propios para dominios específicos (por ejemplo, tipografías industriales o idiomas con alfabetos poco representados).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de precisión (por ejemplo, exactitud por idioma o F1 de detección) en la información disponible. Sí se publican métricas de latencia y memoria pico por chipset y precisión para el detector:

| Chipset | Runtime | Precision | Inferencia (ms) | Memoria pico (MB) | Unidad |
|---|---|---|---|---|---|
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | float | 13,561 | 0-156 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | float | 15,843 | 5-166 | NPU |
| Snapdragon 8 Elite For Galaxy Mobile | ONNX | float | 22,175 | 2-158 | NPU |
| Snapdragon X2 Elite | ONNX | float | 19,449 | 9-9 | NPU |
| Snapdragon X Elite | ONNX | float | 35,995 | 35-35 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | float | 65,115 | 1-230 | NPU |
| Dragonwing IQ-8275 | ONNX | float | 77,448 | 2-12 | NPU |
| Snapdragon 8 Elite Extreme Gen 6 Mobile | ONNX | w8a8 | 4,778 | 2-159 | NPU |
| Snapdragon 8 Elite Gen 5 For Galaxy Mobile | ONNX | w8a8 | 5,453 | 2-163 | NPU |
| Snapdragon X Elite | ONNX | w8a8 | 12,603 | 14-14 | NPU |
| Snapdragon 8 Gen 1 Mobile | ONNX | w8a8 | 16,564 | 2-213 | NPU |
| Dragonwing IQ-8275 | ONNX | w8a8 | 14,481 | 1-11 | NPU |

La cuantización w8a8 reduce la latencia del detector aproximadamente a un tercio respecto a float en los chipsets perfilados. No se proporcionan métricas del reconocedor en el extracto disponible.

## Requisitos de hardware

- Tamaño en float: 79,2 MB (detector) + 14,7 MB (reconocedor) ≈ 94 MB de pesos; el repositorio completo ocupa 4,9 GB por incluir todas las variantes de runtime y precisión.
- Memoria pico en inferencia: entre 1 y 230 MB según chipset y precisión (ver tabla de rendimiento).
- Hardware objetivo: NPU de Qualcomm Snapdragon y Dragonwing; también ejecutable en CPU/GPU genéricas mediante ONNX Runtime o TFLite.
- Cabe en GPU de consumo: sí, con enorme margen; cualquier GPU con más de 1 GB de VRAM puede ejecutar la versión ONNX float.
- Despliegue: ONNX Runtime 1.30.0 con QAIRT 2.51, QNN_DLC (Qualcomm AI Engine Direct) y TFLITE; exportación y perfilado con Qualcomm AI Hub Workbench y la librería `ai-hub-models` v0.70.0.
- Latencia: 4,8-77 ms para el detector según chipset y precisión; el reconocedor no tiene métricas publicadas en la información disponible.
- Throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Despliegue en el borde | Notas |
|---|---|---|---|---|---|
| qualcomm/EasyOCR | 24,64 M (detector + reconocedor) | 80+ | Apache 2.0 | NPU Qualcomm, ONNX, TFLite | Exportaciones optimizadas y perfiladas por chipset |
| EasyOCR (JaidedAI) | Similar (misma base) | 80+ | Apache 2.0 | CPU/GPU vía PyTorch | Implementación de referencia sin optimización NPU |
| PaddleOCR | No disponible en la información | Decenas | Apache 2.0 | CPU/GPU, algunos backends móviles | Ecosistema amplio, sin perfilado Qualcomm publicado aquí |
| Tesseract | No disponible en la información | 100+ | Apache 2.0 | CPU | Motor clásico, sin aceleración NPU |

La comparativa se limita a características cualitativas: no hay datos de precisión publicados en la información disponible para contrastar numéricamente.

## Limitaciones y advertencias

- No se publican métricas de precisión (exactitud, F1) en la información disponible; la calidad real por idioma y dominio debe validarse antes de producción.
- El rendimiento está perfilado solo para chipsets Qualcomm; en otras plataformas se depende de ONNX Runtime o TFLite sin garantías de latencia.
- La resolución de entrada está fijada en 608x800 para las exportaciones pregeneradas; imágenes muy grandes o textos muy pequeños pueden requerir reexportación con otras formas.
- El repositorio ocupa 4,9 GB por las múltiples variantes; conviene descargar solo el asset necesario.
- Riesgo de alucinación de caracteres en textos degradados, manuscritos o alfabetos poco representados: es un comportamiento conocido de los pipelines OCR y no se cuantifica en la información disponible.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las licencias de los checkpoints originales de EasyOCR y de los modelos de detección/reconocimiento subyacentes.
- No se especifican sesgos por idioma ni cobertura detallada de los 80+ idiomas declarados.
- La fecha de actualización del repositorio (2026-12-18) es posterior a la de creación (2025-02-15); verificar compatibilidad de versiones de QAIRT y ONNX Runtime antes de integrar.

## Enlaces

- Hugging Face: https://huggingface.co/qualcomm/EasyOCR
- EasyOCR en Qualcomm AI Hub: https://aihub.qualcomm.com/models/easyocr
- Repositorio ai-hub-models (EasyOCR): https://github.com/qualcomm/ai-hub-models/blob/v0.70.0/src/qai_hub_models/models/easyocr
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Implementación original de EasyOCR: https://github.com/JaidedAI/EasyOCR
- Descarga ONNX float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/easyocr/releases/v0.70.0/easyocr-onnx-float.zip
- Descarga ONNX w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/easyocr/releases/v0.70.0/easyocr-onnx-w8a8.zip
- Descarga QNN_DLC float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/easyocr/releases/v0.70.0/easyocr-qnn_dlc-float.zip
- Descarga TFLITE float: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/easyocr/releases/v0.70.0/easyocr-tflite-float.zip
- Descarga TFLITE w8a8: https://qaihub-public-assets.s3.us-west-2.amazonaws.com/qai-hub-models/models/easyocr/releases/v0.70.0/easyocr-tflite-w8a8.zip
- Qualcomm (web corporativa): https://www.qualcomm.com/
- Qualcomm Software Center: https://softwarecenter.qualcomm.com/
