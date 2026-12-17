# Pixfanthav/Z-Image-Turbo-Kroma

## Resumen

Z-Image-Turbo-Kroma es una conversión del modelo de generación de imágenes Z-Image-Turbo (desarrollado por Tongyi-MAI, el laboratorio de IA de Alibaba) empaquetada específicamente para Kroma, una aplicación de inferencia de modelos de imagen sobre la NPU de teléfonos con chipset Snapdragon. El repositorio no contiene un modelo nuevo entrenado desde cero, sino los pesos del modelo base reorganizados y recuantizados al formato y layout que espera el motor de Kroma.

El paquete incluye el transformador de difusión en fp16 y una variante con bloques en 8 bits, el codificador de texto Qwen3-4B cuantizado a 8 bits y el VAE, todo ello en un repositorio de 23,3 GB. La relevancia de esta ficha es acotada: se trata de un artefacto de despliegue para un runtime concreto (Kroma), no de un checkpoint de propósito general, por lo que no debe cargarse con herramientas estándar como diffusers, ComfyUI o vLLM.

La licencia declarada es Apache 2.0, heredada del modelo base, y la conversión la realiza un autor independiente (Pixfanthav) sin afiliación con los creadores originales de Z-Image-Turbo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para generacion de imagenes (transformador de difusion + codificador de texto Qwen3-4B + VAE); detalles internos del transformador no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp16 (transformador completo) y 8 bits (bloques del transformador y text encoder) |
| Idiomas soportados | no disponible (el codificador de texto es Qwen3-4B, multilingue, pero no se detalla el soporte efectivo de prompts) |
| Licencia | Apache 2.0 |
| Formato de pesos | Layout propietario del motor Kroma (no compatible con safetensors/GGUF estandar); repo de 23,3 GB |

## Arquitectura y entrenamiento

El modelo subyacente es Z-Image-Turbo de Tongyi-MAI, un modelo de difusion para texto-a-imagen. La model card de esta conversión no describe la arquitectura interna del transformador, el número de parámetros ni el proceso de entrenamiento del modelo base (tokens, composición del dataset, técnicas de destilación o ajuste). Lo único documentado es la composición del paquete: un transformador en fp16, una variante `transformer_i8` con los ficheros de bloque en 8 bits compartiendo el resto con fp16, un text encoder Qwen3-4B en 8 bits y un VAE.

La innovación técnica de esta ficha no está en el modelo sino en el empaquetado: todos los ficheros han sido modificados por Kroma, con los pesos almacenados en otro formato numérico y reorganizados al layout del motor, de modo que la aplicación pueda ejecutar la inferencia sobre la NPU del Snapdragon. No se documenta si la conversión incluye cambios en el grafo de cómputo, fusión de operadores o calibración específica para la NPU.

## Capacidades

- Generación de imágenes a partir de prompts de texto (texto-a-imagen), heredada de Z-Image-Turbo.
- Ejecución en la NPU de teléfonos Snapdragon mediante la aplicación Kroma.
- Dos modos de precisión seleccionables en la pantalla de descarga de la app: fp16 y 8 bits.
- Codificación de prompts mediante Qwen3-4B, lo que aporta comprensión de instrucciones textuales complejas en varios idiomas (soporte efectivo no documentado).
- No se documentan capacidades de edición de imagen, inpainting, control por imagen, tool calling, agentes ni modo de razonamiento.
- No se documenta soporte de system prompts ni de parámetros de generación específicos.

## Casos de uso

