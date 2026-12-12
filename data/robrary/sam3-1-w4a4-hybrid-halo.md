# robrary/sam3.1-w4a4-hybrid-halo

## Resumen

sam3.1-w4a4-hybrid-halo es una distribucion de pesos cuantizados del modelo Segment Anything Model 3.1 de Meta (facebook/sam3.1), publicada por el usuario robrary. No se trata de un modelo de lenguaje ni de un modelo fundacional nuevo, sino de un conjunto de pesos en safetensors optimizados para inferencia de segmentacion de imagenes y video sobre hardware AMD Strix Halo (Ryzen AI MAX+ 395 / Radeon 8060S, arquitectura gfx1151). La cuantizacion aplicada es ConvRot W4A4: pesos y activaciones en INT4 con rotacion Hadamard regular y escalado por grupo calibrado por MSE, manteniendo en FP16 las cabezas y los cuellos FPN para preservar la calidad de las mascaras.

El paquete incluye seis ficheros de pesos: cuatro variantes del backbone de vision (W4A4 puro con grupo 64 y 128, e hibridas que mantienen en FP16 los bloques de atencion global 7, 15, 23 y 31), el decodificador PVS en FP16 (segmentacion por clics y cajas) y el modulo PCS en FP16 (segmentacion por prompt de texto con encoder CLIP y DETR). El repositorio ocupa 2,0 GB y esta pensado para el servicio de inferencia independiente therobrary/sam31-halo, escrito en Rust con kernels HIP personalizados.

Su relevancia es practica: demuestra que un modelo de segmentacion de gran tamano puede ejecutarse de forma interactiva en una APU consumer con memoria unificada, con latencias de decenas de milisegundos por clic y una fidelidad de mascara superior al 98 % de IoU respecto a la referencia FP16 en PyTorch. Es un artefacto de despliegue, no una investigacion nueva sobre el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SAM 3.1 (ViT de vision + decodificadores PVS y PCS con encoder de texto CLIP y DETR) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (tokenizer CLIP con context_length = 32 para prompts de texto) |
| Tipos de cuantizacion | W4A4 (INT4 con signo, grupo 64 y grupo 128), hibrida W4A4 + FP16 en atencion global; cabezas PVS/PCS en FP16 |
| Idiomas soportados | no disponible (prompts de texto via CLIP; el modelo base no declara lista de idiomas) |
| Licencia | SAM License (license_name: sam-license, license: other) |
| Formato de pesos | safetensors (INT4 empaquetado 2 elementos por uint8 + escalas float16; FP16 para cabezas) |

## Arquitectura y entrenamiento

El modelo base facebook/sam3.1 es un segmentador promptable con backbone ViT de 32 bloques y dos cabezas: PVS (Promptable Visual Segmentation, con clics y cajas) y PCS (Promptable Concept Segmentation, con prompts de texto mediante CLIP y un decoder tipo DETR). Esta distribucion no reentrena el modelo: aplica cuantizacion post-entrenamiento sobre los pesos originales. En el backbone de vision, cada capa lineal se transforma con una Hadamard regular de Sylvester normalizada (W_rot = W @ H) y se cuantiza a INT4 con signo en el rango [-8, 7], empaquetado dos valores por uint8 y con escalas float16 por grupo de 64 o 128 caracteristicas de entrada. El escalado se calibra por busqueda en rejilla MSE sobre el rango 0,75 a 1,00.

Las activaciones se cuantizan en linea con una transformada Hadamard por bloques a lo largo de la dimension K y escalado simetrico dinamico por grupo de tokens (scale = absmax / 7,0, con recorte a [-8, 7]). Las variantes hibridas dejan en FP16 los bloques de atencion global 7, 15, 23 y 31, lo que reduce a 112 las capas lineales cuantizadas frente a 128 en la variante pura. Los cuellos FPN duales, el decodificador PVS y los decodificadores de texto, DETR y pixel de PCS se mantienen en float16 para conservar la calidad en mascaras multiobjeto y bordes finos. No se documenta en la informacion disponible ningun proceso de RLHF, DPO ni datos de entrenamiento adicionales.

## Capacidades

- Segmentacion de imagenes guiada por clics y cajas (PVS), con refinamiento iterativo de la mascara.
- Segmentacion guiada por texto (PCS): deteccion y mascara de conceptos descritos en lenguaje natural mediante encoder CLIP y decoder DETR.
- Segmentacion multiobjeto y de bordes finos, preservada al mantener en FP16 los cuellos FPN y los decodificadores.
- Procesamiento de imagenes de alta resolucion: se han medido 1800x1200, 2K (2560x1707) y 4K (3840x2563).
- Soporte de video segun las etiquetas del repositorio (sam3_video), heredado del modelo base.
- Servicio REST y WebSocket con sesiones multipart para subida de imagen y prompt interactivo.
- No es un modelo generativo de texto: no produce lenguaje, no hace razonamiento simbolico ni tool calling.

## Casos de uso

