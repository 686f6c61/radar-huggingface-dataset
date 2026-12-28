# ThalisAI/solstice-birthday-party-lora

## Resumen

Solstice Birthday Party LoRA es un adaptador de estilo (LoRA) para el modelo generativo de pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su función es introducir un motivo festivo de cumpleaños —una tarta pequeña con velas encendidas y globos de colores con cuerdas— alrededor del sujeto descrito en el prompt, manteniendo la forma y los colores originales del sprite. Se activa anteponiendo el disparador `birthday party` a cualquier caption.

El adaptador se publica en formato safetensors con rango 4 y 0,64 millones de parámetros en fp32 (más una variante bf16), y se apoya en el modelo base ThalisAI/solstice-62m-pixel-art (release d62-1224, versión 1.0). La generación es de texto a imagen en 32×32 píxeles, con una longitud de contexto y unos idiomas no especificados en la información disponible.

Su relevancia radica en que demuestra un método de entrenamiento sintético: los sprites de entrenamiento se generaron redibujando sprites del propio modelo base mediante un modelo de imagen (Krea 2) con un LoRA de pixel art propio, para luego volver a leerlos como tiles de 32×32. Es un ejemplo de especialización de un modelo generativo pequeño (62M) mediante adaptadores de bajo rango y datos derivados del propio modelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre el modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 0,64 M (rango 4, fp32); no disponible el total del modelo base |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en fp32 y bf16) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (`birthday-party.safetensors`, `birthday-party.bf16.safetensors`) |

## Arquitectura y entrenamiento

El LoRA se entrenó a rango 16 (alpha 16) sobre todas las capas lineales de atención y MLP más las capas de píxel del modelo base, y después se redujo a rango 4 con el comando `reduce` del entrenador oficial del release. El optimizador fue AdamW con tasa 2e-4, 100 pasos de warmup y tasa constante después, batch 16 y 5.000 pasos (el dato de pasos aparece truncado en la model card).

En cuanto a los datos, se partió de sprites del propio modelo base, redibujados por un modelo de imagen (Krea 2 con el LoRA de pixel art de ThalisAI) mediante image-to-image a fuerza 0,9, con prompts de fiesta de cumpleaños, y se volvieron a leer como tiles de 32×32. El LoRA se entrenó con el sprite redibujado de cada par bajo el caption original (incluidas las palabras de color) y con el disparador antepuesto. Para la versión 1.0, el conjunto de prior son los mismos captions planos regenerados por el modelo base 1.0 sin disparador; el 10% de los pares se reservó para validación. La versión beta (d62-1211) se distribuye en el subdirectorio `d62-1211/` y solo es compatible con los pesos beta.

## Capacidades

- Generación de imágenes pixel art de 32×32 a partir de captions de texto.
- Aplicación de estilo festivo (tarta con velas y globos de colores) mediante el disparador `birthday party`.
- Funciona con objetos, animales y personas como sujeto; el sujeto conserva forma y colores.
- Control de intensidad del efecto mediante `--lora-strength` (rango recomendado 0,75 a 1,0).
- Integración con el nodo LoRA de Pixel Art Nodes para ComfyUI.
- Compatible con las variantes Regular y Turbo del modelo base (en Turbo el efecto puede ser más fuerte y conviene bajar la fuerza).
- Sin soporte declarado de tool calling, agentes, visión ni capacidades multilingües; son capacidades de imagen, no de lenguaje.

## Casos de uso

- Generación de sprites con motivo de cumpleaños para videojuegos 2D: se antepone el disparador al caption del personaje u objeto y se obtiene el sprite con tarta y globos, preservando la silueta y la paleta del sujeto.
- Creación de assets temáticos para eventos o promociones: sprites de cumpleaños para tarjetas, avatares o decoración de interfaz, generados en lote con distintos seeds y la misma fuerza.
- Prototipado rápido de estilos en pipelines de arte pixel art: el LoRA permite evaluar variantes de un estilo concreto sin reentrenar el modelo base.
- Control de intensidad en producción: la fuerza entre 0,75 y 1,0 permite ajustar la densidad de props (a 0,5 el efecto es parcial y a 1,0 pueden aparecer dos tartas y cuatro a seis globos).
- Integración en ComfyUI: mediante el nodo LoRA de Pixel Art Nodes se puede montar un flujo de generación con el modelo base Solstice 62M y este adaptador.
- Validación de técnicas de datos sintéticos: sirve como caso reproducible de entrenamiento de LoRA a partir de sprites redibujados por un modelo de imagen y vueltos a 32×32.
- Experimentación en entornos con poca VRAM: con el text encoder Prism 60M el flujo de generación cabe en 1,0 a 1,4 GB de memoria de GPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU usando el text encoder Prism 60M; el text encoder por defecto está restringido (gated) y su requisito no se detalla.
- GPU recomendadas: no disponible en la información proporcionada; el consumo de memoria indicado permite ejecución en GPU de consumo, aunque no se especifican modelos concretos.
- Cabe en GPU de consumo: sí, según el rango de 1,0 a 1,4 GB con Prism 60M, aunque no se enumeran tarjetas concretas.
- Opciones de despliegue: `generate.py` y `model.py` del repositorio de Solstice 62M; ComfyUI mediante Pixel Art Nodes; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Solstice Birthday Party LoRA | LoRA de estilo sobre Solstice 62M | 0,64 M (rango 4) | no disponible | sin benchmarks publicados | Apache 2.0 | Hugging Face, repo de 0,0 GB |
| Solstice 62M (base) | Modelo text-to-image pixel art | 62 M (modelo base) | no disponible | sin benchmarks publicados | no disponible | Hugging Face |
| Otros LoRAs de Solstice 62M | Adaptadores de estilo sobre el mismo base | no disponible | no disponible | sin benchmarks publicados | no disponible | Catálogo de LoRAs para Solstice 62M en Hugging Face |

No se dispone de datos de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Riesgo de saturación visual: a fuerza 1,0 los globos pueden tapar parte del sujeto en tiles pequeños (cráneo, rana, pato); se recomienda 0,75 para resultados más limpios.
- A fuerza 0,5 el efecto es inconsistente: algunos sujetos (cráneo, árbol, bota, manzana) a menudo no reciben ni tarta ni globos.
- El efecto desplaza y reduce el sujeto para hacer sitio a la tarta y los globos, lo que puede alterar composiciones ajustadas.
- Sin el disparador, los sprites se mantienen cercanos al modelo base, pero se detectan derivas menores (por ejemplo, el escudo del caballero se vuelve dorado en ambos seeds probados).
- Compatibilidad restringida: los archivos principales solo funcionan con los pesos d62-1224 (1.0); la beta d62-1211 requiere los archivos de `d62-1211/`.
- En las variantes Turbo el efecto puede ser más intenso y sobrescribir el sujeto si no se baja la fuerza.
- El text encoder por defecto está restringido (gated), lo que complica la descarga; como alternativa se indica Prism 60M.
- Sesgos conocidos: no disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del text encoder utilizados.
- Los datos de idiomas, contexto y benchmarks no están disponibles, lo que limita la evaluación cuantitativa en producción.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-birthday-party-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=birthday-party
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio del autor: https://github.com/thalismind
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA de pixel art para Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Catálogo de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
