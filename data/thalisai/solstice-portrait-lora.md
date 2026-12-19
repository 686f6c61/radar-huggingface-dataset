# ThalisAI/solstice-portrait-lora

## Resumen

Solstice Portrait LoRA es un adaptador de bajo rango (LoRA) de rango 16 con 2,4 millones de parametros, desarrollado por ThalisAI (thalismind) para el modelo base Solstice 62M de generacion de pixel art. Su funcion es especializar al modelo base en la generacion de retratos de busto a 32x32 pixeles, con encuadre a la altura de los hombros, al estilo de los retratos de dialogo de los videojuegos. El adaptador permite describir un personaje, indicar una expresion y una direccion, y obtener un retrato coherente que puede mantenerse estable entre expresiones usando la misma semilla.

El modelo es relevante porque demuestra un caso de especializacion muy acotada sobre un modelo de difusion pequeno (62M de parametros), lo que permite ejecutar inferencia en GPU de consumo con un consumo de memoria muy reducido (1,0 a 1,4 GB de VRAM usando el codificador de texto alternativo Solstice Prism 60M). La version actual es d62-1211 (13 de diciembre de 2026) y existe una version piloto anterior (l62-1204) que solo es compatible con los pesos l62-1204.

La arquitectura subyacente es la del modelo base Solstice 62M, un modelo de difusion de texto a imagen para pixel art de 32x32 pixeles. El LoRA no es un modelo autonomo: requiere cargar los pesos del modelo base y el adaptador de forma conjunta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo de difusion de texto a imagen Solstice 62M |
| Parametros totales | 2,4 millones (solo el adaptador LoRA); el modelo base tiene 62 millones |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (no aplica a modelo de difusion) |
| Tipos de cuantizacion | no disponible; pesos en fp32 y bf16 |
| Idiomas soportados | no disponible (prompts en ingles segun los ejemplos de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`portrait.safetensors` en fp32 y `portrait.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 con 2,4 millones de parametros, entrenado sobre el modelo base Solstice 62M en su release d62-1211 (variante Regular). El modelo base es un modelo de difusion de texto a imagen especializado en pixel art de 32x32 pixeles. El LoRA fue entrenado con un conjunto de datos de 12.528 retratos de 32x32 pixeles, procedentes del conjunto piloto de aproximadamente 120 personajes, con recorte de busto a la altura de los hombros. Los datos de entrenamiento incluyen desnudez adulta, por lo que el adaptador puede generar ese tipo de contenido; todas las figuras del conjunto de datos son adultos.

Las leyendas de entrenamiento siguen un orden fijo: `portrait, <quien>, <piel, pelo, cara>, <ropa>, <expresion>, <vista>, <orientacion>`. El adaptador aprendio expresiones concretas (neutral, smiling, laughing, angry, surprised, scared, sad, crying, smirking, entre otras) y direcciones (front view, three-quarter view, side view, back view, con orientacion facing left/right/viewer). Los prompts que no contienen la palabra `portrait` se dejan practicamente sin modificar, de modo que el LoRA puede permanecer cargado para generar otros sprites. La version d62-1211 se reentreno para ese release; el piloto l62-1204 se conserva en el repositorio y solo es compatible con los pesos l62-1204.

## Capacidades

- Generacion de retratos de busto a 32x32 pixeles con encuadre a la altura de los hombros, al estilo de retratos de dialogo de videojuegos.
- Control de expresion facial: neutral, smiling, laughing, angry, surprised, scared, sad, crying, smirking, open mouth, bared teeth, stern, worried.
- Control de direccion y orientacion: front view, three-quarter view, side view, back view, con facing left, facing right o facing viewer.
- Coherencia de personaje entre expresiones manteniendo la descripcion y la semilla.
- Especificacion de especie o arquetipo (adult woman, adult man, orc, elf, robot) en las primeras palabras del prompt.
- Conservacion del color de piel, pelo y ropa segun la model card.
- No dibuja cuerpos completos, grupos ni escenas; para eso debe usarse el modelo base.
- No disponible: soporte de tool calling, agentes, razonamiento multi-paso, vision, audio o modo thinking (no aplica a un modelo de difusion de texto a imagen).

## Casos de uso

- Generacion de retratos de dialogo para videojuegos: el LoRA produce bustos de 32x32 pixeles con expresiones y direcciones controladas, adecuados para sistemas de conversacion con retratos de personaje en juegos de rol o aventuras.
- Creacion de conjuntos de expresiones coherentes: manteniendo la descripcion del personaje y una unica semilla, se obtienen variantes de expresion que conservan el diseno del personaje, utiles para hojas de sprites de un mismo personaje.
- Prototipado rapido de personajes: con 1,0 a 1,4 GB de VRAM usando el codificador Solstice Prism 60M, se pueden generar y revisar candidatos de personaje en GPU de consumo antes de producir arte final.
- Generacion de avatares y retratos para foros o comunidades: el modelo produce imagenes de 32x32 pixeles con control de direccion y expresion, apropiadas para avatares de estilo pixel art.
- Integracion en ComfyUI: el adaptador se carga con el nodo LoRA de Pixel Art Nodes, lo que permite incorporarlo a flujos de trabajo de generacion de pixel art junto al modelo base.
- Exploracion de prompts y embeddings: los atlas de LoRA y de embeddings publicados por el autor permiten inspeccionar el comportamiento del adaptador y comparar variantes antes de integrarlo en un pipeline.
- Generacion de retratos de personajes no humanos: el adaptador admite especies como orcos, elfos o robots, aunque la model card advierte que las especies y atuendos poco frecuentes varian mas entre semillas que los personajes humanos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU usando el codificador de texto Solstice Prism 60M (`--text-encoder prism-60m`); el codificador de texto por defecto esta restringido (gated) y no se indica su consumo.
- GPU recomendadas: no disponible; por el consumo de memoria, cabe en GPU de consumo.
- Cabe en GPU de consumo: si, con 1,0 a 1,4 GB de VRAM en el modo con Solstice Prism 60M.
- Opciones de despliegue: `generate.py` del repositorio de Solstice 62M; nodo LoRA de Pixel Art Nodes para ComfyUI. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (LoRA de retratos pixel art sobre modelos de difusion de 62M).

## Limitaciones y advertencias

- Solo genera bustos: no dibuja cuerpos completos, grupos ni escenas; para eso debe usarse el modelo base.
- Los bordes pueden recoger pixeles sueltos: la model card cita bordes inferiores blancos con moteado en algunas vistas frontales y rayas verdes del pelo en una vista lateral.
- La coherencia del diseno del personaje se mantiene bien entre expresiones, pero menos entre direcciones: una vista lateral puede cambiar detalles como la longitud del pelo.
- Las especies y atuendos poco frecuentes varian mas entre semillas que los personajes humanos.
- El adaptador esta entrenado con datos que incluyen desnudez adulta y puede generar ese contenido; el repositorio esta etiquetado como not-for-all-audiences.
- Compatibilidad estricta con el release: `portrait.safetensors` solo funciona con los pesos d62-1211 y `l62-1204/portrait.safetensors` solo con los pesos l62-1204.
- En los modelos Turbo el efecto puede ser mas fuerte; hay que bajar la fuerza si se pasa de intensidad. La fuerza 1.0 es la que muestran las imagenes de la model card; fuerzas menores derivan hacia los sprites del modelo base.
- Los prompts sin la palabra `portrait` se dejan practicamente sin modificar.
- Licencia Apache 2.0: permite uso comercial, pero debe verificarse el cumplimiento de las condiciones de la licencia y de la model card del modelo base.
- Riesgo de alucinacion: no aplica en el sentido de generacion de texto; en imagenes, el riesgo es de deriva de detalles (tono de piel, barba) entre celdas, segun la model card.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-portrait-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Solstice Prism 60M (codificador de texto alternativo): https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=portrait
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
