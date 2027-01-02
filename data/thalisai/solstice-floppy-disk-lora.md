# ThalisAI/solstice-floppy-disk-lora

## Resumen

Solstice Floppy Disk LoRA es un adaptador LoRA de rango bajo para generación de imágenes en pixel art, desarrollado por ThalisAI (thalismind) sobre el modelo base Solstice 62M, un modelo de difusión de texto a imagen de 62 millones de parámetros. Su propósito es especializar el modelo base en la representación de disquetes de 3,5 pulgadas: pilas de discos, discos insertándose en una unidad, el cubo metálico trasero, etiquetas con garabatos y pegatinas. Se activa anteponiendo la palabra clave `floppy` a la descripción.

La particularidad del proyecto es tanto técnica como simbólica: el adaptador reducido a rango 4 en bf16 ocupa 1.285.344 bytes, el 87 % de la capacidad de un disquete de 3,5 pulgadas de 1,44 MB, y se distribuye físicamente dentro de una imagen de disquete FAT12 (`floppy-disk-lora.img`) que puede montarse o escribirse en un disquete real. Es relevante ahora como ejemplo de adaptación eficiente de modelos de difusión pequeños y como caso práctico de empaquetado de artefactos de IA en soportes heredados.

El adaptador está entrenado para funcionar con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B) y se integra en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de rango bajo) sobre un modelo de difusión de texto a imagen (Solstice 62M) |
| Parámetros totales | No disponible (el modelo base Solstice 62M tiene 62 millones de parámetros; el LoRA no declara su recuento) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; se distribuye en fp32 (rango 16) y bf16 (rango 4) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (también incluido dentro de una imagen de disquete `.img` FAT12) |

Detalles adicionales de los ficheros:

| Fichero | Descripción | Tamaño | Uso recomendado |
|---|---|---|---|
| `floppy-disk.safetensors` | LoRA tal como se entrenó, rango 16, fp32 | 10.073.440 bytes | Máxima calidad |
| `floppy-disk-rank4.safetensors` | Mismo LoRA reducido a rango 4, bf16 | 1.285.344 bytes | Cabe en un disquete; calidad casi equivalente a rango 16 |
| `floppy-disk-lora.img` | Imagen de disquete de 1,44 MB con el fichero de rango 4 | 1.474.560 bytes | Escritura en disquete real o montaje |

SHA-256 declarados por el autor:

- `floppy-disk.safetensors`: `de2feb66a5e295e7beed3404632f33c3f5bdfed907db04addc1d1daa4b5e3531`
- `floppy-disk-rank4.safetensors`: `71e4dbf203fda7c42c218da21bce5becd52528389f25fd955bdce7859ef3009b`
- `floppy-disk-lora.img`: `4e4dcf02d7ec25efb75f409574dc5299c27e812b27ffca3db0a88f1dbe5b0f65`

## Arquitectura y entrenamiento

Se trata de un adaptador LoRA de rango bajo acoplado a Solstice 62M, un modelo de difusión de texto a imagen de 62 millones de parámetros orientado a pixel art de 32 px. El autor indica que el adaptador se entrenó sobre la variante Regular del modelo base (versión d62-1224, 1.0), aunque también funciona sobre las variantes Turbo, que son las empleadas en las imágenes de muestra. El entrenamiento cubre los tres codificadores de texto compatibles: Prism 60M, Prism 140M y T5Gemma 2B.

El adaptador se ofrece en dos configuraciones: rango 16 en fp32 (10,07 MB) y una reducción a rango 4 en bf16 (1,29 MB). El autor afirma que, a simple vista, la versión de rango 4 casi iguala a la de rango 16. La imagen de disquete adjunta es una imagen FAT12 estándar de 1,44 MB con 2.880 sectores de 512 bytes y etiqueta de volumen `SOLSTICE`, que contiene una única copia byte a byte del fichero de rango 4 y deja unos 170 KB libres. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de imágenes de texto a imagen especializada en disquetes de 3,5 pulgadas en estilo pixel art de 32 px.
- Activación mediante la palabra clave `floppy` antepuesta a la descripción.
- Control por prompt de colores de carcasa, etiqueta y obturador; también de la vista (frontal, trasera, disco inclinado, medio insertado en una unidad).
- Generación de escenas concretas: pilas altas de disquetes cuadrados (principalmente rojos, negros y amarillos), discos dentro de fundas transparentes, etiquetas con garabatos escritos a mano y pegatinas.
- Compatibilidad con los modelos base Regular (teacher) y Turbo (students de 20 pasos) de Solstice 62M.
- Compatibilidad con tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B.
- Integración con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No se declaran capacidades de tool calling, agentes, visión, audio ni razonamiento multi-paso; no aplica a un adaptador de difusión de texto a imagen.

## Casos de uso

