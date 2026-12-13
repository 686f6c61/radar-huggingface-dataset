# spotnack/triposg-sm8750-qnn

## Resumen

SpotnackGen es la adaptación del modelo de generación de mallas 3D TripoSG (desarrollado por VAST-AI-Research) para ejecutarse íntegramente en el NPU Hexagon de los teléfonos con Snapdragon 8 Elite (SM8750). El autor, spotnack, ha convertido los pesos originales de TripoSG a ONNX y los ha compilado con Qualcomm AI Hub para producir binarios de contexto QNN que corren en el dispositivo sin conexión a un servidor. El objetivo es claro: convertir una fotografía en una malla 3D en unos 3 minutos, de forma totalmente offline, en un móvil.

El modelo base, TripoSG, es un generador image-to-3D basado en un transformer de difusión (DiT) de 1.440 millones de parámetros que opera sobre representaciones latentes de superficies (SDF) y produce mallas de alta fidelidad. Esta versión on-device mantiene el transformer, el decodificador VAE y el codificador de imagen DINOv2 ViT-Large, y añade un eliminador de fondo BiRefNet para preprocesar la imagen de entrada. La innovación principal no está en la arquitectura, sino en la ingeniería de despliegue: cuantización FP16 en NPU, padding de tokens a múltiplos de 32 y fusión de 23 partes del transformer en una única sesión QNN.

Es relevante porque demuestra que la generación 3D de calidad investigación puede ejecutarse en hardware móvil de consumo con requisitos estrictos (16 GB de RAM, 5,2 GB de almacenamiento) y con una fidelidad geométrica que, según el autor, iguala al pipeline FP32 en GPU en 5 imágenes de prueba.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión (DiT) sobre latentes SDF, con VAE decoder, codificador DINOv2 ViT-Large y eliminador de fondo BiRefNet |
| Parametros totales | 1.440 millones (transformer); el conjunto incluye además VAE, DINOv2 y BiRefNet |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de imagen a 3D, no de texto); tokens del transformer 2049-2080 tras padding, DINOv2 257-288 |
| Tipos de cuantizacion | FP16 en NPU (compilado desde ONNX FP32); DINOv2 y BiRefNet en FP32 sobre CPU |
| Idiomas soportados | No disponible (no es un modelo de lenguaje) |
| Licencia | MIT |
| Formato de pesos | ONNX y binarios de contexto QNN (`.onnx`, `dit_chain.onnx`, `head/`, `blk00/`…`blk20/`, `tail/`) |

## Arquitectura y entrenamiento

El modelo base TripoSG emplea un transformer de difusión que genera representaciones latentes de superficies (SDF) a partir de una imagen codificada por DINOv2 ViT-Large; un decodificador VAE convierte esos latentes en una malla 3D mediante consulta de puntos. Esta versión on-device conserva esa arquitectura pero redistribuye la carga: el transformer (23 partes fusionadas en una sola sesión) y el decodificador VAE corren en el NPU Hexagon V79 en FP16, mientras que DINOv2 y BiRefNet se ejecutan en CPU con ONNX FP32.

La conversión aplica dos optimizaciones clave: el padding de tokens a múltiplos de 32 (de 2049 a 2080 en el transformer y de 257 a 288 en DINOv2) para evitar que el compilador duplique pesos, y la compilación desde ONNX FP32 a binarios QNN que el compilador traduce a FP16. El conjunto v3 ocupa 5,2 GB y requiere 5,3 GB de RAM bloqueada para el NPU. No se dispone de información sobre el dataset de entrenamiento original, el número de tokens ni si hubo RLHF o ajuste por preferencias, ya que la model card no lo detalla.

## Capacidades

- Generación de mallas 3D a partir de una imagen (image-to-3D) con calidad geométrica alta.
- Eliminación automática de fondo de la imagen de entrada mediante BiRefNet (o u2net en la versión v2).
- Ejecución totalmente offline en el dispositivo, sin servidor ni conexión de red.
- Control del número de pasos de muestreo (50 por defecto, 25 para mayor velocidad).
- Control de guidance (7.0 en las pruebas reportadas).
- Opción de textura desactivada en las mediciones de referencia.
- No soporta tool calling, agentes ni generación de texto; es un modelo puramente visual-3D.

## Casos de uso

