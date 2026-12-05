# nxp/visual-wake-word-imx

## Resumen

Visual Wake Words para i.MX es un modelo de clasificación de imágenes binaria (persona / no persona) derivado del benchmark MLPerf Tiny de MLCommons y redistribuido por NXP con variantes compiladas para sus procesadores i.MX 8M Plus, i.MX 93, i.MX 95 e i.MX 952. Se basa en una MobileNet compacta que recibe una imagen RGB de 96x96 píxeles y devuelve un vector de dos probabilidades (no persona / persona). Con unos 221.794 parámetros y 15 MOPS, está pensado para visión embebida de muy bajo consumo en microcontroladores y SoC con NPU.

La relevancia de esta ficha no está en la capacidad del modelo (es un clasificador binario muy limitado), sino en su empaquetado: NXP publica los artefactos int8 TFLite ya compilados para las NPU Ethos-U65 (i.MX 93) y eIQ Neutron (i.MX 95 e i.MX 952), con versiones atadas a BSP y SDK concretos. Esto lo convierte en una referencia práctica para validar pipelines de despliegue LiteRT/TFLite sobre aceleradores NXP.

El modelo original lo entrena MLCommons sobre la variante Visual Wake Words del dataset COCO 2014 y se distribuye bajo licencia Apache 2.0. NXP no reentrena ni recalibra: solo cuantiza (artefacto proporcionado por MLCommons) y compila para cada plataforma.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MobileNet (CNN convolucional ligera) |
| Parametros totales | 221.794 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, entrada 96x96x3) |
| Tipos de cuantizacion | INT8 (entrada int8, salida int8) |
| Idiomas soportados | no disponible (no procesa texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | TFLite (LiteRT), variantes precompiladas con Vela y eIQ Neutron SDK |
| Entrada | Tensor (1, 96, 96, 3), dtype int8 |
| Salida | Tensor (1, 2), dtype int8 (descuantizar con scale/zero point) |
| Operaciones | ~15 MOPS |
| Tamano del fichero int8 | 326 KB |
| Etiquetas de salida | [non-person, person] |

## Arquitectura y entrenamiento

El modelo es una MobileNet convolucional de profundidad reducida, diseñada para el caso de uso de "visual wake word": decidir si hay una persona en la imagen y, en caso afirmativo, despertar el resto del pipeline de visión o del sistema. La entrada es una imagen RGB de 96x96 y la salida es una distribución de probabilidad sobre dos clases. El modelo original fue entrenado por MLCommons sobre la variante Visual Wake Words del dataset COCO 2014, dentro del benchmark MLPerf Tiny.

NXP no aporta información sobre número de tokens, composición exacta del dataset, ni sobre etapas de RLHF/DPO (no aplicables a un clasificador). Las modificaciones declaradas son exclusivamente de despliegue: se toma el TFLite int8 publicado por MLCommons sin recalibración local, se compila para i.MX 93 con la NPU Arm Ethos-U65 mediante Vela (tags `lf-6.18.20_2.0.0` y `lf-6.18.37_2.1.0`) y se convierte para i.MX 95 e i.MX 952 con la NPU eIQ Neutron usando las versiones 3.1.3, 3.2.1 y 3.2.3 del SDK. El fichero de i.MX 8M Plus es idéntico (mismo sha256) al asset de referencia cuantizado del host.

## Capacidades

- Clasificación binaria de imágenes: determina presencia o ausencia de persona en una imagen de 96x96 píxeles.
- Salida de probabilidades de dos clases (`non-person`, `person`) en formato int8, descuantizable con scale y zero point del tensor de salida.
- Inferencia acelerada en NPU: variantes precompiladas para Ethos-U65 (i.MX 93) y eIQ Neutron (i.MX 95, i.MX 952), y variante TFLite estándar para i.MX 8M Plus.
- Ejecución en runtime LiteRT (TFLite), compatible con el ecosistema TensorFlow Lite.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, generación de texto, código, matemáticas, visión general, audio ni modo thinking.
- No tiene capacidades multilingües: no procesa lenguaje natural.

## Casos de uso

- Activación por presencia en dispositivos de bajo consumo: el clasificador se ejecuta de forma continua sobre fotogramas de una cámara y solo despierta el SoC o el pipeline de visión cuando detecta una persona, ahorrando energía en dispositivos alimentados por batería.
- Validación de despliegue en NPU NXP: sirve como modelo de referencia para verificar que el BSP, el runtime LiteRT y las versiones de Vela o eIQ Neutron funcionan correctamente en i.MX 93, i.MX 95 o i.MX 952 antes de portar modelos propios.
- Detección de presencia en cámaras de seguridad embebidas: filtro de primera etapa que descarta fotogramas vacíos y reduce el coste de transmisión o de inferencia de modelos mayores aguas abajo.
- Domótica y sensores de ocupación: integración en paneles o sensores con cámara para encender pantallas, luces o activar modos de ahorro según haya personas en la escena.
- Benchmarking de latencia y consumo en hardware i.MX: al ser un modelo de 326 KB y 15 MOPS, permite medir el rendimiento base de la NPU y comparar configuraciones de BSP y SDK con una carga reproducible.
- Pruebas de regresión en CI de firmware embebido: el modelo y el manifiesto `release_manifest.json` permiten automatizar comprobaciones de que los artefactos compilados siguen ejecutándose tras actualizar el BSP o el SDK.
- Prototipado rápido de visión en placas de evaluación NXP: punto de partida para desarrolladores que necesitan un clasificador funcional y ya compilado antes de entrenar su propio modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card únicamente declara 221.794 parámetros, ~15 MOPS y un tamaño de fichero int8 de 326 KB; no incluye métricas de precisión, latencia ni throughput por plataforma.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo se ejecuta en SoC embebidos con memoria unificada. El fichero int8 ocupa 326 KB, por lo que la huella de pesos es mínima.
- Hardware objetivo declarado: NXP i.MX 8M Plus (runtime LiteRT, sin NPU precompilada en este repo), i.MX 93 (NPU Arm Ethos-U65, compilado con Vela), i.MX 95 e i.MX 952 (NPU eIQ Neutron, SDK 3.1.3, 3.2.1 y 3.2.3).
- GPU de escritorio: no aplica; no es un modelo pensado para A100, H100 ni RTX 4090. Puede ejecutarse en CPU de host con el intérprete TFLite de referencia para validación.
- Cabe en cualquier MCU o SoC con unos cientos de KB de memoria libre para pesos y activaciones; es un modelo de clase MLPerf Tiny.
- Opciones de despliegue: LiteRT/TFLite (intérprete de referencia en host), Vela para Ethos-U65, eIQ Neutron SDK para i.MX 95/952. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Entrada | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nxp/visual-wake-word-imx | 221.794 | 96x96x3 | INT8 | Apache 2.0 | Hugging Face, variantes por SoC NXP |
| MLPerf Tiny Visual Wake Words (original MLCommons) | 221.794 | 96x96x3 | INT8 | Apache 2.0 | GitHub mlcommons/tiny |
| MobileNetV1 (referencia general) | ~4,2 M (configuración estándar) | 224x224x3 | FP32/INT8 | Apache 2.0 | TensorFlow/Keras |

La comparación relevante es con el modelo original de MLCommons, del que este repositorio es un derivado directo con artefactos compilados por plataforma. Frente a una MobileNetV1 estándar, este modelo es dos órdenes de magnitud más pequeño y está especializado en una única tarea binaria. No se dispone de datos de benchmarks para comparar precisión entre alternativas.

## Limitaciones y advertencias

- Tarea extremadamente restringida: solo distingue persona / no persona; no identifica individuos, no detecta otras clases y no proporciona bounding boxes.
- Resolución de entrada fija de 96x96: objetos pequeños o escenas complejas degradan la detección; no es adecuado para análisis detallado de imágenes.
- Riesgo de falsos positivos y negativos inherente a un clasificador binario de muy baja capacidad; la model card no publica métricas de precisión para acotar el error.
- Posibles sesgos del dataset COCO 2014 subyacente (composición demográfica, iluminación, encuadres) que se trasladan al modelo sin que NXP documente análisis de sesgo.
- Artefactos atados a versiones concretas de BSP y SDK (lf-6.18.20_2.0.0, lf-6.18.37_2.1.0; Vela y eIQ Neutron 3.1.3/3.2.1/3.2.3): una actualización del BSP puede invalidar la compilación y exigir regenerar el artefacto.
- La variante para i.MX 8M Plus no incluye compilación específica de NPU en este repositorio; se ejecuta mediante el runtime LiteRT sobre el asset cuantizado de referencia.
- Licencia Apache 2.0 permite uso comercial, pero conviene conservar avisos de copyright y atribución a MLCommons y NXP; el modelo original se rige por la licencia del repositorio mlcommons/tiny.
- No apto para decisiones de vigilancia o identificación sin supervisión humana ni para contextos donde un falso negativo tenga consecuencias críticas de seguridad.
- Sin soporte de texto, audio ni interacción conversacional: no debe evaluarse como modelo de lenguaje.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nxp/visual-wake-word-imx
- Modelo original MLPerf Tiny Visual Wake Words: https://github.com/mlcommons/tiny/tree/master/benchmark/training/visual_wake_words
- Licencia MLPerf Tiny: https://github.com/mlcommons/tiny/blob/master/LICENSE.md
- MLPerf Tiny (MLCommons): https://mlcommons.org/en/
- Referencia MobileNetV1 usada como base: https://github.com/SiliconLabs/platform_ml_models/blob/master/eembc/Person_detection/mobilenet_v1_eembc.py
- Manifiesto de artefactos: https://huggingface.co/nxp/visual-wake-word-imx/blob/main/release_manifest.json
- Paper MobileNetV1 (arXiv:1704.04861, referenciado por la arquitectura base): https://arxiv.org/abs/1704.04861
- Paper MLPerf Tiny (arXiv:2106.07597, citado en los tags): https://arxiv.org/abs/2106.07597
- Paper Visual Wake Words (arXiv:1906.05721, citado en los tags): https://arxiv.org/abs/1906.05721
