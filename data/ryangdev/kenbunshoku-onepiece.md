# ryangdev/kenbunshoku-onepiece

## Resumen

Kenbunshoku One Piece (release B2.7) es un sistema de visión por computador en dos etapas, publicado por el usuario ryangdev bajo licencia Apache-2.0, que localiza y reconoce cartas del juego de cartas coleccionables One Piece Card Game en fotogramas de vídeo de partidas. Consta de un detector YOLOX-Nano (dos clases: cara y dorso de carta) y un reconocedor basado en características MobileNetV3-Small con proyección, que transforma cada recorte en un vector de 128 valores que se compara contra un banco de 5.874 vectores correspondientes a 3.057 identidades de carta.

El modelo se distribuye en formato ONNX (fp32), con un peso de 3,7 MB para el detector y 4,0 MB para el reconocedor, y con reglas de aceptación explícitas (umbral tau de 0,62, delta de 0,05 y reintento con rotación) documentadas en `release.json` y `accept.json`. Es relevante porque combina detección y recuperación por embeddings en un paquete muy ligero, ejecutable en navegador, sin necesidad de un VLM grande ni de generación de texto: la tarea es puramente de reconocimiento cerrado contra un catálogo de 5.887 cartas descrito en `catalog.json`.

Se trata de un proyecto de fans no oficial, no afiliado a Bandai, que alimenta la extensión de Chrome Kenbunshoku para mostrar el arte oficial de una carta al pasar el puntero sobre ella en vídeos de YouTube o Twitch. La release B2.7 añade 93 impresiones nuevas (ST-37, ST-38 y las primeras cartas de EB-06) respecto a B2, sin cambios en los pesos de los modelos ni en la regla de aceptación.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Pipeline de dos etapas: detector YOLOX-Nano + reconocedor MobileNetV3-Small con proyección a 128 dimensiones y búsqueda por similitud en banco de embeddings |
| Parametros totales | no disponible (pesos: detector 3,7 MB, reconocedor 4,0 MB en fp32) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, sin ventana de texto) |
| Tipos de cuantizacion | fp32 (los pesos distribuidos están en fp32; no se documentan otras precisiones) |
| Idiomas soportados | no disponible (reconocimiento de cartas por imagen, no de texto) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`detector.onnx`, `recognizer.onnx`) |

## Arquitectura y entrenamiento

El sistema es un pipeline de detección y recuperación. La primera etapa, `detector.onnx`, es un YOLOX-Nano con dos clases (cara de carta y dorso) que devuelve cajas, puntuaciones y clase. La segunda etapa, `recognizer.onnx`, toma el recorte de la cara y produce un vector de 128 valores mediante características de MobileNetV3-Small seguidas de una proyección. Ese vector se compara contra `bank.json`, que contiene un embedding por carta para 5.874 cartas (de las 5.887 del catálogo, 13 carecen de arte y no están en el banco). La decisión final aplica la regla de aceptación: tau 0,62, delta 0,05 y reintento con rotación activado. `bank.identity-groups.json` agrupa impresiones equivalentes en 3.057 identidades, y `catalog.json` aporta identificadores, nombres, tipos y facetas de las cartas.

Los datos de entrenamiento documentados incluyen 23 fotogramas etiquetados y 400 escenas generadas. Las comprobaciones de cada añadido desde B2 se hicieron únicamente sobre datos de desarrollo, bajo una regla congelada con hash sha256 el 2026-10-16, con adendas aprobadas el 2026-11-09 y el 2026-12-09 que no cambiaron umbrales, conjuntos de datos ni semillas. Cada paso compara las impresiones nuevas frente a una referencia de 200 impresiones no vistas por el reconocedor, dibujadas en escenas generadas similares. El autor advierte explícitamente de que son comprobaciones de desarrollo y no una prueba en conjunto reservado. No se documenta RLHF, DPO ni datos de texto.

## Capacidades

- Detección de cartas de One Piece Card Game en fotogramas de vídeo: cajas delimitadoras, puntuación de confianza y clasificación entre cara y dorso.
- Reconocimiento cerrado de carta: asignación de una identidad del catálogo (3.057 identidades) a partir del recorte de la cara.
- Recuperación por embeddings: distancias vectoriales frente a un banco de 5.874 vectores de carta.
- Manejo de rotación: reintento con rotación configurable en la regla de aceptación.
- Gestión de impresiones: un mismo nombre con varias impresiones se agrupa por identidad, de modo que la aplicación puede mostrar un arte distinto al de la impresión detectada.
- Ejecución en navegador: los ONNX de 3,7 MB y 4,0 MB están pensados para el runtime web `cardvision-browser`.
- Soporte de catálogo multi-conjunto: incluye los conjuntos publicados hasta ST-37, ST-38 y las primeras 24 cartas de EB-06.
- Sin generación de imágenes, sin generación de texto, sin tool calling, sin razonamiento multi-paso y sin soporte multimodal más allá de la imagen de entrada.

## Casos de uso

