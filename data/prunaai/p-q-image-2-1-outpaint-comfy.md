# PrunaAI/P-Q-Image-2.1-Outpaint-Comfy

## Resumen

P-Q-Image-2.1-Outpaint-Comfy es el export para ComfyUI de un conjunto de adaptadores LoRA de outpainting (extension de imagen mas alla de sus bordes) construidos sobre Qwen-Image-2.1. Lo desarrolla PrunaAI y su funcion es ampliar una fotografia anadiendo pixeles nuevos por cualquiera de los cuatro lados mientras la region original permanece intacta, rellenando el area nueva con una continuacion coherente de la escena, opcionalmente guiada por una descripcion textual.

El repositorio incluye cuatro variantes del adaptador (6 pasos, 8 pasos, turbo y base), workflows JSON listos para arrastrar a ComfyUI, una imagen de ejemplo y un nodo personalizado (Outpaint Canvas) que permite indicar cuantos pixeles anadir en cada lado. Las variantes de pocos pasos funcionan sin CFG y se apoyan en los LoRA de destilacion de PrunaAI para reducir el numero de pasos de muestreo de 40 a 6 u 8, lo que rebaja drasticamente el coste de inferencia.

Es relevante porque el outpainting de calidad suele requerir pipelines de difusion costosos y ajustes finos por caso; aqui se entrega como adaptador ligero (el repo completo ocupa 0,7 GB en bf16) sobre un modelo base conocido, con flujos reproducibles y un nodo que resuelve la gestion del lienzo ampliado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre el modelo de difusion Qwen-Image-2.1 (pipeline image-to-image) |
| Parametros totales | No disponible (el repo pesa 0,7 GB en bf16 y contiene cuatro variantes de LoRA) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; el prompt es una descripcion de escena de una o dos frases) |
| Tipos de cuantizacion | Pesos del adaptador en bf16; el modelo base se distribuye en int8 convrot (Comfy-Org) y bf16 |
| Idiomas soportados | No disponibles |
| Licencia | qwen-research (etiquetada como "other" en Hugging Face) |
| Formato de pesos | safetensors (formato LoRA de ComfyUI, bf16) |

## Arquitectura y entrenamiento

El modelo no es una red completa sino un conjunto de adaptadores LoRA que se aplican sobre Qwen-Image-2.1, un modelo de difusion para edicion de imagen. El flujo es de tipo image-to-image: se carga la imagen original, se amplia el lienzo con el nodo Outpaint Canvas indicando los pixeles a anadir por lado (left, top, right, bottom) y, opcionalmente, una frase de escena; el adaptador rellena unicamente la zona nueva manteniendo la original sin modificar.

Las variantes 6-step y 8-step se combinan con los LoRA de destilacion de PrunaAI (P-Q-Image-2.1-Comfy), que reducen el muestreo a 6 u 8 pasos y eliminan la necesidad de CFG. La variante turbo se ejecuta sobre Qwen-Image-2.1-Turbo (int8 convrot de Comfy-Org) en 8 pasos, y la variante base funciona sobre el modelo base sin destilar en 40 pasos. La fuerza del adaptador de outpainting es 1.0 en todas las variantes y el LoRA de destilacion tambien corre a 1.0. Las versiones v0.2 de 6-step, 8-step y turbo producen rellenos mas nitidos y detallados que v0.1. No se dispone de informacion sobre el dataset de entrenamiento, el numero de tokens o imagenes, ni sobre si se empleo RLHF o preferencias humanas.

## Capacidades

- Outpainting: extension de una imagen por izquierda, arriba, derecha y abajo con continuacion coherente de la escena.
- Preservacion de la region original: la parte existente de la foto no se altera.
- Condicionamiento textual opcional: una o dos frases describiendo la escena completa guian el contenido generado.
- Generacion en pocos pasos: 6 u 8 pasos sin CFG en las variantes destiladas; 40 pasos en la variante base.
- Integracion nativa con ComfyUI mediante workflows JSON y un nodo personalizado (Outpaint Canvas).
- Compatibilidad con el modelo base Qwen-Image-2.1 y con Qwen-Image-2.1-Turbo en la variante turbo.
- No dispone de capacidades de generacion de texto, razonamiento, codigo, tool calling, agentes ni audio.

## Casos de uso

