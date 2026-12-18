# zijielou/BridgeRemoval

## Resumen

BridgeRemoval es un modelo de difusion para eliminacion de objetos en video mediante traduccion video-a-video, desarrollado por Zijie Lou y colaboradores (con participacion de MTLab y autores afiliados a varias instituciones) y presentado en ICML 2026. Resuelve el problema de eliminar objetos no deseados de secuencias de video manteniendo coherencia temporal y rellenando el hueco con contenido plausible, formulandolo como un problema de "puentes estocasticos" (stochastic bridges) en lugar de una simple sustitucion por inpainting por fotogramas.

El modelo se construye sobre la arquitectura Wan2.1-Fun-V1.1-1.3B-InP de Alibaba, reutilizando su VAE, su codificador de texto UMT5-XXL y su tokenizador, y anadiendo el mecanismo de puentes estocasticos entrenado especificamente para la tarea de video-to-video translation con mascaras. El repositorio pesa 3,1 GB, lo que es coherente con un modelo de aproximadamente 1.300 millones de parametros en precision bfloat16 junto con los componentes auxiliares.

Es relevante ahora porque propone un enfoque generativo para una tarea de produccion real (postproduccion de video, edicion, eliminacion de marcas de agua o elementos no deseados) y publica de forma abierta tanto los pesos como un benchmark especifico, BridgeRemoval-Bench, con videos y mascaras. La licencia es no comercial, lo que condiciona su uso en productos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion video-a-video basado en Wan2.1-Fun-V1.1-1.3B-InP (VAE + codificador de texto UMT5-XXL) con mecanismo de puentes estocasticos |
| Parametros totales | Aproximadamente 1.300 millones (segun la variante Wan2.1-Fun-V1.1-1.3B-InP de la que parte); no se detalla el recuento exacto del modelo final |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible (modelo de video; no aplica ventana de contexto textual) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (el condicionamiento textual usa UMT5-XXL, multilingue, pero el modelo card no declara idiomas) |
| Licencia | Creative Commons Attribution-NonCommercial 4.0 International (CC BY-NC 4.0), solo uso no comercial |
| Formato de pesos | Pesos PyTorch (.pth) para VAE y codificador T5; el modelo se distribuye como repositorio de 3,1 GB con scripts de inferencia |

## Arquitectura y entrenamiento

El modelo parte de Wan2.1-Fun-V1.1-1.3B-InP, un modelo de difusion de video con control de inpainting, y lo adapta mediante un esquema de "puentes estocasticos" para traducir video a video con eliminacion de objetos. La idea central es modelar la transicion entre el video original (con el objeto a eliminar) y el video objetivo (sin el objeto) como un proceso de puente estocastico, de modo que la generacion no dependa solo del fotograma actual sino de la trayectoria temporal completa, lo que favorece la coherencia temporal. Se reutilizan el VAE de Wan2.1, el codificador de texto UMT5-XXL y el tokenizador, y se anaden el mecanismo de puentes y el condicionamiento por mascaras.

No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. El paper (arXiv:2601.12066) es la referencia para esos detalles. La innovacion tecnica destacable es precisamente la formulacion mediante puentes estocasticos aplicada a video-to-video translation, junto con la publicacion de un benchmark especifico (BridgeRemoval-Bench) con videos originales y mascaras.

## Capacidades

- Eliminacion de objetos en video: dado un video y una mascara que indica el objeto a eliminar, genera un video donde el objeto desaparece y el fondo se reconstruye de forma plausible.
- Traduccion video-a-video condicionada por mascara: el modelo no solo rellena el hueco, sino que traduce el video completo manteniendo coherencia temporal entre fotogramas.
- Condicionamiento textual: al integrar el codificador UMT5-XXL, puede recibir prompts de texto para guiar la generacion (la model card no detalla el uso concreto de prompts).
- Procesamiento de video por lotes: el script de inferencia recorre un CSV de entradas y genera resultados por video.
- No se declaran capacidades de tool calling, agentes, razonamiento multi-paso ni modo thinking; es un modelo generativo de video, no un LLM conversacional.
- Capacidades multilingues: no disponibles de forma explicita; el codificador UMT5-XXL es multilingue, pero no se documenta el soporte por idioma.

## Casos de uso

