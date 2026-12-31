# strangelab/Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF

## Resumen
Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF es un par de ficheros GGUF publicado por el usuario strangelab que contiene el codificador de texto (encoder) y el proyector multimodal (mmproj) necesarios para usar Qwen Image Edit dentro de ComfyUI. No es un modelo generativo completo: se trata de una cuantización optimizada a Q4_K_M del codificador Qwen2.5-VL-7B-Instruct junto con un proyector Q8_0, pensada para ocupar menos espacio en disco que la pareja original publicada por ggml-org.

El paquete reduce la descarga combinada en 447 MB (de 5,536 GB a 5,089 GB) manteniendo una salida de condicionamiento idéntica a la de referencia en las cuatro pruebas realizadas. Es relevante porque permite ejecutar flujos de edición de imagen con Qwen Image Edit en equipos con espacio limitado, siempre que se disponga por separado del modelo de difusión, el VAE y el adaptador Lightning correspondientes.

El modelo base es Qwen2.5-VL-7B-Instruct (7.070.619.136 parámetros), con licencia Apache 2.0 y orientado a pipeline image-to-image. El repositorio ocupa 5,1 GB y acumula 8.029 descargas desde su creación el 17 de diciembre de 2026.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (familia Qwen2.5-VL), cuantizado en GGUF |
| Parametros totales | 7.070.619.136 (modelo base Qwen2.5-VL-7B-Instruct) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M para el encoder, Q8_0 para el proyector (mmproj) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos ficheros: encoder y mmproj) |

## Arquitectura y entrenamiento
El modelo es una cuantización GGUF del codificador de texto basado en Qwen2.5-VL-7B-Instruct. El autor no ha publicado detalles sobre el proceso de entrenamiento, ya que se trata de un trabajo de cuantización y empaquetado, no de un modelo entrenado desde cero. La innovación destacable es la compactación del par encoder + proyector: se conservan 338 tensores del encoder sin cambios y se reduce el tamaño total en 447.069.088 bytes respecto a la pareja original de ggml-org.

La validación realizada compara la salida de condicionamiento con la referencia Q4_K_M + Q8_0 de ggml-org en cuatro casos de edición sobre las imágenes Kodak 01 y 07, ejecutados en ComfyUI 0.49.0 sobre CPU de Apple M4. Se compararon 7.831.040 valores float32 obteniendo coincidencia exacta en los cuatro casos. El autor no ha evaluado calidad de imagen, velocidad de inferencia ni memoria pico.

## Capacidades
- Generacion de condicionamiento para edicion de imagen (image-to-image) dentro de ComfyUI.
- Codificacion conjunta de prompt de texto e imagen de referencia para Qwen Image Edit y Edit Plus.
- Compatible con el nodo CLIPLoaderGGUF de ComfyUI-GGUF.
- Proyecta las caracteristicas del encoder al espacio del modelo de difusion mediante el mmproj Q8_0.
- No es un modelo conversacional: no puede usarse como chat.
- Soporte de modos de edicion con prompt dual (que cambiar y que mantener).
- Compatible con flujos de cuatro pasos mediante el adaptador Lightning.

## Casos de uso
- Edicion fotografica local en ComfyUI: cargar una foto, describir el cambio (por ejemplo, cambiar el color de una tetera) y generar la imagen editada con el modelo de difusion Qwen Image Edit 2511 en cuantizacion Q3_K_S. El par GGUF reduce el espacio en disco frente a la version original.
- Flujos reproducibles con semilla fija: el workflow proporcionado incluye prompt y semilla fijos, lo que permite repetir resultados exactos en maquinas con Apple Silicon (probado en un Mac de 64 GB con resultado identico al montaje manual).
- Despliegue en equipos con almacenamiento limitado: equipos donde los 5,5 GB de la pareja original resultan problematicos pueden usar esta version de 5,09 GB sin cambiar la salida de condicionamiento.
- Integracion en pipelines personalizados con ComfyUI-GGUF: el nodo CLIPLoaderGGUF detecta automaticamente el proyector si se coloca junto al encoder en la misma carpeta, simplificando la configuracion.
- Prototipado de edicion de imagen con modelos cuantizados: combinado con el modelo de difusion Q3_K_S de unsloth y el adaptador Lightning de cuatro pasos, el flujo completo ocupa unos 15,47 GB, apto para estaciones de trabajo consumer.
- Pruebas de regresion de condicionamiento: el autor valida con cuatro condiciones de edicion sobre imagenes Kodak, un metodo replicable para verificar que otras cuantizaciones producen la misma salida.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Tamano original del par Q4_K_M + Q8_0 (bytes) | 5.536.191.744 |
| Tamano compacto del par (bytes) | 5.089.122.656 |
| Reduccion combinada (bytes) | 447.069.088 |
| Tamano del encoder compacto (bytes) | 4.236.002.944 |
| Tamano del proyector Q8 (bytes) | 853.119.712 |
| Tensores del encoder sin cambios | 338 |
| Casos de edicion emparejados | 4 |
| Coincidencias exactas de condicionamiento | 4 de 4 |
| Valores float32 comparados | 7.831.040 |

