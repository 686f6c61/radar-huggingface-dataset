# wiedymi/inkedge

## Resumen

Ink Edge 1.0 es un modelo de superresolucion de imagenes especializado en anime, desarrollado por el usuario wiedymi como experimento personal sobre redes neuronales. Su objetivo es explorar el limite minimo de tamano de modelo que aun mantiene lineas de dibujo nitidas y estables durante la reproduccion en tiempo real, aplicando un factor de escala de 2x en ancho y alto (por ejemplo, 1920 x 1080 pasa a 3840 x 2160).

El modelo contiene 3.946 parametros, que ocupan 7.892 bytes en pesos FP16, y se ejecuta con un unico hilo de CPU mediante WebAssembly SIMD, con soporte adicional de WebGPU. Su licencia MIT y su reducido tamano lo hacen util para despliegue en navegador y en dispositivos sin GPU dedicada, orientado a upscaling de imagen fija y de video en reproduccion.

La relevancia actual reside en su enfoque de eficiencia extrema: un modelo de menos de 4.000 parametros capaz de procesar 1080p a 4K en decenas de milisegundos en CPU y de acercarse a 30 fps en video con WebGPU en Apple M5 Max, lo que permite integrarlo en pipelines web sin servidor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (no se detalla en la model card) |
| Parametros totales | 3.946 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagen, no de texto) |
| Tipos de cuantizacion | FP16 (pesos de 7.892 bytes) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (se menciona FP16 y un archivo TypeScript de pesos; no se especifica safetensors ni GGUF) |

## Arquitectura y entrenamiento

La model card no proporciona detalles sobre la arquitectura interna, la composicion del dataset de entrenamiento, el numero de tokens o imagenes empleados, ni sobre procesos de ajuste como RLHF o DPO. Se indica que forma parte de experimentos personales con redes neuronales y que el objetivo de diseno es minimizar el numero de parametros manteniendo la nitidez y estabilidad de las lineas de anime.

El modelo se distribuye con un informe tecnico y una documentacion de arquitectura y pesos en los archivos RESEARCH.md y MODEL.md del repositorio, pero el contenido de esos archivos no aparece en la informacion proporcionada. La implementacion de referencia esta en TypeScript (ink-edge.mts) y se ejecuta mediante WebAssembly SIMD en CPU o WebGPU en navegador.

## Capacidades

- Superresolucion de imagen con factor 2x en ancho y alto (por ejemplo, 1920 x 1080 a 3840 x 2160).
- Upscaling de video en tiempo real, con seleccion automatica de renderer entre WebGPU y workers de CPU.
- Ejecucion en CPU con WebAssembly SIMD, incluso con un solo hilo.
- Ejecucion acelerada en WebGPU para navegadores compatibles.
- Modo de doble pasada para obtener 4x (limitado en la demo a 518.400 pixeles de entrada y lado maximo de 960, con riesgo de halos exagerados).
- Ajuste de iluminacion, tono HDR y contraste en la demo interactiva.
- Exportacion de resultado a PNG.
- Procesamiento local: imagenes y video no salen del dispositivo.
- Integracion con el reproductor MediaFox mediante API de video acelerada.
- No se documentan capacidades de generacion de texto, razonamiento, codigo, matematicas, vision general ni tool calling.

## Casos de uso

