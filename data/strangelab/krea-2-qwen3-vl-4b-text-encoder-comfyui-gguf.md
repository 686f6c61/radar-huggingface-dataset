# strangelab/Krea-2-Qwen3-VL-4B-Text-Encoder-ComfyUI-GGUF

## Resumen

Krea 2 Qwen3-VL 4B text encoder for ComfyUI es una cuantizacion en GGUF del modelo Qwen/Qwen3-VL-4B-Instruct preparada por el usuario strangelab para usarla como codificador de texto y vision en el pipeline de Krea 2 dentro de ComfyUI. No es un modelo de generacion de texto autonomo en este contexto, sino el componente que convierte prompts e imagenes de referencia en condicionamiento para el modelo de difusion Krea 2 Turbo.

El archivo pesa 3,75 GB en un unico GGUF, frente a los 5,24 GB del encoder FP8 de referencia y los 4,86 GB de la variante INT8, lo que supone un ahorro de 1,49 GB. Los pesos de vision van incluidos en el mismo archivo, por lo que no hace falta un mmproj separado. Se carga con el nodo CLIPLoader (GGUF) de ComfyUI-GGUF y el tipo `krea2`.

Su relevancia practica es inmediata para quien trabaje con Krea 2 en ComfyUI: reduce el consumo de VRAM y de disco del encoder manteniendo una fidelidad alta frente a BF16 (coseno medio de 0,9953 en prompts de texto y de 0,9909 en imagenes de referencia), y resuelve un problema conocido de deteccion de arquitectura que hacia que algunos loaders vieran 2.560 caracteristicas en lugar de 30.720.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3-VL, base Qwen/Qwen3-VL-4B-Instruct), cuantizado a GGUF |
| Parametros totales | 4.437.815.808 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4 (nombre del archivo: Q4_K_M con Q8 en capas iniciales); el autor compara con FP8 e INT8 de ComfyUI |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo unico de 3.752.356.224 bytes, 3,75 GB) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion GGUF del Qwen3-VL-4B-Instruct de Qwen, con la relacion `base_model_relation: quantized`. No hay entrenamiento adicional: el autor reempaqueta los pesos del encoder de texto y de vision de Qwen3-VL en un unico archivo GGUF compatible con el nodo CLIPLoader (GGUF) de ComfyUI-GGUF, y lo adapta al tipo `krea2` que espera el pipeline de Krea 2.

La innovacion practica del paquete es la integracion de los pesos de vision dentro del mismo GGUF, eliminando el archivo mmproj adicional, y la correccion del problema de deteccion de arquitectura: con los archivos GGUF separados de Qwen (Qwen/Qwen3-VL-4B-Instruct-GGUF) en el plugin city96, el loader puede detectar un modelo de texto plano y reportar 2.560 caracteristicas en lugar de 30.720; este archivo suministra las doce capas y evita ese fallo. El autor indica que el cuantizado es Q4_K_M con capas iniciales en Q8, segun el nombre del archivo.

## Capacidades

- Codificacion de prompts de texto para el pipeline de texto-a-imagen de Krea 2 en ComfyUI.
- Codificacion de imagenes de referencia (estilo o edicion) gracias a los pesos de vision incluidos en el mismo GGUF.
- Carga con CLIPLoader (GGUF) y tipo `krea2`, sin mmproj separado.
- Compatibilidad con el plugin ComfyUI-GGUF (el autor cita version 1.1.10 sobre ComfyUI 0.50.0 y frontend 1.62.3).
- Soporte de conversacion heredado del modelo base (el Hub lo etiqueta como `conversational`), aunque el uso previsto es como encoder.
- Idiomas: ingles y chino.
- Workflow de ejemplo incluido en el repositorio para referencia de estilo con Krea 2 Turbo GGUF.

## Casos de uso

