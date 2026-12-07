# ryangdev/kenbunshoku-onepiece

## Resumen

Kenbunshoku One Piece (release B2.5) es un par de modelos ONNX de visión por computador desarrollados por ryangdev para el reconocimiento de cartas del juego de cartas coleccionables One Piece. No se trata de un modelo de lenguaje: es un sistema de detección de objetos y recuperación de imágenes compuesto por un detector YOLOX-Nano que localiza las cartas en un fotograma de vídeo de partida y un reconocedor basado en MobileNetV3-Small que convierte cada recorte en un vector de 128 dimensiones para identificarlo contra un banco de 5.769 embeddings.

El proyecto nace como motor de la extensión de Chrome Kenbunshoku, una herramienta gratuita bajo Apache-2.0 que muestra el arte oficial de una carta al pasar el puntero sobre ella en vídeos de YouTube o Twitch. Los modelos se entrenaron con el toolkit open source cardvision (repositorio riftsight-vision) y se distribuyen junto con un catálogo de 5.782 cartas, un banco de vectores y reglas de aceptación calibradas.

La relevancia de esta ficha es doble: por un lado, documenta un caso práctico de pipeline de visión en producción con modelos extremadamente ligeros (3,7 MB y 4,0 MB en fp32); por otro, sirve de ejemplo de versionado riguroso de artefactos de inferencia, con fijado por sha256 de cada fichero y comprobaciones de regresión entre releases.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Detector YOLOX-Nano (detección de objetos) + reconocedor MobileNetV3-Small con proyección a 128 dimensiones (recuperación de imágenes) |
| Parámetros totales | no disponible (pesos de 3,7 MB y 4,0 MB en fp32) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | fp32 (única precisión publicada) |
| Idiomas soportados | no disponible (etiquetas de carta en inglés y algunas impresiones solo en japonés en el catálogo) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (detector.onnx, recognizer.onnx); banco y catálogo en JSON |

## Arquitectura y entrenamiento

El sistema se compone de dos etapas. La primera es un detector YOLOX-Nano con dos clases (cara de carta y dorso de carta) que devuelve caja, puntuación y clase; se ejecuta en fp32 con un peso de 3,7 MB. La segunda es un reconocedor que toma el recorte de la cara de la carta y produce un embedding de 128 valores mediante características de MobileNetV3-Small más una proyección, con un peso de 4,0 MB en fp32. La identificación final se resuelve por comparación vectorial contra un banco de 5.769 vectores (uno por carta) y una regla de aceptación con umbral tau de 0,62, delta de 0,05 y reintento por rotación activado.

El entrenamiento se realizó con el toolkit cardvision (paquete Python en PyPI y runtime TypeScript cardvision-browser) sobre 23 fotogramas etiquetados y 400 escenas generadas. Las etiquetas están en el dataset companion kenbunshoku-onepiece-labels. No se documenta el número de tokens ni una fase de RLHF o DPO, al no ser un modelo generativo. Destaca la innovación de un índice geométrico de keypoints (etapa geométrica) que mejora la precisión de reconocimiento y que se reconstruye con cada actualización del banco.

## Capacidades

- Detección de cartas en fotogramas de vídeo de partidas, con caja delimitadora, puntuación de confianza y clasificación cara/dorso.
- Reconocimiento de identidad de carta a partir de un recorte, devolviendo un embedding de 128 dimensiones comparable contra un banco de 5.769 cartas.
- Agrupación por identidad: 2.998 identidades que unifican una carta con sus reimpresiones; las variantes DON!! se consideran una sola identidad.
- Reintento por rotación para cartas inclinadas o giradas en el fotograma.
- Etapa geométrica opcional de keypoints que mejora la tasa de acierto (71,0% frente a 54,1% sin ella en las comprobaciones de B2.5).
- No soporta tool calling, agentes, razonamiento multi-paso ni generación de texto o imagen.
- Capacidad multilingüe limitada al etiquetado del catálogo; el autor advierte que la presencia de impresiones solo en japonés no implica soporte de cartas japonesas.

## Casos de uso