- Escaneo 3D desde el móvil: un usuario fotografía un objeto con fondo liso y obtiene una malla 3D en unos 3 minutos sin conexión, útil en entornos sin red o con requisitos de privacidad.
- Prototipado rápido de assets 3D: diseñadores que necesitan una malla base a partir de una foto de referencia para retocar después en Blender o Maya.
- Comercio electrónico: generación de modelos 3D de productos a partir de fotografías de catálogo para visualización en tiendas online.
- Educación y museística: digitalización de piezas u objetos físicos en aulas o museos sin infraestructura de servidores.
- Aplicaciones de realidad aumentada: creación de mallas para superponer en AR a partir de una sola foto, con procesamiento local que evita latencia de red.
- Investigación en despliegue de modelos generativos 3D: banco de pruebas para estudiar cuantización FP16 en NPU y fidelidad geométrica frente a pipelines FP32 en GPU.

## Benchmarks y rendimiento

| Metrica | Resultado (Xiaomi 15 Ultra, 5 imagenes) |
|---|---|
| Chamfer / diagonal | 4,0–5,5e-3 (umbral ≤ 1e-2) |
| F-score | 0,917–0,987 (umbral ≥ 0,90) |
| IoU | 0,958–0,974 (umbral ≥ 0,95) |
| Tiempo con 50 pasos | 170 s |
| Tiempo con 25 pasos | 98 s |
| Imagenes que pasan umbral con 25 pasos | 2 de 5 |
| Imagenes que pasan umbral con 50 pasos | 5 de 5 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, al no tratarse de un modelo de lenguaje. Los datos anteriores son métricas geométricas de fidelidad frente al pipeline oficial FP32 en GPU en la nube.

## Requisitos de hardware

- Chip: Snapdragon 8 Elite (SM8750, Hexagon V79) exclusivamente; los binarios NPU no cargan en otros chips.
- RAM: 16 GB; la conversión v3 bloquea unos 5,3 GB para el NPU (6,8 GB con v2). Los móviles de 12 GB no están probados.
- Almacenamiento: 5,2 GB libres para los archivos del modelo (v3).
- GPU dedicada: no aplica; el modelo está pensado para NPU móvil, no para GPU de escritorio.
- Despliegue: binarios QNN de Qualcomm AI Hub más ONNX Runtime para las partes de CPU (DINOv2 y BiRefNet). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este modelo.
- Latencia: 170 s con 50 pasos y 98 s con 25 pasos en un Xiaomi 15 Ultra, totalmente offline.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Despliegue | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpotnackGen (este) | 1,44 B (transformer) | Imagen única; tokens 2049-2080 | NPU Snapdragon 8 Elite, offline | MIT | Hugging Face (11,3 GB repo) |
| TripoSG (base) | 1,44 B (transformer) | Imagen única | GPU en nube (FP32) | MIT | Hugging Face / GitHub |
| Otros image-to-3D | No disponible | No disponible | No disponible | No disponible | No disponible |

La comparativa directa con alternativas de la misma categoría (por ejemplo, otros modelos image-to-3D de código abierto) no está disponible en la información proporcionada. La diferencia principal frente a TripoSG es el despliegue: mismo transformer, pero compilado para NPU móvil y con pérdida de fidelidad controlada (pasa umbrales en 5 de 5 imágenes con 50 pasos).

## Limitaciones y advertencias

- Funciona mejor con un solo objeto, completamente en el encuadre y sobre fondo liso.
- Exclusivo para Snapdragon 8 Elite (SM8750); no carga en otros chips.
- Requiere 16 GB de RAM; los dispositivos de 12 GB no están probados.
- Con 25 pasos la fidelidad cae: solo 2 de 5 imágenes pasan los umbrales de coincidencia.
- El modelo se distribuye como conjunto de archivos ONNX/QNN, no como pesos safetensors estándar; requiere el manifiesto `models_manifest.json` y el flujo de descarga de la app Spotnack.
- No es un modelo de lenguaje: no genera texto, no soporta tool calling ni agentes.
- Riesgo de alucinación geométrica: la forma generada puede desviarse de la referencia con pocos pasos de muestreo.
- La licencia MIT cubre los pesos de TripoSG, BiRefNet (MIT) y u2net (Apache-2.0); los binarios QNN fueron compilados por Qualcomm AI Hub a partir del modelo MIT, pero conviene verificar los términos de uso de Qualcomm AI Hub para despliegues comerciales.

## Enlaces

- Hugging Face: https://huggingface.co/spotnack/triposg-sm8750-qnn
- Modelo base TripoSG: https://huggingface.co/VAST-AI/TripoSG
- Repositorio TripoSG: https://github.com/VAST-AI-Research/TripoSG
- Proyecto Spotnack: https://github.com/spotnack
- BiRefNet (release v1): https://github.com/ZhengPeng7/BiRefNet/releases/tag/v1
- rembg (u2net): https://github.com/danielgatis/rembg
- Qualcomm AI Hub: no disponible en la información proporcionada.
