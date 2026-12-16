# siliconwat/khmer-pali-ocr-cc0

## Resumen

`siliconwat/khmer-pali-ocr-cc0` es un modelo OCR de Tesseract 5.5.2 entrenado desde cero por el desarrollador independiente siliconwat para leer las dos hojas de cada apertura de la edición del Instituto Budista del Tipiṭaka (Phnom Penh, 1927-1969): el texto en pāli y su traducción al jemer, ambos impresos en escritura jemer con la tipografía de esa edición. Al no partir de ningún modelo base, todo el conocimiento proviene de las páginas transcritas por una sola persona, lo que permite publicarlo bajo dominio público (CC0-1.0) sin las restricciones de licencia habituales en modelos derivados.

El repositorio contiene dos modelos: `khm-pali` (la versión de referencia) y `khm-pali-b5`, una versión posterior con mejor rendimiento en otras impresiones pero que no cumplió tres de los umbrales fijados antes de su entrenamiento. Ambos leen una línea impresa cada vez en modo de línea única de Tesseract y se distribuyen como ficheros `.traineddata`, incluida una versión compacta de 0,4 MB apta para ejecutarse íntegramente en el navegador con tesseract.js.

La relevancia del modelo es doble: por un lado, ofrece una alternativa de dominio público para digitalizar corpus budistas en jemer y pāli; por otro, está diseñado para no "corregir" las lecturas propias de la edición camboyana hacia la forma birmana (CST) que conocen los modelos de propósito general, un sesgo que borraría silenciosamente variantes textuales documentadas en las notas de la propia edición.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tesseract 5.5.2 (tesstrain, commit `405346a`), normalización jemer (modo Indic) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (OCR de línea única, modo `--psm 13`) |
| Tipos de cuantizacion | no aplica; se ofrece versión completa y versión compacta (`-int`, 0,4 MB) |
| Idiomas soportados | km (jemer), pi (pāli), ambos en escritura jemer |
| Licencia | CC0-1.0 (dominio público) |
| Formato de pesos | `.traineddata` de Tesseract (`khm-pali.traineddata`, `khm-pali-int.traineddata`, `khm-pali-b5.traineddata`, `khm-pali-b5-int.traineddata`) |

## Arquitectura y entrenamiento

El modelo es un reconocedor de texto de Tesseract 5.5.2 entrenado con la herramienta tesstrain en modo de normalización Indic para escritura jemer. Se entrenó desde cero, sin modelo base, con 73.663 líneas impresas emparejadas con la transcripción manual del propio transcriptor: 33.658 líneas de pāli procedentes de 2.031 páginas (15.953 tecleadas línea a línea y 17.705 alineadas automáticamente con una precisión del 98,5 % verificada contra los saltos de línea conocidos) y 40.005 líneas de jemer procedentes de 2.257 páginas. En 372 páginas de jemer un modelo de lenguaje se usó únicamente para localizar dónde caía cada línea impresa; las etiquetas son siempre el texto del transcriptor.

Se reservaron cuatro volúmenes y todas las páginas de test antes del entrenamiento, y las reglas de evaluación, las páginas de test y las predicciones se registraron previamente. El mejor checkpoint se eligió sobre líneas retenidas. La versión `khm-pali-b5` continuó el entrenamiento (150.000 iteraciones, checkpoint en 125.700 elegido sobre 10.858 líneas retenidas) con 73.588 de las mismas líneas más 35.000 líneas generadas por ordenador con `text2image` a partir de la transcripción del transcriptor en tres tipografías jemer adicionales (Khmer OS Muol Pali y Khmer OS Metal Chrieng a 14 y 13 pt, 10.000 líneas cada una; Ang Taso a 12 pt, 15.000 líneas). Las imágenes de página usadas en el entrenamiento no se publican; el texto mecanografiado sí, en el dataset `siliconwat/khmer-tipitaka-transcription`.

## Capacidades

