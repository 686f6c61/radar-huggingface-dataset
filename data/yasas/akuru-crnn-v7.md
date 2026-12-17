# yasas/akuru-crnn-v7

## Resumen

akuru-crnn-v7 es un sistema de OCR para texto impreso en cingalés (sinhala), inglés y tamil, desarrollado por el usuario yasas. No es un modelo de lenguaje, sino un par de redes neuronales pequenas que trabajan juntas: un detector de lineas de texto (10,1 M de parametros) y un lector CRNN con decodificacion CTC (5,0 M de parametros). El objetivo es ejecutar OCR completamente offline en un telefono, con pesos convertidos a Core ML para iOS 17+.

El modelo es la evolucion de akuru-crnn-v4, que solo cubria cingalés e inglés. La version v7 anade tamil, un detector nuevo capaz de localizar lineas inclinadas y curvas, y mejoras notables en carteles decorados (CER del 22,3 % al 11,4 %) y en lineas fotograficas en inglés (del 10,30 % al 7,57 %). El repositorio ocupa 0,1 GB y se distribuye bajo licencia CC BY 4.0.

Su relevancia radica en la combinacion de tamano reducido (el lector cuantizado en int8 ocupa 5,1 MB), soporte de tres sistemas de escritura poco cubiertos por los OCR comerciales y un pipeline completo de deteccion y reconocimiento pensado para dispositivos moviles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Detector de lineas (CNN) + lector CRNN con CTC |
| Parametros totales | 15,1 M (10,1 M detector + 5,0 M lector) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision; entrada de lector 48 x W, W = 320, 640 o 960 px) |
| Tipos de cuantizacion | float32 (PyTorch), fp16 e int8 (Core ML) |
| Idiomas soportados | cingalés (si), inglés (en), tamil (ta) |
| Licencia | CC BY 4.0 |
| Formato de pesos | safetensors (float32), mlpackage (Core ML fp16 e int8) |

## Arquitectura y entrenamiento

El sistema consta de dos redes. El detector, de 10,1 M de parametros, recibe una imagen RGB de tamano configurable y produce cinco mapas a resolucion H/4 x W/4: puntuacion de texto (logit), distancia logaritmica a los bordes superior e inferior de la linea en unidades de 16 px y direccion de lectura (x, y). El lector es una CRNN de 5,0 M de parametros con decodificacion CTC greedy; recibe una linea en escala de grises normalizada a 48 px de alto y devuelve logits de forma (1, W/4, 248), donde la clase 0 es el blank de CTC y el resto corresponde a caracteres Unicode en NFC definidos en `charset.json`. El repositorio incluye codigo de referencia en `akuru/` para preprocesado, decodificacion y enderezado de lineas curvas (`ribbons.py`).

El lector se ajusto (fine-tuning) a partir de versiones anteriores con lineas sinteticas en los tres alfabetos renderizadas con HarfBuzz y WebKit con ruido intenso, lineas recortadas de carteles y documentos sinteticos, y 186.041 lineas impresas reales del dataset `pathnirvana/sinhala-pali-ocr-lines` (CC BY 4.0), que incluye las leyes de Sri Lanka de `avishadilhara/sinhala-ocr-lk-acts-1010`. El detector se entreno desde cero con 44.683 paginas sinteticas de carteles y documentos, algunas curvadas en arcos, circulos y ondas, usando 3.906 fotos de COCO val2017 como fondos y como ejemplos sin texto. Los textos sinteticos provienen de las Wikipedias en cingalés, tamil e inglés simple, CC-100, FineWeb-2 y noticias en cingalés.

## Capacidades

- Reconocimiento de texto impreso en cingalés, inglés y tamil, con salida en Unicode NFC.
- Deteccion de lineas de texto completas, incluidas lineas inclinadas y curvas (estas ultimas mediante el modulo de enderezado `ribbons.py`).
- Procesamiento de fotos, escaneos, capturas de pantalla y carteles decorados.
- Salida con puntuacion de confianza por linea.
- Ejecucion offline en dispositivo: pesos Core ML para iOS 17+ en fp16 e int8.
- API Python de alto nivel (`ocr.read_page`, `ocr.read_line`) y codigo de preprocesado y decodificacion incluido.
- No soporta escritura manual, tool calling, agentes ni generacion de texto libre.

## Casos de uso

- Digitalizacion de documentos legales en Sri Lanka: el modelo alcanza un CER del 4,45 % en paginas de leyes de Sri Lanka con lineas detectadas por Apple Vision, lo que permite indexar y buscar texto de boletines oficiales escaneados.
- Lectura de carteles y letras de canciones decoradas: el detector nuevo reduce el CER del 22,3 % al 11,4 % en carteles cingaleses con tipografia decorada, un caso frecuente en fotos de eventos y material promocional.
- OCR en aplicaciones iOS sin conexion: los paquetes Core ML (5,1 MB el lector int8 y 10,2 MB el detector int8) permiten integrar lectura de texto en apps moviles sin enviar imagenes a la nube, con una perdida de precision minima (99,2 % de texto identico frente a PyTorch).
- Extraccion de texto de fotos de libros y apuntes en cingalés e inglés: CER del 3,67 % en lineas de fotos y hojas de letras en cingalés y del 7,57 % en lineas fotograficas en inglés.
- Procesamiento de documentos tamil modernos: CER del 5,68 % en bloques de texto tamil de Indic OCR Bench y del 5,05 % en el conjunto de palabras Mozhi, adecuado para digitalizar prensa y libros tamil contemporaneos.
- Pipeline de digitalizacion masiva con deteccion externa: el lector puede combinarse con detectores como Apple Vision (CER del 2,14 % en bloques en inglés de Indic OCR Bench), lo que sirve para procesar lotes de escaneos en servidor con Python.
- Accesibilidad en movil: lectura en voz alta de carteles y menus en cingalés, inglés o tamil para usuarios con discapacidad visual, aprovechando el reducido consumo de memoria de los modelos cuantizados.

