# ThalisAI/solstice-art-nouveau-lora

## Resumen

Solstice Art Nouveau LoRA es un adaptador de estilo (LoRA) para el modelo de generacion de imagenes Solstice 62M, desarrollado por ThalisAI (thalismind). Su funcion es convertir cualquier sprite pixel-art generado por el modelo base en una pequena lamina o poster de estilo Art Nouveau: el sujeto original, con sus propios colores, sobre una tarjeta cuadrada de color crema con un borde ornamentado en tonos pastel y un arco o halo detras.

El adaptador se activa anadiendo el texto `art nouveau` al principio del prompt de la imagen. Con una fuerza de 1.0 la transformacion es practicamente sistematica en todos los sujetos, mientras que por debajo de 0.75 el efecto desaparece casi por completo. El LoRA se distribuye en formato safetensors, ocupa 0,63 millones de parametros (rango 4) y hereda la licencia Apache 2.0 del proyecto.

Es relevante para desarrolladores y artistas tecnicos que trabajen con pipelines de generacion de sprites retro y necesiten variantes estilisticas consistentes sin reentrenar el modelo base completo. El adaptador es compatible con ComfyUI mediante el nodo de LoRA del paquete Pixel Art Nodes y requiere los pesos Solstice 62M 1.0 (release d62-1224).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre modelo de difusion de texto a imagen (Solstice 62M) |
| Parametros totales | 0,63 millones (rank 4) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es modelo de lenguaje) |
| Tipos de cuantizacion | fp32 (fichero principal), bf16 (fichero alternativo) |
| Idiomas soportados | No disponible (los prompts del ejemplo estan en ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`art-nouveau.safetensors`, `art-nouveau.bf16.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se entrena sobre el modelo base Solstice 62M, un modelo de generacion de imagenes de 62 millones de parametros especializado en pixel-art de 32px. El LoRA original se entreno con rango 16 (alpha 16) sobre todas las capas lineales de atencion, las capas lineales de MLP y las capas encargadas de generar el pixel-art, y posteriormente se redujo a rango 4 mediante el comando `reduce` del trainer del proyecto. El optimizador usado fue AdamW con learning rate 2e-4, 100 pasos de warmup, tamano de batch 16 y mirroring activado. El fichero publicado corresponde al checkpoint de paso 5.000 de una ejecucion de 5.000 pasos.

Los datos de entrenamiento se generaron con Krea 2 y un LoRA de pixel-art propio del autor, a partir de captions de sujetos corrientes y figuras adultas vestidas con palabra clave de poster Art Nouveau (halo ornamental, colores pastel, borde decorativo). El conjunto de pares de entrenamiento asocia cada sprite generado, etiquetado con el prefijo `art nouveau`, con su caption base. Como conjunto previo (prior set) se usaron sprites planos de las mismas captions sin el trigger, generados por el propio modelo base 1.0. La mitad de cada batch corresponde a este conjunto previo.

## Capacidades

- Generacion de imagenes de estilo pixel-art con transformacion a poster Art Nouveau al anadir `art nouveau` al inicio del prompt.
- Conservacion de los colores y la forma del sujeto original dentro de la tarjeta estilo poster.
- Renderizado de tarjeta opaca cuadrada con borde ornamentado pastel y halo o arco decorativo.
- Compatibilidad con pesos Solstice 62M 1.0 (release d62-1224) y, segun el autor, con los modelos Turbo (donde el efecto puede ser mas intenso).
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo de imagen).
- No dibuja texto en las tarjetas generadas.

## Casos de uso

- Generacion de sprites con estetica retro-modernista: usar el LoRA con fuerza 1.0 sobre captions de objetos o personajes para obtener sprites que conservan su forma y colores originales, ideales para juegos indie con direccion de arte Art Nouveau.
- Creacion de avatares estilizados para perfiles: aplicar `art nouveau,` delante de descripciones de personajes (por ejemplo, `old wizard with a long white beard in a blue robe`) para producir retratos de pocos pixeles con tarjeta decorativa.
- Prototipado de cartas coleccionables: el formato de tarjeta cuadrado encaja como base para cartas de juegos digitales, con el sujeto centrado y borde ornamentado ya resuelto.
- Exploracion creativa en ComfyUI: el LoRA se carga con el nodo de Pixel Art Nodes y permite probar distintos valores de fuerza (0.5, 0.75, 1.0) para descubrir donde aparece el efecto de tarjeta.
- Generacion consistente de miniaturas con estilo homogeneo: al ser un LoRA ligero de solo 0,63 M de parametros, se puede combinar con otros LoRAs del ecosistema Solstice 62M sin inflar el coste de memoria.
- Ilustraciones pequenas para landing pages o tiendas: el modo `--text-encoder prism-60m` permite ejecutar la inferencia en 1.0-1.4 GB de VRAM, haciendo viable generar pequeñas laminas decorativas en GPUs modestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 1,0 y 1,4 GB de GPU con `--text-encoder prism-60m` segun el propio autor.
- El modelo base completo tiene 62 M de parametros; el LoRA anade 0,63 M de parametros, practicamente sin impacto en memoria.
- Cabe en GPUs de consumo muy modestas (cualquier GPU con al menos 2 GB de VRAM deberia ser suficiente con el codificador de texto Prism 60M).
- Si se usa el codificador de texto por defecto, gestionado como gated, el requisito de VRAM puede ser mayor (no se especifica la cifra exacta en la informacion disponible).
- Opciones de despliegue: script `generate.py` del repositorio del modelo base Solstice 62M, nodo LoRA de Pixel Art Nodes en ComfyUI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Art Nouveau LoRA | 0,63 M (LoRA r4) sobre Solstice 62M | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (`ThalisAI/solstice-art-nouveau-lora`) |
| Solstice 62M (modelo base) | 62 M | No disponible | Sin benchmarks publicados | Apache 2.0 | Hugging Face (`ThalisAI/solstice-62m-pixel-art`) |
| Solstice Prism 60M (text encoder) | 60 M | No disponible | Sin benchmarks publicados | No disponible en la informacion | Hugging Face (`ThalisAI/solstice-prism-60m-t5gemma2b`) |
| Otros LoRAs Solstice | Variable | No disponible | Sin benchmarks publicados | Apache 2.0 | Catalogo LoRA Atlas (`thalismind.github.io/solstice-lora-atlas`) |

## Limitaciones y advertencias

- El efecto de tarjeta Art Nouveau solo aparece de forma sistematica con fuerza 1.0; con 0.5 la mayoria de sujetos siguen siendo sprites planos y por debajo de 0.75 casi no cambia nada.
- El LoRA esta disenado sobre los pesos Solstice 62M 1.0 (d62-1224); usar la version beta (d62-1211) requiere los ficheros de la carpeta `d62-1211/` del repositorio.
- En modelos Turbo el efecto puede ser mas fuerte de lo deseado, por lo que puede ser necesario reducir la fuerza del LoRA.
- El sujeto se renderiza mas pequeno para caber en el marco, lo que provoca perdida de detalle fino en elementos pequenos (escudo del caballero, arco del arquero).
- Sujetos largos y delgados (por ejemplo, una espada) se dibujan en diagonal sobre la ornamentacion, rompiendo la composicion esperada.
- El LoRA no genera texto dentro de las tarjetas.
- El LoRA puede "activarse" con la sola aparicion de `art nouveau` en el prompt aunque no se aplique el fichero, si bien el modelo base por si solo no dibuja la tarjeta, segun las pruebas del autor.
- No se especifican sesgos ni limitaciones de idioma mas alla de que los ejemplos y captions estan en ingles.
- La licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base y del codificador de texto (gated) antes de desplegar en produccion.

## Enlaces

- Repositorio Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-art-nouveau-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=art-nouveau
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodo ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
