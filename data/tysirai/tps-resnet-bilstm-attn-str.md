# tysirai/TPS-ResNet-BiLSTM-Attn-STR

## Resumen

TPS-ResNet-BiLSTM-Attn-STR es un modelo de reconocimiento de texto en escena (scene text recognition, STR) publicado en Hugging Face por el usuario tysirai. Se trata de un reconocedor óptico de caracteres especializado en leer palabras y cadenas de texto que aparecen en imágenes naturales: fotografías de calles, carteles, señales, productos o capturas de pantalla. El modelo transforma una imagen que contiene texto en la cadena de caracteres correspondiente, una tarea clásica de visión por computador con aplicación directa en digitalización documental, accesibilidad y análisis de imágenes.

La nomenclatura del modelo describe su arquitectura: un módulo de transformación de perspectiva TPS (Thin-Plate Spline) que rectifica la imagen de entrada, un extractor de características ResNet, un codificador de secuencia BiLSTM y un mecanismo de atención (Attn) para la decodificación. Es, por tanto, un modelo de tipo CRNN con corrección espacial y atención, no un transformer generativo. Cuenta con aproximadamente 49,66 millones de parámetros, un tamaño de repositorio de 0,2 GB y pesos en formato safetensors.

El modelo se entrenó sobre los datasets sintéticos MJSynth y SynthText, y se evalúa en un conjunto amplio de benchmarks estándar de STR (IIIT5K, SVT, IC03, IC13, IC15, SVTP, CUTE80, SVHN, COCO-Text-V2, TextZoom y los benchmarks de Union14M-L). Su relevancia radica en que ofrece un reconocedor ligero, con licencia Apache-2.0 y desplegable en hardware modesto, útil para pipelines de OCR donde un modelo basado en atención con rectificación TPS aporta robustez frente a texto curvado o inclinado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN con corrección TPS, backbone ResNet, codificador BiLSTM y decodificador con atención |
| Parametros totales | 49.655.999 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen a texto, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (entrenado sobre MJSynth y SynthText, de alfabeto latino) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo sigue el esquema clásico de reconocimiento de texto en escena con corrección espacial. La entrada pasa primero por un módulo de transformación de perspectiva basado en Thin-Plate Spline (TPS), que aprende a rectificar la región de texto para compensar deformaciones, curvaturas e inclinaciones. A continuación, un backbone convolucional ResNet extrae un mapa de características que se interpreta como una secuencia a lo largo del eje horizontal. Esa secuencia se procesa con una BiLSTM bidireccional que modela dependencias contextuales en ambos sentidos, y finalmente un decodificador con mecanismo de atención genera la cadena de caracteres paso a paso.

El entrenamiento se realizó sobre los datasets sintéticos MJSynth y SynthText, que son los corpus de preentrenamiento habituales en la literatura de STR y contienen millones de imágenes de texto renderizado sobre fondos naturales. La model card no detalla el número exacto de tokens ni de imágenes, la composición exacta del dataset, ni si hubo etapas de ajuste fino supervisado o refinamiento con RLHF/DPO (no aplicable en esta tarea). Tampoco se documentan innovaciones adicionales como decodificación especulativa o atención lineal; el interés técnico reside en la combinación TPS + ResNet + BiLSTM + atención, una receta consolidada y bien conocida en el reconocimiento de texto en escena.

## Capacidades

- Reconocimiento de texto en imágenes (image-to-text): convierte una imagen que contiene una palabra o línea de texto en la cadena de caracteres correspondiente.
- Manejo de texto deformado o curvado gracias al módulo de transformación de perspectiva TPS, que rectifica la región antes de la extracción de características.
- Modelado de contexto secuencial mediante BiLSTM, útil para desambiguar caracteres visualmente similares.
- Decodificación con atención, que permite alinear dinámicamente cada carácter generado con la región relevante de la imagen.
- Reconocimiento de texto en escenas naturales: carteles, señales, rótulos y texto sobre fondos complejos.
- Reconocimiento de texto en imágenes de documentos y capturas, dentro de los límites de su entrenamiento sintético.
- No dispone de tool calling, function calling, razonamiento multi-paso, modo thinking, visión general, audio ni capacidades de agente: es un modelo especializado exclusivamente en STR.

## Casos de uso

- Digitalización de rótulos y carteles en fotografías: el modelo lee el texto presente en imágenes de calle capturadas con cámara, aprovechando la rectificación TPS para compensar la perspectiva y la curvatura de las superficies.
- Lectura de señales y paneles en sistemas de asistencia a la conducción: integrado en un pipeline que recorta la región de la señal, el modelo transcribe el texto para tareas de inventario o alertas.
- Extracción de texto en aplicaciones de accesibilidad: a partir de una foto tomada por el usuario, el reconocedor devuelve la cadena de texto que después puede sintetizarse por voz.
- Procesamiento de tickets, etiquetas y productos: recortando la zona de texto, el modelo transcribe nombres de producto o precios en flujos de inventario y logística.
- Indexación de imágenes y archivos fotográficos: transcripción del texto visible para habilitar búsqueda por contenido textual sobre grandes colecciones de imágenes.
- Preprocesado en pipelines de OCR de dos etapas: un detector de texto localiza las regiones y este modelo las transcribe; su tamaño reducido (unos 50 millones de parámetros) permite ejecutarlo en CPU o GPU de gama baja dentro del pipeline.
- Análisis de texto en capturas de pantalla y documentos escaneados ligeros, siempre que el texto sea predominantemente horizontal y de alfabeto latino.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (no verificados de forma independiente). Métricas: word accuracy y 1 − NED (1 menos la distancia de edición normalizada).

