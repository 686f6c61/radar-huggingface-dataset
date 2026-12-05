# Vimoo-AI/Vimoo-1.0

## Resumen

Vimoo-1.0 es un modelo generativo de vídeo desarrollado por Vimoo-AI que produce clips a partir de texto (text-to-video) o de una imagen de referencia combinada con texto (image-to-video). Segun la model card, la familia Vimoo 1.0 incluye dos modelos independientes de aproximadamente 11,7B parametros cada uno, uno para cada tarea, y Vimoo-1.0 es la variante de mayor calidad de la familia. El repositorio de Hugging Face empaqueta los pesos en formato diffusers con 11.696.932.656 parametros reales en safetensors y un tamano de repo de 46,8 GB.

El modelo se integra en un sistema de tres etapas: Vimoo-PE (interpretacion y refinado de instrucciones multimodales), Vimoo-Base (generacion de video a 720p, que es lo que se libera como open source) y Vimoo-Enhancer (reconstruccion a 1080p, disponible solo via API). Por tanto, los pesos publicados permiten validar la salida a 720p, mientras que la mejora a 1080p requiere llamar al servicio del autor.

Es relevante ahora porque ofrece una alternativa Apache 2.0 para generacion de video con soporte en diffusers, ComfyUI y MLX (Apple Silicon), lo que facilita su despliegue local y su integracion en pipelines existentes. La salida anunciada es de clips de 5 segundos a 720p, con una variante de e-commerce que genera videos de 20 segundos en formato 9:16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de difusion para generacion de video, libreria diffusers) |
| Parametros totales | 11.696.932.656 (11,7B) |
| Parametros activos | no disponible (no es MoE segun la informacion) |
| Longitud de contexto | no disponible (no aplica en el sentido de LLM; ver limitaciones de duracion) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (libreria diffusers) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna (tipo de backbone, mecanismo de atencion, uso de VAE o de un tokenizer de video). Se sabe que es un modelo de difusion empaquetado para la libreria diffusers con pipeline `image-text-to-video`, y que la familia separa la tarea text-to-video y la tarea image-to-video en dos modelos de aproximadamente 11,7B parametros cada uno. El sistema completo anade dos modulos adicionales no incluidos en este repositorio: Vimoo-PE, que estructura y refina el prompt multimodal, y Vimoo-Enhancer, que regenera la salida a 1080p.

No se han publicado en la informacion disponible datos sobre el numero de tokens o clips de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de alineacion como RLHF o DPO. Tampoco se documentan innovaciones tecnicas concretas (decodificacion especulativa, atencion lineal, etc.). La model card si destaca como pieza critica el modulo Vimoo-PE: el autor afirma que la calidad de la salida depende en gran medida de ese refinado de prompt y recomienda integrarlo o seguir la guia de prompts publicada.

## Capacidades

- Generacion de video a partir de texto (T2V): convierte descripciones de escenas, historias, movimientos de camara y atmosfera en clips de 5 segundos a 720p.
- Generacion de video a partir de imagen y texto (I2V): anima una imagen de referencia manteniendo la apariencia y la consistencia del sujeto, segun la model card.
- Control de movimiento de camara y narrativa mediante prompt.
- Integracion con diffusers mediante pipeline `image-text-to-video`.
- Flujos de trabajo para ComfyUI (repositorio ComfyUI-Vimoo y pesos especificos).
- Ejecucion en Apple Silicon mediante MLX (repositorio Vimoo-1.0-MLX y pesos Lite MLX).
- Variante de e-commerce via API (Vimoo-1.0-Ecom): combina de 1 a 9 imagenes de producto con titulos, descripciones y puntos de venta para generar videos de 20 segundos en 9:16 y 720p.
- Variante Lite via API: prioriza velocidad y menor consumo de recursos, con salida de 5 segundos a 720p.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni audio.

## Casos de uso

