# ThalisAI/solstice-joker-lora

## Resumen
Solstice Joker LoRA es un adaptador LoRA de bajo rango (rank 16) para el modelo de generacion text-to-image Solstice 62M, un modelo compacto de 62 millones de parametros centrado en sprites de pixel art a 32×32 pixeles. Lo desarrolla ThalisAI (thalismind) sobre su propia familia de modelos Solstice, y su objetivo es especializar al modelo base en la generacion de sprites pixel art del personaje The Joker de DC Comics, controlando proporciones (estilo de juego o de pelicula), vestuario, pose, encuadre y vista.

El adaptador se entrena sobre 169 sprites sinteticos con captions estructurados que describen las palabras clave de vestuario, proporciones y perspectiva. Con una ventana de contexto que no aplica (es un modelo de difusion/imagen) y un unico archivo de pesos de 0.0 GB (repo vacio en el momento de la consulta, los archivos `joker.safetensors` y `joker.bf16.safetensors` se distribuyen como releases), la relevancia actual es que demuestra la viabilidad de especializacion de modelos de pixel art muy pequenos (62M) mediante LoRAs de rank bajo, lo que permite inferencia en 1.0-1.4 GB de VRAM.

La version d62-1211 (2026-12-16) es compatible con el modelo base Solstice 62M en su variante Regular y Turbo, e incluye integracion con ComfyUI via nodos de pixel art.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16, fp32/bf16) sobre modelo base Solstice 62M de text-to-image |
| Parametros totales | 62M (modelo base); parametros del adaptador LoRA no disponibles |
| Parametros activos | no disponible |
| Longitud de contexto | no aplica (modelo text-to-image) |
| Tipos de cuantizacion | no disponible; pesos LoRA en fp32 (`joker.safetensors`) y bf16 (`joker.bf16.safetensors`) |
| Idiomas soportados | no disponibles (prompts en ingles segun ejemplos) |
| Licencia | Apache 2.0 (pesos); ver restricciones del personaje en la model card |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento
El adaptador es un LoRA de rank 16 entrenado sobre Solstice 62M, un modelo text-to-image de 62M de parametros con arquitectura de difusion (no se detalla en la informacion disponible). El LoRA fue entrenado unicamente sobre los pesos d62-1211, por lo que no es compatible con otras versiones del modelo base. Trabaja conjuntamente con el codigo de generacion del modelo base (`generate.py`, `model.py`, `config.json`, `configs/` y `pytorch/d62-1211/teacher.safetensors`), y opcionalmente con el text encoder Solstice Prism 60M (`solstice-prism-60m-t5gemma2b`) para evitar el descargador gated por defecto.

El entrenamiento se realizo sobre 169 sprites sinteticos del personaje, con captions que codifican de forma explicita las palabras clave de control: `The Joker` como trigger, `game proportions` o `film proportions` para las proporciones, y descripciones exactas de vestuario para cada uno de los cuatro atuendos (traje morado con chaleco verde y camisa naranja, camisa de saten morada, abrigo largo morado con corbata verde, y camisa verde con tirantes morados). El modelo demuestra capacidad de transferencia parcial a prompts sin el trigger: descripciones del vestuario sin el nombre del personaje recogen rasgos como el pelo verde.

