# Vich07/vichstudio-voxcpm2

## Resumen

VichStudio VoxCPM2 es una conversión no oficial a ONNX de `openbmb/VoxCPM2`, un modelo de síntesis de voz (text-to-speech) desarrollado originalmente por OpenBMB. El autor, Vich07, publica el modelo con el objetivo declarado de generar voz dentro del navegador mediante WebGPU, lo que lo convierte en una alternativa orientada al despliegue en cliente para la web en lugar de en servidor. La ficha se publica el 31 de diciembre de 2026 y no registra descargas ni "likes" en el momento de la consulta.

La conversión mantiene la licencia Apache-2.0 del modelo original y transforma los pesos a formato ONNX, dividiéndolos en partes y cuantizándolos en dos variantes (`q4` y `q8`) que corresponden a dos tamaños del modelo de lenguaje interno. El repositorio ocupa 3,9 GB. Al tratarse de un derivado cuantizado de un modelo de TTS, su interés práctico está en la posibilidad de ejecutar síntesis de voz localmente en el navegador sin depender de API externas.

No hay información pública en la ficha sobre idiomas soportados, arquitectura detallada del modelo base, número de parámetros ni evaluación de calidad de la voz. Toda la información de esta ficha se limita a lo que expone la model card del autor y a las etiquetas de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (conversión ONNX de una arquitectura de TTS de openbmb/VoxCPM2) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q4 y q8 (dos tamaños del modelo de lenguaje interno) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | ONNX (dividido en partes) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura del modelo base: solo indica que se trata de una conversión de `openbmb/VoxCPM2` a ONNX, que los pesos se dividieron en partes y se cuantizaron con dos niveles (`q4` y `q8`) para las dos variantes de tamaño del modelo de lenguaje. No se aportan datos sobre número de tokens de entrenamiento, composición del dataset ni procesos de alineación como RLHF o DPO.

La innovación técnica de esta publicación no está en el modelo en sí, sino en el formato de despliegue: ONNX optimizado para WebGPU, pensado para inferencia en el navegador. El autor indica explícitamente que es una conversión no oficial y que los cambios respecto al original se limitan a la conversión, partición y cuantización de los pesos.

## Capacidades

- Síntesis de voz (text-to-speech) a partir de texto.
- Ejecución en navegador mediante ONNX y WebGPU.
- Dos variantes de tamaño (`q4` y `q8`) para ajustar el equilibrio entre requisitos de memoria y calidad.
- Conversión no oficial: se heredan las capacidades del modelo base, pero no se documentan en la ficha.
- No se documenta en la información disponible soporte de clonación de voz, control de emociones, streaming, tool calling ni capacidades multilingües.

## Casos de uso

- Narración en aplicaciones web: el modelo ONNX puede cargarse en el cliente y sintetizar voz sin enviar texto a un servidor, lo que reduce latencia de red y evita exponer contenido del usuario a terceros.
- Accesibilidad en páginas web: leer contenido en voz alta en el propio navegador aprovechando WebGPU, sin depender de servicios de TTS en la nube.
- Generación de audio para contenido educativo o interactivo en el navegador: la inclusión en una web (el autor menciona el sitio VichStudio) sugiere este uso.
- Demos y prototipos sin infraestructura: al ser ONNX y Apache-2.0, permite publicar una demostración de TTS sin servidor GPU propio.
- Aplicaciones de escritorio o híbridas basadas en ONNX Runtime: el formato ONNX es portable a distintos runtimes, no solo el navegador.
- Experimentación en investigación sobre TTS cuantizado en cliente: comparar las variantes `q4` y `q8` permite evaluar el impacto de la cuantización en calidad de voz dentro de un entorno web.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Repositorio de 3,9 GB en disco para los pesos ONNX sin cuantizar/completos; el tamaño de cada variante (`q4` y `q8`) no se detalla.
- Ejecución prevista en navegador con WebGPU: requiere un navegador compatible con WebGPU (Chrome, Edge, Safari recientes) y una GPU con soporte WebGPU.
- No se indican cifras de VRAM ni de memoria necesaria por variante.
- No se indican GPU recomendadas ni si cabe en GPUs de consumo; el uso en WebGPU sugiere que se pretende ejecutar en GPUs de cliente, pero no se aporta confirmación ni mediciones.
- Opciones de despliegue documentadas: ONNX Runtime con backend WebGPU. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables directamente a este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| VichStudio VoxCPM2 | ONNX (q4/q8), TTS web | no disponible | Apache-2.0 | Hugging Face (0 descargas) |
| openbmb/VoxCPM2 | Original TTS | no disponible | Apache-2.0 | Hugging Face |
| Otros TTS ONNX WebGPU | no disponible | no disponible | no disponible | no disponible |

No hay datos suficientes en la información proporcionada para establecer una comparativa técnica con alternativas concretas.

## Limitaciones y advertencias

- Es una conversión no oficial; el autor no garantiza paridad con el modelo original.
- La cuantización `q4`/`q8` puede degradar la calidad de la voz respecto al modelo base no cuantizado.
- No se documentan los idiomas soportados ni el comportamiento multilingüe.
- No se documenta el rendimiento, la latencia ni la calidad subjetiva de la síntesis.
- El modelo tiene 0 descargas y 0 "likes" en el momento de la consulta; no ha sido validado por la comunidad.
- La ejecución en navegador depende de WebGPU, que no está disponible en todos los dispositivos ni navegadores.
- Licencia Apache-2.0: permite uso comercial, con las obligaciones de atribución y aviso de cambios propias de la licencia; el modelo base es de OpenBMB.
- Riesgo de uso indebido de la voz sintética (suplantación, desinformación): aunque no se documenta en la ficha, es un riesgo intrínseco de los modelos TTS y debe considerarse en producción.

## Enlaces

- Hugging Face: https://huggingface.co/Vich07/vichstudio-voxcpm2
- Modelo base: https://huggingface.co/openbmb/VoxCPM2
- Licencia Apache-2.0: https://www.apache.org/licenses/LICENSE-2.0
