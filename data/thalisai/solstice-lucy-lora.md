# ThalisAI/solstice-lucy-lora

## Resumen

Solstice Lucy LoRA es un adaptador LoRA de bajo rango (rank 16) entrenado sobre el modelo de generacion de imagenes Solstice 62M en su variante pixel-art, desarrollado por ThalisAI (thalismind). Su funcion es incorporar al modelo base la identidad visual del personaje Lucy (de *Cyberpunk: Edgerunners*) para generar sprites pixel-art de 32×32 con su pelo corto pastel con puntas rosa, azul y verde, manteniendo la capacidad de cambiar vestuario, pose y vista segun el prompt.

El adaptador se entrena sobre 308 sprites sinteticos generados localmente con Krea 2 Turbo y los LoRA de pixel-art del mismo autor, sin usar fotogramas de juego o pelicula ni imagenes de terceros. Incorpora dos palabras clave de control de proporciones (`game proportions` y `film proportions`) que permiten alternar entre una build de sprite clasico (cabeza grande, cuerpo corto) y una figura estilizada de siete cabezas.

Es relevante porque demuestra un flujo de trabajo completo de destilacion de personaje con licencia Apache 2.0 sobre un modelo pequeno (62M parametros), util para pipelines de generacion de assets en juegos indie y prototipado rapido de sprites.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre modelo base text-to-image Solstice 62M pixel-art |
| Parametros totales | No disponible (el LoRA tiene rank 16; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (pesos); ver seccion de derechos del personaje en el repo |
| Formato de pesos | safetensors (rank 16, fp32) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 en precision fp32, compatible exclusivamente con los pesos de la release d62-1211 del modelo base Solstice 62M. Se carga mediante el nodo LoRA de Pixel Art Nodes en ComfyUI o mediante el script `generate.py` del repositorio base.

El entrenamiento utilizo 352 sprites RGBA de 32×32 generados localmente con Krea 2 Turbo y los LoRA de pixel-art del autor, a partir de prompts que nombran al personaje y describen el vestuario. Cada outfit se dibujo en ocho direcciones como retratos de cabeza y hombros y como sprites de cuerpo completo en dos builds (proporciones de juego y de pelicula), con re-renderizado de los que tenian detalle mas fino que la rejilla del sprite. Se reservaron 44 sprites para validacion (cubriendo todas las direcciones, encuadres y outfits), dejando 308 sprites de entrenamiento. Las leyendas comienzan con el nombre del personaje; los sprites de cuerpo completo incluyen `game proportions` o `film proportions`, mientras que los retratos no llevan ninguna de las dos. No se usaron fotogramas de juego o pelicula, imagenes online, imagenes privadas ni LoRA de personajes de terceros.

## Capacidades

- Generacion text-to-image de sprites pixel-art de 32×32 con la identidad visual de Lucy (pelo corto pastel con puntas rosa, azul y verde).
- Control de proporciones mediante las palabras clave `game proportions` (cabeza grande, cuerpo corto) y `film proportions` (figura estilizada de siete cabezas).
- Generacion de cuerpo completo y retratos de cabeza y hombros.
- Vistas frontales, tres cuartos, laterales y traseras.
- Cambio de vestuario a partir del prompt, incluyendo outfits no vistos en entrenamiento (por ejemplo, impermeable amarillo y botas marrones).
- Cambio de pose y accion (de pie, caminando, etc.).
- No soporta tool calling, agentes ni capacidades multilingues: es un adaptador de generacion de imagen.

## Casos de uso

- Generacion de sprites para juegos indie: el LoRA permite producir hojas de personaje de 32×32 con vistas frontales, laterales y traseras coherentes, usando `Lucy` mas la descripcion de vestuario y direccion, lo que acelera la creacion de assets para prototipos.
- Prototipado rapido de personajes: con `game proportions` se obtienen sprites legibles a baja resolucion para pruebas de gameplay antes de encargar arte final.
- Creacion de variantes de vestuario: el adaptador aprende la cara y el pelo y toma la ropa del prompt, por lo que se pueden generar conjuntos alternativos (impermeable, abrigo, sudadera) sin reentrenar.
- Generacion de retratos para dialogos o fichas de personaje: los retratos de cabeza y hombros son la parte mas solida del adaptador y llenan el encuadre con claridad.
- Automatizacion en ComfyUI: el LoRA se integra mediante el nodo de Pixel Art Nodes, permitiendo flujos por lotes con semillas y prompts variables para generar catalogos de sprites.
- Experimentacion academica sobre destilacion de personajes: el repositorio documenta el pipeline completo (generacion sintetica, curado, holdout de validacion) y sirve como referencia reproducible con licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta una metrica interna: sobre 256 sprites ordinarios reservados, el LoRA incrementa la loss del modelo base en un 3.9% cuando el prompt no incluye el nombre del personaje.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base tiene 62M parametros y el LoRA es de rank 16 en fp32, por lo que el conjunto es muy ligero y cabe en GPUs consumer de gama baja.
- GPU recomendadas: no disponible; por tamano del modelo base, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente.
- Cabe en consumer GPU: si, por el tamano reducido del modelo base (62M) y del adaptador.
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M y nodo LoRA de Pixel Art Nodes en ComfyUI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Lucy LoRA (este) | LoRA rank 16 sobre base de 62M | No disponible | Sin benchmarks publicos; +3.9% loss en 256 sprites sin trigger | Apache 2.0 (pesos) | Hugging Face, 0 descargas |
| Solstice 62M pixel-art (base) | 62M | No disponible | Base sin identidad de personaje | Apache 2.0 | Hugging Face |
| Krea 2 Turbo + LoRA pixel-art del autor | No disponible | No disponible | Usado para generar el dataset de entrenamiento | No disponible | Hugging Face |

No se dispone de datos de benchmarks comparativos entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Deriva en prompts ajenos al personaje: el LoRA incrementa la loss del modelo base un 3.9% en 256 sprites ordinarios sin el nombre del personaje.
- A strength 0.5 el pelo sale blanco o marron plano y el personaje apenas se reconoce; la model card recomienda usar strength 1.0.
- Los retratos deben generarse sin las palabras clave de proporciones, ya que se entrenaron sin ellas.
- La direccion y la pose varian segun la semilla, por lo que no hay control determinista sobre el resultado.
- El LoRA solo es compatible con los pesos de la release d62-1211 del modelo base.
- La licencia Apache 2.0 cubre los pesos, pero los derechos sobre el personaje Lucy (de *Cyberpunk: Edgerunners*) se rigen por la seccion de fuentes y derechos del repositorio; conviene revisarla antes de uso comercial.
- Riesgo de alucinacion visual en detalles finos: los renders con detalle mas fino que la rejilla de 32×32 se re-renderizaron durante el entrenamiento, pero el modelo puede producir artefactos en prompts complejos.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/ThalisAI/solstice-lucy-lora
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- LoRA de pixel-art usados en el dataset: https://huggingface.co/ThalisAI/Krea-2-Pixel-Art-LoRAs
- Repositorio del autor: https://github.com/thalismind
- Nodos de ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