- Postproduccion y edicion de video: eliminar objetos no deseados (marcas de agua, elementos de atrezo, personas que aparecen en plano) de secuencias rodadas, usando la mascara del objeto y el modelo para reconstruir el fondo con coherencia temporal.
- Limpieza de material de archivo: retirar logotipos o marcas de agua de videos historicos o de stock antes de reutilizarlos, siempre que el uso sea no comercial por la licencia.
- Investigacion en vision por computador: servir como referencia y baseline para tareas de video object removal, con el benchmark BridgeRemoval-Bench para comparar metodos.
- Prototipado de efectos visuales: generar variantes de una escena sin un elemento concreto para evaluar composiciones antes de rodar o renderizar.
- Creacion de datasets sinteticos: producir videos con objetos eliminados para entrenar o evaluar otros modelos de inpainting o de deteccion.
- Demostraciones y divulgacion: ejecutar el script de inferencia sobre las primeras filas del CSV del benchmark para validar el entorno y mostrar resultados en articulos o charlas.
- Evaluacion de infraestructura de difusion de video: medir latencia, throughput y requisitos de VRAM en un caso real de video-to-video con un modelo de 1,3B.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card y el repositorio no incluyen tablas de metricas (PSNR, FVD, LPIPS u otras) ni comparaciones numericas con otros metodos; el paper en arXiv:2601.12066 es la fuente donde aparecerian.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Con aproximadamente 1.300 millones de parametros en bfloat16, el peso del modelo ronda los 2,6 GB, pero el VAE, el codificador UMT5-XXL y los tensores intermedios de video elevan el consumo; se recomienda una GPU con al menos 16-24 GB para video a resolucion moderada.
- GPU recomendadas: no se especifican en la model card. Por tamano, cabria esperar que funcione en A100, H100, L40S o RTX 4090; no hay confirmacion oficial.
- Cabe en GPU consumer: probablemente si en RTX 4090 (24 GB) y posiblemente en GPUs de 16 GB con resolucion y longitud de video reducidas; no confirmado.
- Opciones de despliegue: el repositorio proporciona un script de inferencia en PyTorch (`BridgeRemoval_inference.py`) con entorno conda y torch 2.4.0 con CUDA 12.1. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo de difusion de video).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos comparativos en la informacion proporcionada. Como referencia de categoria, el modelo se apoya en Wan2.1-Fun-V1.1-1.3B-InP (Alibaba), del que hereda arquitectura y componentes, pero no se ofrecen metricas que permitan comparar rendimiento frente a el ni frente a otros metodos de video object removal. Cualquier comparativa numerica requeriria consultar el paper.

## Limitaciones y advertencias

- Licencia CC BY-NC 4.0: prohibido el uso comercial sin permiso formal previo del autor; esto descarta su integracion en productos o servicios de pago.
- Riesgo de artefactos y alucinacion visual: como modelo generativo, puede inventar contenido en la zona enmascarada que no coincida con la escena real, especialmente con oclusiones complejas o movimiento rapido.
- Dependencia de la calidad de la mascara: el resultado depende de que la mascara delimite correctamente el objeto; mascaras imprecisas degradan la reconstruccion.
- Sin datos publicados de benchmarks en la informacion disponible, por lo que no se puede evaluar su rendimiento cuantitativo frente a alternativas.
- Requisitos de hardware no documentados oficialmente; el consumo de VRAM para video puede ser elevado y no hay guia de cuantizacion.
- Soporte de idiomas y de prompts de texto no documentado en detalle.
- El repositorio tiene 0 descargas y 2 likes en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion comunitaria.
- Requiere descargar por separado los pesos base de Wan2.1-Fun-V1.1-1.3B-InP y el dataset del benchmark, lo que anade pasos de configuracion y posibles errores de rutas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zijielou/BridgeRemoval
- Pagina del proyecto: https://bridgeremoval.github.io/
- Paper (arXiv): https://arxiv.org/abs/2601.12066
- Codigo en GitHub: https://github.com/MTLab/BridgeRemoval
- Dataset BridgeRemoval-Bench: https://huggingface.co/datasets/zijielou/BridgeRemoval-Bench
- CSV del benchmark: https://huggingface.co/datasets/zijielou/BridgeRemoval-Bench/resolve/main/BridgeRemoval-Bench.csv
- Modelo base Wan2.1-Fun-V1.1-1.3B-InP: https://huggingface.co/alibaba-pai/Wan2.1-Fun-V1.1-1.3B-InP/tree/main