- Mejora de ilustraciones de anime en aplicaciones web: el modelo puede aplicar 2x de superresolucion en el navegador del usuario, sin enviar la imagen a un servidor, gracias a la ejecucion en WebAssembly SIMD o WebGPU.
- Reproductores de video para contenido de anime: integrado mediante la API de video acelerada o MediaFox, permite mostrar video 1080p escalado a 4K durante la reproduccion, con seleccion automatica de renderer segun el dispositivo.
- Herramientas de edicion de imagen en cliente: la demo ya permite comparar original y resultado con divisor deslizante, ajustar iluminacion y tono HDR y guardar PNG, lo que sirve como base para utilidades de retoque ligeras.
- Preprocesado de assets para catalogos de arte digital: se puede ejecutar por lotes en Node.js con Sharp para generar versiones 2x de miniaturas o ilustraciones destinadas a pantallas de alta densidad.
- Aplicaciones offline o de privacidad: al ejecutarse integramente en CPU o GPU local, es adecuado para entornos sin conectividad o con requisitos de privacidad estrictos, como visores de material grafico local.
- Prototipado de experimentos de eficiencia en IA: con 3.946 parametros y pesos FP16 de 7.892 bytes, sirve como referencia educativa para estudiar modelos minimos de superresolucion y comparar CPU frente a WebGPU.
- Mejora de fotogramas en visores de manga digital o webtoons: el enfoque en nitidez de lineas de contorno encaja con el escalado de paneles y lineas al ampliar en pantalla.

## Benchmarks y rendimiento

Los datos publicados miden latencia, no calidad perceptual con metricas estandar como PSNR o SSIM.

### Imagen 1080p a 4K en Apple M5 Max (WebAssembly SIMD, un render completo)

| Gestion de salida | Un hilo CPU, mediana | Automatico, mediana | Automatico, p95 |
|---|---:|---:|---:|
| Nueva copia 4K por llamada | 64,53 ms | 9,87 ms | 10,60 ms |
| Reutilizar buffer de salida | 64,19 ms | 7,43 ms | 9,35 ms |

El modo automatico selecciono 18 workers de CPU y produjo salida identica byte a byte, 6,5 veces mas rapido que un solo hilo. Se excluyen decodificacion y visualizacion.

### Reproduccion de video

| Prueba | Carga | Resultado |
|---|---|---|
| Apple M5 Max, Node.js, 16 workers | H.264 1080p a 4K, 60 segundos a 30 fps | Los 1.800 fotogramas listos a tiempo; mediana de 8,39 ms en escalado y 14,48 ms con decodificacion |
| Chromium headless, dos CPU logicas | Trailer 1080p a 4K, dos ejecuciones de 8 segundos | Modo automatico: 10,00 y 14,62 fps de canvas; un hilo: 9,22 y 13,61 fps |

En la demo en vivo con Apple M5 Max se selecciono WebGPU para un clip H.264 1080p y la vista comparativa 4K reporto 28,8 y 28,9 fps; forzando WebGPU, 29,6 y 30,0 fps; forzando un hilo de CPU, 15,8 y 16,3 fps. El navegador con dos CPU no alcanzo la fuente de 24 fps.

### Benchmark de imagen a un solo hilo (Apple M5 Max, Node.js 26.15.0, WebAssembly SIMD, Sharp 0.34.5)

| Entrada | Salida | Pasadas | Mediana | p95 |
|---|---|---:|---:|---:|
| 480 x 270 | 960 x 540 | 1 | 5,45 ms | 5,57 ms |
| 480 x 270 | 1920 x 1080 | 2 | 23,48 ms | 25,12 ms |
| 960 x 540 | 1920 x 1080 | 1 | 17,63 ms | 18,65 ms |
| 1920 x 1080 | 3840 x 2160 | 1 | 64,49 ms | 66,72 ms |

No se han publicado resultados de benchmarks de calidad (PSNR, SSIM, LPIPS) ni comparativas contra modelos de superresolucion de referencia en la informacion disponible.

## Requisitos de hardware

