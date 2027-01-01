# ThalisAI/solstice-bulma-lora

## Resumen

Solstice Bulma LoRA es un adaptador de bajo rango (LoRA) para el modelo de difusion de generacion de imagenes pixel art Solstice 62M de ThalisAI. Su funcion es especializar el modelo base para generar sprites y bustos de 32x32 del personaje Bulma, manteniendo el estilo pixel art de la familia Solstice. El adaptador se publica en formato safetensors y es compatible con las variantes Regular y Turbo del modelo base.

El modelo resuelve el problema de la consistencia de personaje en genera­cion de pixel art: sin un adaptador, el modelo base no reproduce de forma fiable el peinado teal corto, los ojos azules grandes ni el conjunto de atuendos del personaje a partir de una simple descripcion textual. Con el LoRA, basta anteponer la palabra clave `Bulma` al prompt para activar el concepto entrenado.

Es relevante ahora por su enfoque de entrenamiento poco habitual para un modelo de difusion de 62M: combina datos sinteticos generados con Krea 2, preservacion previa del 50 % y una mezcla aleatoria de tres codificadores de texto (T5Gemma 2B, Prism 60M y Prism 140M) durante el entrenamiento. Publicado el 29 de diciembre de 2026 con licencia Apache 2.0, el adaptador ocupa espacio minimo (repo de 0.0 GB) y esta pensado para ejecutarse en GPU de consumo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion text-to-image |
| Parametros totales | no disponible (rank 16, alpha 16 sobre capas de atencion y MLP) |
| Parametros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible; pesos publicados en fp32 y bf16 |
| Idiomas soportados | no disponibles (prompts de ejemplo en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`bulma.safetensors` fp32, `bulma.bf16.safetensors` bf16) |

## Arquitectura y entrenamiento

Se trata de un LoRA de rango 16 y alpha 16 aplicado sobre las capas de atencion y MLP de todos los bloques del modelo base Solstice 62M pixel art. No es un modelo autonomo: requiere cargar el modelo base y uno de los codificadores de texto compatibles (Prism 60M, Prism 140M o T5Gemma 2B). El adaptador se publica a su rango completo de entrenamiento.

El entrenamiento se realizo con sprites sinteticos de Krea 2 (cuerpo completo, de cintura hacia arriba, busto y retrato), reservando aproximadamente una de cada diez imagenes para validacion. Se aplico un 50 % de preservacion previa usando las propias generaciones del modelo base a partir de las leyendas de entrenamiento sin la palabra clave. El optimizador fue AdamW a 2e-4 con 100 pasos de calentamiento y tasa constante, batch 16 y volteo especular activado. Cada leyenda se codifico con uno de tres codificadores de texto elegidos al azar: T5Gemma 2B para la mitad de las filas, Prism 60M para un cuarto y Prism 140M para el otro cuarto. El archivo publicado corresponde al paso 3.000 de una ejecucion de 5.000; la perdida de validacion bajo de 0.1547 a 0.1039 (minimo 0.1017 en el paso 5.000).

## Capacidades

- Generacion de sprites pixel art de 32x32 del personaje Bulma en cinco vistas: juego frontal, juego trasero, pelicula frontal, pelicula trasera y busto.
- Control de proporciones mediante las palabras clave `game proportions` (cabida mayor y cuerpo mas corto) y `film proportions` (figura mas alta); sin ninguna de ellas se genera busto o retrato.
- Control de encuadre con los terminos `portrait`, `bust`, `waist-up` y `full body`.
- Seguimiento de atuendos por prompt: mono naranja, vestido morado, bata blanca, chaqueta amarilla, camiseta teal y banador naranja; permite atuendos no vistos como un impermeable amarillo, con deriva del color del pelo hacia el verde.
- Consistencia del peinado teal corto en todas las vistas, incluida la trasera.
- Compatibilidad con las variantes Regular y Turbo del modelo base y con los tres codificadores de texto mencionados.
- Integracion con el nodo LoRA de Pixel Art Nodes para ComfyUI.
- No dispone de capacidades de texto, codigo, tool calling, agentes ni vision mas alla de la generacion de imagen.

