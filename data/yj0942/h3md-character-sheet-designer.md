# yj0942/H3MD-Character-Sheet-Designer

## Resumen

H3MD Character Sheet Designer es un node pack para ComfyUI que automatiza la generación de hojas de referencia de personajes (character sheets) mediante el modelo de difusión Qwen Image 2.1. El plugin, desarrollado por el usuario yj0942 y distribuido bajo licencia AGPL-3.0-or-later, permite crear una imagen base de cuerpo completo y derivar de ella el resto de vistas (turnaround, retratos 2x2, poses) manteniendo la coherencia de rostro, ropa y fondo. No se trata de un modelo de pesos, sino de una herramienta de orquestación de flujos de trabajo en ComfyUI.

El paquete incluye una librería de poses, un armario de vestuario, maniquíes de ángulo y un workflow de ejemplo. Para su funcionamiento depende de otros nodos externos: ComfyUI-Prompt-Enhancer (con sus modelos GGUF qwenimage-pe), comfyui_controlnet_aux (DWPose) y TE-Speed-VOSR2. El repositorio de Hugging Face actúa únicamente como espejo de descarga; el código fuente y la documentación se mantienen en GitHub.

La relevancia de esta ficha es acotada: el artefacto no contiene pesos de modelo, su versión es v0.1.0, no registra descargas ni interacciones y no publica especificaciones técnicas del modelo subyacente. La información disponible se limita a la model card y a los metadatos del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (el paquete es un node pack para ComfyUI; el modelo subyacente es Qwen Image 2.1, cuyas especificaciones no se detallan) |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el modelo; el plugin depende de modelos GGUF qwenimage-pe a través de ComfyUI-Prompt-Enhancer |
| Idiomas soportados | No disponibles (la documentación del plugin está en inglés y chino) |
| Licencia | AGPL-3.0-or-later (el paquete no incluye pesos; Qwen Image 2.1 tiene su propia licencia) |
| Formato de pesos | No aplica al plugin; los modelos auxiliares se distribuyen en GGUF (qwenimage-pe) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura del modelo subyacente Qwen Image 2.1 en la documentación proporcionada. El artefacto analizado es un conjunto de nodos personalizados para ComfyUI que estructura un pipeline de generación de imágenes en varias fases: una imagen base de cuerpo completo y la derivación del resto de vistas a partir de ella. El flujo emplea DWPose (a través de comfyui_controlnet_aux) para el control de pose y TE-Speed-VOSR2 como componente adicional del pipeline.

No se documentan datos de entrenamiento, número de tokens, composición del dataset ni procesos de RLHF o DPO, dado que el paquete no entrena ningún modelo. La innovación técnica declarada es la coherencia entre vistas: al generar todas las imágenes a partir de una base común, se preservan el rostro, la vestimenta y el fondo, lo que evita la deriva visual típica de generar cada vista de forma independiente.

## Capacidades

- Generación de hojas de referencia de personajes con múltiples vistas coherentes entre sí.
- Modo "Hero + 4": una imagen principal más cuatro vistas derivadas.
- Modo turnaround o tres vistas (vista frontal, lateral y trasera).
- Retratos en cuadrícula 2x2 para detalle facial.
- Cuerpo completo en cuadrícula 2x2 con variaciones de pose.
- Control de pose mediante DWPose a través de comfyui_controlnet_aux.
- Librería de poses, armario de vestuario y maniquíes de ángulo incluidos en el paquete.
- Mejora de prompts mediante ComfyUI-Prompt-Enhancer con modelos GGUF qwenimage-pe.
- Integración como panel de un solo clic dentro de ComfyUI, con workflow de ejemplo listo para arrastrar.

## Casos de uso

- Preproducción de personajes para animación o videojuegos: el plugin genera una hoja de referencia completa con vistas coherentes a partir de una única descripción, lo que reduce el trabajo manual de mantener consistencia entre ángulos.
- Diseño de personajes para cómic e ilustración: el modo turnaround permite obtener las tres vistas canónicas necesarias para modelar o dibujar el personaje en distintas orientaciones sin que cambien rostro ni vestuario.
- Creación de fichas de personaje para narrativa transmedia: el modo Hero + 4 produce una imagen principal y cuatro derivadas que sirven como referencia compartida entre equipos de arte y guion.
- Exploración de vestuario: el armario incluido en el paquete permite iterar sobre la ropa del personaje manteniendo la identidad facial fija entre variantes.
- Generación de retratos de detalle: el modo 2x2 de cabeza facilita primeros planos coherentes para fichas de expresión o para alimentar pipelines de animación facial.
- Documentación de assets para estudios pequeños: al ejecutarse dentro de ComfyUI con un workflow de ejemplo, un artista individual puede producir hojas de referencia estandarizadas sin infraestructura adicional más allá de una instalación local de ComfyUI.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. Depende enteramente del modelo Qwen Image 2.1 y de los modelos auxiliares (qwenimage-pe GGUF, DWPose, TE-Speed-VOSR2), cuyas especificaciones no se detallan en la documentación.
- GPU recomendadas: no disponibles.
- Compatibilidad con GPU de consumo: no confirmada; requiere verificar los requisitos de Qwen Image 2.1 y de los nodos dependientes.
- Opciones de despliegue: ComfyUI con los nodos ComfyUI-Prompt-Enhancer, comfyui_controlnet_aux (DWPose) y TE-Speed-VOSR2 instalados en `ComfyUI/custom_nodes/`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada herramientas comparables de generación de hojas de referencia de personajes integradas en ComfyUI, ni se dispone de datos de rendimiento del modelo subyacente para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- El repositorio no contiene pesos de modelo: es un espejo de descarga de un node pack; el modelo generativo real es Qwen Image 2.1, con licencia propia que debe verificarse por separado.
- Versión v0.1.0 sin descargas ni interacciones registradas: madurez y soporte comunitario no verificables.
- Depende de tres nodos externos (ComfyUI-Prompt-Enhancer, comfyui_controlnet_aux, TE-Speed-VOSR2) y de sus modelos asociados; cualquier cambio en ellos puede romper el flujo.
- La licencia AGPL-3.0-or-later impone obligaciones de copyleft sobre el código del plugin que pueden afectar a integraciones en productos de código cerrado.
- No se documentan sesgos, tasas de alucinación visual ni limitaciones idiomáticas del modelo subyacente.
- La documentación mezcla inglés y chino; no se garantiza documentación completa en castellano.
- Al ser una versión temprana, la interfaz y los workflows de ejemplo pueden cambiar sin compatibilidad hacia atrás.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yj0942/H3MD-Character-Sheet-Designer
- Código fuente y documentación en GitHub: https://github.com/1113800942/ComfyUI-H3MD-Character-Sheet-Designer
- Espejo de descarga: sustituir `huggingface.co` por `hf-mirror.com` en la URL del repositorio
- Imágenes de ejemplo: https://raw.githubusercontent.com/1113800942/ComfyUI-H3MD-Character-Sheet-Designer/main/docs/images/hero4.jpg, https://raw.githubusercontent.com/1113800942/ComfyUI-H3MD-Character-Sheet-Designer/main/docs/images/turnaround.jpg, https://raw.githubusercontent.com/1113800942/ComfyUI-H3MD-Character-Sheet-Designer/main/docs/images/head22.jpg, https://raw.githubusercontent.com/1113800942/ComfyUI-H3MD-Character-Sheet-Designer/main/docs/images/body22_poses.jpg
