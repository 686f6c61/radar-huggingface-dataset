# ThalisAI/solstice-ice-lora

## Resumen

Solstice Ice LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es especifica: aplicar un acabado de hielo azul palido a cualquier sprite generado, independientemente de los colores que el prompt de texto especifique. El adaptador se activa anteponiendo la frase "made of ice" al caption.

El modelo base es Solstice 62M (release d62-1211), un generador text-to-image de 62 millones de parametros especializado en sprites pixel art de 32 px. El LoRA tiene rango 16, 2,5 millones de parametros y se distribuye en formato safetensors (fp32 y bf16). La fuerza del adaptador actua como un deslizador entre 0,25 y 1,0, permitiendo controlar cuantos sujetos de la imagen se convierten en hielo.

Es relevante porque demuestra un caso de uso muy concreto en el ecosistema de generacion de assets para videojuegos: controlar un atributo de material (hielo) sin sacrificar la forma, pose y detalles del sprite original, y sin necesidad de reentrenar el modelo base ni de reescribir los prompts con vocabulario de color.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre un modelo base text-to-image de 62M de parametros; rango 16 aplicado a capas lineales de atencion, MLP y capas de pixel |
| Parametros totales | 2,5 millones (LoRA); el modelo base tiene 62 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible (los prompts de ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`ice.safetensors` en fp32, `ice.bf16.safetensors` en bf16) |
| Modelo base | ThalisAI/solstice-62m-pixel-art (release d62-1211) |
| Version | d62-1211 (2026-12-14) |
| Pipeline | text-to-image |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. El modelo base Solstice 62M es un generador text-to-image de 62 millones de parametros especializado en sprites pixel art de 32 px; la informacion disponible no detalla su arquitectura interna (transformer, difusion u otra).

El entrenamiento se realizo con datos generados por el propio modelo base: 249 sujetos dibujados dos veces con la misma semilla, una vez a partir de un caption plano con colores y otra como "&lt;sujeto&gt; made of ice". Tras revision visual se conservaron 199 pares. El LoRA se entreno sobre el sprite de hielo azul palido de cada par bajo el caption plano con el trigger antepuesto, de modo que el trigger aprende a sobrescribir los colores del caption. Los sprites planos, con los mismos captions sin trigger, formaron el conjunto prior. Se reservaron 20 pares para validacion y ninguno de los 16 sujetos mostrados en las imagenes de ejemplo pertenece al conjunto de entrenamiento.

La receta emplea AdamW con learning rate 2e-4, batch de 16, 750 pasos (guardado de una ejecucion de 1500 pasos) y mirroring activado. La mitad de cada batch corresponde al conjunto prior (los 199 sprites planos sin trigger), lo que permite que el LoRA permanezca cargado sin alterar prompts que no incluyen la frase de activacion.

## Capacidades

- Generacion text-to-image de sprites pixel art de 32 px con acabado de hielo azul palido.
- Control de intensidad del efecto mediante el parametro de fuerza del LoRA (0,25 a 1,0).
- Preservacion de forma, pose y detalles del sprite base (contorno, accesorios, vestimenta) al aplicar el material de hielo.
- Sobrescritura de los colores nombrados en el caption: el material de hielo prevalece sobre las palabras de color.
- Comportamiento selectivo: los prompts sin "made of ice" quedan mayoritariamente inalterados, permitiendo mantener el LoRA cargado para otros sprites.
- Compatibilidad con los modelos Regular y Turbo de Solstice 62M (en Turbo el efecto puede ser mas fuerte y requiere reducir la fuerza).
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes, vision ni audio (es un adaptador de generacion de imagen).

## Casos de uso

- Generacion de assets de hielo para videojuegos: anteponiendo "made of ice" a cualquier caption de sprite (personaje, objeto, enemigo), el LoRA produce la version helada manteniendo la silueta y los detalles, lo que permite generar variantes tematicas de un mismo asset sin redibujar.
- Creacion de tilesets y decorados de niveles helados: objetos como arboles, sillas, teteras o calaveras se convierten en hielo con fuerza 0,25 a 1,0, adecuado para biomas de nieve o mazmorras congeladas.
- Variantes de material en pipelines de contenido: al mantener el LoRA cargado, los prompts sin trigger generan sprites normales y los que lo incluyen generan la version helada, facilitando la produccion por lotes de dos variantes por sujeto.
- Prototipado rapido de personajes con tematica de hielo: caballeros, arqueros o magos pueden convertirse en versiones heladas con fuerza 0,75 a 1,0, ya que las figuras humanas son las que tardan mas en transformarse.
- Iteracion controlada de estilo en ComfyUI: el nodo LoRA de Pixel Art Nodes permite ajustar la fuerza en tiempo real y comparar el resultado con el modelo base sobre la misma semilla.
- Generacion de iconos y sprites para mods o juegos indie: el modelo base de 62M y el LoRA caben en 1,0 a 1,4 GB de VRAM con el text encoder Prism 60M, lo que permite ejecutarlo en equipos modestos para producir assets a pequena escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe cualitativamente el comportamiento del LoRA sobre 16 captions con semillas 42 y 43: con fuerza 1,0 los 16 sujetos se convierten en hielo azul palido en ambas semillas; la conversion es por sujeto (tetera, calavera, arbol y silla a 0,25; gato, cangrejo y rana a 0,5; seta a 0,75; arquero en ultimo lugar) y las personas requieren fuerza 0,75 a 1,0.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU con el text encoder Prism 60M (`--text-encoder prism-60m`); el text encoder por defecto esta restringido (gated) y no se especifica su requisito de memoria.
- GPU recomendadas: no disponible; por el rango de VRAM indicado, cabe en GPUs consumer de gama media y baja.
- Cabe en GPU consumer: si, segun el rango de 1,0 a 1,4 GB indicado por el autor.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base (con flags `--lora` y `--lora-strength`), y ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de otros adaptadores LoRA ni de modelos comparables de generacion de pixel art.

## Limitaciones y advertencias

- La fuerza del efecto es dependiente del sujeto: cada sujeto cambia dentro de un margen de aproximadamente un paso de 0,25 y la conversion no es un tinte uniforme.
- Las figuras humanas son las ultimas en convertirse y requieren fuerza 0,75 a 1,0.
- En los modelos Turbo el efecto puede ser mas fuerte de lo esperado; el autor recomienda reducir la fuerza si se sobrepasa.
- El LoRA solo es compatible con los pesos de la release d62-1211 del modelo base.
- Algunos acentos pueden permanecer: la manzana conserva su hoja, el pato su pico naranja y la espada de acero apenas cambia.
- Sin el trigger, el LoRA introduce pequenos cambios en algunos sprites (marcas del gato, pose del caballero, respaldo de la silla), aunque no aplica hielo.
- El texto de la model card esta en ingles y los prompts de ejemplo tambien; no se especifican idiomas soportados.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada; al ser un adaptador de generacion de imagen, el riesgo se limita a artefactos visuales del modelo base.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales conocidas, pero conviene revisar la licencia del modelo base y del text encoder por defecto (gated).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-ice-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=ice
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Repositorio GitHub de thalismind: https://github.com/thalismind
- Nodos ComfyUI (Pixel Art Nodes): https://github.com/thalismind/comfyui-pixel-art-nodes
- Listado de todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