- Generación de imágenes en dispositivo móvil sin conexión: la aplicación Kroma descarga los pesos y ejecuta el modelo en la NPU del Snapdragon, permitiendo crear imágenes a partir de texto localmente, sin enviar prompts a un servidor y sin depender de la nube.
- Prototipado de prompts para Z-Image-Turbo en movilidad: un desarrollador o diseñador puede probar ideas de prompts en el teléfono y validar la estética antes de ejecutar la versión completa en un equipo con GPU.
- Integración en aplicaciones Android que usen Kroma como motor: el paquete está pensado para que la app lo descargue automáticamente, de modo que un desarrollador que construya sobre Kroma puede ofrecer generación de imágenes local a sus usuarios.
- Demostraciones y pruebas de concepto de IA generativa on-device: útil para evaluar latencia y calidad de imagen en hardware móvil sin infraestructura de servidores.
- Generación de recursos visuales de baja fidelidad en flujos creativos: bocetos, variaciones de concepto y exploración de estilo directamente en el dispositivo durante una sesión de diseño.
- Evaluación comparativa de cuantización: al ofrecer fp16 e 8 bits, permite medir en el mismo dispositivo la pérdida de calidad frente a la reducción de memoria y el aumento de velocidad.
- Uso educativo: sirve para ilustrar cómo se adapta un modelo de difusión de gran tamaño a las restricciones de memoria y cómputo de una NPU móvil.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Hardware objetivo: NPU de teléfonos con chipset Snapdragon (modelos concretos no especificados en la model card).
- Repositorio de 23,3 GB; la variante 8 bits reduce el espacio de los bloques del transformador y del text encoder respecto a fp16, pero no se detalla el tamaño exacto de cada variante.
- No está pensado para GPU de escritorio ni para servidores; no hay datos de VRAM para A100, H100 o RTX 4090.
- No cabe en una GPU consumer en el sentido habitual porque el formato de pesos es propietario de Kroma y no lo cargan los runtimes estándar.
- Opciones de despliegue: exclusivamente la aplicación Kroma (https://github.com/Pixfanthav/Kroma), que descarga los ficheros desde la pantalla de descarga de la app. No es compatible con vLLM, llama.cpp, Ollama, TGI, diffusers ni ComfyUI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Z-Image-Turbo-Kroma (este) | Difusion texto-a-imagen, empaquetado para Kroma | no disponible | no disponible | Apache 2.0 | Hugging Face, solo para Kroma |
| Z-Image-Turbo (Tongyi-MAI) | Difusion texto-a-imagen, modelo base | no disponible | no disponible | Apache 2.0 (segun este repo) | Hugging Face, uso general con diffusers |
| Modelos de difusion on-device tipo Stable Diffusion 1.5 cuantizado | Difusion texto-a-imagen para movil | ~860 M (UNet) | no disponible | CreativeML OpenRAIL-M | Amplia, multiples runtimes |

La comparación es limitada porque no se dispone de parámetros ni benchmarks del modelo base en la información proporcionada. La diferencia clave frente a Z-Image-Turbo original es el formato de pesos y el runtime: este repositorio solo funciona con Kroma, mientras que el original se carga con herramientas estándar de difusión.

## Limitaciones y advertencias

- Los ficheros están en el layout del motor Kroma y no están pensados para cargarse con otro software; intentar usarlos con diffusers, ComfyUI u otras herramientas fallará.
- Todos los pesos han sido modificados por Kroma (otro formato numérico y reorganización), por lo que no son intercambiables con el checkpoint original de Z-Image-Turbo.
- Kroma es un proyecto independiente no afiliado ni respaldado por los creadores de Z-Image-Turbo; el soporte y el mantenimiento dependen del autor de la conversión.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar los ficheros LICENSE y NOTICE del repositorio, que no se han podido inspeccionar en detalle.
- No hay información sobre sesgos, riesgo de alucinación visual, fidelidad de los prompts ni calidad de imagen en la model card.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, lo que indica que es un artefacto recién publicado y sin validación comunitaria.
- El tamaño de 23,3 GB puede ser problemático en dispositivos con almacenamiento limitado; la variante 8 bits reduce el peso pero no se documenta cuánto.
- No se especifican los Snapdragon compatibles ni los requisitos mínimos de RAM, lo que impide garantizar el funcionamiento en un dispositivo concreto.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Pixfanthav/Z-Image-Turbo-Kroma
- Aplicación Kroma: https://github.com/Pixfanthav/Kroma
- Modelo base Z-Image-Turbo: https://huggingface.co/Tongyi-MAI/Z-Image-Turbo
