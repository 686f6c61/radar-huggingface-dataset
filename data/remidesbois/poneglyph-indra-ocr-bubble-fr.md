# Remidesbois/poneglyph-indra-ocr-bubble-fr

## Resumen

Poneglyph · Indra OCR — French One Piece bubble OCR es un ajuste fino de Indra OCR de Datalab, especializado en el reconocimiento de texto de bocadillos (speech bubbles) de manga One Piece en frances. Lo desarrolla Remidesbois como parte de la infraestructura del lector Poneglyph, que ejecuta OCR directamente en el navegador. El modelo resuelve un problema muy concreto: los OCR genericos rinden mal sobre bocadillos de manga en frances, y el ajuste fino reduce el error de caracteres de forma sustancial frente a la linea de produccion previa.

Tecnicamente son dos redes ONNX independientes heredadas de Indra OCR sin cambios estructurales: un detector de lineas de 390 kB y un reconocedor CTC de 5,0 MB. El reconocedor trabaja con ventanas de altura 32 y un factor de ventana de 3 (recorte a altura 96), token blank en el indice 0 y un vocabulario definido en el manifiesto. El contexto no aplica en el sentido de un LLM: el modelo procesa un recorte de bocadillo por pasada.

Su relevancia actual es practica: demuestra que un ajuste fino de apenas unos minutos sobre un OCR pequeno puede superar a una pipeline de produccion mas pesada (YOLO + PP-OCRv6) en precision y, sobre todo, en latencia (4,4 ms frente a 157,7 ms por bocadillo en CPU). Es un caso de estudio util para quien necesite OCR de dominio especifico desplegable en el navegador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Dos redes: detector de lineas (core/distance maps) + reconocedor CTC; estructura heredada de Indra OCR |
| Parametros totales | no disponible (no declarado en los ficheros publicos) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica; una pasada por bocadillo (reconocedor con `rec_height` 32, `rec_window` 3, altura de recorte 96) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | frances (fr) |
| Licencia | indra-ocr-openrail-m (etiquetada como `other` en Hugging Face) |
| Formato de pesos | ONNX (`indra_det_bubble.onnx`, 389.948 bytes; `indra_rec_bubble.onnx`, 5.042.161 bytes) + `browser_manifest.json` |

## Arquitectura y entrenamiento

La arquitectura es la de Indra OCR v1.1.0 sin modificaciones estructurales. El detector produce mapas de nucleo (core) y de distancia que se decodifican con `indra_ocr det_post.decode` para obtener cajas de linea, ordenadas por bandas de media linea y luego por coordenada x. El reconocedor es un CTC con altura de entrada 32, ventana 3 (las lineas se recortan como ventanas altas de altura 96) y token blank en el indice 0. La entrada del detector es un mapa de tinta (1 - gris/255) redimensionado a lado largo redondeado a 0,75 veces el del recorte y rellenado a multiplos de 32.

El entrenamiento se hizo sobre una NVIDIA RTX PRO 6000 Blackwell con AdamW, weight decay 0,01, schedule coseno y EMA 0,999. El reconocedor uso learning rate 3e-4, 300 pasos de warmup, batch 48 y se selecciono la epoca 27 de 40 (5,3 minutos de entrenamiento); aprendio de objetivos CTC de bocadillo completo con cajas de linea de YOLO (60 %) o de Indra (40 %), con jitter de cajas y aumentacion fotometrica. El detector uso learning rate 1e-3, 200 pasos de warmup, batch 32 y las 30 epocas (3,6 minutos), aprendiendo de pseudo-etiquetas de YOLO26n (confianza 0,10, NMS 0,75) y con jitter de escala de entrada entre 0,8 y 1,25 alrededor de 0,75. Los datos son recortes de bocadillo de referencia validados por Poneglyph (One Piece, frances): 9.256 de entrenamiento, 1.193 de validacion y 1.221 de test, con particion a nivel de pagina.

## Capacidades

- Reconocimiento de texto (OCR) sobre recortes de bocadillo de manga, en una sola pasada por bocadillo.
- Deteccion de lineas de texto dentro del bocadillo y ordenacion de lectura por bandas y coordenada x.
- Normalizacion posterior configurable: lexico aprendido de las etiquetas, espaciado de puntuacion francesa y sentence case, definidos en el manifiesto.
- Ejecucion en navegador mediante ONNX Runtime (implementacion de referencia en `frontend/src/lib/indraOcr.js`).
- Ejecucion en CPU con latencia muy baja (4,4 ms medianos por bocadillo con 4 hilos).
- Sin soporte de tool calling, agentes, razonamiento multi-paso, vision general ni audio: es un OCR de dominio especifico.
- Capacidad multilingue limitada al frances de este corpus.

## Casos de uso

- Lectura de manga en navegador: el modelo procesa cada bocadillo recortado en el cliente con ONNX Runtime y devuelve el texto en 4,4 ms medianos, lo que permite traduccion o busqueda sin enviar imagenes al servidor.
- Traduccion automatica de One Piece al vuelo: el texto reconocido alimenta un pipeline de traduccion frances a otro idioma; la precision del 0,690 % CER reduce los errores que arrastraria el traductor.
- Digitalizacion de colecciones privadas de manga: indexacion y busqueda full-text sobre paginas escaneadas, con particion por pagina para mantener la coherencia del corpus.
- Control de calidad editorial: comparar el texto OCR con el guion original para detectar erratas en reediciones, usando el modo exact match (88,53 %).
- Pipeline de bajo consumo en dispositivos modestos: al ser dos modelos de 390 kB y 5 MB, cabe en entornos con recursos limitados donde YOLO + PP-OCRv6 no es viable.
- Investigacion en OCR de dominio especifico: base reproducible para experimentar con ajuste fino de Indra OCR sobre otros idiomas o estilos de rotulacion.

