# ThalisAI/solstice-floppy-disk-lora

## Resumen

Solstice Floppy Disk LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes pixel art Solstice 62M, ambos desarrollados por ThalisAI (thalismind). El adaptador especializa al modelo base en la representacion de disquetes de 3,5 pulgadas: pilas de disquetes, discos introducidos en una unidad, la cara trasera con el cubo metalico, etiquetas con garabatos y fundas de plastico transparente. Se activa anteponiendo la palabra clave `floppy` al prompt.

Lo distintivo de este adaptador es su tamano: la version reducida a rango 4 en bf16 ocupa 1.285.192 bytes, el 87% de la capacidad de un disquete de 3,5 pulgadas de 1,44 MB, y el repositorio incluye ademas una imagen de disco real (`floppy-disk-lora.img`) que contiene el fichero `floppy-disk-rank4.safetensors`, con la etiqueta de volumen `SOLSTICE`. Es un ejercicio de ingenieria y de preservacion de formato tanto como una herramienta practica.

El modelo base es un generador text-to-image pixel art de 62 millones de parametros que usa un codificador de texto T5Gemma de 2B y puede ejecutarse en 1,0-1,4 GB de VRAM. La licencia es Apache 2.0. La fecha de creacion es diciembre de 2026 y el adaptador tiene, en el momento de la ficha, 0 descargas y 0 likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo base text-to-image Solstice 62M |
| Parametros totales | no disponible en la model card (no indica rangos ni capas adaptadas; el fichero rango 16 en fp32 pesa 10.073.288 bytes y el rango 4 en bf16, 1.285.192 bytes) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (los pesos del adaptador se distribuyen en fp32 y bf16) |
| Idiomas soportados | no disponibles (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Ficheros distribuidos:

| Fichero | Descripcion | Tamano |
|---|---|---|
| `floppy-disk.safetensors` | LoRA entrenado, rango 16, fp32 | 10.073.288 bytes |
| `floppy-disk-rank4.safetensors` | misma LoRA reducida a rango 4, bf16 | 1.285.192 bytes |
| `floppy-disk-lora.img` | imagen FAT12 de disquete de 1,44 MB con el fichero de rango 4 | 1.474.560 bytes |

## Arquitectura y entrenamiento

El adaptador es una LoRA (rango 16 en la version completa, reducida a rango 4 para caber en un disquete de 1,44 MB) acoplada al modelo base Solstice 62M, release d62-1224 (1.0). Segun la model card, fue entrenada sobre la variante "Regular" del modelo (el `teacher.safetensors`) y la versión publicada corresponde a la fecha 2026-12-29. No se proporcionan datos sobre volumen de imagenes de entrenamiento, composicion del dataset, numero de pasos ni si se aplicaron tecnicas de ajuste adicionales (RLHF, DPO no aplican a esta modalidad; no hay informacion sobre regularizacion o dropout).

La tarjeta indica que los ficheros funcionan tanto sobre el modelo "teacher" como sobre los estudiantes "Turbo"; en concreto cita `pytorch/d62-1224/student-20-step.safetensors` para el ejemplo de generacion con 20 pasos. En la hoja comparativa publicada se usó el modelo "Regular" con 30 pasos Heun, codificador de texto T5Gemma 2B y guidance 4.0. La inferencia se apoya en el codificador de texto Solstice Prism 60M (variante T5Gemma2B), que se descarga en el primer uso. Existe un nodo de LoRA para ComfyUI en el repositorio auxiliar `comfyui-pixel-art-nodes`.

## Capacidades

- Generacion text-to-image especializada en pixel art a 32 px (el script `generate.py` antepone automaticamente el prefijo `pixel art, 32px, `).
- Especializacion en disquetes de 3,5 pulgadas: discos individuales, pilas de varios discos, disco introducido o medio introducido en una unidad beige, cara trasera con cubo metalico, etiquetas con garabatos o pegatinas, fundas de plastico transparente.
- Control del color de la carcasa, la etiqueta y la persiana metalica mediante el prompt.
- Activacion mediante la palabra clave `floppy` al inicio del prompt.
- Ajuste de intensidad de la LoRA mediante el parametro `--lora-strength` (0 en el modelo base, 0,5 intermedio, 1,0 recomendado).
- Conservacion de las capacidades generales del modelo base en prompts sin la palabra clave, segun los ejemplos publicados.
- No se admiten otras modalidades (no hay vision, audio, codigo ni tool calling).

## Casos de uso

- Generacion de sprites retro para videojuegos: el adaptador produce disquetes con colores de carcasa, etiqueta y persiana controlados por prompt, lo que permite poblar escenarios de oficina de los anos 90 o tiendas de informatica retro con assets coherentes a 32 px.
- Ilustraciones para documentacion de preservacion digital: la capacidad de dibujar la cara trasera con el cubo metalico y la funda transparente sirve para portadas, cabeceras o iconos de articulos sobre emulacion, formatos FAT12 y soportes magneticos.
- Creacion de iconos y avatares tematicos: la salida a 32 px y el control de color permiten generar insignias de perfil o iconos de aplicacion con estetica pixel art de disquete.
- Contenido editorial y merchandising: pilas de disquetes en colores concretos permiten componer ilustraciones para camisetas, pegatinas o articulos de blog sin fotografias ni renders 3D.
- Demostraciones educativas sobre loRA y cuantizacion de rango: los ficheros de rango 16 y rango 4 permiten comparar visualmente el impacto de reducir el rango en un adaptador real, con la hoja de comparacion publicada como referencia.
- Integracion en flujos de ComfyUI: el nodo de LoRA de `comfyui-pixel-art-nodes` permite aplicar el adaptador dentro de grafos de nodos para generar lotes de variantes con distintas semillas y prompts.
- Pruebas de despliegue en hardware modesto: el modelo base cabe en 1,0-1,4 GB de VRAM y el adaptador en un fichero de 1,2 MB (rango 4), lo que permite validar pipelines de inferencia en GPUs de gama baja o entornos embebidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye unicamente comparaciones visuales cualitativas (hoja de pares con el modelo base y el adaptador a fuerzas 0,5 y 1,0, semillas 0 y 1) sin metricas numericas como FID, CLIP score o evaluaciones de precision de prompt.

## Requisitos de hardware

- VRAM del modelo base: el codificador de texto Solstice Prism 60M ocupa entre 1,0 y 1,4 GB de GPU segun la model card; el generador de 62M y el adaptador anaden una cantidad no especificada.
- Adaptador: los pesos son de 10 MB (rango 16, fp32) o 1,2 MB (rango 4, bf16), por lo que no anaden requisitos apreciables de memoria.
- GPU recomendadas: no se especifican modelos concretos; por el rango de memoria indicado, el conjunto cabe en practicamente cualquier GPU consumer (por ejemplo, RTX 3060 o superiores) y en GPUs de datacenter sobredimensionadas para este tamano (A100, H100).
- Despliegue: el repositorio del modelo base incluye `generate.py`, `model.py`, `config.json` y `configs/`; se cita funcionamiento con `pytorch/d62-1224/student-20-step.safetensors` y con el "teacher". Para ComfyUI existe el nodo de LoRA de `comfyui-pixel-art-nodes`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a LLM y este es un modelo de difusion text-to-image).
- Latencia y throughput: no disponibles. Se cita el numero de pasos de muestreo (30 pasos Heun para las imagenes publicadas, 20 pasos para el estudiante Turbo), pero no tiempos medidos.

