# oneryalcin/ui-controls-rfdetr

## Resumen

ui-controls-rfdetr es un detector de objetos basado en RF-DETR-Medium, afinado por el usuario oneryalcin para localizar y clasificar los elementos visuales de capturas de pantalla de paginas web. El modelo resuelve un problema concreto en el ambito de los agentes de computer-use: convertir una imagen de una pagina en una lista estructurada de controles interactivos (iconos, enlaces, botones, campos de entrada) y contenido no interactivo (texto e imagenes), de modo que un sistema automatico pueda decidir donde hacer clic o donde leer.

Se trata de un fine-tuning ligero: 33 minutos de entrenamiento en una sola GPU sobre 1.274 capturas etiquetadas de forma automatica a partir de la estructura del DOM, no dibujadas a mano. El resultado es un checkpoint de 142 MB que detecta cinco clases con una resolucion de entrada de 1.280 px. La relevancia actual reside en que los pipelines de agentes que operan navegadores necesitan un componente de percepcion barato y rapido, y este modelo ofrece una alternativa compacta a detectores genericos de UI con licencia Apache 2.0.

El modelo se publica como checkpoint de PyTorch Lightning para la libreria rfdetr (version 1.12.1) y esta pensado exclusivamente para paginas web a 1440x900 y escala 1. No es un modelo de lenguaje ni un modelo multimodal generativo: es un detector puro de cajas y clases, sin capacidad de razonamiento ni de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RF-DETR-Medium (transformer detector basado en DETR con backbone convolucional, segun la familia RF-DETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible (solo se publica checkpoint PyTorch en .pth) |
| Idiomas soportados | no disponible (el modelo no procesa texto de forma nativa; las clases son independientes del idioma de la pagina) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch Lightning checkpoint (.pth, pickle) |
| Resolucion de entrada | 1280 px |
| Numero de clases | 5 (icon, text_control, input, text, image) |
| Tamano del repositorio | 0,3 GB |
| Libreria | rfdetr 1.12.1 |
| Pipeline | object-detection |

## Arquitectura y entrenamiento

El modelo parte de los pesos de RF-DETR-Medium, un detector de la familia DETR (transformer con asignacion de consultas y decodificador set-prediction) que en esta variante se presenta en tamano "Medium". El autor no detalla en la model card la composicion interna del backbone ni el numero de parametros; unicamente indica que se trata de la misma red que la primera version publicada, con la diferencia de que ahora predice cinco clases en lugar de tres. La resolucion de inferencia es de 1.280 px, lo que condiciona el coste computacional y la capacidad de detectar elementos pequenos.

El entrenamiento consistio en un unico run de 33 minutos sobre una GPU, con 1.274 capturas de pantalla cuyas etiquetas se derivaron automaticamente de la estructura de la pagina (DOM), no de anotacion manual. El dataset asociado es oneryalcin/ui-controls-web. No se menciona en la informacion disponible el uso de RLHF, DPO ni tecnicas de alineacion, algo esperable en un detector de objetos. Tampoco se especifica el numero de tokens ni una composicion detallada del dataset mas alla del recuento de imagenes y del origen automatico de las etiquetas. La model card advierte de que las clases son heuristicas y de que solo hubo un run de entrenamiento, con los umbrales comparados sobre las mismas paginas de test.

## Capacidades

- Deteccion de objetos en capturas de pantalla de paginas web con cinco clases: icon, text_control, input, text e image.
- Localizacion de controles clicables (iconos, enlaces y botones con texto, campos de entrada) mediante cajas delimitadoras con puntuacion de confianza.
- Distincion entre controles interactivos y contenido no interactivo (parrafos, titulos, etiquetas e imagenes).
- Salida compatible con el API de rfdetr: cajas xyxy, class_id y confidence, lista para postprocesado.
- Ajuste de sensibilidad mediante umbral de confianza (recomendado 0.2; 0.1 o 0.05 para obtener mas cajas).
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni generacion de texto: es exclusivamente un detector visual.
- No tiene capacidades multilingues en sentido estricto; la clasificacion depende de la apariencia visual, no del idioma del contenido.

## Casos de uso

- Agentes de computer-use sobre navegador: el detector alimenta un pipeline que identifica los controles clicables de una captura y permite a un agente decidir donde pulsar. La model card reporta 51/62 objetivos resueltos a umbral 0.2 y 54/62 a 0.1 en una prueba de "encontrar el control para este objetivo" sobre cinco sitios.
- Automatizacion de pruebas de interfaz (E2E): localizar botones, enlaces y campos de formulario en capturas para generar selectores o verificar que los elementos esperados aparecen en la pagina.
- Extraccion de estructura de paginas para RAG o scraping visual: separar bloques de texto e imagenes de los controles permite segmentar el contenido de una captura sin acceso al DOM.
- Moderacion y auditoria de interfaces: detectar si una pagina muestra controles ocultos, enlaces enganosos o elementos interactivos no declarados comparando la captura con el arbol de accesibilidad.
- Asistencia a la accesibilidad: generar mapas de elementos interactivos a partir de capturas para herramientas que asisten a usuarios con dificultades motoras o visuales.
- Preprocesado para modelos multimodales: reducir la imagen a regiones de interes (texto, imagenes, controles) antes de pasarla a un VLM, ahorrando tokens y coste de inferencia.
- Monitorizacion de cambios en UI: comparar las detecciones entre versiones de una pagina para detectar regresiones visuales en despliegues.

## Benchmarks y rendimiento

La model card presenta resultados sobre 52 capturas de 11 sitios no vistos en entrenamiento, a 1440x900, con 2.866 etiquetas (1.911 controles clicables). Una etiqueta se considera encontrada si una caja la solapa con IoU >= 0,5 o si los centros caen dentro del otro.

| Metrica (umbral 0,2) | UI-DETR-1 | Primera version (3 clases) | Este modelo |
|---|---|---|---|
| Controles clicables encontrados por caja de cualquier clase | 87,1% | 91,5% | 94,5% |
| Controles clicables encontrados solo por las tres clases de control | no disponible | 91,5% (3.284 cajas) | 90,9% (3.221 cajas) |
| Iconos clicables pequenos encontrados | 57/67 | 56/67 | 56/67 |
| Enlaces de texto pequenos encontrados | 262/283 | 171/283 | 221/283 |
| Todas las etiquetas encontradas (texto e imagenes incluidos) | 89,4% | no entrenado para ello | 93,9% |
| Cajas generadas en las 52 paginas | 5.793 | 3.284 | 4.571 |
| Cajas que coinciden con una etiqueta | 71% | no disponible | 78% |
| Clases | una | tres | cinco |
| Pesos | 535 MB | 142 MB | 142 MB |

Datos adicionales reportados: clase correcta para el 89,6% de todas las etiquetas a umbral 0,2 (texto plano 809 de 881, controles de texto grandes 836 de 872); 96,5% de etiquetas encontradas a umbral 0,1 (7.643 cajas) y 97,0% a 0,05 (12.188 cajas). En velocidad, la primera version tardaba 0,30 s por imagen en un portatil Apple M-series frente a 0,57 s de UI-DETR-1; esta version no se volvio a medir. No se han publicado resultados de benchmarks estandar (COCO, MMLU, HumanEval) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el checkpoint ocupa 142 MB y la resolucion de entrada es 1.280 px, por lo que se espera un consumo moderado, apto para GPU de consumo, aunque la cifra exacta no se publica.
- GPU recomendadas: no especificadas en la model card. Por tamano del checkpoint y resolucion, cabe razonablemente en GPU consumer (RTX 3060 en adelante) y en GPU de datacenter (A100, H100) para lotes grandes.
- Cabe en GPU consumer: si, segun el tamano del checkpoint (142 MB) y la resolucion de 1.280 px; no se confirma una cifra de VRAM concreta.
- Opciones de despliegue: libreria rfdetr (pip install rfdetr), con el API RFDETRMedium. No se mencionan exportaciones a ONNX, TensorRT ni integraciones con vLLM, llama.cpp, Ollama o TGI, que no aplican a un detector visual.
- Latencia y throughput: 0,30 s por imagen en un portatil Apple M-series para la primera version (misma red); esta version no fue cronometrada de nuevo. No hay datos de throughput por lotes.

## Comparativa con modelos similares

| Modelo | Parametros / pesos | Contexto / resolucion | Rendimiento (controles clicables) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ui-controls-rfdetr (este) | 142 MB, 5 clases | 1280 px | 94,5% (cualquier clase), 90,9% (solo clases de control) | Apache 2.0 | Hugging Face |
| Primera version (3 clases) | 142 MB, 3 clases | 1280 px | 91,5% | Apache 2.0 | Historial del mismo repo |
| UI-DETR-1 (racineai) | 535 MB, 1 clase | no disponible | 87,1% | no disponible en la informacion | Hugging Face |

La comparativa se limita a estos tres modelos porque son los que aparecen en la model card. No se dispone de datos de otros detectores de UI comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Solo probado en paginas web a 1440x900 y escala 1; no se ha evaluado en aplicaciones de escritorio nativas, moviles ni otras resoluciones.
- Confusion entre enlaces y texto plano: de 283 enlaces de texto pequenos, 221 se detectan pero solo 171 se clasifican como text_control; el resto suele salir como text. Un enlace y un texto normal a menudo son visualmente identicos.
- Puntos debiles: pictogramas pequenos no clicables (3 de 26 encontrados) y clase image (26 de 41 con la clase correcta, con solo 382 etiquetas de entrenamiento).
- Sin mejora en clic end-to-end: en la prueba de 62 objetivos, este modelo obtiene 51/62 a umbral 0,2 y 54/62 a 0,1, frente a 54/62 de la primera version y 55/62 de UI-DETR-1. Para ese uso, el umbral 0,1 es mejor.
- Las etiquetas del dataset son automaticas y las clases son heuristicas; los errores de etiquetado se propagan al modelo.
- Un solo run de entrenamiento, con los umbrales comparados sobre las mismas paginas de test, lo que introduce riesgo de sobreajuste a la seleccion de umbral.
- Riesgo de alucinacion en sentido figurado: el modelo puede generar cajas sobre regiones sin control real o clasificar mal elementos por su apariencia; no hay mecanismo de calibracion mas alla del umbral.
- Licencia Apache 2.0, igual que los pesos RF-DETR-Medium de partida, por lo que el uso comercial esta permitido con las obligaciones habituales de atribucion.
- El archivo es un checkpoint de PyTorch Lightning (pickle); cargarlo implica ejecutar codigo de deserializacion, con el riesgo de seguridad asociado a ficheros pickle de origen no verificado.
- La version de rfdetr debe ser 1.12.1 para garantizar compatibilidad con el checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oneryalcin/ui-controls-rfdetr
- Dataset: https://huggingface.co/datasets/oneryalcin/ui-controls-web
- Modelo comparado UI-DETR-1: https://huggingface.co/racineai/UI-DETR-1
- Libreria rfdetr (referenciada en la model card mediante pip install rfdetr): no disponible como enlace directo en la informacion proporcionada
