# stdstu123/LynnReal-Omni-2-Flash-3-ComfyUI

## Resumen

LynnReal-Omni-2-Flash-3-ComfyUI es un paquete de pesos y flujos de trabajo para ComfyUI que implementa un modelo de generación de vídeo con audio estéreo a partir de una o varias imágenes de referencia (pipeline `image-to-video`). Lo publica el usuario `stdstu123` bajo la marca LynnReal, y según la model card se basa en la arquitectura H3 (etiquetada como `minimax-h3`), con la particularidad de generar vídeo y audio en tan solo 3 pasos de muestreo mediante pesos destilados.

El repositorio ocupa 21,5 GB e incluye un archivo de pesos principal (`omni2_flash3_lite.safetensors`, 20,00 GiB) con las proyecciones de difusión, además de nodos personalizados, imágenes de entrada y flujos JSON listos para usar. El modelo está orientado a la generación de vídeo de alta calidad con audio sincronizado, con soporte declarado para inglés y chino, y una variante opcional de refinado a 1080p en un repositorio separado.

Su relevancia radica en que reduce el coste de inferencia de un modelo de vídeo-audio a 3 pasos (4 con el refinador opcional) y lo empaqueta para el ecosistema ComfyUI, lo que facilita su uso en flujos de trabajo visuales sin necesidad de escribir código de inferencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Difusión basada en H3 (etiquetada `minimax-h3`), con proyecciones W8A8, actualizaciones de bajo rango en BF16 y tablas AdaLN de paso fijo |
| Parametros totales | no disponible (peso principal de 20,00 GiB en `omni2_flash3_lite.safetensors`) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (modelo de vídeo; longitud de clip no especificada en tokens) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en un único formato; se mencionan proyecciones W8A8 internas) |
| Idiomas soportados | inglés (en) y chino (zh) |
| Licencia | no disponible |
| Formato de pesos | safetensors (archivo principal) + nodos y flujos ComfyUI en ZIP/JSON |

## Arquitectura y entrenamiento

El modelo sigue un esquema de difusión para vídeo con audio, construido sobre la arquitectura H3 (referenciada en las etiquetas como `minimax-h3`). La model card indica que las proyecciones de atención y feed-forward usan cuantización W8A8, con actualizaciones de bajo rango en BF16 y tablas AdaLN de paso fijo, lo que permite un muestreo destilado de solo 3 pasos. El cargador "Lite" transmite las consultas de atención densas y las activaciones feed-forward por fragmentos (streaming en chunks), una técnica pensada para reducir el pico de memoria durante la inferencia.

El paquete depende de tres componentes compartidos que no se incluyen en este repositorio: un codificador Qwen, un VAE ligero de 26 bloques y un VAE de audio. Existe además un refinador opcional de un paso (40,85 GB) que eleva la salida a 1080p y conserva el audio estéreo del primer muestreo. No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

## Capacidades

- Generación de vídeo a partir de imagen (image-to-video) con control mediante prompt de texto.
- Generación de vídeo con audio estéreo sincronizado en el mismo proceso de difusión.
- Modo reference-to-video: admite varias imágenes de referencia (por ejemplo, dos imágenes fijas que aportan el sujeto y el entorno) combinadas con el texto para controlar la cámara.
- Muestreo destilado de 3 pasos (4 con el refinador opcional), con parámetros de shift de vídeo/audio 12/3.
- Salida de alta resolución: ejemplo publicado a 1792 × 768, 24 fps, 15 s, con audio estéreo.
- Refinado opcional a 1080p mediante un modelo separado de un paso.
- Soporte multilingüe de prompts en inglés y chino.
- Integración nativa con ComfyUI mediante nodos personalizados y flujos JSON.

## Casos de uso

