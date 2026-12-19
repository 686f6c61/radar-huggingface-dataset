# Remidesbois/indra-ocr-poneglyph-bubble

## Resumen

Indra OCR Poneglyph Bubble es un fine-tune de Datalab's Indra OCR (version v1.1.0, revision base `a1283c4b42a273c09480ad50e71461daff50fcc7`) especializado en el reconocimiento de texto en bocadillos de manga en frances, concretamente de la obra One Piece. Lo desarrolla el autor Remidesbois para el proyecto Poneglyph (poneglyph.fr), donde se ejecuta directamente en el navegador mediante ONNX Runtime.

El modelo resuelve un problema muy concreto: la lectura automatica de texto en bocadillos de manga en frances con latencia muy baja en CPU. Frente al pipeline de produccion anterior (deteccion de lineas con YOLO + reconocimiento con PP-OCRv6), reduce el CER del 0,902 % al 0,690 % sobre 1.221 bocadillos de test con particion a nivel de pagina, y baja la latencia mediana por bocadillo en CPU de 4 hilos de 157,7 ms a 4,4 ms.

La relevancia del modelo radica en su enfoque: dos redes pequenas (detector de 390 kB y reconocedor CTC de 5,0 MB) que caben en un navegador y que superan a un pipeline OCR generico en un dominio muy especifico, a costa de perder rendimiento en textos muy cortos (efectos de sonido, puntuacion aislada).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de lineas (mapas core/distance) + reconocedor CTC, estructura heredada sin cambios de Indra OCR |
| Parametros totales | No disponible (el autor indica que el conteo no aparece en los archivos publicos) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de vision, sin contexto textual de entrada) |
| Tipos de cuantizacion | No disponible (el repo distribuye pesos ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | Frances (fr) |
| Licencia | indra-ocr-openrail-m (campo `license: other` con `license_name: indra-ocr-openrail-m`) |
| Formato de pesos | ONNX (`indra_det_bubble.onnx`, `indra_rec_bubble.onnx`, `browser_manifest.json`) |

Datos adicionales: detector de 389.948 bytes (SHA256 `064d4fa6639f25a3581798a43e9ea4cecd79f361e728270b8bf3b68357569803`) y reconocedor de 5.042.161 bytes (SHA256 `d9811067d9ae67fecef08e3da8a12a0871b4cf82ceaf7f784943f3f7d5148fa8`). El reconocedor usa `rec_height` 32 y `rec_window` 3 (ventanas altas x3, altura 96), token blank con id 0 y vocabulario en el manifest.

## Arquitectura y entrenamiento

La arquitectura se hereda sin cambios de Indra OCR: un detector de lineas pequeno que decodifica mapas core/distance mediante `indra_ocr det_post.decode`, y un reconocedor CTC con `rec_height` 32 y `rec_window` 3. El detector recibe un recorte de bocadillo escalado a 0,75 de su tamano; el reconocedor recibe las ventanas de cada linea concatenadas en una sola pasada por bocadillo. Si no se detecta ninguna linea, el recorte completo se trata como una unica linea.

El entrenamiento se hizo sobre una NVIDIA RTX PRO 6000 Blackwell con AdamW, weight decay 0,01, schedule coseno y EMA 0,999. El reconocedor uso learning rate 3e-4, 300 pasos de warmup, batch 48, epoca seleccionada 27 de 40 y 5,3 minutos de entrenamiento. El detector uso learning rate 1e-3, 200 pasos de warmup, batch 32, epoca seleccionada 30 de 30 y 3,6 minutos. El reconocedor aprendio de objetivos CTC de bocadillo completo usando cajas de linea de YOLO (60 %) o de Indra (40 %), con jitter de cajas y aumento fotometrico. El detector aprendio bandas core y distancias superior/inferior a partir de pseudo-etiquetas de YOLO26n (confianza 0,10, NMS 0,75). Se excluyeron bocadillos sin lineas YOLO y 28 omisiones revisadas. El jitter de escala del detector se aplico entre 0,8 y 1,25 alrededor de 0,75.

El dataset son recortes de bocadillos de referencia validados por Poneglyph (One Piece, frances), con particiones a nivel de pagina de dataset-v5: 9.256 bocadillos de entrenamiento, 1.193 de validacion y 1.221 de test (40.136 caracteres de referencia normalizados en test; 343 bocadillos cortos). Los datos privados no se distribuyen.

## Capacidades

- Reconocimiento de texto en bocadillos de manga en frances a partir de un recorte en escala de grises.
- Deteccion de lineas de texto dentro del bocadillo (mapas core/distance) y ordenacion por bandas de media linea y luego por x.
- Reconocimiento CTC en una sola pasada por bocadillo, concatenando ventanas de linea.
- Postprocesado integrado en el manifest: lexico de etiquetas de entrenamiento, espaciado de puntuacion francesa y capitalizacion de frase.
- Ejecucion en navegador via ONNX Runtime (implementacion en `frontend/src/lib/indraOcr.js` de Poneglyph).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso, vision general ni audio; es un modelo estrictamente OCR de dominio.

## Casos de uso

- Lectura de manga en navegador: el modelo procesa cada bocadillo recortado en cliente con ONNX Runtime, con 0,693 % CER en la implementacion de navegador (1.219/1.221 textos identicos a la referencia Python), lo que permite traduccion o accesibilidad sin enviar imagenes a un servidor.
- Digitalizacion de volumenes de One Piece en frances: aplicar el pipeline sobre paginas completas con deteccion previa de bocadillos y obtener texto con 88,53 % de exact match y 0,690 % CER, suficiente para indexacion y busqueda full-text.
- Traduccion automatica asistida de manga: el texto reconocido alimenta un traductor; la baja latencia (4,4 ms por bocadillo en CPU de 4 hilos) permite procesar paginas completas de forma interactiva.
- Accesibilidad para lectores con discapacidad visual: generacion de texto para lectores de pantalla en tiempo real sobre la pagina de manga, con latencia despreciable frente a los 157,7 ms del pipeline anterior.
- Archivado y catalogacion de colecciones: extraccion masiva de dialogos para construir bases de datos de personajes, capitulos y frases, aprovechando el lexico y las reglas de postprocesado del manifest.
- Control de calidad editorial: comparar el texto OCR con el guion original para detectar erratas o diferencias de edicion en publicaciones francesas.
- Integracion en pipelines de vision por computador: el detector y el reconocedor son dos ONNX independientes que pueden encadenarse con cualquier detector de bocadillos externo (por ejemplo, YOLO) sin reentrenar.

## Benchmarks y rendimiento

Test sobre 1.221 bocadillos con particion a nivel de pagina:

| Pipeline | CER | Exact match |
|---|---:|---:|
| A: YOLO lines + PP-OCRv6 (linea base de produccion) | 0,902 % | 85,01 % |
| C: Indra det (fine-tuned) + Indra rec (fine-tuned) - esta release | 0,690 % | 88,53 % |
| B: YOLO lines + Indra rec (fine-tuned) | 0,912 % | 87,80 % |
| C: Indra det (original) + Indra rec (fine-tuned) | 1,084 % | 85,83 % |

Baselines zero-shot con Indra v1.1.0 original, mismo conjunto de test:

| Pipeline | CER final | Exact match |
|---|---:|---:|
| B zero-shot: YOLO lines + Indra rec v1.1.0 | 72,67 % | 3,11 % |
| C zero-shot: Indra det + rec v1.1.0 | 73,05 % | 2,70 % |
| indra_ocr 1.1.2 pipeline completo sobre el recorte | 101,04 % (505 salidas vacias) | 0 % |

Otros datos: esta release frente a produccion supone 277 frente a 362 errores de caracter, diferencia de CER de -0,212 puntos (bootstrap pareado por pagina al 95 %: -0,414 a -0,005). Latencia mediana en CPU de 4 hilos: 4,4 ms por bocadillo frente a 157,7 ms de YOLO + PP-OCRv6. En textos cortos (≤ 12 caracteres) el CER de test es 6,36 % frente al 4,37 % de produccion. La implementacion de navegador obtiene 0,693 % CER. La seleccion se hizo solo sobre validacion (configuracion seleccionada: det + rec fine-tuned, 300 errores / 0,788 % CER sobre 1.193 bocadillos); las paginas de test se inspeccionaron en auditorias previas, por lo que no es un benchmark ciego y las etiquetas del detector son pseudo-etiquetas de YOLO.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; los pesos ONNX suman unos 5,4 MB, por lo que cabe en cualquier GPU consumer y en CPU.
- GPU recomendadas: no se especifican; el modelo esta pensado para ejecucion en CPU y en navegador. El entrenamiento se hizo en una NVIDIA RTX PRO 6000 Blackwell.
- Cabe en GPU consumer: si, con margen amplio, aunque el caso de uso principal es CPU y navegador.
- Opciones de despliegue: ONNX Runtime (Python y navegador), con la implementacion de referencia en `docker_scripts/eval_indra_ocr` y `frontend/src/lib/indraOcr.js` del repositorio Poneglyph. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 4,4 ms de mediana por bocadillo en CPU de 4 hilos; 0,693 % CER en navegador con ONNX Runtime.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en este test | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Indra OCR Poneglyph Bubble (esta release) | No disponible (pesos ONNX de 390 kB + 5,0 MB) | No aplica | 0,690 % CER, 88,53 % exact match | indra-ocr-openrail-m | Hugging Face, ONNX |
| YOLO lines + PP-OCRv6 (linea base de produccion) | No disponible | No aplica | 0,902 % CER, 85,01 % exact match | No disponible | Pipeline de produccion Poneglyph |
| Indra OCR v1.1.0 original (zero-shot) | No disponible | No aplica | 72,67-73,05 % CER en este dominio | indra-ocr-openrail-m | Hugging Face (datalab-to/indra-ocr) |
| YOLO lines + Indra rec fine-tuned | No disponible | No aplica | 0,912 % CER, 87,80 % exact match | indra-ocr-openrail-m | Variante interna de la evaluacion |

## Limitaciones y advertencias

- Dominio muy restringido: solo bocadillos de manga en frances de One Piece; no se ha validado en otros generos, idiomas ni formatos de texto.
- El zero-shot de Indra v1.1.0 no transfiere a este dominio (CER superior al 70 %), por lo que el fine-tune es imprescindible.
- Textos cortos (efectos de sonido, puntuacion aislada) rinden peor que PP-OCRv6: 6,36 % CER frente a 4,37 % en cadenas de 12 caracteres o menos.
- El benchmark no es ciego: las paginas de test se inspeccionaron en auditorias previas y las etiquetas del detector son pseudo-etiquetas de YOLO26n, no anotaciones humanas.
- El conteo de parametros no esta publicado, lo que dificulta comparaciones formales de eficiencia.
- La licencia `indra-ocr-openrail-m` es de tipo OpenRAIL con restricciones de uso; hay que revisar el archivo LICENSE antes de un uso comercial.
- El modelo no realiza deteccion de bocadillos en la pagina: requiere un recorte previo del bocadillo.
- El postprocesado depende del lexico y las reglas del manifest; cambios en ese archivo alteran la salida.
- Los datos de entrenamiento son privados y no se distribuyen, lo que limita la reproducibilidad completa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/indra-ocr-poneglyph-bubble
- Modelo base: https://huggingface.co/datalab-to/indra-ocr
- Proyecto Poneglyph: https://poneglyph.fr
- Informe de evaluacion: https://huggingface.co/Remidesbois/poneglyph-indra-ocr-bubble-fr/blob/main/metrics/evaluation_20261105.json
- Manifest del navegador: https://huggingface.co/Remidesbois/poneglyph-indra-ocr-bubble-fr/blob/main/onnx/browser_manifest.json
- Tarjeta de PP-OCRv6 de referencia: https://huggingface.co/Remidesbois/poneglyph-ppocrv6-small-line-rec-fr