- Extensiones de navegador para vídeo: la extensión Kenbunshoku usa el detector y el reconocedor para mostrar el arte oficial de una carta cuando el usuario pasa el puntero sobre ella en vídeos de YouTube o Twitch. Es el caso de uso principal y está soportado por el tamaño reducido de los ONNX.
- Herramientas de coaching y análisis de partidas: procesar grabaciones para identificar las cartas jugadas y generar estadísticas de lista de mazos a partir de las identidades detectadas en el banco.
- Indexación de vídeos bajo demanda: un pipeline que muestrea fotogramas y etiqueta cada aparición de carta con su identidad para búsqueda posterior por carta o por carta concreta dentro de archivos largos.
- Herramientas de coleccionismo y verificación de inventario: capturar fotos de una colección física y comprobar identidad y disponibilidad de impresión contra el catálogo de 5.887 entradas.
- Detección de impresiones paralelas: el banco distingue impresiones, de modo que se pueden marcar variantes paralelas de una carta y agruparlas por identidad para inventarios o listas.
- Monitorización de lanzamientos de sets: el pipeline de chequeo del autor valida cada release nueva (B2.2 a B2.7 añadieron 385 impresiones) frente a una referencia de 200 impresiones no vistas, algo replicable por terceros con los mismos scripts.
- Preprocesado para búsqueda de imágenes de cartas: la salida de 128 valores por recorte sirve como índice compacto para buscar caras similares en bases de imágenes de partidas.

## Benchmarks y rendimiento

Las cifras publicadas corresponden a la release B2 (26a98a0f49a74545), no a B2.7, y el autor advierte de que B2.7 no se volvió a medir en el conjunto reservado.

| Prueba | Sin etapa geométrica | Con etapa geométrica | Referencia |
|---|---|---|---|
| Reconocimiento de las 93 impresiones nuevas de B2.7 (200 escenas generadas, 1.865 caras legibles) | 57,9% de aciertos | 73,5% de aciertos | 58,8% sin etapa / 73,0% con etapa |
| Error de identidad sobre la mostrada en B2.7 (200 escenas generadas) | 6,1 (unidades no especificadas) | no disponible | no disponible |
| Regresión en fotogramas etiquetados (408 eventos de hover), B2.7 frente a B2.6 | 0 empeorados | 0 empeorados | no disponible |
| Regresión en escenas generadas (4.064 eventos), B2.7 frente a B2.6 | 0 empeorados | 0 empeorados | no disponible |

No se han publicado resultados de benchmarks de propósito general (MMLU, HumanEval, GSM8K, COCO mAP, etc.) en la información disponible; el modelo es un detector de dominio cerrado.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos son 3,7 MB (detector) y 4,0 MB (reconocedor) en fp32; el banco de 5.874 vectores de 128 valores ocupa aproximadamente 3 MB en fp32. El conjunto cabe holgadamente en memoria por debajo de 1 GB en cualquier GPU.
- GPU recomendadas: no se especifica ninguna. Dado el tamaño, cualquier GPU NVIDIA consumer, o incluso ejecución en CPU, es suficiente.
- Cabe en consumer GPU: sí, en cualquier GPU de consumo actual y en la mayoría de portátiles, además de ejecución en CPU y en navegador mediante ONNX.
- Opciones de despliegue: ONNX Runtime (Python, C++, navegador), paquete Python `cardvision` de `ryangswe/riftsight-vision`, runtime TypeScript `cardvision-browser` para páginas web, y la extensión Chrome Kenbunshoku. No se menciona soporte de vLLM, llama.cpp u Ollama, que no aplican a un modelo ONNX de visión en dos etapas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se citan modelos comparables en la información proporcionada. Como referencia estructural del propio sistema: detector YOLOX-Nano (2 clases, 3,7 MB) frente a reconocedor MobileNetV3-Small con proyección (4,0 MB, vectores de 128 dimensiones), comparados por el autor en la tabla de benchmarks anterior.

## Limitaciones y advertencias

- Proyecto de fans no oficial: no está afiliado ni respaldado por Bandai ni por ningún editor; los nombres y artes de las cartas pertenecen a sus dueños.
- El modelo solo lee cartas; no genera imágenes y no incluye arte de cartas. El banco almacena embeddings numéricos calculados sobre imágenes, no las imágenes.
- Cobertura del catálogo: 5.887 cartas en `catalog.json`, 13 sin arte y por tanto ausentes del banco; 5.874 vectores y 3.057 identidades. Las 24 cartas EB-06 están recortadas de imágenes publicadas en X por la cuenta oficial de Bandai, con nombres y facetas leídos de esas imágenes, y se reemplazarán cuando Bandai publique el conjunto completo.
- El catálogo contiene algunas impresiones solo japonesas, pero eso no constituye una declaración de soporte de cartas japonesas.
- Las cifras de precisión publicadas son de B2 y se obtuvieron con 23 fotogramas etiquetados y escenas generadas, no en un conjunto reservado exhaustivo. B2.7 no se volvió a medir en el reservado.
- Los pesos y los vectores de B2 son idénticos byte a byte en B2.7, pero el autor advierte de que añadir cartas o corregir un grupo de identidad puede alterar las salidas: una carta nueva o reagrupada puede convertirse en candidata o finalista para otra carta.
- El reconocimiento agrupa por identidad, por lo que una coincidencia nombra la identidad y la imagen mostrada puede corresponder a otra impresión.
- No hay datos de sesgos, de rendimiento por tipo de carta ni de latencia; tampoco se documenta soporte multilingüe.
- Licencia Apache-2.0 para los pesos, con la salvedad de que el catálogo y los derechos sobre nombres y artes de cartas no son del autor.

## Enlaces

- Hugging Face: https://huggingface.co/ryangdev/kenbunshoku-onepiece
- Dataset de etiquetas: https://huggingface.co/datasets/ryangdev/kenbunshoku-onepiece-labels
- Repositorio de la extensión Kenbunshoku: https://github.com/ryangswe/kenbunshoku
- Toolkit de entrenamiento (riftsight-vision): https://github.com/ryangswe/riftsight-vision