## Comparativa con modelos similares

No se dispone de informacion sobre adaptadores LoRA comparables en la documentacion proporcionada. La model card enlaza a la lista completa de LoRA para Solstice 62M, pero no incluye sus especificaciones ni comparativas de rendimiento.

| Aspecto | Solstice Floppy Disk LoRA | Alternativas comparables |
|---|---|---|
| Modelo base | Solstice 62M (d62-1224) | Otros adaptadores de la familia Solstice 62M (datos no disponibles) |
| Tamano del adaptador | 1,2 MB (rango 4, bf16); 10 MB (rango 16, fp32) | no disponible |
| Licencia | Apache 2.0 | no disponible |
| Cualidad destacada | Disco de 1,44 MB que contiene el adaptador | no disponible |

## Limitaciones y advertencias

- La LoRA esta entrenada sobre la release d62-1224 (1.0) del modelo base; usarla con otras versiones o arquitecturas no garantiza el comportamiento descrito.
- El efecto depende de la fuerza: a 0,5 las pilas tienen menos discos y el prompt de unidad dibuja solo el disco; la model card recomienda 1,0.
- Los prompts de ejemplo estan en ingles y no hay informacion sobre el comportamiento con prompts en otros idiomas; los "idiomas soportados" no estan declarados.
- El modelo base "ya dibuja bien" disquetes en vistas frontales simples, segun la tarjeta, por lo que la mejora del adaptador en esos casos es limitada (contornos mas oscuros y persiana mas nitida).
- Al ser un modelo de 62M de parametros con salida de 32 px, la fidelidad esta limitada a esa resolucion y estetica; no es apto para realismo ni para resoluciones altas.
- No se publican sesgos conocidos ni tasas de alucinacion; no hay evaluaciones cuantitativas.
- La imagen de disco y la etiqueta FAT12 son un formato de distribucion; en sistemas modernos requiere montar la imagen con `mount` (Linux), `hdiutil` (macOS) o utilidades como 7-Zip, WinImage o RawWrite (Windows). Al escribir en un disquete fisico con `dd` se sobrescribe el dispositivo completo.
- La licencia Apache 2.0 permite uso comercial con las condiciones habituales (atribucion, inclusion del aviso de licencia y de cambios); no se indican restricciones adicionales.
- El repositorio figura con tamano 0.0 GB y sin descargas ni likes en el momento de la ficha, por lo que no hay validacion de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-floppy-disk-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio de nodos para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Lista de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
- Fichero de prompts: `prompts.txt` (en el repositorio de Hugging Face)
