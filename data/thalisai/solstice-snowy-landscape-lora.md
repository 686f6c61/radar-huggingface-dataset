# ThalisAI/solstice-snowy-landscape-lora

## Resumen
Solstice Snowy Landscape LoRA es un adaptador de bajo rango (LoRA) desarrollado por ThalisAI para el modelo de generación de imágenes Solstice 62M Pixel Art. Su función es añadir fondos completos de paisaje nevado (suelo nevado, pinos oscuros y cielo de invierno) detrás de los sprites de 32×32 sin alterar el sujeto principal. Se activa añadiendo el disparador `snowy landscape` al comienzo de la descripción del prompt.

El adaptador tienen un rango 4 y 0,63 millones de parámetros, lo que lo hace extremadamente ligero y fácilmente desplegable sobre el modelo base. Es relevante porque permite convertir sprites planos con fondo transparente en tiles opacos de escena completa, útiles como tarjetas de escena, iconos con fondo o fondos reutilizables, manteniendo la coherencia estilística del conjunto Solstice.

Se publica en formato safetensors bajo licencia Apache 2.0, con versiones en fp32 y bf16, y se integra en ComfyUI mediante los Pixel Art Nodes del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango, rango 4) sobre el modelo base Solstice 62M Pixel Art |
| Parametros totales | 0,63 M (LoRA); el modelo base cuenta con 62 M |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de text-to-image; el texto se procesa mediante el codificador de texto del modelo base) |
| Tipos de cuantizacion | fp32 y bf16 (los pesos del LoRA); el modelo base soporta ejecución en 1,0 a 1,4 GB de VRAM con el codificador de texto Prism 60M |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`snowy-landscape.safetensors` en fp32 y `snowy-landscape.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento
Se trata de un LoRA de estilo, no de un modelo completo. Se entrena sobre el modelo base Solstice 62M Pixel Art (release d62-1224, versión 1.0, modelo Regular) y es compatible también con las variantes Turbo, donde el efecto puede intensificarse y conviene reducir la fuerza. Los pesos del adaptador se suministran en fp32 y bf16, y el repositorio completo ocupa 0,0 GB.

Los datos de entrenamiento proceden de los propios sprites del modelo base: se tomó el conjunto público de prior d62-1224, se descartaron por revisión manual los redibujados que perdían o cambiaban el sujeto, y cada sprite se amplió y redibujó con Krea 2 aplicando el LoRA de pixel-art del autor (image-to-image a fuerza 0,9), con prompts que describían el sujeto situado frente a un paisaje nevado de suelo nevado, pinos y cielo pálido llenando todo el fondo. Cada imagen redibujada se leyó de vuelta como tile opaco completo y después como 32×32. El LoRA se entrenó sobre el sprite redibujado de cada par, manteniendo la descripción original del sujeto.

## Capacidades
- Generación de fondos de paisaje nevado completos detrás de sprites de 32×32: suelo blanco, pinos nevados en el horizonte y cielo azul pálido.
- Preservación del sujeto: el protagonista permanece centrado, con su tamaño, forma y colores originales.
- Activación mediante el trigger `snowy landscape` antepuesto al prompt; sin el trigger, el modelo se comporta cerca del base.
- Control de intensidad: rango de fuerza recomendado de 0,5 a 1,0; a partir de 0,75 el tile se vuelve completamente opaco y la escena se completa.
- Compatibilidad con los modelos Regular y Turbo del base (en Turbo se recomienda bajar la fuerza si hay sobreefecto).
- Integración con ComfyUI mediante Pixel Art Nodes y ejecución con el script `generate.py` del modelo base.
- Capacidad monoescena: la composición de fondo apenas varía entre sujetos.

## Casos de uso
- Tarjetas de escena para videojuegos 2D: generar tiles opacos de 32×32 con un personaje u objeto sobre un paisaje nevado coherente, listos para usar como fondos o tarjetas de nivel sin postprocesado.
- Iconos y avatares temáticos de invierno: obtener iconos con fondo de paisaje nevado completo para banners, perfiles o menús de aplicaciones con estética pixel-art.
- Generación de material gráfico navideño: robótica repetible de escenas invernales con sujetos variados (animales, objetos, personajes) usando prompts como el del gato naranja o el cactus con sombrero.
- Fondos de escena para ilustraciones de blog o documentación: crear fondos pixel-art de invierno que combinen con el resto de assets del conjunto Solstice.
- Prototipado rápido de assets en pipelines de diseño: insertar el LoRA en `generate.py` o en ComfyUI para producir variantes de escenas navideñas con seed fija y consistencia de estilo.
- Experimentación con estilos condicionados: comparar el efecto del trigger sin LoRA (sombreros de nieve sin escena) frente al LoRA completo para estudiar la transferencia de estilo en adaptadores ligeros.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: 1,0 a 1,4 GB con el codificador de texto Prism 60M (`--text-encoder prism-60m`); el codificador de texto por defecto está restringido (gated) y su huella no se detalla.
- GPU recomendadas: no disponible de forma específica; el requisito de VRAM tan bajo permite ejecución en GPU consumer.
- Cabe en consumer GPU: sí, con 1,0 a 1,4 GB de memoria según la documentación del autor.
- Opciones de despliegue: script `generate.py` del modelo base; ComfyUI con Pixel Art Nodes (nodo LoRA); el LoRA es estándar en safetensors y puede cargarse con blended_lora habitual en PyTorch.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Solstice Snowy Landscape LoRA | 0,63 M (LoRA sobre base de 62 M) | no disponible | Apache 2.0 | Hugging Face, ComfyUI | Adaptador de estilo para fondos nevados |
| Solstice 62M Pixel Art (base) | 62 M | no disponible | no disponible en la información | Hugging Face | Sin LoRA, genera sprites con fondo transparente; con el trigger sin LoRA añade nieve pero no escena |
| LoRA de Krea 2 Pixel Art del autor | no disponible | no disponible | no disponible | Hugging Face | Usado en el pipeline de redibujado para entrenar este LoRA |
| Otros LoRA de Solstice 62M | variable | no disponible | variable | Hugging Face (filtro `base_model:adapter:ThalisAI/solstice-62m-pixel-art`) | Colección de adaptadores para el mismo base |

## Limitaciones y advertencias
- Un solo escenario: la composición de fondo (suelo nevado, pinos, cielo pálido) apenas cambia entre sujetos; no es un LoRA de paisajes variados.
- Los sujetos que ya son árboles pueden mezclarse con los pinos del fondo.
- A fuerza 0,75 o superior el tile es opaco; no sirve para sprites con fondo transparente (recorte).
- A 0,5 algunos sujetos (manzana, tetera) conservan fondo liso y no muestran escena.
- En modelos Turbo el efecto puede ser demasiado intenso; hay que bajar la fuerza.
- Los archivos de la carpeta `d62-1211/` son solo para la versión beta; los de la raíz solo encajan con los pesos d62-1224 (1.0).
- Riesgo de alucinación en el sujeto: el autor descartó a mano redibujados que perdían o cambiaban el sujeto, lo que indica que ocurre.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y dependencias (codificador de texto gated, Krea 2) tienen sus propias condiciones que deben revisarse.
- No hay datos de idiomas, benchmarks ni latencia publicados.

## Enlaces
- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-snowy-landscape-lora
- Modelo base Solstice 62M Pixel Art: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=snowy-landscape
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio GitHub del autor: https://github.com/thalismind
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Dataset prior d62-1224: https://huggingface.co/datasets/ThalisAI/solstice-prior-d62-1224-dataset
- Krea 2 Pixel Art LoRAs: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Otros LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