- Edicion fotografica asistida: el modelo permite seleccionar objetos con un clic o una caja y devolver la mascara a resolucion completa en torno a 10,86 ms sin filtro y 22,8 ms con filtro guiado a 4K, lo que habilita herramientas de recorte interactivo en tiempo real.
- Anotacion de datasets de vision: con PCS se pueden generar mascaras a partir de descripciones textuales, acelerando el etiquetado semantico de grandes corpus de imagenes.
- Segmentacion en pipelines de video: la variante sam3_video del modelo base permite propagar mascaras entre fotogramas, util para seguimiento de objetos en postproduccion o videovigilancia.
- Analisis medico o cientifico de imagenes: la alta fidelidad de mascara (IoU de 0,9925 en PVS y 0,9817 en PCS) permite aislar regiones de interes en imagenes de microscopia o radiologia con intervencion minima.
- Automatizacion de fondos y composicion: integrado en un servicio WebSocket con RTT de 8,77 ms a 2K, sirve para retirar fondos en aplicaciones de videollamada o retransmision en directo.
- Prototipado en hardware consumer: al ejecutarse en una APU Strix Halo con memoria unificada, permite desplegar segmentacion de calidad en estaciones de trabajo sin GPU dedicada, usando el contenedor Docker del repositorio therobrary/sam31-halo.
- Investigacion en cuantizacion: las variantes con grupo 64 y 128 y las hibridas permiten comparar el compromiso entre compresion y fidelidad de mascara sobre el mismo backbone.

## Benchmarks y rendimiento

Medidos de extremo a extremo en AMD Ryzen AI MAX+ 395 / Radeon 8060S (ROCm 10.2 / HIP 7.17) frente a la referencia FP16 en PyTorch, con sam3.1_vision_w4a4_convrot.safetensors:

| Metrica | Resultado |
|---|---|
| Mask IoU en C++/HIP puro (PVS / refinamiento ROI / PCS) | 0,99254 / 0,99013 / 0,98169 |
| Mask IoU con pila HTTP completa (PVS / refinamiento ROI / PCS) | 0,98821 / 0,99078 / 0,98568 |
| Triturador ViT solo (mediana) | 208,178 ms |
| Creacion de sesion HTTP multipart (subida + decodificacion + ViT + preparacion PVS/PCS) | 232,809 ms |
| Clic interactivo a mascara a resolucion completa (sin filtro / filtro guiado 4K, media) | 10,86 ms / 22,816 ms |
| RTT de clic por WebSocket a 2K | 8,771 ms |
| Deteccion por prompt de texto (prompt cacheado, media) | 104,513 ms |

No se han publicado resultados de benchmarks estandar (COCO, SA-V, etc.) en la informacion disponible; las cifras anteriores son de latencia e IoU frente a la referencia, no comparativas con otros modelos.

## Requisitos de hardware

- Hardware objetivo: AMD Strix Halo, es decir, Ryzen AI MAX+ 395 con Radeon 8060S (gfx1151). No se documenta soporte para otras GPU.
- VRAM o memoria unificada estimada: el conjunto completo de pesos ronda los 1,6 GB (264 MB + 8,1 MB + 737 MB en la configuracion por defecto), por lo que cabe holgadamente en los 128 GB de memoria unificada de la plataforma; no se especifica un minimo.
- GPU dedicadas (A100, H100, RTX 4090): no disponible; los kernels HIP del servicio estan escritos para gfx1151.
- Cabe en GPU consumer: si, en la APU Strix Halo indicada; no hay datos para GPUs consumer de NVIDIA o Intel.
- Despliegue: servicio propio therobrary/sam31-halo en Rust con HIP, empaquetado en Docker con acceso a /dev/kfd y /dev/dri. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI, que ademas no aplican a un modelo de segmentacion.
- Latencia y throughput: ViT en 208 ms de mediana, clic interactivo en 10,86 a 22,8 ms, prompt de texto en 104,5 ms y sesion HTTP completa en 232,8 ms (cifras del autor en el hardware objetivo).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sam3.1-w4a4-hybrid-halo (este) | no disponible | no disponible | safetensors INT4/FP16 | SAM License | Hugging Face, 0 descargas |
| facebook/sam3.1 (base) | no disponible | no disponible | PyTorch (sam3.1_multiplex.pt) | SAM License | Hugging Face |
| Segment Anything 2 (SAM 2) | no disponible | no disponible | PyTorch | Apache 2.0 (historico) | Hugging Face, Meta |
| Otros modelos de segmentacion promptable | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion cuantitativa con SAM 2 u otras alternativas no esta disponible en la informacion proporcionada; la unica referencia directa es el modelo base sin cuantizar, frente al cual se reportan los IoU de la seccion de benchmarks.

## Limitaciones y advertencias

- Es una cuantizacion INT4: aunque el IoU medido supera 0,98, puede haber degradacion en casos limite no cubiertos por las pruebas del autor (mascaras muy pequenas, texturas de bajo contraste, objetos ocluidos).
- Los benchmarks proceden del propio autor y de un unico hardware (Strix Halo, gfx1151); no hay validacion independiente ni resultados en otras plataformas.
- El repositorio registra 0 descargas y fue creado y actualizado el mismo dia, sin historial de uso ni comunidad que lo respalde.
- La licencia SAM License no es de codigo abierto permisivo: impone restricciones de uso comercial que deben revisarse en el fichero LICENSE antes de cualquier despliegue en produccion.
- El modelo base no declara lista de idiomas; los prompts de texto dependen del encoder CLIP con context_length = 32, lo que limita la longitud y posiblemente la cobertura linguistica de las descripciones.
- No es un modelo de lenguaje: no genera texto, no responde preguntas ni soporta tool calling; cualquier expectativa en ese sentido es erronea.
- La dependencia de kernels HIP personalizados para gfx1151 limita la portabilidad; no hay soporte documentado para CUDA, ROCm en otras arquitecturas ni CPU.
- Riesgo de sesgo heredado del dataset de entrenamiento de SAM 3.1, no documentado en esta ficha.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/robrary/sam3.1-w4a4-hybrid-halo
- Modelo base: https://huggingface.co/facebook/sam3.1
- Servicio de inferencia: https://github.com/therobrary/sam31-halo
- Licencia SAM: fichero LICENSE dentro del repositorio
