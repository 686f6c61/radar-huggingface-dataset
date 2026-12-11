# OpenVDN/vdn-minimax-h3-edge

## Resumen

VDN-H3 Edge es un paquete de pesos cuantizados en FP8 y constantes AdaLN portables para FreeVideo, un motor de generación de vídeo con audio. Está desarrollado por OpenVDN y deriva de MiniMax-H3, el modelo base sobre el que se construye toda la familia VDN. No se trata de un modelo entrenado desde cero: es una redistribución optimizada del transformer de MiniMax-H3 en dos formatos FP8 (per-tensor y per-channel), junto con tablas de modulación AdaLN precalculadas que evitan regenerar constantes en cada inferencia.

El paquete está pensado para que el instalador de FreeVideo detecte la arquitectura de GPU y el sistema operativo, descargue únicamente la variante correspondiente (aproximadamente 22,9 GB) y verifique los kernels en la máquina. La relevancia actual radica en que reduce drásticamente el espacio en disco y el coste de puesta en marcha respecto a los pesos BF16 originales, al tiempo que preserva la aritmética del motor y la fidelidad bit a bit de los resultados validados.

La licencia es la MiniMax H3 Community License Agreement, que restringe el territorio de uso aplicable y excluye explícitamente la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos. El modelo solo declara soporte para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de difusión para generación de vídeo con audio (derivado de MiniMax-H3); no se detalla la topología interna en la información disponible |
| Parametros totales | no disponible (el paquete contiene 101 grupos BF16 fusionados y 363 matrices FP8; no se declara el recuento de parámetros) |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 per-tensor (Blackwell, incl. RTX 50) y FP8 per-channel rowwise (Ada/RTX 40, Hopper/SM90; Ampere/RTX 30 usa almacenamiento rowwise con cómputo BF16) |
| Idiomas soportados | en |
| Licencia | minimax-h3-community-license-agreement (territorio aplicable: mundial excepto UE, Reino Unido, Corea del Sur y EE. UU.) |
| Formato de pesos | safetensors; caché `freevideo-fp8-slim-v1` y tablas portables `freevideo-adaln-v2` |

## Arquitectura y entrenamiento

El paquete no incluye entrenamiento adicional: deriva del checkpoint `OpenVDN/vdn-minimax-h3@751739ee5b9e3ac802dca5d5111075fdaeb47885` y se compone de 101 grupos BF16 fusionados convertidos a FP8. La innovación principal es la eliminación de las proyecciones AdaLN originales (ahorro de aproximadamente 26,02 GB por instalación) y su sustitución por dos conjuntos de tablas portables: un calendario estándar de ocho pasos para text-to-video y un calendario visual para keyframes. Estas tablas no dependen de prompt, semilla, dimensiones, duración, modelo de GPU ni versiones de Torch/CUDA.

El empaquetado rowwise copia las 363 matrices FP8 previamente preparadas sin recuantizar; solo cambian las cabeceras de los avisos de modificación. Las 50 tablas de solo texto son idénticas byte a byte a la generación rowwise anterior. En Windows, la ruta rowwise emplea un GEMM FP8 escalar propio de FreeVideo con escalado fila/columna fusionado, porque la build fijada de PyTorch para Windows no incluye la implementación nativa rowwise; en Linux se usa la ruta nativa. La validación reportada incluye una petición de ocho pasos a 1344×768 y 243 fotogramas en Linux SM120 con latentes de vídeo/audio, RGB decodificado y audio bit a bit idénticos, y una comprobación del paquete per-tensor contra el modelo completo en una petición de 1344×768 y 362 fotogramas, también bit a bit idéntica.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) con audio asociado.
- Generación de vídeo a partir de imagen (image-to-video) y desde keyframes visuales.
- Rutas I2VA, L2VA, FL2VA y peticiones de referencia visual, que comparten el calendario visual cuando el contrato de timesteps del motor coincide.
- Generación de audio junto con el vídeo en la misma inferencia.
- Integración con ComfyUI y con la configuración por línea de comandos de FreeVideo.
- Selección automática de formato de cuantización según arquitectura de GPU y sistema operativo.
- Compatibilidad con LoRA de atención/FF ordinarias, que conservan las tablas portables.
- Soporte de LoRA que modifican la modulación solo mediante las proyecciones originales opcionales de la revisión histórica fijada.
- Idioma: únicamente inglés.

## Casos de uso

