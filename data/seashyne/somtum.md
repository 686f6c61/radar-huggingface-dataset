# seashyne/somtum

## Resumen

Somtum es un reconocedor de líneas de texto impreso para tailandés e inglés desarrollado por SEASHYNE. Se trata de una red neuronal convolucional recurrente (CRNN) compacta de aproximadamente 3 millones de parámetros que se entrenó desde cero para sustituir la mitad de reconocimiento (`rec.onnx`) del sistema OpenThai2.2-OCR-Text dentro del pipeline `caelum-ocr`. El detector de líneas sigue siendo externo; somtum se encarga únicamente de leer cada recorte de línea que recibe.

El modelo se distribuye en formato ONNX y está pensado para ejecutarse en runtimes ligeros como `tract`, motivo por el cual prescinde de capas LSTM (que `tract` no resuelve correctamente por el tamaño de lote que Torch incrusta en el subgrafo). La entrada es un tensor `(N, 3, 48, W)` en RGB y la salida es un tensor de probabilidades `(N, T, C)` con decodificación CTC.

La versión actual es la 1.1.0 (7 de diciembre de 2026), que reduce el CER de referencia un 19 % respecto a la 1.0.0 gracias a dos cambios: entrenamiento con márgenes en blanco dentro del ancho de la función de pérdida y un corpus que incorpora palabras latinas y dígitos. Es relevante para quienes necesitan OCR tailandés ejecutable en entornos con recursos limitados y sin dependencia de frameworks pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CRNN: 4 bloques convolucionales, 3 convoluciones 1-D dilatadas, cabeza CTC (sin LSTM) |
| Parametros totales | ~3 M |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (reconocimiento de línea, no secuencia de texto) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | tailandés (th), inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX |
| Entrada | tensor `(N, 3, 48, W)` RGB, altura fija 48 |
| Salida | tensor `(N, T, C)` de probabilidades; clase 0 = blank CTC, espacio = última clase |
| Tamano del charset | 169 clases (167 caracteres + blank CTC + espacio) |
| Tamano del repositorio | 0.0 GB (según Hugging Face) |

## Arquitectura y entrenamiento

Somtum es una CRNN de unos 3 millones de parámetros compuesta por cuatro bloques convolucionales seguidos de tres convoluciones 1-D dilatadas y una cabeza CTC. La decisión de eliminar la LSTM habitual en las CRNN responde a una restricción del runtime: `tract` no puede resolver el tamaño de lote que Torch incrusta en el subgrafo de una LSTM. La entrada se prepara igual que lo hace el runtime con un recorte de línea: aplanado a texto gris sobre blanco, redimensionado a altura 48 y normalización con media y desviación estándar. La salida son probabilidades directas, no logits, y el decodificador debe detenerse en los fotogramas propios del recorte.

El entrenamiento se realizó sobre 58.800 líneas y se reservaron 1.200 para validación (2 %, con la misma mezcla). Los datos son recortes de línea con transcripciones renderizadas a partir de Wikipedia tailandesa (`pythainlp/thai-wiki-dataset-v3`) con 23 tipografías tailandesas de Google Fonts, filtradas al bloque tailandés más ASCII imprimible. Un 15 % de las líneas incluye una palabra o número latino insertado y un 3 % son solo latino o números. Se aplicó aumento de datos (rotación ±1,5°, reducción 0,55–0,9×, desenfoque gaussiano, sombreado desigual, ruido de sensor, ringing JPEG, variaciones de brillo y contraste) más márgenes blancos o gris medio de hasta el 30 % por lado dentro del ancho de la pérdida, que es la novedad de la versión 1.1.0. El optimizador fue AdamW con lr 1e-3, weight decay 1e-4 y cosine annealing, durante 20 épocas en una única NVIDIA T4 (Colab), con la mejor métrica en la época 20 y aún en mejora.

## Capacidades

