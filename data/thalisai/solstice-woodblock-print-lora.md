# ThalisAI/solstice-woodblock-print-lora

## Resumen

Solstice Woodblock Print LoRA es un adaptador de estilo (LoRA) de rango 16 desarrollado por ThalisAI para el modelo de generacion de imagenes Solstice 62M, un modelo de difusion de 62 millones de parametros especializado en pixel art de 32x32. El adaptador transforma cualquier sprite generado por el modelo base en una estampa japonesa de estilo ukiyo-e, anadiendo fondos de olas, montanas nevadas, pinos y cielos bandeados en indigo, bermellon y crema.

El disparador es el prefijo textual `woodblock print` en el caption. Con fuerza 1.0 el sujeto permanece centrado y conserva su forma y colores mientras el fondo se llena con una escena completa de impresion xilografica. El adaptador pesa 0,89 millones de parametros en fp32 y funciona con tres codificadores de texto distintos (Prism 60M, Prism 140M y T5Gemma 2B).

Es relevante porque demuestra que un LoRA de menos de un millon de parametros puede aplicar una transformacion estilistica completa y consistente sobre un modelo de difusion de solo 62M de parametros, manteniendo el coste de inferencia bajo y la licencia Apache 2.0 para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image |
| Parametros totales | 0,89 M (rango 16) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo de imagenes, no de texto) |
| Tipos de cuantizacion | no disponible; pesos en fp32 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`woodblock-print.safetensors` en fp32, `woodblock-print.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con 0,89 millones de parametros que se acopla al modelo base Solstice 62M (release d62-1224, 1.0, variante Regular; tambien funciona sobre Turbo). La arquitectura subyacente del modelo base es un modelo de difusion de 62M de parametros para generacion de imagenes de 32x32 pixeles, con soporte para tres codificadores de texto: Prism 60M, Prism 140M y T5Gemma 2B.

Segun la model card, los datos de entrenamiento consisten en sprites generados por el propio modelo base y redibujados por un modelo de imagen para incorporar la estilistica xilografica. Las redibujados se verificaron para comprobar que no hubiera pintura fuera de la rejilla de pixeles antes del entrenamiento. La version 1.0 corresponde al guardado a 3.000 pasos sobre un conjunto previo; existe una version beta en el directorio `d62-1211/` para los pesos d62-1211. No se especifica en la informacion disponible el tamano del dataset, el numero total de tokens de texto, ni si se empleo RLHF o DPO.

## Capacidades

- Aplicacion de estilo de impresion xilografica japonesa (ukiyo-e) a cualquier sprite generado por Solstice 62M mediante el disparador `woodblock print`.
- Generacion de fondos completos de olas, montanas nevadas, pinos y cielos bandeados en indigo, bermellon y crema.
- Preserva el sujeto centrado, su forma y sus colores originales.
- Compatible con los codificadores de texto Prism 60M, Prism 140M y T5Gemma 2B.
- Compatible con las variantes Regular y Turbo del modelo base.
- Funcionamiento en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Integracion directa en el script `generate.py` del modelo base con parametros `--lora`, `--lora-strength` y `--text-encoder`.

## Casos de uso

- Generacion de escenas pixel art de tematica japonesa para videojuegos: el LoRA produce tiles de 32x32 opacos con fondos completos, adecuados como escenas de fondo o iconos con fondo.
- Creacion de tarjetas de escena y sprites de estilo ukiyo-e para juegos retro: con fuerza 1.0 todos los sujetos reciben una escena completa, util para assets de relleno no transparentes.
- Ilustracion de fondo para narrativa o fichas de personajes: el sujeto permanece centrado e independiente del fondo, lo que permite usarlo como escena con protagonista.
- Generacion rapida en local: al ser un LoRA de 0,89 M de parametros sobre un modelo de 62 M, la inferencia es ligera y cabe en GPU de consumo.
- Experimentacion con estilos mediante ComfyUI: integrable en flujos de trabajo visuales con el nodo LoRA de Pixel Art Nodes.
- Prototipado de variaciones estilisticas en pipelines de investigacion: permite comparar el mismo prompt con y sin el adaptador (fuerzas 0.5, 0.75 y 1.0) para estudiar el efecto del LoRA.
- Integracion en herramientas de generacion de assets bajo licencia permisiva: Apache 2.0 facilita su uso en proyectos comerciales de videojuego o publicacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; el adaptador pesa 0,89 M de parametros (en fp32 y bf16), por lo que su huella adicional es despreciable frente al modelo base de 62 M.
- GPU recomendadas: no disponible; el modelo base de 62 M puede ejecutarse en GPU de consumo. Las instrucciones de la model card muestran inferencia via `generate.py` en PyTorch con el checkpoint `student-20-step.safetensors` (Turbo 20 pasos) o `teacher.safetensors` (Regular).
- Cabe en GPU de consumo: si, dado el tamano del modelo base (62M) y del adaptador (0,89M), aunque no se detallan modelos concretos en la informacion disponible.
- Opciones de despliegue: script `generate.py` del repositorio base; ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput: no disponibles. La model card menciona que la variante Regular con T5Gemma 2B es mas lenta pero de mayor calidad, y que el Turbo de 20 pasos es el ajuste por defecto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Woodblock Print LoRA | 0,89 M (sobre base 62 M) | no disponible | no disponible | Apache 2.0 | Hugging Face |
| Solstice Prism 60M (codificador de texto compatible) | 60 M | no disponible | no disponible | no disponible | Hugging Face |
| Prism 140M (codificador de texto compatible) | 140 M | no disponible | no disponible | no disponible | Hugging Face |
| T5Gemma 2B (codificador de texto compatible) | 2,0 B | no disponible | no disponible | no disponible | Hugging Face (gated) |

No se dispone de modelos comparables en la misma categoria (LoRA de estilo ukiyo-e para pixel art 32x32) en la informacion proporcionada.

## Limitaciones y advertencias

- A fuerza 1.0 el sprite pasa a ser un tile completamente opaco: no hay fondo transparente, por lo que no sirve como sprite recortable.
- A fuerza 0.5 solo algunos sujetos reciben un parche de fondo; a 0.75 la mayoria tiene escena pero algunos quedan planos (la bota, el arbol y la silla en la semilla 42).
- En las variantes Turbo el efecto puede ser mas intenso y conviene bajar la fuerza si se sobrepasa.
- Los archivos de esta version solo encajan con los pesos d62-1224 (1.0); la beta requiere los archivos del directorio `d62-1211/`.
- El arbol puede cambiar a tono marron respecto al modelo base.
- Las montanas y ramas se dibujan con mayor claridad con el modelo Regular y T5Gemma 2B.
- Riesgo de alucinacion: no disponible; es un modelo de imagen, no de texto.
- Sesgos e idiomas: no disponible en la informacion proporcionada.
- Restriccion de licencia: Apache 2.0 permite uso comercial; no obstante, el codificador T5Gemma 2B es una descarga con acceso restringido (gated download) y su licencia es independiente.
- Versionado: el LoRA fue entrenado para una version concreta del modelo base y puede no ser compatible con futuras releases de Solstice 62M.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-woodblock-print-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M / T5Gemma 2B: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Atlas de LoRA de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=woodblock-print
- Atlas de embeddings de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio de nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
