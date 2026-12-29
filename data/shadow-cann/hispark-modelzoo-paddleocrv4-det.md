# shadow-cann/hispark-modelzoo-paddleocrv4-det

## Resumen

PaddleOCRv4-det es el modelo de detección de texto de la familia PP-OCRv4 de PaddlePaddle, empaquetado y compilado por HiSilicon (HiSpark model zoo) para su ejecución sobre aceleradores NPU de esa marca. No es un modelo generativo: es un detector de regiones de texto pensado para alimentar una etapa de reconocimiento OCR posterior, con una entrada fija de 960x960 píxeles y solo 3,476 millones de parámetros.

La versión publicada en este repositorio se distribuye como artefactos compilados en formato `.om` (omni model de HiSilicon) para tres dianas de hardware concretas: Hi3403V100 con pipeline SVP_NNN, Hi3403V100 NNN y Hi3516CV610. Los binarios están cuantizados en A8W8 o FP16, lo que los orienta a dispositivos de borde (edge) con presupuesto de cómputo reducido, no a servidores GPU.

Su relevancia es acotada: es un espejo de la tarjeta del portal de desarrolladores de HiSilicon creado en 2026 y pensado para evaluar detección OCR en SoCs HiSilicon dentro de OpenHarmony y Linux. Solo soporta chino (`zh`), la licencia no está declarada en la ficha y el propio autor indica que el modelo es únicamente para estudio y evaluación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red convolucional de detección de texto (PP-OCRv4-det: backbone PP-LCNetV3 + cabeza PFhead con fusión de ramas paralelas) |
| Parametros totales | 3,476 M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión; entrada de imagen fija de 960x960) |
| Tipos de cuantizacion | A8W8 (int8) y FP16 |
| Idiomas soportados | Chino (zh) |
| Licencia | No disponible en la ficha del repo; la referencia enlazada es la licencia de PaddleOCR 2.10 en GitHub |
| Formato de pesos | `.om` (modelo compilado para NPU HiSilicon); el repo también se etiqueta como PyTorch y ONNX |
| Cómputo por inferencia | 24,83 GFLOPs |
| Resolución de entrada | 960x960 |
| Sistemas operativos soportados | OpenHarmony, Linux |
| Hardware objetivo | Hi3403V100 SVP_NNN, Hi3403V100 NNN, Hi3516CV610 |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

PP-OCRv4-det evoluciona el detector de PP-OCRv3 en tres frentes según la model card original: sustituye el backbone MobileNetV3 por PP-LCNetV3 e introduce PFhead, una cabeza de detección con fusión de ramas paralelas; ajusta dinámicamente la proporción de *shrink ratio* durante el entrenamiento; y optimiza la pérdida de destilación CML (Collaborative Mutual Learning) para mejorar la detección de texto. El resultado es un detector denso de regiones de texto sobre imagen completa, con 3,476 M de parámetros y 24,83 GFLOPs a 960x960.

No se proporciona información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de tokens ni sobre etapas de alineación tipo RLHF o DPO (no aplicables a este tipo de modelo). Tampoco se detallan innovaciones de inferencia como decodificación especulativa, ni datos sobre el proceso de compilación y calibración empleado para generar los binarios A8W8 y FP16.

## Capacidades

- Detección de regiones de texto en imágenes, como etapa previa al reconocimiento OCR.
- Entrada de imagen de tamaño fijo 960x960 píxeles.
- Ejecución sobre NPU HiSilicon mediante modelos compilados `.om` para Hi3403V100 (con y sin pipeline SVP_NNN) y Hi3516CV610 (SVP_NNN).
- Soporte de cuantización A8W8 para las variantes SVP_NNN y FP16 para la variante NNN de Hi3403V100.
- Sin soporte de tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo de lenguaje.
- Sin capacidades generativas, multimodales de texto o de audio.
- Cobertura lingüística limitada al chino según el campo `language` de la ficha.

## Casos de uso