- Prototipado de anuncios: generar clips de 5 segundos a 720p a partir de un brief de texto para validar conceptos creativos antes de producir con metodos tradicionales, usando el pipeline diffusers de forma local.
- Animacion de fotografia de producto: con la tarea I2V, animar una imagen de catalogo manteniendo la consistencia del sujeto, util para fichas de producto o redes sociales.
- Creacion de contenido para redes: producir videos cortos a partir de descripciones de escena y movimientos de camara, integrando el modelo en un flujo ComfyUI para iterar rapidamente.
- Generacion de video de e-commerce: la variante Ecom via API admite de 1 a 9 imagenes de producto con textos de venta y devuelve videos de 20 segundos en 9:16, adecuados para escaparates y campanas.
- Storyboarding y previsualizacion: convertir guiones en clips de referencia para equipos de direccion antes del rodaje, aprovechando el control de camara por prompt.
- Despliegue en equipos Apple: usar los pesos MLX para ejecutar Vimoo-Base en Mac con Apple Silicon, util para estudios pequenos sin GPU dedicada.
- Investigacion en generacion de video: al ser Apache 2.0 y estar disponible en diffusers, sirve como base para experimentos de fine-tuning o evaluacion de tecnicas de difusion para video.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 11,7B parametros y pesos en safetensors (repo de 46,8 GB), la inferencia en precision completa requiere hardware de gama alta. El calculo exacto depende de la precision y del pipeline, datos no publicados.
- GPU recomendadas: no especificadas por el autor. Por el tamano del modelo, se orienta a GPU de datacenter (A100, H100) o GPUs profesionales con memoria amplia; no se confirma soporte en consumer GPU.
- Compatibilidad con consumer GPU: no confirmada. Existen pesos Lite y versiones MLX orientadas a equipos de menores prestaciones, pero no se detallan requisitos minimos.
- Opciones de despliegue: diffusers (pipeline `image-text-to-video`), ComfyUI (ComfyUI-Vimoo), MLX en Apple Silicon (Vimoo-1.0-MLX) y API online en vimoo.ai.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone en la informacion proporcionada de datos de rendimiento ni de especificaciones de modelos comparables de la misma categoria, por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parametros | Contexto/duracion | Licencia | Disponibilidad |
|---|---|---|---|---|
| Vimoo-1.0 | 11,7B | clips de 5 s a 720p | apache-2.0 | Hugging Face, ComfyUI, MLX, API |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- La version open source solo cubre Vimoo-Base (720p); la salida a 1080p depende de Vimoo-Enhancer, disponible unicamente via API del autor.
- La calidad depende fuertemente del modulo Vimoo-PE, que no se distribuye con los pesos; sin el, es necesario construir un sistema de prompting propio siguiendo la guia del autor.
- Idioma soportado declarado: solo ingles. El rendimiento en castellano no esta documentado.
- Duracion de salida limitada a 5 segundos por clip en la version base; la variante Ecom llega a 20 segundos pero solo via API.
- No se documentan sesgos, tasas de alucinacion visual ni evaluaciones de seguridad; se desconoce el comportamiento en dominios sensibles.
- Riesgo de inconsistencias de movimiento o defectos visuales en escenas complejas, habitual en modelos de difusion para video; el autor menciona reparacion generativa de defectos como funcion del Enhancer, lo que sugiere que la salida base puede presentarlos.
- Licencia Apache 2.0 permite uso comercial de los pesos, pero el acceso al pipeline completo (PE y Enhancer) esta sujeto a los terminos del servicio online.
- El modelo se publico en octubre de 2026 y se actualizo en diciembre de 2026; el ecosistema (ComfyUI, MLX) puede estar en evolucion y no se garantiza estabilidad de las integraciones.
- No se especifican requisitos minimos de hardware ni cuantizaciones oficiales, lo que dificulta planificar el despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Vimoo-AI/Vimoo-1.0
- Organizacion en Hugging Face: https://huggingface.co/Vimoo-AI
- Web oficial: https://vimoo.ai
- Repositorio principal: https://github.com/Vimoo-AI/Vimoo-1.0
- ComfyUI: https://github.com/Vimoo-AI/ComfyUI-Vimoo
- Pesos ComfyUI: https://huggingface.co/Vimoo-AI/Vimoo-1.0-ComfyUI
- Pesos Lite ComfyUI: https://huggingface.co/Vimoo-AI/Vimoo-1.0-Lite-ComfyUI
- MLX (Apple Silicon): https://github.com/Vimoo-AI/Vimoo-1.0-MLX
- Pesos MLX: https://huggingface.co/Vimoo-AI/Vimoo-1.0-Lite-MLX
- Informe tecnico: https://vimoo.ai/research
- Guia de prompts: https://vimoo.ai/vimoo-docs/api#prompts
