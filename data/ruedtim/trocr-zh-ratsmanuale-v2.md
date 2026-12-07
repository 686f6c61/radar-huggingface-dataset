# ruedtim/trocr-zh-ratsmanuale-v2

## Resumen

trocr-zh-ratsmanuale-v2 es un modelo de reconocimiento de texto manuscrito (HTR) especializado en los Ratsmanuale del Archivo Estatal del Cantón de Zúrich (StAZH B II), un corpus de actas del consejo municipal fechadas entre 1514 y 1798. Lo desarrolla Tim Rüdiger, del Staatsarchiv des Kantons Zürich, mediante ajuste fino del modelo `dh-unibe/trocr-kurrent-XVI-XVII` sobre las transcripciones del dataset `staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines`. No es un modelo generativo de propósito general, sino un transductor imagen-a-texto de una sola línea de escritura histórica alemana.

Arquitectónicamente es un TrOCR base (VisionEncoderDecoderModel de transformers, 333,9 millones de parámetros): un encoder visual tipo ViT seguido de un decoder de texto autorregresivo. La entrada es un recorte de una línea de manuscrito y la salida es su transcripción en convención diplomática (ortografía y mayúsculas originales, con grafías como `uͦ` o `¬` y abreviaturas tal cual aparecen).

Su relevancia es práctica: sobre el conjunto de test del corpus alcanza un CER del 4,80 % (beam 4) en 7.813 líneas, frente al 8,78 % de la lectura cruda de más de veinte modelos CITlab HTR+ y PyLaia de Transkribus en el subconjunto comparable. Está publicado con licencia MIT y se entrenó en unas 7,1 horas sobre una GPU de portátil (Apple M2 Max), lo que lo convierte en un caso reproducible de HTR histórica de bajo coste.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VisionEncoderDecoderModel (TrOCR base): encoder visual + decoder de texto autorregresivo |
| Parametros totales | 333.921.792 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | una línea de texto por llamada; `max_new_tokens=64` en el ejemplo de uso; ventana de contexto del decoder no especificada |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors, sin variantes GGUF ni cuantizadas) |
| Idiomas soportados | alemán (`de`), en su variante histórica de los siglos XVI-XVIII |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 1,3 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura TrOCR base de Microsoft, implementada como `VisionEncoderDecoderModel` en transformers: un encoder visual procesa el recorte de la línea y un decoder de texto genera la transcripción token a token. Parte de `dh-unibe/trocr-kurrent-XVI-XVII` (MIT, Digital Humanities Center de la Universidad de Berna), que a su vez deriva de `dh-unibe/trocr-kurrent` y de `microsoft/trocr-base-handwritten`.

El ajuste fino se hizo en dos ejecuciones: primero `trocr-zh-ratsmanuale-e6` (6 épocas desde el modelo base) y después este modelo, con 4 épocas adicionales sobre los datos ampliados. Los datos de entrenamiento son el split de train del dataset citado: 61.322 líneas de 1.093 páginas, con las líneas del siglo XVI sobremuestreadas ×5, lo que da 66.530 muestras por época; la validación durante el entrenamiento usó 2.150 líneas. Hiperparámetros: learning rate 1,25e-5, batch 16 × 2 con acumulación de gradiente, precisión fp32, aumento de datos activado, semilla 42, y selección de la época 4 según una mezcla del CER global y el del siglo XVI. El autor documenta una particularidad técnica: transformers 4.57 desplaza por defecto las etiquetas de `VisionEncoderDecoderModel` una segunda vez, por lo que se usó una función de pérdida de entropía cruzada propia. El entrenamiento completo de esta ejecución llevó 7,1 horas en una Apple M2 Max (MPS), más unas 10 horas de la primera ejecución.

## Capacidades

- Reconocimiento de texto manuscrito histórico (HTR) línea a línea sobre imágenes de manuscritos alemanes de los siglos XVI a XVIII.
- Transcripción en convención diplomática: respeta ortografía y mayúsculas originales, grafías especiales (`uͦ`, `¬`) y abreviaturas tal como están escritas.
- Funciona como OCR/HTR de documento histórico, no como modelo conversacional.
- Entrada multimodal limitada a imagen de una línea de texto; salida en texto plano.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingüe limitada al alemán histórico; no se declaran otros idiomas.
- No dispone de modo de razonamiento (thinking), visión general, audio ni otras capacidades especiales.

## Casos de uso

- Digitalización masiva de los Ratsmanuale de Zúrich: el modelo transcribe automáticamente los recortes de línea del corpus StAZH B II (1514-1798) con un CER del 4,80 %, lo que reduce drásticamente el trabajo de tecleado manual frente a la corrección de lecturas HTR previas.
- Enriquecimiento de catálogos archivísticos: al generar transcripciones de calidad se pueden indexar actas del consejo municipal para búsqueda full-text sobre fondos históricos que hasta ahora solo existían como imagen.
- Investigación histórica y lingüística: permite extraer corpus de alemán de los siglos XVI-XVIII con grafías originales para estudios de variación ortográfica, onomástica o historia del derecho.
- Flujo de trabajo con Transkribus: el modelo puede emplearse como motor HTR alternativo dentro de pipelines que ya usan Transkribus, comparando o sustituyendo lecturas con un CER aproximadamente la mitad del de la lectura cruda de Transkribus en el subconjunto evaluado.
- Corrección asistida por humanos: integrado en una herramienta de revisión, el transcriptor propone la línea y el equipo solo valida o corrige, aprovechando que el modelo reproduce la convención diplomática del proyecto.
- Prototipado y docencia en humanidades digitales: al entrenarse en 7,1 horas sobre una GPU de portátil (M2 Max) y publicarse con licencia MIT, sirve como ejemplo reproducible de ajuste fino de TrOCR para colecciones documentales propias.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (CER sobre texto normalizado NFC con espacios colapsados, beam 4, conjunto de test del dataset `staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines`):

