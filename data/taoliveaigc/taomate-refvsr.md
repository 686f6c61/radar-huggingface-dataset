# TaoLiveAIGC/TaoMate-RefVSR

## Resumen

TaoMate-RefVSR es un adaptador LoRA de superresolucion de video guiada por referencias, desarrollado por el equipo TaoLiveAIGC (Taobao y Tmall Group) y construido sobre el modelo base MiniMaxAI/MiniMax-H3, en su variante H3-Ref2VA. Resuelve un problema concreto: reconstruir video de baja resolucion (tipicamente 480p) hasta 2K manteniendo la fidelidad de detalles finos como textos pequenos, bordados o numeros de serie, algo que los upscalers genericos tienden a distorsionar. El modelo se distribuye como adaptador LoRA en formato safetensors (repo de 3,9 GB) y se integra en flujos video-to-video, con soporte para ComfyUI.

Su relevancia actual radica en que ofrece una alternativa abierta y ejecutable en una sola GPU frente a APIs cerradas de upscaling 2K (como la API de MiniMax H3) y frente a otras soluciones abiertas como NVIDIA Open-H3 IC. Segun las comparativas publicadas por el autor, RefVSR preserva mejor el texto pequeno (por ejemplo, `T-08 / 036` en un reloj) que Open-H3 IC, que lee `035`, acercandose al resultado de la API oficial. El proyecto incluye un flujo comunitario INT8 con LoRA PCA r16 que reduce el tiempo por clip de 610 s a 214 s (aceleracion de 2,85x) en resolucion 2560 x 1440.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre MiniMax-H3 (variante H3-Ref2VA); arquitectura interna del modelo base no disponible |
| Parametros totales | No disponible (adaptador LoRA; tamano del repo 3,9 GB) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (flujo comunitario con ConvRot), pesos completos ("1550-raw"); otras cuantizaciones no disponibles |
| Idiomas soportados | No disponible (modelo de video, no de texto) |
| Licencia | minimax-h3-community (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors |
| Modelo base | MiniMaxAI/MiniMax-H3 |
| Pipeline | video-to-video |
| Libreria | minimax-h3 |
| Descargas | 13.551 |
| Likes | 17 |
| Fecha de creacion | 2026-12-10 |
| Ultima actualizacion | 2026-12-17 |

## Arquitectura y entrenamiento

TaoMate-RefVSR es un adaptador LoRA (relacion `adapter` respecto a MiniMaxAI/MiniMax-H3) orientado a una tarea de superresolucion de video en dos pasos directamente a 2K. El flujo es "reference-guided": el modelo recibe, ademas del video de entrada, imagenes de referencia (por ejemplo, fotos del producto o del objeto) y un prompt textual, y utiliza esas referencias para reconstruir detalles finos que el video de baja resolucion ha perdido. El pipeline declarado es video-to-video y la libreria asociada es `minimax-h3`.

No se dispone de informacion publica sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. La model card destaca una innovacion practica: un flujo comunitario que combina cuantizacion INT8 (ConvRot de Comfy-Org) con un LoRA PCA r16 experimental, y que permite ejecutar el modelo en una sola GPU con nodos nativos de ComfyUI. El autor reporta que este flujo logra una aceleracion de 2,85x frente al flujo "1550-raw" balanceado (214 s frente a 610 s por clip a 2560 x 1440), aunque advierte que ambos flujos usan metodos de atencion, componentes de modelo y runtimes distintos, por lo que la comparacion no es estrictamente controlada.

## Capacidades

- Superresolucion de video guiada por referencias: reconstruye video de baja resolucion (480p) hasta 2K (por ejemplo, 2560 x 1440) utilizando imagenes de referencia y un prompt.
- Restauracion de video: recupera detalles finos como texto pequeno, bordados, etiquetas y numeros de serie.
- Upscaling en dos pasos directamente a 2K, con factores configurables (2x, 3x en los ejemplos publicados).
- Integracion con ComfyUI mediante nodos nativos desarrollados por la comunidad (1Kynx) y un ejemplo 2x.
- Soporte de flujo INT8 para inferencia mas rapida en una sola GPU.
- Procesamiento a 24 fps (en los ejemplos reportados: salida 1708 x 960, 24 fps desde entradas 854 x 480 en el demo ZeroGPU).
- Capacidad multilingue: no disponible (modelo de video; los prompts de ejemplo son en ingles).

## Casos de uso

- Restauracion de video de producto para e-commerce: el modelo toma un video 480p de un articulo y fotos de referencia del producto para generar una version 2K donde las etiquetas, numeros de serie y textos pequenos se mantienen legibles. Es adecuado porque la guia por referencias evita que el modelo invente caracteres, un fallo tipico de upscalers generativos.
- Mejora de catalogos de video legacy: empresas con archivos de video en baja resolucion pueden reescalarlos a 2K sin perder informacion de marca ni texto legal, usando como referencia las imagenes oficiales del producto.
- Postproduccion de contenido para redes y publicidad: generacion de versiones 2K de clips grabados en 480p para su publicacion en plataformas que exigen alta resolucion, con control del factor de escala (2x, 3x).
- Restauracion de archivo audiovisual: recuperacion de grabaciones historicas o de baja calidad donde se necesita preservar texto en pantalla, rotulos o detalles de vestuario y bordados.
- Pipelines de video-to-video en ComfyUI: integracion en flujos de trabajo de creadores que ya usan ComfyUI, con nodos nativos y soporte INT8 para reducir tiempos de ejecucion en una sola GPU.
- Prototipado rapido en demo alojado: uso del Space de ZeroGPU para probar el upscaling 2K en el navegador con clips cortos (1-2 s) antes de desplegar en infraestructura propia.
- Comparacion y seleccion de upscalers en produccion: el modelo sirve como referencia abierta para evaluar si conviene una solucion local (RefVSR) frente a APIs cerradas (MiniMax H3 2K API) en terminos de fidelidad de texto y coste.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks cuantitativos (PSNR, SSIM, LPIPS, VMAF, etc.) en la informacion disponible. La model card incluye comparativas cualitativas y mediciones de tiempo:

| Metrica | 1550-raw balanceado | Comunidad INT8 + PCA r16 |
|---|---|---|
| Tiempo por clip (2560 x 1440) | 610 s | 214 s |
| Aceleracion | 1x | 2,85x |
| Resolucion de salida | 2560 x 1440 | 2560 x 1440 |
| Fidelidad de texto (ejemplo reloj) | `T-08 / 036` preservado | `G07 / 02` preservado en etiqueta de te; "INK" se desenfoca mas |

Comparativa cualitativa frente a otras soluciones (segun el autor):

| Metodo | Texto del reloj (`T-08 / 036`) | Notas |
|---|---|---|
| TaoMate-RefVSR 1550-raw | Preserva `036` | Usa fotos de referencia y prompt |
| MiniMax H3 2K API | Preserva `036` | Usa fotos de referencia y prompt |
| NVIDIA Open-H3 IC | Lee `035` | Solo video y prompt, sin referencias |

El autor advierte que los prompts, el preprocesado y la codificacion difieren entre metodos, por lo que la comparacion no es estrictamente equivalente.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita en la informacion proporcionada. El repo pesa 3,9 GB (adaptador LoRA); el modelo base MiniMax-H3 requiere memoria adicional no especificada.
- GPU recomendadas: no disponibles de forma explicita. El flujo comunitario esta disenado para "single GPU" y el demo ZeroGPU de Hugging Face ejecuta clips de 1-2 s, lo que sugiere que cabe en GPUs de gama alta de consumo o profesional, pero no se confirman modelos concretos.
- Cabe en consumer GPU: el flujo INT8 + PCA r16 esta orientado a una sola GPU; no se especifica si es una RTX 4090 u otra.
- Opciones de despliegue: ComfyUI (nodos nativos de la comunidad), Hugging Face Space con ZeroGPU, y flujos video-to-video basados en la libreria `minimax-h3`. vLLM, llama.cpp, Ollama y TGI no aplican (modelo de video, no de texto).
- Latencia y throughput: 214 s por clip a 2560 x 1440 con el flujo INT8 comunitario; 610 s con el flujo 1550-raw balanceado; salida 1708 x 960 a 24 fps desde 854 x 480 en el demo ZeroGPU para clips de 1-2 s.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento (texto fino) | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| TaoMate-RefVSR | LoRA sobre MiniMax-H3 (video-to-video) | No disponible (repo 3,9 GB) | No disponible | Preserva `036` en el ejemplo del reloj | minimax-h3-community | Hugging Face, GitHub, ComfyUI, Space |
| MiniMax H3 2K API | API cerrada de upscaling 2K | No disponible | No disponible | Preserva `036`; mejor en fibras finas de fieltro | Propietaria (API) | Solo via API |
| NVIDIA Open-H3 IC | Solucion abierta de upscaling | No disponible | No disponible | Lee `035` en el ejemplo del reloj | No disponible | Publica (segun la comparativa del autor) |

No se dispone de datos de parametros, contexto ni benchmarks cuantitativos de los modelos comparados en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Riesgo de alucinacion: el modelo puede generar detalles verosimiles pero incorrectos en texto pequeno; el autor muestra que el flujo INT8 desenfoca brevemente la palabra "INK" en una botella en movimiento.
- Limitaciones de contexto o idioma: no disponible; los prompts de ejemplo estan en ingles.
- Restricciones de licencia: licencia `minimax-h3-community` (etiquetada como "other"). Es necesario revisar el archivo LICENSE del repo antes de cualquier uso comercial; no se detallan los terminos en la informacion disponible.
- Dependencia del modelo base: al ser un adaptador LoRA, requiere MiniMaxAI/MiniMax-H3 y no funciona de forma autonoma.
- Comparativas no controladas: el autor advierte que los prompts, el preprocesado y la codificacion difieren entre RefVSR, la API de MiniMax y NVIDIA Open-H3 IC, por lo que las conclusiones cualitativas deben tomarse con cautela.
- El flujo INT8 comunitario usa un LoRA PCA r16 experimental y componentes distintos al flujo 1550-raw, lo que introduce variabilidad en la calidad de salida.
- El demo ZeroGPU tiene limite diario de uso en Hugging Face.
- No se han publicado benchmarks cuantitativos estandar (PSNR, SSIM, VMAF), lo que dificulta la comparacion objetiva.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TaoLiveAIGC/TaoMate-RefVSR
- Pagina del proyecto y demos interactivos: https://taoliveaigc.github.io/TaoMate-RefVSR/
- Codigo en GitHub: https://github.com/TaoLiveAIGC/TaoMate-RefVSR
- Demo online (Hugging Face Space): https://huggingface.co/spaces/hugging-apps/taomate-refvsr
- Nodos ComfyUI: https://github.com/TaoLiveAIGC/TaoMate-RefVSR/tree/comfyui#comfyui
- Comparativa de lineas base: https://taoliveaigc.github.io/TaoMate-RefVSR/#compare-1550
- Comparativa INT8 vs 1550-raw: https://taoliveaigc.github.io/TaoMate-RefVSR/examples/int8/
- Guia ZeroGPU: https://taoliveaigc.github.io/TaoMate-RefVSR/examples/zerogpu/
- Nodos ComfyUI de la comunidad (1Kynx): https://github.com/1Kynx/ComfyUI-TaoMate-RefVSR
- LoRA PCA r16 de la comunidad (Denoche): https://huggingface.co/Denoche/ComfyUI-TaoMate-RefVSR
- Ref2VA INT8 ConvRot de Comfy-Org: https://huggingface.co/Comfy-Org/MiniMax-H3
- Equipo TaoLiveAIGC: https://github.com/TaoLiveAIGC
