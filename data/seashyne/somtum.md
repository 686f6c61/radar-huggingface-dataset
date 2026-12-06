# seashyne/somtum

## Resumen

somtum es un reconocedor de líneas de texto (line recognizer) para tailandés e inglés impresos, desarrollado por SEASHYNE y publicado bajo licencia Apache-2.0. Se trata de un modelo CRNN compacto de aproximadamente 3 millones de parámetros que se distribuye en formato ONNX y está diseñado específicamente para sustituir la mitad de reconocimiento (`rec.onnx`) del pipeline OpenThai2.2-OCR-Text, manteniendo el detector de líneas original. Es, por tanto, una pieza de un sistema OCR mayor y no un modelo autónomo de detección.

El modelo resuelve el problema concreto de leer recortes de línea ya detectados, con una entrada RGB de forma `(N, 3, 48, W)` y una salida de probabilidades `(N, T, C)` sobre un conjunto de 168 clases (166 caracteres más el token CTC blank y el espacio). Su relevancia radica en que ofrece una alternativa ligera y entrenada desde cero para OCR tailandés en entornos con restricciones de runtime (el autor cita limitaciones de `tract` con subgrafos LSTM, motivo por el que prescinde de LSTM).

La versión 1.0.0 se publicó el 6 de diciembre de 2026. El propio autor advierte de que lee bien tailandés impreso y peor inglés y dígitos, y que las métricas publicadas miden concordancia con la referencia OpenThai2.2, no exactitud contra transcripciones corregidas. No se han registrado descargas ni likes en Hugging Face en el momento de la consulta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CRNN (4 bloques convolucionales + 3 convoluciones 1-D dilatadas + cabeza CTC, sin LSTM) |
| Parámetros totales | ~3 M |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de reconocimiento de línea, sin ventana de contexto textual; entrada de altura fija 48 px y anchura variable) |
| Tipos de cuantización | no disponible |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (`rec.onnx`) + diccionario de caracteres (`rec_dict.txt`) |

## Arquitectura y entrenamiento

somtum es una red neuronal convolucional recurrente (CRNN) sin componente recurrente LSTM: cuatro bloques convolucionales seguidos de tres convoluciones 1-D dilatadas y una cabeza CTC. La decisión de eliminar el LSTM responde a una limitación del runtime `tract`, que no resuelve el tamaño de batch que Torch incrusta en el subgrafo LSTM. La entrada es una imagen RGB de forma `(N, 3, 48, W)` preparada por el runtime (texto gris sobre fondo blanco mediante `flatten`, redimensionado a altura 48 y normalización media/desviación). La salida son probabilidades `(N, T, C)` donde la clase 0 es el blank CTC y el espacio es la última clase; el conjunto de caracteres se define en `rec_dict.txt`, un carácter por línea.

El entrenamiento se realizó sobre recortes de línea y transcripciones renderizadas a partir de Wikipedia tailandesa (`pythainlp/thai-wiki-dataset-v3`), con 23 tipografías tailandesas de Google Fonts, filtradas al bloque tailandés más ASCII imprimible. Se usaron 58.800 líneas de entrenamiento y 1.200 de validación (5 % reservado). El conjunto de caracteres tiene 168 clases. La aumentación incluyó rotación de ±1,5°, reducción de escala de 0,55 a 0,9×, desenfoque gaussiano, sombreado desigual, ruido de sensor, artefactos JPEG y variaciones de brillo y contraste; el autor señala que esta aumentación no es opcional, ya que sin ella el CER empeora drásticamente a través del pipeline (de 0,2214 a 0,0110 en una prueba sintética de 40 líneas). Se usó AdamW con lr 3e-4, weight decay 1e-4 y cosine annealing, durante 6 épocas en una NVIDIA L4 (Colab), con la mejor métrica en la época 6 y margen de mejora.

## Capacidades

- Reconocimiento de texto impreso en tailandés e inglés a nivel de línea.
- Lectura de dígitos y caracteres ASCII imprimibles dentro de líneas tailandesas.
- Salida de probabilidades por fotograma temporal mediante decodificación CTC.
- Integración como reconocedor en `caelum-ocr` u otros runtimes que respeten el contrato `(N, 3, 48, W)` → `(N, T, C)`.
- Normalización de orden de marcas tailandesas, sara am y glifos heredados delegada al pase `canonical` del runtime (no la realiza el modelo).
- No incluye detección de líneas, ordenación de líneas ni generación de tablas o Markdown.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo puramente perceptivo de imagen a texto.

## Casos de uso

- Digitalización de libros impresos en tailandés: el modelo lee recortes de línea de páginas de libro con un CER de 0,0758 en pipeline completo sobre una página de 35 líneas, adecuado para proyectos de preservación documental donde se acepte revisión posterior.
- Procesamiento de exámenes y hojas densas: con un CER de 0,0284 y 43/43 líneas conservadas en una hoja de examen densa, encaja en flujos de extracción de respuestas o digitalización de archivos académicos.
- Formularios y documentos administrativos tailandeses: al integrarse en `caelum-ocr` junto al detector OpenThai2.2, permite procesar formularios impresos sustituyendo solo el reconocedor por un modelo de 3 M de parámetros con menor coste computacional.
- Sustitución ligera en despliegues con recursos limitados: al ser un ONNX de ~3 M de parámetros y sin LSTM, puede ejecutarse en runtimes embebidos o en CPU con `tract`, reduciendo los requisitos frente al reconocedor original de OpenThai2.2.
- Pipelines OCR bilingües tailandés-inglés: para líneas mayoritariamente latinas el modelo lee bien, por lo que sirve en documentos mixtos donde el inglés aparezca en líneas separadas del tailandés.
- Investigación y evaluación de OCR: al publicarse con guía de entrenamiento y código en `caelum.rs`, sirve como base reproducible para experimentar con CRNN y CTC en tailandés, o para comparar arquitecturas sin LSTM en runtimes restrictivos.
- Preprocesado para extracción de información: combinado con un detector de líneas, permite obtener texto por línea que alimente etapas posteriores de NER o búsqueda, siempre que se respete la decodificación limitada a los fotogramas del recorte.