- Extensión de navegador para vídeos de partidas: el par de modelos se integra en Kenbunshoku para mostrar el arte oficial de una carta al pasar el puntero sobre ella en YouTube o Twitch, aprovechando la detección en tiempo real y el embedding de 128 dimensiones.
- Herramientas de análisis de partidas grabadas: procesar fotogramas de un vídeo y generar un registro de las cartas que aparecen, útil para estadísticas de mazo o análisis de metajuego.
- Asistentes de coleccionismo: identificar cartas a partir de fotos o capturas para catalogar una colección, usando el banco de 5.769 vectores y la agrupación por identidad de 2.998 cartas.
- Verificación de mazos en torneos: comprobar que las cartas mostradas en una retransmisión corresponden a las declaradas, con la regla de aceptación (tau 0,62, delta 0,05) como criterio de confianza.
- Aplicaciones móviles o web de consulta: dado el tamaño reducido (3,7 MB + 4,0 MB), el pipeline cabe en dispositivos con recursos limitados y puede ejecutarse en el navegador mediante el runtime TypeScript.
- Investigación en recuperación de imágenes: servir de base reproducible para experimentar con embeddings de 128 dimensiones y reglas de aceptación en dominios de catálogo cerrado.
- Generación de datos etiquetados: usar el detector para preetiquetar fotogramas y acelerar la anotación de nuevos conjuntos de datos de cartas.

## Benchmarks y rendimiento

Los datos disponibles corresponden a la release B2 (evaluada) y a comprobaciones de desarrollo de B2.5 sobre 200 escenas generadas (1.875 caras legibles), no a un conjunto de test reservado.

| Métrica | B2.5 sin etapa geométrica | B2.5 con etapa geométrica | Referencia (200 cartas no vistas en entrenamiento) |
|---|---|---|---|
| Nombrada correctamente | 54,1% | 71,0% | 58,8% / 73,0% |
| Nombrada incorrectamente sobre mostradas | 4,9% | 2,8% | 5,2% / 5,0% |
| Caras con nombre erróneo | 55 | 34 | no disponible |

En B2.5, el banco previo ya nombraba correctamente la carta en el 53,3% y 57,8% de estas caras (siempre con la imagen japonesa); B2.5 muestra la imagen inglesa en el 76% de las caras nombradas sin etapa geométrica y en el 98% con ella. El autor advierte que los resultados de B2.5 no se remidieron en el conjunto reservado y que los pesos y vectores sin cambios no garantizan salidas idénticas tras añadir cartas o corregir grupos de identidad.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para ambos modelos (3,7 MB + 4,0 MB de pesos); el coste dominante es el banco de 5.769 vectores de 128 dimensiones y el índice geométrico.
- GPU recomendadas: cualquier GPU moderna sirve; el pipeline es viable en CPU para uso interactivo, y en GPU (RTX 3060, RTX 4090, A100, H100) el cuello de botella será el vídeo, no los modelos.
- Cabe en cualquier GPU de consumo e incluso en dispositivos integrados; el runtime TypeScript permite ejecución en el navegador.
- Opciones de despliegue: ONNX Runtime (Python o JavaScript), cardvision-browser para web, y el paquete cardvision de PyPI para pipelines en Python. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. Como referencia estructural, el sistema es análogo a pipelines de detección + recuperación (por ejemplo, YOLO + embeddings de imagen) empleados en reconocimiento de productos o de cartas coleccionables, pero no se han encontrado datos de benchmarks que permitan una comparación numérica con alternativas concretas.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kenbunshoku One Piece B2.5 | no disponible (3,7 MB + 4,0 MB fp32) | no aplica | 71,0% acierto con etapa geométrica (desarrollo) | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Proyecto no oficial: no está afiliado ni respaldado por Bandai ni por ningún editor; los nombres y artes de las cartas pertenecen a sus propietarios.
- El modelo lee cartas, no genera imágenes, y no incluye arte de cartas en el repositorio.
- Los resultados de B2.5 no se remidieron en el conjunto reservado; las cifras citadas son de B2 y de comprobaciones de desarrollo sobre escenas generadas.
- Añadir cartas o corregir grupos de identidad puede alterar las salidas aunque los pesos y vectores no cambien, ya que una carta nueva puede convertirse en candidata o finalista de otra.
- La presencia de impresiones solo en japonés en el catálogo no implica soporte real de cartas japonesas.
- Riesgo de confusión entre impresiones de una misma identidad: la coincidencia nombra la identidad, pero la imagen mostrada puede corresponder a otra impresión.
- No hay información sobre sesgos, alucinación (no aplica en sentido generativo) ni latencia; la licencia Apache-2.0 permite uso comercial de los pesos, pero el uso de nombres y artes de cartas puede estar sujeto a derechos de terceros.
- El repo figura con 0 descargas y 0 likes, y tamaño de 0,0 GB, lo que sugiere que los artefactos podrían no estar materializados en el momento de la consulta.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ryangdev/kenbunshoku-onepiece
- Dataset de etiquetas: https://huggingface.co/datasets/ryangdev/kenbunshoku-onepiece-labels
- Extensión Kenbunshoku: https://github.com/ryangswe/kenbunshoku
- Toolkit cardvision: https://github.com/ryangswe/riftsight-vision