| Split | Líneas | CER | 1500s | 1600s | 1700s |
|---|---|---|---|---|---|
| test | 7.813 | 4,80 % | 4,07 % | 4,33 % | 5,01 % |
| validation | 8.389 | 4,30 % | 3,85 % | no disponible | no disponible |

Comparación con Transkribus en las 5.068 líneas de test con versión HTR previa a la corrección:

| Sistema | CER frente a la transcripción |
|---|---|
| Lectura cruda de Transkribus (más de 20 modelos CITlab HTR+ y PyLaia, 2019-2026) | 8,78 % |
| trocr-zh-ratsmanuale-v2 | 4,51 % |

Comprobación de fuga de datos (el modelo base se entrenó, entre otros, con Ratsmanuale del StAZH hasta 2025-03-25): en páginas transcritas con posterioridad, 4,18 % frente a 6,86 % de Transkribus. El autor advierte de que las cifras mezclan errores del modelo con errores de las transcripciones de referencia y de que la comparación con Transkribus favorece a este último, porque las transcripciones se hicieron corrigiendo su lectura.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con 333,9 millones de parámetros en fp32 los pesos ocupan aproximadamente 1,3 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: cualquier GPU con al menos unos pocos GB de VRAM; el propio autor entrenó en una Apple M2 Max vía MPS.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier RTX o equivalente con 4 GB o más de VRAM; no se publican medidas oficiales.
- Opciones de despliegue: transformers (`TrOCRProcessor` + `VisionEncoderDecoderModel`); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF no es desplegable directamente en llama.cpp u Ollama.
- Latencia y throughput estimados: no disponibles; el entrenamiento de esta ejecución requirió 7,1 horas en M2 Max, pero no se publican cifras de inferencia.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto / entrada | CER declarado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| trocr-zh-ratsmanuale-v2 | 333,9 M | una línea de imagen por llamada | 4,80 % (test, beam 4) | MIT | Hugging Face |
| dh-unibe/trocr-kurrent-XVI-XVII (modelo base) | no disponible en la información | una línea de imagen | no disponible | MIT | Hugging Face |
| microsoft/trocr-base-handwritten (origen de la cadena) | no disponible en la información | una línea de imagen | no disponible | MIT | Hugging Face |
| Transkribus (más de 20 modelos CITlab HTR+ y PyLaia) | no disponible | una línea de imagen | 8,78 % (lectura cruda, subconjunto comparable) | propietaria / servicio | plataforma Transkribus |

La comparación con Transkribus procede de la propia model card y debe leerse con la cautela que el autor señala: las transcripciones de referencia se obtuvieron corrigiendo la lectura de Transkribus, lo que favorece a este sistema.

## Limitaciones y advertencias

- Modelo especializado: solo transcribe líneas de manuscritos alemanes de los siglos XVI-XVIII del corpus de los Ratsmanuale; no es un modelo de propósito general y no debe usarse para otras tareas.
- Entrada restringida: espera un recorte de línea con el polígono de línea unido a una banda alrededor de la línea base, tal como aparece en el dataset; otros recortes funcionan peor.
- Riesgo de error en grafías y abreviaturas: el CER del 4,80 % implica que una parte del texto transcrito contiene errores, especialmente en el siglo XVIII (5,01 %), por lo que en producción conviene revisión humana.
- Las métricas mezclan errores del modelo con errores de las transcripciones de referencia, y la comparación con Transkribus favorece a este último por el método de corrección empleado.
- Riesgo de fuga de datos: el modelo base se entrenó con Ratsmanuale del StAZH hasta 2025-03-25; el autor aporta una comprobación específica, pero conviene tenerla en cuenta al interpretar resultados.
- Idiomas: solo alemán histórico; no se declaran capacidades multilingües.
- Licencia MIT: permite uso comercial, pero los pesos derivan de `dh-unibe/trocr-kurrent-XVI-XVII` (MIT, Copyright (c) 2023 Digital Humanities Center, University of Bern), cuyo aviso figura en el archivo NOTICE del repositorio y debe conservarse.
- Sin datos publicados sobre cuantización, latencia ni throughput, lo que limita la planificación de despliegues a gran escala.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ruedtim/trocr-zh-ratsmanuale-v2
- Dataset de entrenamiento: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii-lines
- Dataset de transcripciones de referencia: https://huggingface.co/datasets/staatsarchiv-zh/image-text_zh-ratsmanuale_xvi-xviii
- Modelo base: https://huggingface.co/dh-unibe/trocr-kurrent-XVI-XVII
- Modelo base de la cadena: https://huggingface.co/dh-unibe/trocr-kurrent
- Modelo original de Microsoft: https://huggingface.co/microsoft/trocr-base-handwritten
- Contacto del autor: tim.ruediger@zh.ch