## Benchmarks y rendimiento

CER sobre imagenes reales tras normalizacion NFC (menor es mejor):

| Conjunto de prueba | akuru-crnn-v4 | akuru-crnn-v7 |
|---|---|---|
| 9 carteles decorados en cingalés (154 lineas), detectadas y leidas | 22,3 % | 11,4 % |
| Lineas de fotos y hojas de letras, cingalés (148) | 3,74 % | 3,67 % |
| Lineas de fotos, inglés (88) | 10,30 % | 7,57 % |
| Lineas impresas de libros cingaleses no vistos (12.368) | 1,50 % | 1,51 % |
| Leyes de Sri Lanka, paginas de test (202), lineas de Apple Vision | 4,48 % | 4,45 % |
| Bloques de texto en inglés, Indic OCR Bench (299), lineas de Apple Vision | 3,10 % | 2,14 % |
| Bloques de texto tamil, Indic OCR Bench, impresion moderna (imagenes 000-198), lineas de Apple Vision | no disponible | 5,68 % |
| Palabras tamil, conjunto de test Mozhi (9.944) | no disponible | 5,05 % |

Paridad entre PyTorch y Core ML (medida en un Mac):

| Metrica | PyTorch | Core ML fp16 | Core ML int8 |
|---|---|---|---|
| Lector: mismo texto, 243 lineas de fotos | - | 99,6 % | 99,2 % |
| Lector: CER en las mismas lineas | 5,16 % | 5,16 % | 5,17 % |
| Detector: lineas encontradas completas, 9 carteles | 152 de 154 | 153 de 154 | 153 de 154 |

## Requisitos de hardware

- Inferencia en CPU: los pesos PyTorch en float32 suman unos 15,1 M de parametros (aproximadamente 60 MB), ejecutables en cualquier CPU moderna sin GPU.
- Core ML en iOS 17+: lector fp16 de 10,1 MB o int8 de 5,1 MB; detector fp16 de 20,2 MB o int8 de 10,2 MB. Cabe holgadamente en cualquier iPhone compatible con iOS 17.
- GPU dedicada: no es necesaria; el modelo es lo bastante pequeno para ejecutarse en CPU o en la NPU del movil.
- Despliegue: PyTorch (con `torch`, `numpy`, `opencv-python` y `safetensors`), Core ML para iOS. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de vision de este tipo.
- Latencia y throughput: la velocidad en iPhone no se ha medido todavia; no hay datos publicados de latencia en otras plataformas.

## Comparativa con modelos similares

No se han publicado comparativas con otros modelos de OCR en la informacion disponible. Como referencia interna, el propio autor compara con akuru-crnn-v4 (solo cingalés e inglés, sin detector de lineas curvas): v7 mejora el CER en carteles decorados (11,4 % frente a 22,3 %), en lineas fotograficas en inglés (7,57 % frente a 10,30 %) y anade tamil, con un rendimiento practicamente identico en libros impresos (1,51 % frente a 1,50 %).

## Limitaciones y advertencias

- Solo texto impreso: no reconoce escritura manual.
- La tipografia decorada sigue siendo dificil: solo el 28 % de las lineas de carteles se leen sin ningun error.
- Las lineas curvas solo se han probado en carteles curvados por codigo (CER del 21,8 %), no en impresion curva real.
- Mezcla ocasional de alfabetos: algunas lineas poco claras en cingalés o inglés salen con letras tamil.
- Tamil solo en impresion moderna: los libros antiguos sin pulli (punto) se leen mal y no hay pruebas en fotos tamil.
- Las mayusculas en rotulos se leen a veces como minusculas.
- Los textos de los carteles de prueba fueron tecleados por un asistente de IA y no han sido revisados por una segunda persona.
- La licencia CC BY 4.0 permite uso comercial pero exige atribucion a Path Nirvana, avishadilhara, los contribuyentes de Wikipedia, CC-100, FineWeb-2, el dataset COCO y los creadores de las fuentes abiertas.
- La velocidad de inferencia en iPhone no esta medida, por lo que no hay garantias de latencia en produccion movil.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yasas/akuru-crnn-v7
- Version anterior: https://huggingface.co/yasas/akuru-crnn-v4
- Dataset de lineas de entrenamiento: https://huggingface.co/datasets/pathnirvana/sinhala-pali-ocr-lines
- Dataset de leyes de Sri Lanka: https://huggingface.co/datasets/avishadilhara/sinhala-ocr-lk-acts-1010