## Benchmarks y rendimiento

Test sobre 1.221 bocadillos con particion a nivel de pagina (40.136 caracteres de referencia normalizados; 343 bocadillos cortos):

| Pipeline | CER | Exact match |
|---|---:|---:|
| A: lineas YOLO + PP-OCRv6 (linea base de produccion) | 0,902 % | 85,01 % |
| C: Indra det (ajustado) + Indra rec (ajustado) — esta release | 0,690 % | 88,53 % |
| B: lineas YOLO + Indra rec (ajustado) | 0,912 % | 87,80 % |
| C: Indra det (original) + Indra rec (ajustado) | 1,084 % | 85,83 % |

Comparado con produccion: 277 frente a 362 errores de caracter, diferencia de CER de -0,212 puntos (bootstrap pareado por pagina al 95 %: -0,414 a -0,005). Latencia mediana en CPU por bocadillo (4 hilos): 4,4 ms frente a 157,7 ms de YOLO + PP-OCRv6. La implementacion en navegador obtiene 0,693 % CER en el mismo test (1.219 de 1.221 textos identicos a la referencia en Python).

Lineas base zero-shot con Indra v1.1.0 original, mismo test:

| Pipeline | CER final | Exact match |
|---|---:|---:|
| B zero-shot: lineas YOLO + Indra rec v1.1.0 | 72,67 % | 3,11 % |
| C zero-shot: Indra det + rec v1.1.0 | 73,05 % | 2,70 % |
| indra_ocr 1.1.2 pipeline completo sobre el recorte | 101,04 % (505 salidas vacias) | 0 % |

Textos cortos (≤ 12 caracteres): CER de 4,37 % en produccion frente a 6,36 % en esta release. El autor advierte que el test no es ciego (las paginas se inspeccionaron en auditorias previas) y que las etiquetas del detector son pseudo-etiquetas de YOLO.

## Requisitos de hardware

- VRAM: no aplica en la practica; los modelos suman unos 5,4 MB en disco y la inferencia es en CPU por defecto.
- GPU: no se requieren. El entrenamiento se hizo en una RTX PRO 6000 Blackwell, pero la inferencia documentada es en CPU y en navegador.
- Cabe en cualquier GPU de consumo, e incluso en entornos sin GPU; el limite practico es la memoria del navegador o del proceso, no el modelo.
- Despliegue: ONNX Runtime (navegador y Python), con la implementacion de referencia `docker_scripts/eval_indra_ocr` y `frontend/src/lib/indraOcr.js`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia: 4,4 ms medianos por bocadillo en CPU con 4 hilos; 0,693 % CER en navegador. El throughput no se publica, pero a esa latencia permite decenas de bocadillos por segundo por nucleo.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | CER en el test | Licencia | Disponibilidad |
|---|---|---|---:|---:|---|---|
| Poneglyph Indra OCR bubble FR (este) | Detector + CTC ONNX | no disponible (5,4 MB en disco) | por bocadillo | 0,690 % | indra-ocr-openrail-m | Hugging Face |
| YOLO + PP-OCRv6 (linea base de produccion) | Detector + OCR | no disponible | por linea | 0,902 % | no disponible | pipeline interno de Poneglyph |
| Indra OCR v1.1.0 original (datalab-to) | Detector + CTC | no disponible | por linea | 72,67-73,05 % zero-shot en este dominio | indra-ocr-openrail-m | Hugging Face |

La comparacion con PP-OCRv6 no es completamente homogenea: la fila de PP-OCRv6 procede de la evaluacion de esta misma model card, mientras que su propia card reporta 363 errores / 0,9044 % en su propia ejecucion. No se dispone de otros OCR de manga en frances con resultados comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: solo bocadillos de One Piece en frances; no es un OCR general ni multilingue.
- Textos cortos (efectos de sonido, puntuacion aislada) rinden peor que PP-OCRv6: 6,36 % frente a 4,37 % de CER en cadenas de 12 caracteres o menos.
- El benchmark no es ciego: las paginas de test se inspeccionaron en auditorias anteriores y las etiquetas del detector son pseudo-etiquetas de YOLO, lo que puede inflar la precision reportada.
- Riesgo de alucinacion en el sentido de sustituciones o inserciones de caracteres, especialmente con rotulacion atipica o ruido en el recorte.
- El recuento de parametros no se declara en los ficheros publicos, lo que dificulta comparaciones de eficiencia a nivel de modelo.
- Licencia `indra-ocr-openrail-m` (etiquetada como `other`): es necesario revisar el fichero LICENSE antes de cualquier uso comercial; no se detallan aqui sus restricciones.
- Los datos de entrenamiento son privados y no se distribuyen, lo que limita la reproducibilidad completa del ajuste.
- Requiere respetar el preprocesado exacto (mapa de tinta, escala 0,75, relleno a multiplos de 32, recorte de lineas a altura 96) y las reglas de postprocesado del manifiesto para obtener los resultados publicados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Remidesbois/poneglyph-indra-ocr-bubble-fr
- Modelo base Indra OCR: https://huggingface.co/datalab-to/indra-ocr
- Informe de evaluacion: https://huggingface.co/Remidesbois/poneglyph-indra-ocr-bubble-fr/blob/main/metrics/evaluation_20261105.json
- Manifiesto del navegador: https://huggingface.co/Remidesbois/poneglyph-indra-ocr-bubble-fr/blob/main/onnx/browser_manifest.json
- Poneglyph: https://poneglyph.fr
- Modelo relacionado PP-OCRv6: https://huggingface.co/Remidesbois/poneglyph-ppocrv6-small-line-rec-fr