La comparativa del autor incluye tambien la cuantizacion Unsloth IQ4_XS (5,089 GB) con 0 de 1 coincidencia exacta en la prueba realizada; el autor aclara que esa diferencia no implica peor calidad de imagen. No hay benchmarks de calidad de imagen, velocidad ni memoria pico publicados.

## Requisitos de hardware
- El par de ficheros ocupa 5,09 GB en disco; se necesita espacio adicional para el modelo de difusion (por ejemplo, Q3_K_S de 2511), el adaptador Lightning y el VAE (el flujo completo suma 15,47 GB).
- En un Mac de 64 GB el flujo completo se ejecuta con resultado identico al montaje manual en una imagen de 1024 × 1024.
- En un Mac de 24 GB el autor detuvo una prueba por presion de memoria.
- No se ha medido latencia ni throughput.
- Compatible con ComfyUI + ComfyUI-GGUF (version 1.1.10 probada con ComfyUI 0.50.0); no es compatible con vLLM, llama.cpp server ni Ollama como modelo conversacional porque no es un chat model.
- No hay datos de VRAM minima especifica para GPU consumer.

## Comparativa con modelos similares

| Modelo | Tamano del par | Coincidencias exactas | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este compact Q4_K_M (strangelab) | 5,089 GB | 4 de 4 | Apache 2.0 | Hugging Face, GGUF para ComfyUI |
| Original Q4_K_M (ggml-org) | 5,536 GB | Referencia | Apache 2.0 | Hugging Face, GGUF |
| Unsloth IQ4_XS | 5,089 GB | 0 de 1 probado | Apache 2.0 | Hugging Face, GGUF |

## Limitaciones y advertencias
- El paquete solo contiene el encoder y el proyector: sin modelo de difusion, VAE y adaptador no es funcional. No puede usarse como modelo de chat.
- Solo procesa ingles.
- La validacion se limita a cuatro casos de condicionamiento: no hay datos de calidad visual, velocidad o memoria.
- La cuantizacion Q4_K_M puede afectar a la calidad en prompts mas complejos o imagenes con mas detalle; el autor no lo ha evaluado.
- La prueba de Unsloth IQ4_XS muestra que cuantizaciones distintas del encoder pueden cambiar la salida de condicionamiento.
- En Mac con 24 GB de memoria puede fallar por presion de memoria.
- Qwen Image 2.1 emplea un encoder diferente y no es compatible.
- El workflow requiere instalar los cinco ficheros manualmente y respetar los nombres de carpeta (`StrangeLab-Edit` para el encoder y el proyector).

## Enlaces
- Repositorio en Hugging Face: https://huggingface.co/strangelab/Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF
- Workflow de ComfyUI Qwen Edit 2511: https://huggingface.co/strangelab/Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF/resolve/main/workflows/Qwen-Edit-2511-full.json?download=true
- Licencia del workflow: https://huggingface.co/strangelab/Qwen-Image-Edit-Text-Encoder-ComfyUI-GGUF/blob/main/workflows/LICENSE.txt
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-7B-Instruct
- GGUF original de ggml-org: https://huggingface.co/ggml-org/Qwen2.5-VL-7B-Instruct-GGUF
- GGUF Unsloth (IQ4_XS): https://huggingface.co/unsloth/Qwen2.5-VL-7B-Instruct-GGUF
- Modelo de difusion Qwen Image Edit 2511 GGUF (unsloth): https://huggingface.co/unsloth/Qwen-Image-Edit-2511-GGUF
- Adaptador Lightning de cuatro pasos: https://huggingface.co/lightx2v/Qwen-Image-Edit-2511-Lightning
- VAE de Qwen Image (Comfy-Org): https://huggingface.co/Comfy-Org/Qwen-Image_ComfyUI
- Plantilla de workflow en Comfy-Org: https://github.com/Comfy-Org/workflow_templates/blob/b6cb76fd3a58c9ef8d7e8884cb8b32e3507623b9/templates/image_qwen_image_edit_2511.json
- Imagen de ejemplo del flujo: https://raw.githubusercontent.com/alesha-pro/tools/f097202af13ba588b4b2decc556a39de8e8e8dd0/qwen-image-2.1-gguf/examples/qwen21-example.png