- Publicidad y contenido de marca: generar clips cortos con audio a partir de una imagen de producto y un prompt de cámara, usando el modo reference-to-video para mantener la coherencia del sujeto entre planos.
- Creación de vídeo para redes sociales: producir piezas verticales u horizontales de 15 s con sonido estéreo en 3 pasos, lo que reduce el tiempo de iteración frente a modelos de difusión de vídeo de decenas de pasos.
- Prototipado de storyboards: convertir ilustraciones o conceptos fijos en secuencias animadas con movimiento de cámara controlado por texto para validar ideas antes de una producción mayor.
- Efectos y transiciones en postproducción: usar el refinador opcional de 1080p para elevar tomas generadas y conservar el audio del primer muestreo, integrándolo en un pipeline de edición.
- Generación de vídeo con sonido para videojuegos o experiencias interactivas: crear clips de ambiente o cinemáticas cortas con audio incorporado sin un pipeline separado de audio.
- Automatización de flujos creativos en ComfyUI: encadenar el modelo con nodos de entrada de imagen y salida de vídeo para generar variaciones masivas de un mismo concepto con distintos prompts.
- Investigación en generación de vídeo-audio conjunto: servir como referencia reproducible de un modelo destilado de pocos pasos sobre arquitectura H3, con flujos y parámetros de muestreo documentados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El peso principal ocupa 20,00 GiB en disco; el refinador opcional añade 40,85 GB. El cargador Lite fragmenta atención y feed-forward para reducir el pico de memoria, pero no se indica la VRAM mínima.
- GPU recomendadas: no disponible. Por el tamaño de los pesos (20 GiB) y el uso de BF16 en las actualizaciones de bajo rango, se requiere una GPU con al menos 24 GB de VRAM para cargar el modelo principal sin offloading; no se especifican modelos concretos.
- Cabe en GPU de consumo: no confirmado. Una RTX 4090 (24 GB) es el límite inferior plausible para el peso principal, pero el paquete completo con VAE y codificador Qwen probablemente exija más memoria o descarga a RAM/CPU.
- Opciones de despliegue: ComfyUI (librería declarada en el repositorio), con nodos personalizados incluidos en el ZIP de instalación. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusión de vídeo.
- Latencia y throughput: no disponible. Solo se indica que la inferencia se completa en 3 pasos (4 con refinador), sin tiempos medidos.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables en la información proporcionada para establecer una comparativa rigurosa con otros modelos de generación de vídeo-audio. Los modelos de la misma categoría (difusión de vídeo con audio, como los de la familia H3 o alternativas image-to-video) no aparecen con parámetros, contexto ni licencia en la información disponible, por lo que la comparativa se declara no disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| LynnReal-Omni-2-Flash-3 | no disponible | no disponible | no disponible | no disponible | Hugging Face (ComfyUI) |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se especifica la licencia del modelo ni de los pesos, por lo que el uso comercial no está autorizado de forma explícita y debe consultarse con el autor antes de producción.
- El repositorio no incluye los tres componentes compartidos necesarios (codificador Qwen, VAE ligero de 26 bloques y VAE de audio); hay que descargarlos por separado siguiendo la guía de pesos, lo que añade dependencias externas y tamaño adicional.
- El refinador a 1080p es un modelo aparte de 40,85 GB, lo que duplica con creces el espacio en disco y la memoria necesaria si se activa.
- El modelo está orientado a prompts en inglés y chino; no se declara soporte para castellano ni otros idiomas.
- Riesgo de alucinación y artefactos visuales o de audio propios de los modelos de difusión de vídeo destilados a pocos pasos; no se documentan evaluaciones de fidelidad ni de sincronía audio-vídeo.
- No se publican benchmarks, métricas de calidad ni comparativas, lo que impide verificar las afirmaciones de "ultra-alta calidad" de la model card.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria muy limitada.
- Los parámetros de muestreo (Euler, simple, 3 pasos, shifts 12/3) se indican como fijos; desviarse de ellos puede degradar la salida.
- No se especifican requisitos mínimos de hardware ni tiempos de inferencia, lo que dificulta planificar el despliegue.

## Enlaces

- Hugging Face: https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-3-ComfyUI
- Paquete de instalación ComfyUI (ZIP): https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-3-ComfyUI/resolve/main/Omni2_Flash_ComfyUI.zip
- Flujo de trabajo JSON de ejemplo: https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-3-ComfyUI/resolve/main/examples/omni2_flash3_lite_reference.json
- Colección Omni 2: https://huggingface.co/collections/stdstu123/lynnreal-omni-20
- Vídeo de ejemplo (Deep-sea creature, 15 s, estéreo): https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-3-ComfyUI/resolve/main/examples/deepsea_flash3_15s.mp4
- Refinador 1080p opcional: https://huggingface.co/stdstu123/LynnReal-Omni-2-1080p-Refiner
- Pesos principales (safetensors, 20,00 GiB): https://huggingface.co/stdstu123/LynnReal-Omni-2-Flash-3-ComfyUI/resolve/main/diffusion_models/omni2_flash3_lite.safetensors
- Guía de pesos compartidos: https://github.com/LynnReal-AI/LynnReal/blob/main/lynnreal-omni/comfyui/WEIGHTS.md
- Instrucciones de instalación para agentes: https://github.com/LynnReal-AI/LynnReal/blob/main/lynnreal-omni/comfyui/AGENTS.md