- Reconocimiento de texto impreso en tailandés e inglés, una línea por recorte.
- Soporte de caracteres latinos y dígitos insertados en líneas tailandesas (categoría mejorada en v1.1.0).
- Lectura de documentos impresos: libros, formularios, informes y hojas de examen.
- Integración como reconocedor en `caelum-ocr` o en cualquier runtime que respete el contrato `(N, 3, 48, W)` → `(N, T, C)` y detenga la decodificación en los fotogramas del recorte.
- Inferencia ligera en ONNX, compatible con runtimes que no soportan LSTM.
- No incluye detección de líneas, ordenación de las mismas ni generación de tablas o Markdown.

## Casos de uso

- Digitalización de libros impresos en tailandés: el modelo lee cada línea recortada por un detector externo y produce texto plano; su CER de 0,0295 en la página de libro de prueba con el pipeline completo lo hace adecuado para volcados masivos con revisión posterior.
- Procesamiento de formularios y documentos administrativos tailandeses: al ser un reconocedor de línea ligero, se puede desplegar en servidores modestos para extraer campos de formularios escaneados antes de un paso de validación.
- OCR de hojas de examen densas: con 43 líneas y 1.725 caracteres de referencia procesados sin perder ninguna línea, encaja en flujos de corrección automática o archivado de exámenes.
- Sustitución del reconocedor en pipelines `caelum-ocr` existentes: al mantener el mismo contrato de entrada y salida que `rec.onnx` de OpenThai2.2-OCR-Text, se puede intercambiar sin reescribir el detector ni el orquestador.
- Despliegue en entornos con recursos limitados: sus ~3 M de parámetros y su formato ONNX permiten ejecución en CPU o GPU de gama baja, útil para aplicaciones de digitalización en campo o en dispositivos con poca VRAM.
- Preprocesado de corpus tailandeses para NLP: extracción de texto de documentos impresos como paso previo a la construcción de datasets de entrenamiento o a la indexación de motores de búsqueda.
- Procesamiento por lotes de documentos mixtos tailandés-inglés: aunque la mezcla es su punto débil, sigue siendo 1,6 veces mejor que Tesseract 5 en el conjunto de evaluación con transcripciones humanas, por lo que sirve para triaje inicial con revisión humana.

## Benchmarks y rendimiento

Tasa de error de caracteres (CER, menor es mejor). Las filas de pipeline ejecutan la ruta completa de `caelum-ocr`, incluido el detector, sobre páginas enteras; las filas de solo reconocedor alimentan ambos modelos con los mismos recortes de línea de la referencia.

| Evaluación | CER | Notas |
|---|---|---|
| Partición de validación | 0,0122 | 1.200 líneas reservadas, sin aumento |
| Página de libro impreso, pipeline completo | 0,0295 | 35 líneas, 2.103 caracteres de referencia, 35/35 líneas conservadas |
| Hoja de examen densa, pipeline completo | 0,0224 | 43 líneas, 1.725 caracteres de referencia, 43/43 líneas conservadas |
| Página de libro impreso, solo reconocedor | 0,0304 | mismos recortes que lee la referencia |
| Hoja de examen densa, solo reconocedor | 0,0232 | mismos recortes que lee la referencia |
| OpenThai2.2 sobre esos recortes | 0,0048 | la referencia, para escala |

Comparación con otros motores sobre los mismos 58 fragmentos impresos de `openthaigpt/thai-ocr-evaluation` (CC BY-SA 4.0; 22 documentos, 12 con tailandés más latino/dígitos, 24 fotografiados), cada uno con transcripción humana. CER tras NFC + `canonical` y eliminación de espacios.

| Motor | CER | Coincidencia exacta |
|---|---|---|
| OpenThai2.2-OCR-Text (referencia) | 0,0749 | 69,0 % |
| somtum 1.1.0 | 0,1916 | 46,6 % |
| somtum 1.0.0 | 0,2360 | 36,2 % |
| Tesseract 5, `tessdata_best` tha | 0,3058 | 31,0 % |