- Reconocimiento óptico de caracteres en escritura jemer para pāli y jemer, en la tipografía de la edición del Instituto Budista (1927-1969).
- Lectura de una línea impresa cada vez (modo `--psm 13` de Tesseract), con el diccionario del sistema y el de frecuencias desactivados (`load_system_dawg=0`, `load_freq_dawg=0`).
- Preservación de las lecturas camboyanas propias de la edición frente a la forma birmana (CST): en la prueba de sesgo, solo 2 de 48 lecturas camboyanas conocidas se convirtieron a la forma CST.
- Versión compacta (`khm-pali-int`, 0,4 MB) con precisión medida equivalente a la completa, apta para web.
- Ejecución en navegador mediante tesseract.js, sin subida de imágenes a un servidor.
- No incluye detección de líneas: el recorte de la página en líneas debe hacerse aparte (perfil horizontal de tinta; en la hoja jemer, donde las vocales apiladas hacen que las líneas se toquen, se parte una banda mucho más alta que el resto por su fila más fina).

## Casos de uso

- Digitalización del Tipiṭaka camboyano: el modelo convierte en texto las páginas escaneadas de la edición de Phnom Penh (1927-1969) línea a línea, con una mediana del 2,1 % de caracteres erróneos en pāli y del 2,3 % en jemer sobre volúmenes no vistos en entrenamiento, lo que permite reconstruir el corpus sin depender de modelos con licencias restrictivas.
- Preservación filológica de variantes camboyanas: al no haber visto nunca el texto CST, el modelo no "corrige" las lecturas propias de la edición hacia la forma birmana, algo crítico para ediciones críticas que deben documentar las diferencias entre tradiciones textuales.
- OCR en el navegador para investigadores: la versión compacta de 0,4 MB se carga con tesseract.js en `ocr.siliconwat.dev` y procesa un PDF, un escaneo o una foto sin enviar las imágenes a ningún servidor, útil para material con restricciones de difusión.
- Integración en pipelines de digitalización masiva: al ser un `.traineddata` estándar de Tesseract 5.5.2, se puede invocar desde scripts con `tesseract line.png - --tessdata-dir . -l khm-pali --psm 13` tras un recorte de líneas propio, encajando en flujos de procesamiento por lotes de colecciones enteras.
- Proyectos con requisitos de licencia permisiva: al estar en dominio público (CC0-1.0), puede incrustarse en productos, publicaciones o datasets comerciales sin obligaciones de atribución ni de compartición, a diferencia de la variante fina-ajustada `khmer-pali-ocr` (Apache-2.0).
- Lectura de otras impresiones con `khm-pali-b5`: para reimpresiones taiwanesas (2009-2014), comentarios pāli impresos o una impresión jemer de 2009, la versión B5 reduce el error respecto al modelo base (7,4 % / 10,1 % / 9,3 % / 5,9 % de caracteres erróneos en la versión compacta), aunque no alcanzó tres de los umbrales previstos.
- Investigación sobre OCR de escrituras de Asia sudoriental: el repositorio documenta reglas de evaluación fijadas antes del entrenamiento, páginas de test reservadas y una prueba específica de sesgo textual, lo que lo convierte en un caso reproducible para estudiar cómo evitar que un modelo "normalice" variantes de edición.

## Benchmarks y rendimiento

Medido el 2026-11-20 sobre páginas de cuatro volúmenes no vistos en entrenamiento (Vinaya vol. 13, Majjhima vol. 25, Aṅguttara vol. 45, Abhidhamma vol. 83), comparando con la transcripción manual del transcriptor:

| Metrica | Hoja pāli (80 páginas) | Hoja jemer (80 páginas) |
|---|---|---|
| Caracteres erróneos (mediana por página) | 2,1 % · versión compacta 2,0 % | 2,3 % · versión compacta 2,2 % |
| Palabras correctas (mediana por página) | 88 % | no disponible (el jemer no separa palabras con espacios) |
| Por volumen (13 · 25 · 45 · 83) | 4,1 % · 1,6 % · 2,2 % · 1,9 % | 3,2 % · 1,2 % · 2,9 % · 1,9 % |
| Lecturas camboyanas convertidas a forma CST | 2 de 48 | no disponible (ninguna fuente externa marca las grafías jemer de la edición) |