- Generacion de imagenes con Krea 2 en ComfyUI con menos VRAM: sustituir el encoder FP8 de 5,24 GB por este GGUF de 3,75 GB permite ejecutar el pipeline en equipos con menos memoria disponible, manteniendo el modelo de difusion y el VAE.
- Edicion o transferencia de estilo por imagen de referencia: el encoder incluye los pesos de vision, por lo que puede procesar fotos de referencia y pasarlas como condicionamiento al modelo de difusion sin cargar un encoder de vision aparte.
- Flujos de trabajo en equipos Apple Silicon: el autor midio en un M4 CPU un tiempo mediano de 3,06 segundos por foto de referencia, lo que hace viable la carga de referencias en CPU sin GPU dedicada.
- Despliegue en servidores con presupuesto ajustado de disco: el paquete completo de cuatro archivos con encoder Q4 ocupa 10,72 GB frente a 12,21 GB con FP8, una reduccion de 1,49 GB en el total.
- Reproduccion de resultados entre instalaciones: dos rutas distintas de carga Q4 (manual e importada) produjeron pixeles identicos en las dos referencias probadas, lo que facilita compartir workflows y verificaciones.
- Integracion en pipelines automaticos de ComfyUI: al ser un GGUF unico que se carga con el nodo estandar, encaja en servidores headless sin cambios de nodos.
- Recuperacion de instalaciones con el fallo de 2.560 caracteristicas: usar este archivo en lugar de los GGUF separados de Qwen evita la deteccion incorrecta que rompe el condicionamiento de Krea 2.

## Benchmarks y rendimiento

Datos declarados por el autor en el model-index de la model card (no verificados):

| Metrica | Valor |
|---|---:|
| Archivo GGUF unico (bytes) | 3.752.356.224 |
| Encoder FP8 de ComfyUI (bytes) | 5.242.467.968 |
| Encoder INT8 de ComfyUI (bytes) | 4.858.559.240 |
| Coseno medio vs BF16, cinco prompts de texto | 0,995341 |
| Coseno medio por tensor completo vs BF16, ocho fotos reservadas | 0,99088 |
| Coseno minimo vs BF16, ocho fotos reservadas | 0,945327 |
| Coseno medio INT8 vs BF16, mismas ocho entradas | 0,999876 |
| Tiempo mediano por foto en CPU (M4), ocho llamadas | 3,0658 s |

Entorno: ComfyUI 0.49.0 sobre CPU M4, encoder unicamente, sin muestreo de difusion.

Prueba de estilo en Linux con L40S y ComfyUI 0.50.0 (dos fotos Kodak, un prompt, una semilla, 8 pasos, 512 x 512):

| Configuracion | Encoder | Cuatro archivos | Primera imagen | Segunda imagen |
|---|---:|---:|---:|---:|
| Plantilla FP8 + difusion Q3 | 5,24 GB | 12,21 GB | 19,9 s | 14,2 s |
| Q4 manual + difusion Q3 | 3,75 GB | 10,72 GB | 26,2 s | 14,5 s |
| Q4 importado + difusion Q3 | 3,75 GB | 10,72 GB | 29,5 s | 14,5 s |

