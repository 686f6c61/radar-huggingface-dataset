# rhymeas/CreativeField-Fibo-Writer-2B

## Resumen

CreativeField Fibo Writer 2B es un modelo derivado de Qwen3-VL-2B-Instruct, afinado por el usuario rhymeas para actuar como "prompt writer" del modelo de generación de imágenes Fibo 2.0 de Bria AI dentro de ComfyUI. Su función es transformar una petición breve del usuario (y, en el caso de ediciones, la imagen de entrada) en una descripción de escena larga y estructurada que Fibo utiliza después para generar o editar la imagen. Sustituye al writer estándar de Fibo, basado en Qwen3-VL-8B, reduciendo el peso de 9,4 GB a 2,85 GB en int8 y aproximadamente duplicando la velocidad del paso de escritura.

El modelo conserva la arquitectura multimodal de Qwen3-VL-2B (transformer con torre de visión), pero el ajuste se ha centrado exclusivamente en la generación de descripciones de escena y, de forma destacada, en la preservación literal de texto rotulado (rótulos, carteles, menús, matrículas). El resultado es un componente especializado de un pipeline generativo, no un modelo de propósito general: su utilidad está acotada al ecosistema Fibo/ComfyUI.

Es relevante ahora porque demuestra una estrategia de destilación práctica (teacher de 8B, student de 2B) para reducir requisitos de hardware en pipelines de difusión con control de texto, un problema habitual en flujos de generación de imágenes con tipografía fiel. La licencia Apache 2.0 y el formato int8 específico de ComfyUI facilitan su integración local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL-2B-Instruct) con torre de visión; capas lineales del LM en int8 |
| Parametros totales | 2B (heredados de Qwen3-VL-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | int8 tensorwise con ConvRot (grupo 256) en 196 capas lineales; visión y embedding en bf16 |
| Idiomas soportados | No disponible (la model card menciona siete idiomas en los datos de lettering, con ä, ß, é y €) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (int8 ConvRot para ComfyUI) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-VL-2B-Instruct, un transformer multimodal con torre de visión, y se afina mediante LoRA de rango 64 sobre las capas de atención y MLP del modelo de lenguaje, con pérdida calculada únicamente sobre los tokens de respuesta, durante 2 épocas y con learning rate 2e-4. Posteriormente el adaptador se fusiona en el modelo base y se aplica cuantización int8 ConvRot (rotación Hadamard antes del redondeo int8 por filas) con grupo de 256 sobre las 196 capas lineales del LM; la torre de visión y la tabla de embeddings permanecen en bf16.

Los datos de entrenamiento se generaron por destilación desde Qwen3-VL-8B-Instruct como teacher, usando los system prompts y el muestreo propios de Fibo: 800 peticiones de edición y 200 de creación sobre 400 imágenes de Fibo, más 820 peticiones de lettering (340 escenas con texto exacto conocido en siete idiomas, 240 renderizadas por Fibo con dos ediciones cada una). Se aplicó un filtro de calidad que solo conservaba respuestas de lettering que contuvieran literalmente todas las cadenas requeridas (el 8B lo logró en el 98 % de los casos), quedando 1.702 filas de entrenamiento. La innovación principal es el uso de datos de lettering con cadenas verificables para evitar que el writer parafrasee el texto rotulado, problema que en la primera versión provocaba que Fibo inventara palabras en los rótulos.

## Capacidades

- Generación de descripciones de escena largas y estructuradas a partir de peticiones breves, adaptadas al formato que espera Fibo 2.0.
- Escritura de prompts de edición de imagen: cambios de texto en rótulos, cambios de color de prendas, eliminación de objetos, modificaciones parciales ("cambia solo X, deja Z igual").
- Preservación literal de cadenas de texto rotulado en varios idiomas (rótulos de calle, carteles de tienda, etiquetas, pósteres con fechas, menús de pizarra con precios, neones, furgonetas, portadas de libros, camisetas), incluyendo caracteres como ä, ß, é y €.
- Procesamiento multimodal de entrada: acepta la imagen de entrada en tareas de edición, gracias a la torre de visión heredada de Qwen3-VL-2B.
- No se documenta soporte de tool calling, function calling, agentes ni modo thinking en la información disponible.
- Capacidades multilingües limitadas a lo observado en los datos de entrenamiento (siete idiomas en lettering); no se especifica la cobertura general.

## Casos de uso

- Generación de imágenes con tipografía fiel en ComfyUI: el modelo escribe la descripción de escena con las cadenas de texto exactas que deben aparecer en la imagen, evitando que Fibo invente palabras en rótulos, carteles o menús.
- Edición de rótulos en imágenes existentes: sustituir un texto por otro ("cambia el cartel a RUA DO SOL") manteniendo el resto de la escena, gracias a los datos de edición con instrucciones de preservación.
- Flujos de trabajo con requisitos de hardware modestos: al ocupar 2,85 GB en int8 y ejecutar el paso de escritura en 6-13 s frente a 18-26 s del writer de 8B, permite iterar en GPUs de consumo dentro de ComfyUI.
- Prototipado rápido de pipelines de difusión: la integración se reduce a colocar el safetensors en `ComfyUI/models/text_encoders` y seleccionarlo en el `CLIPLoader` con tipo `fibo2`, sin cambios adicionales en el grafo.
- Generación de material gráfico multilingüe: menús de pizarra con precios, carteles de comercio, señalización urbana y portadas, con soporte de caracteres diacríticos y símbolos monetarios.
- Automatización de descripciones para edición por lotes: el modelo puede producir prompts de edición consistentes (cambio de color de prenda, eliminación de objetos) sobre conjuntos de imágenes con seeds fijas, como se documenta en las comprobaciones del autor.
- Integración en la aplicación CreativeField: el modelo se descarga automáticamente desde el repositorio de GitHub del autor, lo que facilita su uso en ese entorno concreto.

## Benchmarks y rendimiento

| Prueba | Este writer (2B int8) | Qwen3-VL-8B int8 (estándar) |
|---|---|---|
| Lettering retenido (92 peticiones con cadenas requeridas) | 91 de 92 cadenas exactas | 91 de 92 cadenas exactas |
| Tamaño en disco | 2,85 GB | 9,4 GB |
| Paso de escritura en edición | 6-13 s | 18-26 s |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K u otros) en la información disponible. Las comprobaciones cualitativas del autor sobre imágenes con seeds 11 y 23 (rótulos callejeros, menú de pizarra, ediciones de texto, retratos, grupos de personas, manos de alfarero, cambio de color de chaqueta, eliminación de un mapa) indican paridad con el writer de 8B en caras, manos y ediciones, y calidad de lettering equivalente.