## Casos de uso

- Prototipado de videojuegos indie: generacion rapida de hojas de sprites coherentes del personaje en vistas frontal y trasera para juegos de rol o aventuras 2D, usando `game proportions` y el encuadre `full body`.
- Diseno de variantes de vestuario: produccion de conjuntos alternativos de atuendos (mono, vestido, bata, chaqueta) manteniendo la identidad del personaje gracias a la palabra clave `Bulma` y a la consistencia del peinado.
- Creacion de retratos y bustos para dialogos: generacion de retratos de cara o de hombros con `portrait` y `bust` para interfaces de conversacion en juegos.
- Assets para prototipos de moda o cosplay pixelado: comparacion de combinaciones de prendas en varias vistas con el mismo seed para evaluar paletas y siluetas.
- Generacion de material promocional o fan art: creacion de escenas pixel art del personaje para redes o merchandising, con la cautela legal sobre derechos de terceros.
- Pruebas de investigacion sobre LoRA y preservacion previa: el adaptador sirve como caso de estudio reproducible de entrenamiento con multiples codificadores de texto y bajo grado de deriva sobre prompts no relacionados.
- Integracion en pipelines de ComfyUI: uso del nodo LoRA de Pixel Art Nodes para automatizar la generacion de lotes de sprites en flujos de trabajo de produccion artistico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye metricas de entrenamiento: perdida de validacion de 0.1039 en el paso 3.000 (minimo 0.1017 en el paso 5.000) y un cambio de perdida de +3.3 % sobre 256 sprites ordinarios mantenidos fuera del entrenamiento generados por el modelo base a fuerza 1.0, dentro del umbral aceptable del 5 %. Esta metrica mide deriva, no parecido.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de un LoRA sobre un modelo base de 62M de parametros, la huella es pequena y cabe en GPU de consumo.
- GPU recomendadas: cualquier GPU consumer con al menos unos pocos GB de VRAM; no se especifican modelos concretos en la informacion disponible.
- Cabe en GPU consumer: si, al estar disenado sobre un modelo base de 62M y ejecutarse con el codificador Prism 60M por defecto.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base, nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a un modelo de difusion.
- Latencia y throughput estimados: no disponibles; la configuracion por defecto usa Turbo a 20 pasos y la alternativa de maxima calidad usa el modelo Regular con T5Gemma 2B, descrita como mas lenta.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Bulma LoRA | LoRA sobre difusion text-to-image 62M | rank 16, alpha 16 | no disponible | Apache 2.0 | Hugging Face |
| Modelo base Solstice 62M pixel art | Difusion text-to-image | 62M | no disponible | no disponible | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre otros LoRA de personajes pixel art directamente comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Los bustos tienden a situarse demasiado cerca del borde superior de la imagen, segun reconoce el autor como punto debil.
- La preservacion previa no elimina del todo la deriva sobre prompts no relacionados: en las pruebas sin la palabra clave, una figura anonima similar puede aparecer y ciertos elementos (como una pluma roja de un caballero o una manzana) se alteran ligeramente.
- Los atuendos no vistos en entrenamiento pueden provocar deriva del color del pelo hacia tonos verdes.
- El archivo publicado corresponde al paso 3.000 de 5.000; existe una perdida de validacion ligeramente menor en el paso final.
- El adaptador no es autonomo: requiere el modelo base y uno de los codificadores de texto compatibles; T5Gemma 2B es una descarga restringida (gated).
- Riesgo de alucinacion y sesgos: no documentados en la informacion disponible.
- Uso comercial: la licencia Apache 2.0 cubre los pesos del adaptador, pero el personaje representado es propiedad de terceros (franquicia Dragon Ball); el uso comercial del personaje requiere autorizacion del titular de derechos.
- El ajuste de fuerza recomendado es 1.0; no se documentan comportamientos a otras fuerzas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-bulma-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=bulma
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes (ComfyUI): https://github.com/thalismind/comfyui-pixel-art-nodes
- Configuracion de entrenamiento: train-config.json (referenciado en la model card)
- Prompts de ejemplo: prompts.txt (referenciado en la model card)