Los dos recorridos Q4 produjeron pixeles identicos en ambas referencias; las imagenes FP8 difirieron. No se han publicado otros benchmarks (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM del encoder: al tratarse de un GGUF de 3,75 GB, el peso en memoria ronda esa cifra mas el overhead de contexto y activaciones; el resto del presupuesto se destina al modelo de difusion y al VAE.
- Paquete completo: 10,72 GB en disco para los cuatro archivos con encoder Q4 (difusion Q3, encoder, VAE y adaptador de estilo), frente a 12,21 GB con FP8.
- GPU probadas por el autor: NVIDIA L40S en Linux. En Mac, el autor indica que ninguna prueba con FP8 completo termino una imagen dentro de sus limites, sin concretar GPU Mac equivalentes.
- CPU: el encoder funciona en CPU M4 con 3,07 s medianos por foto de referencia; el pipeline completo de difusion no se probo en CPU.
- Opciones de despliegue: ComfyUI 0.50.0, frontend 1.62.3 y plugin ComfyUI-GGUF 1.1.10; el nodo CLIPLoader (GGUF) con tipo `krea2`. El autor menciona compatibilidad del plugin con el workflow de Qwen Image 2.1 usando el pin `f912d5e` de leejet.
- Latencia observada: primera imagen entre 19,9 s (FP8) y 29,5 s (Q4 importado) en L40S; segunda imagen entre 14,2 s y 14,5 s. El autor advierte que esa prueba no establece requisitos generales de memoria ni calidad de imagen.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Licencia | Encoder de vision incluido | Uso |
|---|---:|---|---|---|---|
| Este GGUF (strangelab) | 4.437.815.808 | GGUF unico, 3,75 GB | Apache 2.0 | Si | Encoder de Krea 2 en ComfyUI |
| Qwen3-VL-4B-Instruct-GGUF (Qwen) | 4B clase | GGUF separado + mmproj | Apache 2.0 | No, requiere archivo aparte | Uso general; puede dar 2.560 features en el loader de Krea 2 |
| Encoder FP8 de ComfyUI | 4B clase | FP8, 5,24 GB | Apache 2.0 | No disponible | Encoder de Krea 2 |
| Encoder INT8 de ComfyUI | 4B clase | INT8, 4,86 GB | Apache 2.0 | No disponible | Encoder de Krea 2 |

El coseno medio INT8 (0,999876) es superior al del GGUF Q4 (0,99088) en las mismas ocho entradas, a cambio de 4,86 GB frente a 3,75 GB. El GGUF Q4 gana en tamano y en integracion de los pesos de vision en un solo archivo.

## Limitaciones y advertencias

- El autor no aporta datos sobre sesgos; al heredar el modelo base Qwen3-VL-4B-Instruct, los sesgos de ese modelo aplican.
- Solo se declaran ingles y chino como idiomas; el rendimiento en castellano no esta documentado.
- La evaluacion publicada cubre cinco prompts de texto y ocho fotos de referencia, y un test de estilo de una semilla con dos fotos a 512 x 512; el propio autor advierte que no permite establecer calidad general de imagen ni requisitos de memoria.
- La perdida de fidelidad frente a BF16 es mayor en imagen que en texto: el peor caso por tensor completo baja a 0,945327.
- El tiempo de primera imagen con Q4 es superior al de FP8 en la prueba del autor (26,2 s manual y 29,5 s importada frente a 19,9 s); en regimen estable las diferencias son pequenas (14,5 s frente a 14,2 s).
- En Mac no se completo ninguna imagen FP8 dentro de los limites de la prueba; la afirmacion de rendimiento en Apple Silicon solo cubre el encoder en CPU.
- El workflow incluido esta pensado para Krea 2 Turbo; no debe sustituirse el modelo de difusion por otro distinto del probado sin recalcular resultados.
- Licencia Apache 2.0: permite uso comercial con las obligaciones de atribucion y aviso de cambios habituales; el modelo base Qwen3-VL-4B-Instruct tambien es Apache 2.0.
- No usar los archivos GGUF separados de Qwen si el loader de Krea 2 reporta 2.560 en lugar de 30.720 caracteristicas.

## Enlaces

- [Hugging Face: strangelab/Krea-2-Qwen3-VL-4B-Text-Encoder-ComfyUI-GGUF](https://huggingface.co/strangelab/Krea-2-Qwen3-VL-4B-Text-Encoder-ComfyUI-GGUF)
- [Modelo base: Qwen/Qwen3-VL-4B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct)
- [GGUF separados de Qwen3-VL-4B-Instruct](https://huggingface.co/Qwen/Qwen3-VL-4B-Instruct-GGUF)
- [Plugin ComfyUI-GGUF en registry.comfy.org](https://registry.comfy.org/nodes/comfyui-gguf)
- [Plugin city96/ComfyUI-GGUF (commit de referencia)](https://github.com/city96/ComfyUI-GGUF/tree/6ea2651e7df66d7585f6ffee804b20e92fb38b8a)
- [Modelo de difusion Krea-2-Turbo-Q3_K_M (byteshape)](https://huggingface.co/byteshape/Krea-2-Turbo-GGUF/resolve/086f4b961740a430c8799cdf8441dc3bea57a47a/Krea-2-Turbo-Q3_K_M-3.91bpw.gguf)
- [VAE de Krea 2 (Comfy-Org)](https://huggingface.co/Comfy-Org/Krea-2/resolve/588feaf955b08b9ac4723eeb751752ab045dba71/vae/qwen_image_vae.safetensors)
- [Adaptador de estilo de Krea 2 (Comfy-Org)](https://huggingface.co/Comfy-Org/Krea-2/resolve/588feaf955b08b9ac4723eeb751752ab045dba71/loras/krea2_style_refe)
- [Workflow Qwen Image 2.1 ComfyUI Text Encoder GGUF](https://huggingface.co/strangelab/Qwen-Image-2.1-ComfyUI-Text-Encoder-GGUF#qwen-image-21-comfyui-workflow-for-photo-editing)
