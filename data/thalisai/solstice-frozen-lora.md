# ThalisAI/solstice-frozen-lora

## Resumen

Solstice Frozen LoRA es un adaptador de bajo rango (LoRA) para el modelo de generacion text-to-image Solstice 62M, especializado en pixel art de 32x32. Desarrollado por ThalisAI (thalismind), permite activar dos identidades de personaje independientes mediante las palabras clave `Elsa` y `Anna` en el prompt, manteniendo sus rasgos distintivos (cabello rubio palido y trenzas pelirrojas respectivamente) mientras el usuario controla vestuario, pose, encuadre y direccion.

El adaptador se ha entrenado sobre 112 sprites sinteticos (64 por personaje) generados con Krea 2 Turbo y un LoRA de pixel art propio, con un rango de 16 y 2,41M de parametros en fp32. Es relevante porque demuestra que un unico adaptador de rango bajo puede alojar dos identidades independientes sin sustitucion cruzada, algo poco habitual en LoRA de personajes donde lo normal es un adaptador por personaje.

Su publicacion (diciembre de 2026) coincide con la version d62-1211 del modelo base Solstice 62M, y esta pensado para integrarse en flujos de generacion de sprites pixel art en ComfyUI mediante los Pixel Art Nodes del mismo autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base text-to-image Solstice 62M |
| Parametros totales | 2,41M (rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 (archivo principal), bf16 (archivo `frozen.bf16.safetensors`) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (pesos); ver seccion de derechos de personajes en el repositorio |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 que se aplica sobre los pesos del modelo base Solstice 62M (release d62-1211). El archivo principal `frozen.safetensors` esta en fp32 con 2,41M de parametros; se ofrece tambien una version en bf16 de la mitad de tamano. El LoRA solo encaja con los pesos de la release d62-1211 del modelo base.

Los datos de entrenamiento consisten en 128 sprites RGBA de 32x32 generados localmente con Krea 2 Turbo text-to-image y el LoRA de pixel art del mismo autor: 64 de Elsa y 64 de Anna, balanceados en cuatro grupos de vestuario, ocho direcciones y numeros iguales de sprites de cuerpo entero y retratos. Se reservaron 16 sprites (8 por personaje) para validacion, cubriendo todas las direcciones, ambos encuadres y todos los vestuarios. El entrenamiento seleccionado fue el de learning rate 2e-4, que mostro mejor validacion y una ligera ventaja visual frente al run de 1e-4.

## Capacidades

- Generacion de sprites pixel art de 32x32 con dos identidades de personaje activables por nombre (`Elsa` o `Anna`).
- Control independiente de vestuario, accion, encuadre (cuerpo entero o retrato de hombros para arriba) y direccion (frontal, tres cuartos, lateral y trasera).
- Vestuarios de entrenamiento: Elsa con vestido azul hielo, blanco, viaje verde azulado oscuro y coronacion verde azulado; Anna con capa magenta de viaje, traje verde de coronacion, blusa crema/chaleco verde/falda marron y camison azul palido.
- Control de vestuario bajo demanda: el prompt puede pedir prendas no vistas en entrenamiento (por ejemplo, abrigo rojo de invierno para Elsa o impermeable amarillo para Anna) sin que los vestuarios de entrenamiento se impongan.
- Compatibilidad con modelos Turbo del base, donde el efecto puede ser mas fuerte y conviene bajar la fuerza del LoRA.
- Integracion en ComfyUI mediante el nodo LoRA de Pixel Art Nodes.
- No dispone de tool calling, agentes, vision ni capacidades multilingues documentadas (es un adaptador de generacion de imagen).

## Casos de uso

- Generacion de sprites para videojuegos pixel art: el LoRA produce sprites de 32x32 con identidad consistente de personaje en ocho direcciones y dos encuadres, listos para integrarse en hojas de sprites de un juego 2D.
- Creacion de variantes de vestuario sin reentrenar: pidiendo prendas nuevas en el prompt (abrigo rojo, impermeable amarillo) se obtienen outfits no presentes en el entrenamiento, util para contenido estacional o DLC.
- Prototipado rapido de personajes en ComfyUI: el nodo LoRA de Pixel Art Nodes permite encadenar el adaptador con el modelo base en un grafo de ComfyUI para iterar prompts y semillas sin salir del entorno.
- Generacion de retratos y vistas traseras: el conjunto de entrenamiento cubre retratos de hombros para arriba y vistas traseras, adecuado para dialogos con retrato o animaciones de espalda.
- Control de direccion y pose en prompts: con vistas frontales, tres cuartos, laterales y traseras cubiertas, se pueden generar poses direccionales para animaciones de caminar o estar de pie.
- Evaluacion comparativa de adaptadores de personaje: el LoRA sirve como referencia para estudiar si un adaptador compartido de rango 16 mantiene dos identidades sin sustitucion cruzada, con tests de semilla fija documentados.
- Generacion de assets con control de deriva: para prompts sin los nombres activadores, el autor documenta un aumento de loss del 4,46% en 256 sprites ordinarios retenidos, dato util para decidir cuando usar el adaptador en pipelines mixtos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor reporta metricas internas de entrenamiento:

| Metrica | Valor |
|---|---|
| Sprites de entrenamiento | 128 (64 Elsa, 64 Anna) |
| Sprites de validacion | 16 (8 por personaje) |
| Deriva de loss en 256 sprites ordinarios retenidos (sin trigger) | +4,46% (run 2e-4 seleccionado) |
| Deriva de loss en el run 1e-4 equivalente | +3,64% |
| Rango del LoRA | 16 |
| Parametros del adaptador | 2,41M |

## Requisitos de hardware

- VRAM estimada: entre 1,0 y 1,4 GB de GPU si se usa el encoder de texto Solstice Prism 60M (`--text-encoder prism-60m`) en lugar del encoder por defecto, que esta restringido (gated).
- GPU recomendadas: no se especifican modelos concretos; por el rango de VRAM (1,0-1,4 GB) cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090, etc.) y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU consumer: si, con el encoder Prism 60M.
- Opciones de despliegue: script `generate.py` del modelo base; ComfyUI mediante Pixel Art Nodes; el modelo base incluye `model.py`, `config.json`, `configs/` y `pytorch/d62-1211/teacher.safetensors`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Frozen LoRA | LoRA de personaje (2 identidades) | 2,41M (rango 16) | no disponible | Apache 2.0 | Hugging Face |
| LoRA de personaje individual para Solstice 62M | LoRA de un personaje | no disponible | no disponible | no disponible | Hugging Face (catalogo del autor) |
| Krea 2 Pixel Art LoRAs | LoRA de estilo pixel art | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al ecosistema del propio autor, ya que no se dispone de datos de adaptadores equivalentes de otros desarrolladores en la informacion proporcionada. Frente a LoRA de personaje individuales, el autor documenta que el adaptador compartido de rango 16 mantuvo ambas identidades y ambos controles de vestuario nuevo en tests de semilla fija, con resultados comparables a LoRA separados.

