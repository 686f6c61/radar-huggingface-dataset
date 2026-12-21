# todo1111/drawing-ocr-reader-z38

## Resumen

`drawing-ocr-reader-z38` es un modelo especializado en lectura de recortes de planos de ingeniería (engineering drawings), desarrollado por el usuario `todo1111` y publicado en Hugging Face. Se trata de un fine-tune mediante LoRA (rango 32, aplicado tanto al componente de lenguaje como al de visión) sobre el modelo base multimodal `Qwen/Qwen3.5-2B`, con los pesos del adaptador fusionados en el checkpoint final. El modelo recibe una imagen correspondiente a un único recorte de plano y devuelve una respuesta en JSON con la forma `{"type": ..., "text": ...}`, clasificando el tipo de elemento (tolerancias `tol`, GD&T `gdt`, cotas `dim`, ajustes `fit`, etc.) y transcribiendo su texto.

El problema que resuelve es la extracción estructurada de anotaciones técnicas en planos: símbolos de tolerancia geométrica, tolerancias dimensionales, cotas y ajustes, que son difíciles de procesar con OCR genérico. Con 2.213.241.664 parámetros de pesos completos (modelo base de 2B) y un tamaño de repositorio de 4,4 GB, es un modelo pequeño que puede desplegarse en GPU de consumo. Su relevancia radica en que demuestra un flujo de trabajo reproducible de fine-tuning multimodal sobre Qwen3.5-2B para una tarea industrial concreta (digitalización de planos), con licencia Apache 2.0 y datos de entrenamiento sintéticos derivados de componentes de Zero-to-CAD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (base Qwen/Qwen3.5-2B, con torre de vision y componente de lenguaje); fine-tune LoRA fusionado |
| Parametros totales | 2.213.241.664 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion no documentada por el autor) |
| Idiomas soportados | no disponible (la model card esta en japones; la tarea es lectura de anotaciones tecnicas) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un modelo multimodal de 2B parámetros con torre de visión y componente de lenguaje. El autor aplica LoRA con rango 32 sobre ambos componentes (lenguaje y visión) y fusiona los pesos resultantes en el checkpoint final, de modo que el modelo se distribuye como un modelo completo y no como un adaptador separado. No se especifica en la información disponible el número de tokens de entrenamiento ni la composición exacta del dataset.

Los datos de entrenamiento son exclusivamente sintéticos: planos generados a partir de componentes de Zero-to-CAD. Respecto a la versión anterior (`z36a`), esta versión `z38` incorpora dos cambios en los datos: se reemplazaron los planos por una nueva generación de dibujo (v32) que uniformiza el trazado del símbolo Φ al inicio de las anotaciones, y se añadieron 565 filas de tolerancias angulares. El autor advierte explícitamente que los números de validación sintética pueden no correlacionarse con el rendimiento en planos reales y recomienda verificar sobre planos reales antes de usar el modelo en producción.

## Capacidades

- Lectura de recortes de planos de ingeniería: extrae el tipo de elemento y el texto de anotaciones técnicas.
- Clasificación de anotaciones en categorías: `tol` (tolerancia), `gdt` (tolerancia geométrica y dimensional), `dim` (cota), `fit` (ajuste) y `unreadable` (elemento ilegible).
- Salida estructurada en JSON con el formato `{"type": ..., "text": ...}`.
- Procesamiento multimodal imagen-texto (hereda la torre de visión de Qwen3.5-2B).
- Inferencia determinista con `temperature 0` y modo de razonamiento desactivado (el autor indica explícitamente usar "thinking off").
- Uso con un prompt fijo de una línea: `Read the middle item of this drawing crop. Output JSON {"type","text"}.`

## Casos de uso

- Digitalización de planos de ingeniería: el modelo procesa recortes individuales de planos y devuelve anotaciones estructuradas en JSON, que pueden agregarse en una base de datos o en un sistema de gestión documental para sustituir la lectura manual de tolerancias y cotas.
- Control de calidad en inspección dimensional: al extraer automáticamente tolerancias (`tol`) y cotas (`dim`) de planos de piezas, el modelo puede alimentar un pipeline que compare las especificaciones del plano con mediciones de metrología y marque desviaciones.
- Extracción de GD&T para metrología: la categoría `gdt` obtiene un 100 % de coincidencia en la validación sintética, por lo que es adecuado para poblar fichas de inspección con tolerancias geométricas antes de validar con un operador humano.
- Automatización de flujos CAD/CAM: los datos extraídos (`type`, `text`) pueden convertirse en parámetros de proceso para generar rutas de mecanizado o comprobar ajustes (`fit`) en ensamblajes.
- Clasificación y filtrado de recortes en un pipeline de OCR de planos: el modelo actúa como clasificador de tipo de anotación y detector de elementos `unreadable`, permitiendo derivar a revisión humana solo los recortes que no puede leer.
- Prototipado en GPU de consumo: con 2,2B parámetros y licencia Apache 2.0, puede integrarse en un servicio local de OCR de planos para talleres o despachos de ingeniería sin infraestructura de servidor dedicada.