- Digitalización de documentos en chino en dispositivos de borde: el detector localiza bloques de texto en capturas o escaneos a 960x960 y entrega las cajas delimitadoras a un reconocedor OCR posterior, todo ejecutado en la NPU local sin salida a la nube.
- Lectura de cartelería y señalética en kioscos o paneles con SoC Hi3561CV610: el modelo A8W8 SVP_NNN ofrece un coste de cómputo bajo (24,83 GFLOPs) adecuado a dispositivos con recursos restringidos.
- Preprocesado OCR en terminales industriales con Hi3403V100: la variante FP16 (NNN) permite mayor fidelidad de detección cuando el presupuesto de memoria lo permite, y la A8W8 reduce el consumo energético.
- Análisis de formularios y tickets en aplicaciones OpenHarmony: sirve como primer eslabón del pipeline OCR embarcado antes de la extracción de campos.
- Investigación y evaluación de pipelines OCR sobre NPU HiSilicon: el repositorio incluye binarios de referencia para comparar precisión y latencia entre configuraciones A8W8 y FP16.
- Prototipado de flujos de reconocimiento de texto para dispositivos Linux embebidos: se integra en demos del model zoo de HiSpark para validar el diseño de la cadena de OCR antes de portar a producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/NPU: el modelo está compilado específicamente para NPU HiSilicon; los requisitos concretos de memoria por variante no están publicados en la información disponible.
- GPU recomendadas: no aplicable; no es una build orientada a GPU. El repo incluye artefactos `.om` para Hi3403V100 SVP_NNN, Hi3403V100 NNN y Hi3516CV610.
- Dispositivos compatibles: SoCs Hi3403V100 y Hi3516CV610 con los pipelines indicados.
- Sistemas operativos: OpenHarmony y Linux.
- Opciones de despliegue: tiempo de ejecución de HiSilicon para modelos `.om`; no se documentan despliegues por vLLM, llama.cpp, Ollama ni TGI (no procede para un modelo de visión compilado).
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto/Entrada | Licencia | Disponibilidad |
|---|---|---|---|---|
| PaddleOCRv4-det (este repo) | 3,476 M | Imagen 960x960 | No disponible en la ficha (referencia: PaddleOCR 2.10) | Repositorio espejo en HF, 0 descargas |
| PP-OCRv3-det (upstream PaddleOCR) | No disponible | No disponible | Apache-2.0 según PaddleOCR 2.10 | PaddleOCR upstream en GitHub |
| Otros detectores OCR de la misma familia | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El propio autor indica que el modelo es "solo para aprendizaje/evaluación", lo que condiciona su uso en producción.
- La licencia no está declarada en la ficha del repositorio; debe verificarse la licencia de PaddleOCR 2.10 en el enlace de referencia antes de cualquier uso comercial.
- El modelo solo detecta regiones de texto; no reconoce caracteres por sí mismo, por lo que requiere un modelo de reconocimiento emparejado.
- El campo de idiomas declara únicamente `zh`; no hay evidencia de soporte para otros alfabetos o idiomas.
- La entrada está fijada a 960x960; textos muy pequeños o escenas de alta densidad pueden requerir preprocesado adicional.
- Los binarios están compilados para NPU HiSilicon concretas (Hi3403V100, Hi3516CV610), por lo que no son portables a GPU o CPU sin recompilación.
- No hay benchmarks publicados que permitan estimar precisión (H-means, detección) en comparación con alternativas; no se recomienda su adopción en producción sin evaluación propia.
- Randtombre de fallos por alucinación: no aplica a un detector, pero sí existe riesgo de detecciones erróneas (falsos positivos y negativos) propia de cualquier detector CNN.
- Riesgo de sesgo: el modelo ha sido entrenado para texto chino; su comportamiento con textos latinos, cifras o idiomas mixtos no está documentado.

## Enlaces

- Hugging Face: https://huggingface.co/shadow-cann/hispark-modelzoo-paddleocrv4-det
- Tarjeta del portal HiSilicon: https://gitbubble.github.io/hisilicon-developer-portal-mirror/model-detail.html?id=lojh9ff8v000
- Repositorio upstream (HiSpark model zoo): https://gitcode.com/HiSpark/modelzoo/tree/master/samples/built-in/ocr/PaddleOCRv4-det
- Licencia de referencia (PaddleOCR 2.10): https://github.com/PaddlePaddle/PaddleOCR/blob/release/2.10/LICENSE