Rendimiento en otras impresiones (medido el 2026-11-24, versión compacta, mediana por página, caracteres erróneos; mismas páginas que B5): reimpresión de la edición tecleada en Taiwán (2009-2014) 7,4 % (pāli) y 10,1 % (jemer); comentarios pāli impresos 9,3 %; impresión jemer de 2009 5,9 %.

## Requisitos de hardware

- Inferencia en CPU: Tesseract es un motor de OCR clásico; no requiere GPU. La versión completa y la compacta (0,4 MB) se ejecutan en CPU de escritorio o portátil.
- GPU recomendadas: no aplica; no se ha publicado información sobre aceleración GPU.
- Cabida en GPU de consumo: no aplica (modelo de OCR sin requisitos de VRAM relevantes; el fichero compacto de 0,4 MB cabe en cualquier dispositivo, incluido un navegador).
- Opciones de despliegue: Tesseract 5.5.2 con `--tessdata-dir`; tesseract.js en navegador; cualquier entorno que admita ficheros `.traineddata`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Licencia | Enfoque | Rendimiento en la edición | Otras impresiones |
|---|---|---|---|---|
| `siliconwat/khmer-pali-ocr-cc0` (`khm-pali`) | CC0-1.0 | Tesseract desde cero, una tipografía | 2,1 % / 2,3 % caracteres erróneos (pāli / jemer) | 7,4 %-10,1 % |
| `siliconwat/khmer-pali-ocr-cc0` (`khm-pali-b5`) | CC0-1.0 | Tesseract desde cero + 35.000 líneas sintéticas en tres tipografías | no disponible en la información proporcionada | mejor que `khm-pali`; no alcanzó tres umbrales previstos |
| `siliconwat/khmer-pali-ocr` | Apache-2.0 | Fine-tuning, más preciso | más preciso que `khm-pali` según la model card | lee bien tres impresiones adicionales desde 2026-11-24 |
| OCR generalista de pāli/jemer | no disponible | modelos de propósito general con conocimiento de pāli | tiende a "corregir" lecturas camboyanas hacia CST | no disponible |

La comparativa se limita a los modelos citados en la información disponible; no se han publicado datos de otros motores OCR para esta edición.

## Limitaciones y advertencias

- `khm-pali` se entrenó con la tipografía de una sola edición y lee mal otras impresiones (7,4 %-10,1 % de caracteres erróneos en las pruebas); `khm-pali-b5` mejora ese aspecto.
- Las fotos tomadas con teléfono móvil no se han medido.
- El modelo aprendió de la mecanografía de una sola persona, incluidos algunos de sus hábitos (por ejemplo, ត donde la impresión tiene គ); conviene verificar la salida contra la impresión, como con cualquier transcripción.
- Las notas al pie (tipo menor) están infrarrepresentadas en el entrenamiento; los volúmenes de Vinaya son los más débiles (4,1 % de caracteres erróneos en pāli).
- La lectura de página completa sin un detector de líneas independiente no se ha medido.
- `khm-pali-b5` no cumplió tres de los umbrales fijados antes de su entrenamiento; la model card recomienda consultar la sección B5 antes de usarlo.
- Las imágenes de página usadas en el entrenamiento no se publican, lo que impide reproducir el entrenamiento completo.
- En jemer no hay separación entre palabras, por lo que la métrica de "palabras correctas" no es aplicable; la medida fiable es el porcentaje de caracteres erróneos.
- La licencia CC0-1.0 no impone restricciones de uso comercial, pero la exactitud del modelo no está garantizada para usos críticos sin verificación humana.

## Enlaces

- Repositorio del modelo: https://huggingface.co/siliconwat/khmer-pali-ocr-cc0
- Modelo alternativo fine-tuned (Apache-2.0): https://huggingface.co/siliconwat/khmer-pali-ocr
- Dataset de transcripción: https://huggingface.co/datasets/siliconwat/khmer-tipitaka-transcription
- Demo en navegador: https://ocr.siliconwat.dev
- tesseract.js: https://github.com/naptha/tesseract.js
- Tesseract (tesstrain): https://github.com/tesseract-ocr/tesstrain