## Benchmarks y rendimiento

El autor publica una tabla de validación sobre datos sintéticos, midiendo la proporción (%) en la que coinciden tanto el tipo como el texto, para recortes limpios y recortes degradados:

| Categoría | z36a (limpio / degradado) | z38 (limpio / degradado) |
|---|---|---|
| Total | 96,7 / 95,7 | 97,0 / 95,9 |
| tol | 94,7 / 93,5 | 95,0 / 93,5 |
| gdt | 98,3 / 98,1 | 100 / 100 |
| dim | 94,6 / 94,7 | 97,1 / 95,0 |
| fit | 95,5 / 90,5 | 86,4 / 85,7 |

El autor señala que la categoría `fit` cuenta con aproximadamente 20 ejemplos en la validación, por lo que su variación es alta y la caída registrada no es concluyente. También advierte que estos números de validación sintética pueden no reflejar el rendimiento en planos reales.

## Requisitos de hardware

- VRAM estimada para inferencia: con 2,2B parámetros en precisión de 16 bits, el peso ocupa aproximadamente 4,4 GB, por lo que se necesitan en torno a 6-8 GB de VRAM para inferencia con margen para el contexto y la torre de visión. En cuantización de 8 bits bajaría a unos 2,5-3 GB y en 4 bits a unos 1,5-2 GB (estimación orientativa; el autor no publica cifras de cuantización).
- GPU recomendadas: cualquier GPU con 8 GB o más de VRAM; cabe en RTX 3060 Ti, RTX 4060, RTX 4070, RTX 4090, A10, L4, A100 y H100.
- Cabe en GPU de consumo: sí, en GPUs de gama media y alta con 8 GB o más.
- Opciones de despliegue: al ser un modelo multimodal en safetensors, puede servirse con vLLM (con soporte multimodal), Transformers, TGI o llama.cpp si se generan pesos GGUF (no documentado por el autor). El formato de entrada es imagen más texto.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drawing-ocr-reader-z38 | 2,2B | no disponible | OCR de planos de ingeniería (JSON estructurado) | Apache 2.0 | Hugging Face (todo1111) |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | Modelo multimodal general | Apache 2.0 | Hugging Face (Qwen) |
| z36a (versión anterior) | 2,2B | no disponible | OCR de planos de ingeniería | Apache 2.0 | Hugging Face (todo1111) |

No se dispone de datos de benchmarks comparativos frente a otros modelos de OCR de planos en la información proporcionada.

## Limitaciones y advertencias

- Entrenado únicamente con planos sintéticos derivados de componentes de Zero-to-CAD; el autor advierte que el rendimiento en planos reales puede diferir de la validación sintética.
- La categoría `fit` muestra una caída en validación (86,4 % / 85,7 % frente a 95,5 % / 90,5 % en z36a) con solo unas 20 muestras, por lo que su fiabilidad es incierta.
- Requiere un prompt fijo literal (`Read the middle item of this drawing crop. Output JSON {"type","text"}.`); desviarse de ese texto puede degradar la salida.
- Debe usarse con razonamiento desactivado y `temperature 0`; no se documenta el comportamiento con otras configuraciones.
- La model card está en japonés y no se especifican los idiomas soportados ni la longitud de contexto.
- Riesgo de alucinación en anotaciones poco legibles: el modelo dispone de la categoría `unreadable`, pero no hay datos sobre su tasa de falsos positivos en planos reales.
- No se documentan sesgos conocidos ni restricciones adicionales de licencia (Apache 2.0 permite uso comercial).
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en producción ni de validación independiente.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/todo1111/drawing-ocr-reader-z38
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Zero-to-CAD (origen de los datos sintéticos): no disponible
- Versión anterior z36a: no disponible (referenciada en la model card sin enlace)
- Paper, blog o demo: no disponible