## Limitaciones y advertencias

- Deriva en prompts sin trigger: en 256 sprites ordinarios retenidos, el LoRA aumenta la loss del modelo base un 4,46%. Prompts de princesas sin los nombres activadores son vecinos cercanos a los personajes entrenados y pueden adquirir rasgos de ellos; no deben tratarse como controles libres de fuga.
- Adherencia variable a direccion y pose segun la semilla: aunque el entrenamiento cubre ocho direcciones y ambos encuadres, los resultados no son identicos entre semillas.
- Fuerza recomendada: 1,0 es lo que muestran las imagenes y da la separacion de identidad mas limpia; a 0,5 algunos retratos de Elsa derivan hacia cabello pelirrojo.
- En modelos Turbo del base el efecto puede ser mas fuerte y conviene reducir la fuerza del LoRA.
- Compatibilidad restringida: el LoRA solo encaja con los pesos d62-1211 del modelo base Solstice 62M.
- Licencia: los pesos son Apache 2.0, pero los personajes Elsa y Anna tienen derechos asociados; la model card remite a la seccion "Sources and rights" del repositorio para su uso.
- Encoder de texto por defecto restringido (gated); es necesario usar Solstice Prism 60M o solicitar acceso.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinacion especificos al ser un adaptador de generacion de imagen.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-frozen-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Encoder de texto Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA de pixel art de Krea 2: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=frozen
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos de ComfyUI para pixel art: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor en GitHub: https://github.com/thalismind
- Catalogo de LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