## Requisitos de hardware

- VRAM estimada: alrededor de 3 GB para los pesos en int8, más el overhead de ComfyUI y del pipeline de Fibo; el consumo total dependerá del grafo completo.
- GPU recomendadas: cualquier GPU con al menos 4-6 GB de VRAM libre para el text encoder; el modelo está pensado para ejecutarse junto a Fibo 2.0, que tiene sus propios requisitos.
- Cabe en GPU de consumo: sí, en tarjetas como RTX 3060, 4060, 4070 o superiores, siempre que el resto del pipeline quepa en memoria.
- Opciones de despliegue: ComfyUI (formato nativo int8 ConvRot), con integración directa mediante `CLIPLoader` tipo `fibo2`; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: paso de escritura de 6-13 s en edición según el autor; no se especifica la GPU utilizada para medir ni el throughput en tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Función | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CreativeField Fibo Writer 2B (este) | 2B | No disponible | Prompt writer para Fibo 2.0 en ComfyUI | Apache 2.0 | Hugging Face |
| Qwen3-VL-8B-Instruct (writer estándar de Fibo) | 8B | No disponible | Prompt writer para Fibo 2.0 | Apache 2.0 | Hugging Face |
| Qwen3-VL-2B-Instruct (base) | 2B | No disponible | Modelo multimodal general | Apache 2.0 | Hugging Face |

La comparación relevante es con el writer estándar de Fibo: este modelo ofrece paridad en las pruebas de lettering y edición con la mitad de parámetros, un tercio del tamaño en disco y aproximadamente la mitad de latencia. Frente a Qwen3-VL-2B-Instruct, la diferencia es de especialización: el base es un modelo general y este está afinado exclusivamente para el formato de prompts de Fibo, por lo que su rendimiento en tareas generales no está evaluado.

## Limitaciones y advertencias

- Modelo altamente especializado: fuera del pipeline Fibo/ComfyUI su utilidad es muy limitada; no está diseñado para conversación general, código, matemáticas ni razonamiento abierto.
- No se han publicado evaluaciones de sesgos; al derivar de Qwen3-VL-2B hereda los sesgos del modelo base y de los datos de destilación.
- Riesgo de alucinación en textos rotulados fuera de la distribución de entrenamiento: el filtro de calidad garantiza fidelidad en los datos vistos, pero no hay garantía en escenas o idiomas no cubiertos.
- Cobertura lingüística no especificada: los siete idiomas de los datos de lettering no equivalen a soporte multilingüe general.
- Longitud de contexto no documentada; el rendimiento en peticiones muy largas o con muchas cadenas de texto simultáneas no está verificado.
- Dependencia de un formato de cuantización concreto (int8 ConvRot de ComfyUI): no es portable directamente a otros runtimes sin reconversión.
- Licencia Apache 2.0 permite uso comercial, pero el modelo depende de Fibo 2.0 (Bria AI) y de Qwen3-VL; conviene revisar las condiciones de esos componentes por separado.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay validación independiente de las afirmaciones del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rhymeas/CreativeField-Fibo-Writer-2B
- Modelo base: https://huggingface.co/Qwen/Qwen3-VL-2B-Instruct
- Teacher: https://huggingface.co/Qwen/Qwen3-VL-8B-Instruct
- Repositorio CreativeField: https://github.com/rhymeas/Creativefield