- Generación de sprites y assets retro para videojuegos: el LoRA produce disquetes en pixel art coherentes con un estilo de 32 px, útiles como objetos de escenario o iconos de inventario en proyectos con estética de ordenador clásico.
- Creación de ilustraciones temáticas de informática histórica: el ajuste en la vista trasera, el cubo metálico y la pila de discos permite ilustrar artículos o portadas sobre almacenamiento heredado con prompts cortos y controlados.
- Prototipado rápido de arte para editoriales y blogs técnicos: al ser un LoRA pequeño sobre un modelo de 62M, se puede generar un conjunto de imágenes con la instrucción `floppy, ...` en entornos de baja VRAM (el codificador Prism 60M ocupa entre 1,0 y 1,4 GB de memoria GPU).
- Integración en flujos de ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con otros LoRA del mismo modelo base para componer escenas retro dentro de un pipeline visual.
- Demostración educativa de empaquetado de artefactos de IA: el fichero `floppy-disk-lora.img` montable o escribible en un disquete real sirve para explicar formatos FAT12, imágenes de disco y la relación entre tamaño de adaptador y soporte físico.
- Ejercicios de fine-tuning y reducción de rango: la pareja rango 16 frente a rango 4 con comparativa visual publicada permite estudiar el compromiso entre tamaño y calidad en adaptadores LoRA.
- Recreación de escenas específicas con control de composición: prompts como un disquete medio insertado en una unidad beige o una pila de cuatro discos de colores permiten generar material ilustrativo con composición reproducible mediante semilla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor aporta únicamente una comparativa visual cualitativa (hoja de pares con semillas 0 y 1, 20 pasos Euler, codificador Prism 60M, guidance 4,0) entre el modelo base, el LoRA a fuerza 0,5 y a fuerza 1,0. Según esa comparativa, el modelo base ya dibuja bien disquetes de 3,5 pulgadas en vista frontal y el LoRA añade esquinas más cuadradas y un obturador más nítido; en pilas, el modelo base tiende a dibujar dos o tres discos redondos mientras el LoRA genera una pila alta de discos cuadrados.

## Requisitos de hardware

- VRAM estimada para inferencia: el codificador de texto Prism 60M consume entre 1,0 y 1,4 GB de memoria GPU; no se publica la VRAM del modelo base Solstice 62M ni del adaptador, aunque por el tamaño del modelo y del LoRA se espera que quepa en GPU de consumo.
- GPU recomendadas: no disponibles en la documentación; el modelo base de 62M y el adaptador de 1,3 a 10 MB no requieren aceleradores de gama alta.
- GPU de consumo: no se indica una lista concreta, pero por requisitos de memoria el conjunto cabe en cualquier GPU de consumo con al menos 2 GB de VRAM disponible para el codificador Prism 60M.
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M (CLI propietaria del modelo), integración en ComfyUI mediante Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles; el autor indica únicamente que las muestras se generan con 20 pasos Euler (configuración Turbo).

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables dentro de la documentación proporcionada. El propio autor enlaza el resto de LoRA disponibles para Solstice 62M, pero no se incluyen sus especificaciones ni métricas.

| Modelo | Parámetros | Contexto | Licencia | Rendimiento | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Floppy Disk LoRA | LoRA sobre base de 62M | No disponible | Apache 2.0 | Cualitativo (comparativa visual del autor) | Hugging Face, ComfyUI |
| Otros LoRA para Solstice 62M | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Alternativas de otros ecosistemas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Especialización estrecha: el adaptador está entrenado únicamente para disquetes de 3,5 pulgadas; fuera de ese dominio no aporta mejoras y puede alterar el estilo de prompts no relacionados.
- En prompts sin la palabra clave `floppy`, el autor muestra seis ejemplos donde el LoRA a 1,0 modifica la imagen respecto al modelo base; se recomienda validar el efecto en dominios distintos antes de uso en producción.
- En vistas frontales simples, el efecto sobre el modelo base es limitado (esquinas más cuadradas y obturador más nítido); a fuerza 0,5 las formas cambian pero la vista trasera, el disco inclinado y la funda transparente quedan menos definidos que a 1,0.
- Riesgo de alucinación propio de los modelos de difusión: no hay un mecanismo de verificación de la composición solicitada; conviene generar varias semillas y filtrar.
- Idiomas soportados no disponibles: no hay información sobre el rendimiento de los prompts en idiomas distintos del inglés.
- La reducción a rango 4 se apoya en una evaluación visual del autor, no en métricas cuantitativas.
- La variante T5Gemma 2B del codificador de texto es una descarga con acceso restringido (gated), aunque el LoRA funciona con Prism 60M y Prism 140M sin esa restricción.
- Licencia Apache 2.0 permisiva para uso comercial, sin restricciones adicionales declaradas; la compatibilidad legal del modelo base debe verificarse por separado.
- Depende de la implementación específica de Solstice 62M (`generate.py`, `model.py`, `config.json`, `configs/`) para cargar el LoRA fuera de ComfyUI.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-floppy-disk-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Otros LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