- VRAM: no disponible. El modelo funciona en CPU mediante WebAssembly SIMD, por lo que no requiere GPU dedicada; con WebGPU usa la GPU integrada o discreta disponible en el navegador.
- Memoria del modelo: 7.892 bytes en pesos FP16, mas buffers de entrada y salida proporcionales a la resolucion (por ejemplo, un fotograma 4K requiere varios megas de buffer).
- GPU recomendadas: no se especifican modelos concretos; las pruebas se realizaron en Apple M5 Max (CPU y WebGPU). Se menciona un Chromium headless con dos CPU logicas y pruebas previas en AMD EPYC 9V45 para video a un hilo.
- Cabe en cualquier GPU consumer y en CPU sin GPU, dado el tamano de 3.946 parametros.
- Opciones de despliegue: WebAssembly SIMD en navegador o Node.js, WebGPU en navegador, y uso por lotes en Node.js 24 o superior con Sharp 0.34.5. No se documentan despliegues con vLLM, llama.cpp, Ollama o TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: 64,49 ms para 1080p a 4K a un hilo en M5 Max; 9,87 ms en modo automatico con 18 workers; en video, hasta aproximadamente 30 fps con WebGPU en M5 Max y 8,39 ms por fotograma en el pipeline Node.js con 16 workers.
- La reproduccion sostenida en telefonos moviles no esta verificada segun la model card.

## Comparativa con modelos similares

No se dispone de datos comparativos contra otros modelos de superresolucion de referencia (por ejemplo, Real-ESRGAN, waifu2x o SwinIR) en la informacion proporcionada.

| Modelo | Parametros | Factor | Licencia | Ejecucion en navegador | Datos comparativos |
|---|---|---|---|---|---|
| wiedymi/inkedge | 3.946 | 2x (doble pasada para 4x) | MIT | Si (WASM SIMD, WebGPU) | 64,49 ms 1080p a 4K en CPU M5 Max a un hilo |
| Alternativas de superresolucion | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos: no documentados; el entrenamiento parece orientado a anime y lineas de dibujo, por lo que el rendimiento en fotografia real o dominios ajenos no esta verificado.
- Alucinacion: al ser un modelo de superresolucion, puede inventar detalle en texturas y lineas; la model card advierte que dos pasadas para 4x pueden exagerar halos.
- Contexto y tamano: en la demo, el modo 4x esta limitado a 518.400 pixeles de entrada y lado maximo de 960; no se midio calidad de imagen de alta resolucion de forma nativa.
- Licencia MIT: permite uso comercial con atribucion; no se indican restricciones adicionales en la informacion disponible.
- Rendimiento dependiente del hardware: el navegador con dos CPU logicas no alcanzo la fuente de 24 fps; la reproduccion sostenida en telefonos no esta verificada.
- WebGPU: las mediciones en vivo incluyen transferencia de fotogramas y dibujado, por lo que no aislar el tiempo de ejecucion de GPU.
- Modelo experimental: el autor lo describe como experimento personal, con 0 descargas y 0 likes en el momento de la consulta, sin senales de mantenimiento o soporte a largo plazo.
- No aplica a tareas de texto, codigo, razonamiento ni agentes; es exclusivamente un modelo de imagen a imagen.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wiedymi/inkedge
- Demo interactiva (Space): https://huggingface.co/spaces/wiedymi/inkedge
- Informe tecnico: RESEARCH.md (en el repositorio del modelo)
- Arquitectura y pesos: MODEL.md (en el repositorio del modelo)
- Codigo fuente TypeScript: ink-edge.mts (en el repositorio del modelo)
- Mediciones de reproduccion: PLAYBACK.md (en el repositorio del modelo)
- Mediciones de imagen a un hilo: measurements.json (en el repositorio del modelo)
- Mediciones aceleradas: accelerated-measurements.json (en el repositorio del modelo)
- Codigo del benchmark de imagen: examples/benchmark.mjs (en el repositorio del modelo)
- Codigo del benchmark acelerado: examples/benchmark-accelerated.mjs (en el repositorio del modelo)
- Codigo de mediciones de pasadas: passes.mjs (en el repositorio del modelo)
- Version anterior a un hilo: https://huggingface.co/wiedymi/inkedge/blob/37e922412db255e7e4c8fff28d823bc725100336/measurements.json