- Generación de clips publicitarios cortos: el modelo produce vídeo con audio sincronizado en una sola pasada, lo que simplifica el pipeline frente a encadenar un generador de vídeo y otro de audio.
- Prototipado rápido de storyboards animados: con image-to-video y keyframes visuales se pueden convertir bocetos o fotogramas clave en secuencias de 243 fotogramas a 1344×768, útiles para previsualizar escenas antes de producción.
- Creación de contenido para redes sociales: la ruta de ocho pasos estándar permite iterar con prompts en inglés y semillas fijas, reutilizando las tablas AdaLN sin recalcular constantes entre ejecuciones.
- Integración en ComfyUI para artistas técnicos: el paquete se instala desde el launcher de FreeVideo y se expone como nodo, de modo que el flujo de trabajo visual reutiliza los mismos kernels verificados.
- Automatización por línea de comandos en pipelines de render: la configuración CLI de FreeVideo permite lanzar lotes de generaciones con parámetros de dimensiones y duración variables sin regenerar las tablas portables.
- Despliegue en estaciones con RTX 40/50: la selección automática entre FP8 per-channel y per-tensor evita que el usuario tenga que elegir formato, lo que reduce errores de configuración en equipos heterogéneos.
- Investigación sobre cuantización FP8 en difusión de vídeo: el repositorio documenta identidades de origen, sumas SHA256 y comparaciones bit a bit, lo que sirve como referencia reproducible para estudiar el impacto de FP8 en latentes de vídeo y audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta validaciones de fidelidad bit a bit (latentes de vídeo/audio, RGB decodificado y audio idénticos) en peticiones de 1344×768 con 243 y 362 fotogramas, sin métricas comparativas de calidad (FVD, CLIP score, etc.) ni cifras de throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; la descarga del paquete es de aproximadamente 22,9 GB / 21,4 GiB, a lo que hay que sumar el codificador de texto y los decodificadores instalados por separado.
- GPU recomendadas por ruta: Blackwell (incl. RTX 50) para FP8 per-tensor; Ada/RTX 40 y Hopper/SM90 para FP8 per-channel rowwise; Ampere/RTX 30 usa almacenamiento rowwise con cómputo BF16.
- Cabe en GPU de consumo: sí, al menos en RTX 30, 40 y 50 según la ruta indicada, aunque no se especifica la VRAM mínima exacta.
- Opciones de despliegue: FreeVideo (launcher, CLI e integración con ComfyUI). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La validación menciona peticiones de ocho pasos a 1344×768 y 243 fotogramas en Linux SM120, pero sin tiempos medidos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| VDN-H3 Edge (este) | no disponible | no disponible | MiniMax H3 Community (excluye UE, UK, Corea del Sur y EE. UU.) | Hugging Face y ModelScope | Pesos FP8 + tablas AdaLN portables para FreeVideo |
| OpenVDN/vdn-minimax-h3 | no disponible | no disponible | MiniMax H3 Community | Hugging Face | Modelo base BF16 del que deriva este paquete |
| MiniMax-H3 (upstream) | no disponible | no disponible | MiniMax H3 Community | Repositorio upstream citado en la licencia | Modelo original; VDN-H3 es un derivado |

No se dispone de datos de benchmarks ni de especificaciones de parámetros para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- La licencia restringe el uso al territorio aplicable, definido como mundial excepto la Unión Europea, el Reino Unido, Corea del Sur y Estados Unidos; el uso fuera de ese territorio no está autorizado según el texto de la licencia.
- La distribución exige incluir el acuerdo, marcar los archivos modificados y adjuntar el archivo NOTICE en distribuciones a terceros que no sean servicios alojados.
- Solo se declara soporte de inglés; no hay evidencia de capacidades multilingües.
- Las tablas AdaLN portables cubren únicamente los calendarios estándar de ocho pasos y el visual; calendarios no soportados o LoRA que modifican la modulación requieren las proyecciones originales de la revisión histórica fijada.
- En Windows, la ruta rowwise usa un GEMM FP8 escalar en lugar de la implementación nativa, lo que puede afectar al rendimiento; la model card advierte que el buen dispatch de SM90 no garantiza el mismo rendimiento en todas las arquitecturas o formas.
- No se han publicado benchmarks de calidad ni comparaciones con otros modelos de vídeo, por lo que no hay evidencia cuantitativa de fidelidad perceptiva frente a alternativas.
- El paquete no incluye entrenamiento adicional; cualquier mejora de calidad depende del modelo base MiniMax-H3.
- Riesgo de alucinación visual y de artefactos inherente a los modelos de difusión de vídeo; no se documentan sesgos específicos en la información disponible.
- El tamaño del repositorio (183,7 GB) incluye ambas variantes y pesos originales; el instalador descarga solo la variante correspondiente, pero el almacenamiento del repositorio completo es elevado.

## Enlaces

- Hugging Face: https://huggingface.co/OpenVDN/vdn-minimax-h3-edge
- ModelScope: https://modelscope.ai/models/OpenVDN/vdn-minimax-h3-edge
- Repositorio FreeVideo: https://github.com/FlashML-org/FreeVideo
- Revisión histórica con proyecciones AdaLN originales: https://huggingface.co/OpenVDN/vdn-minimax-h3-edge/tree/4f16eb1066d96592b84be0de532069f5d69fcfa9
- Modelo base: https://huggingface.co/OpenVDN/vdn-minimax-h3
- Licencia (archivo LICENSE en el repositorio): https://huggingface.co/OpenVDN/vdn-minimax-h3-edge/blob/main/LICENSE
- Licencia de código de OpenVDN: https://huggingface.co/OpenVDN/vdn-minimax-h3-edge/blob/main/OPENVDN-CODE-LICENSE
- Modificaciones: https://huggingface.co/OpenVDN/vdn-minimax-h3-edge/blob/main/MODIFICATIONS.md
- Aviso de atribución: https://huggingface.co/OpenVDN/vdn-minimax-h3-edge/blob/main/NOTICE