- Ampliacion de fotografias para redes sociales y formatos alternativos: a partir de una foto vertical u horizontal se genera la extension necesaria para adaptarla a 16:9, 1:1 o 9:16 sin recortar el sujeto, indicando los pixeles por lado en el nodo Outpaint Canvas.
- Creacion de fondos y banners publicitarios: se parte de un producto recortado o una foto de estudio y se extiende el lienzo para dejar espacio a texto o logotipos, con una descripcion de escena que mantenga la coherencia de iluminacion y estilo.
- Restauracion de encuadres recortados: recuperar margenes perdidos en fotografias antiguas o escaneos, anadiendo pixeles a los lados con la variante base de 40 pasos cuando se prioriza fidelidad sobre velocidad.
- Prototipado rapido en pipelines de diseno: con la variante de 6 pasos y sin CFG, un disenador puede iterar decenas de extensiones en una sesion sobre una GPU de consumo dentro de ComfyUI.
- Generacion de material para videojuegos y escenarios: extender texturas o ilustraciones de fondos para cubrir resoluciones mayores, usando la variante turbo si ya se dispone de Qwen-Image-2.1-Turbo en el flujo.
- Automatizacion por lotes en produccion creativa: los workflows JSON son reproducibles y el nodo no requiere dependencias extra, por lo que se pueden encadenar en scripts de ComfyUI para procesar catalogos de imagenes con parametros fijos de extension.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio de adaptadores ocupa 0,7 GB en bf16; el consumo real de VRAM lo determina el modelo base Qwen-Image-2.1 y sus codificadores, no el LoRA.
- El modelo base se distribuye en int8 convrot (Comfy-Org), lo que reduce la huella frente a bf16; no se especifica la VRAM exacta necesaria en la informacion disponible.
- No se indican GPU recomendadas ni si cabe en GPU de consumo; no disponible.
- Despliegue: ComfyUI con soporte nativo de Qwen-Image-2.1, copiando el nodo `outpaint_canvas/` a `ComfyUI/custom_nodes/`. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles. La reduccion de 40 a 6 u 8 pasos de muestreo implica una disminucion proporcional del coste de inferencia frente a la variante base.

## Comparativa con modelos similares

| Modelo | Tipo | Pasos | Licencia | Disponibilidad |
|---|---|---|---|---|
| P-Q-Image-2.1-Outpaint-Comfy | LoRA de outpainting sobre Qwen-Image-2.1 | 6, 8 o 40 (sin CFG en los destilados) | qwen-research | Hugging Face, repo de 0,7 GB con workflows de ComfyUI |
| PrunaAI/P-Q-Image-2.1-Outpaint | LoRA de outpainting (version original, no ComfyUI) | No disponible | qwen-research | Hugging Face |
| Qwen/Qwen-Image-2.1 | Modelo base de difusion para edicion de imagen | No disponible | qwen-research | Hugging Face |
| Qwen-Image-2.1-Turbo (Comfy-Org) | Modelo base turbo en int8 convrot | 8 (variante turbo) | No disponible | Hugging Face |

No se dispone de datos de rendimiento comparado entre estas opciones en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia qwen-research: restringe el uso comercial; es necesario revisar el enlace de licencia de Qwen-Image-2.1 antes de desplegar en produccion.
- Las variantes de pocos pasos (6 y 8) pueden presentar deriva (drift) respecto al modelo base; la propia model card recomienda la variante base para evitarla.
- Cada variante de pocos pasos esta disenada para su modelo, numero de pasos y sigmas concretos; mezclarlas incorrectamente degrada el resultado.
- El prompt de escena es opcional pero muy breve (una o dos frases); no hay informacion sobre el comportamiento con descripciones largas o en idiomas distintos del ingles.
- No se dispone de informacion sobre sesgos, tasa de alucinacion visual ni limites de resolucion de salida.
- El prompt-enhancer (qwen3.5_9b) viene desactivado en los workflows, aunque ComfyUI exige que el archivo este presente.
- Requiere una version de ComfyUI con soporte nativo de Qwen-Image-2.1 y la descarga de varios archivos del modelo base, codificadores de texto y VAE.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/PrunaAI/P-Q-Image-2.1-Outpaint-Comfy
- Modelo base del adaptador: https://huggingface.co/PrunaAI/P-Q-Image-2.1-Outpaint
- LoRA de destilacion para ComfyUI: https://huggingface.co/PrunaAI/P-Q-Image-2.1-Comfy
- Modelo base Qwen-Image-2.1: https://huggingface.co/Qwen/Qwen-Image-2.1
- Licencia: https://huggingface.co/Qwen/Qwen-Image-2.1/blob/main/LICENSE
- Pesos del modelo base para ComfyUI: https://huggingface.co/Comfy-Org/Qwen-Image-2.1
- GitHub de PrunaAI: https://github.com/PrunaAI/pruna
- Twitter/X: https://twitter.com/PrunaAI
- LinkedIn: https://www.linkedin.com/company/pruna-ai
- Discord: https://discord.com/invite/JFQmtFKCjd
