# optimainetwork/OptimAI-Image-Edge

## Resumen

OptimAI-Image-Edge es un modelo de generacion de imagenes texto-a-imagen de tipo edge, desarrollado por OptimAI a partir del modelo abierto MiniT2I-B-16-MF-compact de lox9973. Su objetivo es ejecutar inferencia de difusion completamente en el dispositivo del usuario, ya sea en el navegador mediante WebGPU y onnxruntime-web, o en Python con onnxruntime, sin necesidad de servidor ni conexion a internet.

El modelo genera imagenes de 512 × 512 pixeles en cuatro pasos de difusion a partir de una frase en ingles. El repositorio ocupa 0,3 GB (un grafo ONNX de 316 MB con pesos en fichero externo), lo que lo hace viable en portatiles y navegadores de escritorio. Es un drop-in replacement de los ficheros int8 de MiniT2I para navegador, con los mismos nombres de entradas y salidas.

Su relevancia actual radica en que demuestra que un modelo de difusion de calidad aceptable puede desplegarse en el navegador sin backend, con un consumo de memoria gestionado (0,65 GB en reposo con el cargador `lend.js`) y licencia MIT que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion texto-a-imagen exportado a ONNX (grafo unico) |
| Parametros totales | No disponible (repositorio de 0,3 GB, fichero de pesos de 316 MB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens de entrada de texto (`input_ids` de forma 1 × 256, int64) |
| Tipos de cuantizacion | No disponible (el repositorio publica un unico grafo ONNX; la model card menciona como alternativa los ficheros int8 de MiniT2I) |
| Idiomas soportados | Ingles (etiqueta `en`) |
| Licencia | MIT |
| Formato de pesos | ONNX con datos externos (`minit2i.onnx` + `minit2i.onnx.data`) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino (finetune) del modelo base `lox9973/MiniT2I-B-16-MF-compact`, que a su vez deriva de MiniT2I, obra de Xianbang Wang, Hanhong Zhao, Yiyang Lu, Kangyang Zhou, Linrui Ma y Kaiming He. El pipeline es de difusion texto-a-imagen con cuatro pasos de muestreo: la entrada de texto se tokeniza con `vocab.json` (rellenando hasta 256 posiciones con ceros y una `attention_mask`), acompanada de ruido gaussiano de forma 1 × 3 × 512 × 512 con desviacion 2; la salida es un tensor de imagen 1 × 3 × 512 × 512 en float32 con valores entre -1 y 1 por canal.

El modelo se ha exportado como un grafo ONNX unico optimizado para WebGPU mediante onnxruntime-web, con soporte de datos externos y de carga por slices mediante el script `lend.js`, que libera buffers en cuanto dejan de usarse. La model card cita como trabajos de base FLAN-T5 (Google) para el codificador de texto, Z-Image-Turbo (Tongyi-MAI) y el dataset PD12M (Spawning). No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de imagenes texto-a-imagen de 512 × 512 pixeles en cuatro pasos de difusion.
- Ejecucion en navegador con WebGPU mediante onnxruntime-web, con el grafo y los pesos como ficheros separados.
- Ejecucion en Python con `onnxruntime`, `numpy` y `pillow` (script de ejemplo `example.py`).
- Control de semilla (`seed`) para reproducibilidad y exploracion de variantes.
- Carga con bajo consumo de memoria mediante `lend.js` (worker de tipo `module`).
- Compatibilidad drop-in con las entradas y salidas de los ficheros int8 de MiniT2I para navegador.
- Estilos ilustrativos: acuarela, posters planos y renders 3D (segun la model card).
- Operacion completamente offline y en el dispositivo, sin servidor.
- Idiomas: solo ingles.

## Casos de uso

- Aplicaciones web offline de generacion de imagenes: el modelo se sirve como ficheros estaticos y se ejecuta en el navegador con WebGPU, de modo que la aplicacion funciona sin backend y sin enviar prompts fuera del dispositivo.
- Privacidad de datos del usuario: al ejecutarse enteramente en el cliente (navegador o portatil via Python), los prompts y las imagenes no salen del equipo, lo que es adecuado para entornos con requisitos de confidencialidad.
- Prototipado rapido de ideas visuales: generar primeras propuestas de bodegones de producto, comida, paisajes e interiores a partir de una frase descriptiva en ingles antes de pasar a un flujo de produccion con un modelo mayor.
- Contenido para redes y presentaciones: ilustraciones y texturas de 512 × 512 para publicaciones sociales, diapositivas y mood boards, generadas localmente sin coste de API.
- Herramientas de escritorio o Electron: integracion del grafo ONNX en aplicaciones de escritorio que necesitan generacion de imagenes sin depender de servicios en la nube.
- Demos educativas de difusion en el navegador: el modelo, con sus entradas y salidas documentadas (tokens, mascara, ruido e imagen), es util para explicar el pipeline de difusion y la inferencia con WebGPU.
- Generacion de recursos para entornos sin conectividad: aplicaciones de campo, quioscos o sistemas aislados que requieren imagenes generadas a partir de texto sin acceso a red.

## Benchmarks y rendimiento

Mediciones publicadas por el autor en la model card, frente al modelo base, sobre 343 prompts no vistos en entrenamiento y con el mismo ruido:

| Metrica | Resultado |
|---|---|
| HPS v2.1 (preferencia estimada) | El modelo se elige en 86 de cada 100 comparaciones frente al base |
| SigLIP 2 (seguimiento del prompt) | El modelo se elige en 58 de cada 100 comparaciones frente al base |
| Tiempo por imagen en navegador de escritorio (Apple M1 Pro) | ~4 s la primera imagen, de los cuales 1,3 s son de dibujo |
| Memoria adicional en Chrome con `lend.js` | ~1,3 GB en el pico y 0,65 GB en reposo |
| Memoria adicional en Chrome sin `lend.js` | 1,6–1,8 GB en el pico; 1,0–1,2 GB en reposo; picos de 2,2 GB en la tercera visita y 3,3 GB en la cuarta |
| Tiempo por imagen en CPU de portatil | ~30 s (estimacion del autor) |
| Tiempo por imagen en telefono | No medido |

Nota del autor: son medidas automaticas, no un estudio con personas.

## Requisitos de hardware

- VRAM estimada: no se publican cifras de VRAM; la memoria necesaria en el navegador con `lend.js` es de ~1,3 GB en el pico y 0,65 GB en reposo (medida con el contador del sistema en macOS, por encima de lo que consume Chrome en una pagina vacia).
- GPU recomendadas: no se especifican modelos concretos; el requisito es WebGPU en el navegador (medido en Apple M1 Pro). En Python basta `onnxruntime` sobre CPU.
- Consumo en GPU de consumo: el modelo cabe en un portatil (ejecucion medida en Apple M1 Pro) y puede ejecutarse solo con CPU (~30 s por imagen). No hay datos para GPU NVIDIA de consumo.
- Opciones de despliegue: onnxruntime-web con WebGPU en navegador, onnxruntime en Python, y el cargador `lend.js` para reducir el pico de memoria en Chrome.
- Latencia y throughput: ~4 s por la primera imagen en navegador de escritorio (1,3 s de dibujo) y 0,1 s adicional por imagen en ejecuciones posteriores; ~30 s por imagen en CPU de portatil.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OptimAI-Image-Edge | No disponible (0,3 GB) | 256 tokens, 512 × 512, 4 pasos | HPS v2.1: 86/100 y SigLIP 2: 58/100 frente a MiniT2I base | MIT | Hugging Face, ONNX |
| lox9973/MiniT2I-B-16-MF-compact | No disponible | No disponible | Modelo base del ajuste | No disponible | Hugging Face |
| cfahlgren1/MiniT2I-B-16-MF-compact-webgpu-int8 | No disponible | 512 × 512 (formato compatible) | No disponible | No disponible | Hugging Face |

No se publican datos de parametros ni benchmarks detallados de los modelos comparables en la informacion disponible. El autor indica que los ficheros son un reemplazo directo de la variante int8 de MiniT2I para WebGPU.

## Limitaciones y advertencias

- No sabe escribir texto: las letras en carteles, etiquetas y posters aparecen inventadas.
- Errores frecuentes en manos, rostros a distancia, conteo y relaciones espaciales ("a la izquierda de", "detras de").
- Solo admite ingles y siempre genera imagenes de 512 × 512 pixeles.
- Puede reproducir sesgos de las imagenes web con las que se aprendio el modelo base.
- No incluye filtro de seguridad en los ficheros; el autor recomienda anadir uno propio antes de ofrecerlo a terceros.
- Riesgo de alucinacion visual: el modelo puede introducir atributos o elementos no solicitados en la imagen; el autor sugiere probar otra semilla si el resultado no encaja.
- Sin datos de VRAM ni de rendimiento en telefonia movil; las mediciones se limitaron a Apple M1 Pro y CPU de portatil.
- Licencia MIT: permite uso comercial, con la obligacion de mantener el aviso de licencia y los creditos indicados en `NOTICE.txt`.
- Uso responsable: el autor prohibe generar imagenes enganosas, sexuales o degradantes de personas reales, o hacer pasar imagenes generadas por hechos reales.

## Enlaces

- Hugging Face: https://huggingface.co/optimainetwork/OptimAI-Image-Edge
- Modelo base: https://huggingface.co/lox9973/MiniT2I-B-16-MF-compact
- Variante int8 compatible para navegador: https://huggingface.co/cfahlgren1/MiniT2I-B-16-MF-compact-webgpu-int8
- Web de OptimAI: https://optimai.studio
- onnxruntime-web (npm): https://www.npmjs.com/package/onnxruntime-web
- Ficheros citados en el repositorio: `example.py`, `lend.js`, `vocab.json`, `minit2i.onnx`, `minit2i.onnx.data`, `LICENSE`, `NOTICE.txt`, `samples/gallery.jpg`