## Benchmarks y rendimiento

Las métricas publicadas son de tasa de error de carácter (CER, menor es mejor). El autor advierte que la referencia es la salida del runtime Python de OpenThai2.2, no transcripciones corregidas, por lo que miden concordancia relativa.

| Evaluación | CER | Notas |
|---|---|---|
| División de validación | 0,0127 | 1.200 líneas reservadas, sin aumentación |
| Página de libro impreso, pipeline completo | 0,0758 | 35 líneas, 2.103 caracteres de referencia, 34/35 líneas conservadas |
| Hoja de examen densa, pipeline completo | 0,0284 | 43 líneas, 1.725 caracteres de referencia, 43/43 líneas conservadas |
| Página de libro impreso, solo reconocedor | 0,0469 | mismos recortes que lee la referencia |
| Hoja de examen densa, solo reconocedor | 0,0327 | mismos recortes que lee la referencia |
| OpenThai2.2 sobre esos recortes | 0,0048 | referencia, para escala |
| Página de nota manuscrita | 0,5391 | fuera de alcance (manuscrito) |

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~3 M de parámetros en ONNX, el modelo ocupa del orden de decenas de MB en precisión original (estimación a partir del recuento de parámetros, no publicada por el autor).
- GPU recomendadas: el autor entrenó en una NVIDIA L4; para inferencia basta cualquier GPU con soporte ONNX Runtime, incluidas GTX 1650 o superiores.
- Cabe en GPU de consumo: sí, en cualquier GPU consumer moderna e incluso en CPU, dado el tamaño reducido.
- Opciones de despliegue: ONNX Runtime, `tract` (runtime nativo de `caelum-ocr`), o cualquier motor que respete el contrato `(N, 3, 48, W)` → `(N, T, C)`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo generativo de lenguaje.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Tipo | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| somtum | ~3 M | CRNN + CTC, ONNX | th, en | Apache-2.0 | Reconocedor de línea; CER 0,0127 en validación |
| OpenThai2.2-OCR-Text (reconocedor `rec.onnx`) | no disponible | OCR de línea | th, en | no disponible | Referencia usada en la evaluación; CER 0,0048 sobre los mismos recortes |
| `th_PP-OCRv5_mobile_rec` (PaddlePaddle) | no disponible | OCR de línea | th (lista de caracteres origen) | Apache-2.0 | Fuente del conjunto de caracteres de somtum |

No se dispone de datos de parámetros ni de benchmarks de los modelos comparables más allá de lo indicado.

## Limitaciones y advertencias

- Solo texto impreso: manuscrito, texto en escena y tipografías decorativas quedan fuera de alcance (CER 0,5391 en una nota manuscrita).
- Punto débil en latín y dígitos dentro de líneas tailandesas: una palabra latina puede recibir una marca tailandesa (`emergency` → `emergūency`) y un número puede leerse mal (`13` → `ป0`); las líneas solo latinas se leen bien.
- Nivel de línea: el llamador debe recortar las líneas; el detector no está incluido en el paquete.
- No genera tablas ni Markdown: es un reconocedor de texto, no un modelo de Markdown.
- Relleno de batch: el modelo emite texto sobre el relleno gris medio que añade el runtime al agrupar recortes de anchuras distintas; el runtime debe decodificar solo los fotogramas que cubre el recorte (`caelum-ocr` lo hace desde el commit `affef21`). El runtime Python original decodifica el relleno y mostrará basura al final de las líneas con este modelo.
- La normalización de orden de marcas tailandesas, sara am y glifos heredados la realiza el pase `canonical` del runtime, no el modelo.
- La calidad depende de que el dominio esté en los datos de entrenamiento: recibos, libros de tipografía antigua y formularios legales requieren sus propias líneas.
- Las métricas publicadas miden concordancia con la referencia OpenThai2.2, no exactitud contra transcripciones corregidas; el autor reconoce que la referencia tampoco es perfecta.
- Licencia Apache-2.0 permite uso comercial; la lista de caracteres deriva de `th_PP-OCRv5_mobile_rec` (PaddlePaddle, Apache-2.0) y, al usarse con OpenThai2.2-OCR-Text, aplica también el NOTICE de ese modelo.
- Riesgo de alucinación: no aplica en el sentido generativo, pero sí hay errores de sustitución de caracteres documentados en latín y dígitos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seashyne/somtum
- Repositorio caelum.rs: https://github.com/seashyne/caelum.rs
- Crate caelum-ocr: https://github.com/seashyne/caelum.rs/tree/main/crates/caelum-ocr
- Guía de entrenamiento: https://github.com/seashyne/caelum.rs/blob/main/crates/caelum-ocr/train/README.md
- Perfil del autor en GitHub: https://github.com/seashyne
- Dataset de entrenamiento: `pythainlp/thai-wiki-dataset-v3` (no se proporciona URL directa)