## Capacidades
- Generacion de sprites pixel art 32×32 del personaje The Joker con pelo verde, cara pintada de blanco y traje morado.
- Control de proporciones mediante palabras clave: `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura esbelta, cabeza pequena).
- Control de vestuario a traves de captions especificas coincidentes con las usadas en el entrenamiento (cuatro atuendos soportados; otros atuendos no listados tambien funcionan).
- Control de encuadre y vista: cuerpo completo o retrato de cabeza y hombros, vistas frontales, tres cuarto, laterales y traseras.
- Control de direccion y pose parcialmente, pero con variacion segun la semilla.
- No es un modelo de texto ni de lenguaje; no aplica tool calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso
- Generacion de sprites de personajes para videojuegos retro 2D: el modelo produce sprites 32×32 de The Joker en cuatro atuendos y con proporciones de juego o de pelicula, lo que permite obtener assets listos para juegos de accion o roguelikes con estilo pixel art.
- Prototipado rapido de personajes en pipelines de game jams: con un prompt estructurado y una semilla se obtienen varia­ciones de pose y vista (frontal, trasera, tres cuarto) sin necesitar un artista para bocetar cada direccion.
- Creacion de retratos y avatares pixel art para perfiles, foros o videojuegos narrativos: el modelo soporta encuadres de cabeza y hombros con vistas tres cuarto mirando a izquierda o derecha.
- Generacion de hojas de sprites orientadas a animacion: las vistas frontales, laterales y traseras del mismo atuendo y proporciones se pueden generar de forma consistente cambiando el prompt, lo que simplifica la produccion de walk cycles basicos.
- Integracion en flujos de ComfyUI: el LoRA se carga con el nodo LoRA de Pixel Art Nodes, permitiendo combinarlo con otros nodos de post-procesado o resize para exportar sprites a resoluciones mayores.
- Experimentacion academica sobre especializacion de modelos pequenos: el modelo sirve como caso de estudio de LoRA de rank bajo (16) sobre difusion text-to-image de 62M con datos sinteticos y control por palabras clave.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una galeria de imagenes de muestra (nueve prompts, semillas 0 y 1, fuerza LoRA 1.0) y comparativas visuales con el modelo base, pero no cifras de metricas como FID, CLIP score o similares.

## Requisitos de hardware
- Inferencia en 1.0 a 1.4 GB de VRAM segun la model card (usando el text encoder Solstice Prism 60M en lugar del encoder gated por defecto).
- Compatible con GPU de consumo: la huella de memoria de 1.0-1.4 GB permite ejecutar en cualquier GPU con al menos ese VRAM (por ejemplo, GTX 1650, RTX 3050, RX 6600, o portatiles con GPU integrada de 4 GB o mas).
- Despliegue: el flujo principal es mediante el script `generate.py` del modelo base; integracion opcional con ComfyUI via Pixel Art Nodes.
- No se especifican latencias ni throughputs en la informacion disponible.
- No se mencionan soporte de vLLM, llama.cpp, Ollama ni TGI (son herramientas orientadas a modelos de lenguaje, no aplicables a este modelo de difusion).

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Joker LoRA (este) | 62M base + LoRA rank 16 | no aplica | no disponible | Apache 2.0 | Hugging Face (repo vacio en consulta, 0 descargas, 0 likes) |
| Solstice 62M (base) | 62M | no aplica | no disponible | no disponible en la informacion | Hugging Face (ThalisAI/solstice-62m-pixel-art) |
| Otros LoRAs para Solstice 62M | no disponible | no aplica | no disponible | no disponible | Listados en la busqueda de Hugging Face por base_model:adapter |

No se dispone de otros modelos comparables en la informacion proporcionada; el ecosistema de pixel art text-to-image de 62M parametros es nicho y no se incluyen alternativas equivalentes de otros autores.

## Limitaciones y advertencias
- La licencia Apache 2.0 cubre los pesos del adaptador, pero el personaje The Joker es propiedad de DC Comics; la model card remite a la seccion "Sources and rights" para las restricciones de uso del personaje, lo que puede limitar el uso comercial en produccion.
- El LoRA solo es compatible con los pesos Solstice 62M de la version d62-1211; no funciona sobre otras versiones.
- En los modelos Turbo puede producir un efecto mas fuerte; se recomienda bajar la fuerza del LoRA si se sobrepasa el efecto deseado.
- Las direcciones y poses varian segun la semilla; la consistencia exacta de pose entre generaciones no esta garantizada.
- En prompts sin `The Joker` el LoRA puede filtrar rasgos del personaje (por ejemplo, pelo verde si se describe el vestuario, o capa roja y adornos dorados en caballeros) por lo que puede contaminar generaciones no relacionadas con el personaje.
- Los retratos deben generarse sin las palabras clave de proporciones, ya que se entrenaron sin ellas.
- El repo de Hugging Face aparece vacio (0.0 GB, 0 descargas, 0 likes) en el momento de la consulta, lo que indica que los archivos pueden no estar publicados en el repositorio aunque se referencian en la model card.
- No hay evaluacion cuantitativa publicada de calidad o fidelidad; la validacion presentada es visual.
- No es un modelo de lenguaje: no soporta razonamiento, codigo, tool calling ni capacidades multilingues.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-joker-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio del autor: https://github.com/thalismind
- Nodos ComfyUI Pixel Art: https://github.com/thalismind/comfyui-pixel-art-nodes
- LoRA Atlas de Solstice: https://thalismind.github.io/solstice-lora-atlas/#lora=joker
- Embedding Atlas de Solstice: https://thalismind.github.io/solstice-embedding-atlas/
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