| Dataset | Word accuracy (%) | 1 - NED (%) |
|---|---|---|
| IIIT5K | 87,63 | 96,10 |
| SVT | 86,55 | 95,37 |
| IC03 | 91,98 | 95,83 |
| IC13 | 88,68 | 94,56 |
| IC15 | 71,88 | 87,17 |
| SVTP | 79,07 | 91,11 |
| CUTE80 | 72,92 | 87,63 |
| SVHN | 61,20 | 63,90 |
| COCO-Text-V2 (valid) | 58,36 | 74,11 |
| TextZoom | 82,70 | 91,61 |
| Union14M-L curve | 10,96 | 42,12 |
| Union14M-L multi-oriented | 1,17 | 10,09 |
| Union14M-L artistic | 33,33 | no disponible en el extracto |

Los resultados son sólidos en los benchmarks clásicos horizontales (IC03, IC13, IIIT5K), pero caen de forma acusada en los benchmarks de Union14M-L, especialmente en texto multi-orientado (1,17 % de word accuracy) y curvo (10,96 %). Esto indica que, pese al módulo TPS, el modelo no generaliza bien a texto muy rotado o artístico.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un modelo de unos 49,66 millones de parámetros, los pesos en precisión completa ocupan aproximadamente 0,2 GB; la inferencia requiere muy poca memoria adicional para activaciones, por lo que cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM es suficiente; tarjetas como RTX 3060, RTX 4060, RTX 4090, A100 o H100 funcionan sin problema, aunque el modelo no aprovecha la capacidad de las GPU de gama alta.
- Cabe en GPU de consumo: sí, en cualquier GPU de consumo actual e incluso en iGPU o CPU para cargas moderadas.
- Opciones de despliegue: al no ser un modelo de la familia transformers estándar (library_name propio "tysirai"), el despliegue requiere el código del autor o una implementación compatible con el formato safetensors; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / tarea | Licencia | Disponibilidad |
|---|---|---|---|---|
| TPS-ResNet-BiLSTM-Attn-STR | 49,66 M | STR (imagen a texto) | Apache-2.0 | Hugging Face (tysirai) |
| CRNN clásico (Shi et al., 2015) | no disponible | STR (imagen a texto) | habitualmente permisiva | Implementaciones múltiples |
| ASTER (Shi et al., 2018) | no disponible | STR con rectificación TPS | no disponible | Repositorios académicos |
| TrOCR (Li et al., 2021) | ~334 M (base) | OCR de imagen a texto basado en transformer | MIT | Hugging Face (microsoft) |

No se dispone de datos de rendimiento comparables de los modelos alternativos en la información proporcionada, por lo que la comparación cuantitativa de precisión queda como no disponible. Frente a TrOCR, este modelo es sustancialmente más pequeño y ligero, lo que lo hace más adecuado para despliegues con recursos limitados, a costa de una menor generalidad.

## Limitaciones y advertencias

- Rendimiento muy bajo en texto multi-orientado (1,17 % de word accuracy en Union14M-L multi-oriented) y en texto curvo (10,96 %), pese al módulo TPS; no es adecuado para escenas con rotaciones fuertes.
- Caída notable en escenas naturales complejas: 71,88 % en IC15, 58,36 % en COCO-Text-V2 y 61,20 % en SVHN, frente a más del 85 % en benchmarks de texto horizontal limpio.
- Entrenado únicamente sobre datos sintéticos (MJSynth y SynthText); puede sufrir un dominio gap frente a fotografías reales con iluminación, desenfoque o ruido.
- Idiomas soportados no documentados; por el corpus de entrenamiento, cabe esperar alfabeto latino y no otros sistemas de escritura.
- Riesgo de alucinación de caracteres: como todo decodificador con atención, puede generar secuencias plausibles que no correspondan al contenido real de la imagen.
- Sesgos conocidos: no documentados en la model card.
- Licencia Apache-2.0 para código y pesos, pero la licencia de los datos de entrenamiento figura como desconocida ("training_data: unknown"), lo que conviene revisar antes de un uso comercial a gran escala.
- Resultados de benchmarks declarados por el autor y no verificados de forma independiente; tratar con cautela.
- Repositorio con muy poca tracción (75 descargas, 0 likes) y librería propia no estándar, lo que puede complicar el soporte y la integración.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tysirai/TPS-ResNet-BiLSTM-Attn-STR
- Resultados del leaderboard STR (TysirAI str board 2026.3): https://huggingface.co/datasets/tysirai/STR-Leaderboard-results/tree/2026.3
- Paper de referencia citado en los tags (arxiv:1904.01906): https://arxiv.org/abs/1904.01906
- Dataset MJSynth: no disponible enlace directo en la información proporcionada
- Dataset SynthText: no disponible enlace directo en la información proporcionada