Somtum 1.1.0 tiene 2,6 veces el CER de la referencia (1,5 veces en documentos solo tailandeses y 3,2 veces en líneas que mezclan tailandés con latino o dígitos) y es 1,6 veces mejor que Tesseract. Con el segundo reconocedor (`rec2`) de la carpeta anfitriona presente, 1.1.0 obtiene 0,1878 (1.0.0: 0,2462). En escritura manuscrita queda fuera de alcance: 0,6112 en la página de nota de ejemplo.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; con ~3 M de parámetros el modelo ocupa pocos megabytes en memoria, aunque no se documenta una cifra oficial de VRAM.
- GPU recomendadas: cualquiera con soporte ONNX; el entrenamiento se hizo en una única NVIDIA T4, por lo que GPUs de gama media o baja son suficientes para inferencia.
- Cabe en GPU de consumo: sí, con margen amplio, dado el tamaño reducido del modelo.
- Opciones de despliegue: ONNX Runtime, `tract` (runtime para el que fue diseñado), y cualquier runtime que respete el contrato de entrada y salida y decodifique CTC deteniéndose en los fotogramas del recorte.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / alcance | CER (conjunto de 58 fragmentos) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| somtum 1.1.0 | ~3 M | Línea de texto (sin detección) | 0,1916 | Apache 2.0 | Hugging Face (ONNX) |
| OpenThai2.2-OCR-Text | no disponible | Línea de texto | 0,0749 | no disponible | Referencia del pipeline `caelum-ocr` |
| Tesseract 5 (`tessdata_best` tha) | no disponible | Página completa con detección propia | 0,3058 | Apache 2.0 | Motor OCR de código abierto |

Somtum prioriza ligereza y compatibilidad con runtimes sin LSTM a costa de precisión frente a OpenThai2.2, pero supera claramente a Tesseract en el conjunto con transcripciones humanas.

## Limitaciones y advertencias

- Solo texto impreso: escritura manuscrita, texto en escena y tipografías decorativas quedan fuera de alcance (CER de 0,6112 en la nota manuscrita de ejemplo).
- El latino y los dígitos dentro de líneas tailandesas siguen siendo el punto débil (CER de 0,3987 frente a 0,4902 en v1.0.0); una palabra latina puede recibir una marca tailandesa y un número puede leerse mal. Las líneas solo en latino se leen bien.
- Funciona a nivel de línea: el llamador debe recortar las líneas; el detector no está incluido.
- No genera tablas ni Markdown; es un reconocedor de texto, no un modelo de Markdown.
- El padding por lotes puede afectar a la decodificación; el runtime debe detener la decodificación en los fotogramas propios del recorte.
- Las métricas de página miden concordancia con la salida del runtime de referencia OpenThai2.2, no precisión frente a transcripciones corregidas; son cifras relativas y no sustituyen una evaluación contra transcripciones humanas, que se espera añadir en la próxima versión.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribución y aviso de cambios; no se documentan restricciones adicionales.
- Riesgo de alucinación y sesgos: no documentados en la información proporcionada; al ser un modelo entrenado sobre Wikipedia tailandesa y tipografías concretas, su cobertura de dominios y estilos tipográficos es limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seashyne/somtum
- Repositorio `caelum.rs`: https://github.com/seashyne/caelum.rs
- Crate `caelum-ocr`: https://github.com/seashyne/caelum.rs/tree/main/crates/caelum-ocr
- Guía de entrenamiento: https://github.com/seashyne/caelum.rs/blob/main/crates/caelum-ocr/train/README.md
- Informe de evaluación (REPORT.md): https://github.com/seashyne/caelum.rs/blob/main/crates/caelum-ocr/somtum/REPORT.md
- Perfil del autor en GitHub: https://github.com/seashyne
- Conjunto de datos de entrenamiento: `pythainlp/thai-wiki-dataset-v3`
- Conjunto de evaluación: `openthaigpt/thai-ocr-evaluation`
