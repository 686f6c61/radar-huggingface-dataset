# ThalisAI/solstice-cloud-lora

## Resumen

Solstice Cloud LoRA es un adaptador LoRA de bajo rango (rank 16) para el modelo de generacion de imagenes Solstice 62M en su variante pixel art, desarrollado por ThalisAI (thalismind). Su proposito es especializar al modelo base para que genere sprites pixel art de 32×32 del personaje Cloud Strife (Final Fantasy VII), controlando proporciones, vestuario, pose y vista mediante palabras clave en el prompt. El adaptador se entrena sobre 182 sprites sinteticos y se publica bajo licencia Apache 2.0 para los pesos.

El modelo base es un generador text-to-image de 62 millones de parametros, por lo que el LoRA hereda esa arquitectura compacta y permite inferencia en GPU de consumo con un consumo de memoria muy reducido (1,0 a 1,4 GB si se usa el codificador de texto Prism 60M en lugar del codificador gated por defecto). El LoRA solo es compatible con los pesos d62-1211 del modelo base.

La relevancia practica reside en que demuestra un flujo de especializacion de personajes muy ligero (adaptador de pocos MB, entrenado con un dataset sintetico pequeno) sobre un modelo generativo diminuto, util para pipelines de assets pixel art en videojuegos y prototipado rapido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (rank 16) sobre el modelo base Solstice 62M (text-to-image) |
| Parametros totales | No disponible (el LoRA es un adaptador; el modelo base tiene 62M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en fp32 y bf16) |
| Idiomas soportados | No disponible (prompts en ingles segun los ejemplos) |
| Licencia | Apache 2.0 (pesos del adaptador); ver seccion de derechos del personaje en la model card |
| Formato de pesos | safetensors (`cloud.safetensors` en fp32, `cloud.bf16.safetensors` en bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 en fp32 (con version bf16 de la mitad de tamano) que se aplica sobre los pesos `d62-1211` del modelo Solstice 62M. El modelo base es un generador text-to-image de 62 millones de parametros orientado a pixel art de 32×32; el LoRA se entrena sobre 182 sprites sinteticos del personaje Cloud Strife, con captions que describen vestuario, proporciones, encuadre y vista.

La innovacion tecnica destacable es el control por palabras clave: `game proportions` genera una cabeza grande y cuerpo corto (estilo sprite clasico) y `film proportions` una figura esbelta con cabeza pequena; ambas funcionan de forma independiente del vestuario. El LoRA tambien funciona sobre las variantes Turbo del modelo base, donde el efecto puede ser mas fuerte y conviene bajar la fuerza. La fuerza recomendada es 1.0; a media fuerza suele perderse el pelo rubio. No se dispone de datos sobre el numero de tokens de entrenamiento ni sobre el uso de RLHF/DPO (no aplica en un modelo de difusion text-to-image de este tipo segun la informacion disponible).

## Capacidades

- Generacion text-to-image de sprites pixel art de 32×32 del personaje Cloud Strife.
- Control de proporciones mediante palabras clave (`game proportions`, `film proportions`).
- Control de vestuario: uniforme caracteristico, conjunto negro con cremallera, casual y de invierno (y vestuarios no vistos en entrenamiento, como chaqueta de chef blanca y pantalon negro).
- Control de encuadre y vista: cuerpo completo, retrato de cabeza y hombros, vistas frontal, tres cuartos, lateral y trasera.
- Generacion determinista por semilla (seeds 0 y 1 en los ejemplos mostrados).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).
- Capacidades multilingues: no disponibles; los prompts de ejemplo estan en ingles.
- Compatible con ComfyUI mediante el nodo LoRA de Pixel Art Nodes.

## Casos de uso

- Generacion de assets para videojuegos pixel art: producir sprites de 32×32 de un personaje concreto en distintas poses, vistas y vestuarios para prototipos o juegos indie, aprovechando la coherencia del personaje y el control por palabras clave.
- Creacion de hojas de personaje (character sheets): generar vistas frontal, tres cuartos, lateral y trasera del mismo personaje con el mismo vestuario para documentar un diseno.
- Prototipado rapido de variantes de vestuario: cambiar el outfit mediante captions (uniforme, casual, invierno, o vestuarios nuevos como chaqueta de chef) sin reentrenar el adaptador.
- Integracion en pipelines de ComfyUI: usar el nodo LoRA de Pixel Art Nodes para encadenar generacion, postproceso y exportacion de sprites dentro de un flujo de produccion de arte.
- Experimentacion academica con LoRA de bajo rango: estudiar el efecto de la fuerza del adaptador (1.0 frente a 0.5), el rango 16 y el entrenamiento con datasets sinteticos pequenos (182 sprites).
- Demostracion de inferencia en hardware modesto: ejecutar el modelo base con el LoRA en GPUs de consumo usando el codificador Prism 60M (1,0-1,4 GB de memoria) para talleres o pruebas locales.
- Generacion de retratos pixel art de cabeza y hombros: usar los prompts de retrato (sin palabra clave de proporciones) para avatares o iconos de personaje.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye comparativas cualitativas (imagenes del modelo base con y sin LoRA, y prompts sin la palabra clave `Cloud Strife`), pero no metricas numericas como FID, CLIP score ni tasas de exito.

## Requisitos de hardware

- VRAM estimada para inferencia: 1,0 a 1,4 GB de GPU si se usa el codificador de texto Prism 60M (`--text-encoder prism-60m`); con el codificador por defecto (gated) el consumo es mayor, pero no se especifica la cifra.
- GPU recomendadas: no se indican modelos concretos; por el consumo de memoria, cabe en cualquier GPU de consumo con al menos 2 GB de VRAM.
- Cabe en GPU de consumo: si, con el codificador Prism 60M.
- Opciones de despliegue: script `generate.py` del repositorio de Solstice 62M; ComfyUI mediante el nodo LoRA de Pixel Art Nodes. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo text-to-image de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de rendimiento ni de especificaciones de modelos comparables en la informacion proporcionada. Como referencia estructural, el adaptador se compara implicitamente con el propio modelo base Solstice 62M sin LoRA (que sigue las palabras de vestuario pero no dibuja al personaje) y con las variantes Turbo del mismo modelo base. No se han identificado alternativas externas comparables en la informacion disponible.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Solstice Cloud LoRA | LoRA rank 16 sobre base de 62M | No disponible | Cualitativo (sin metricas) | Apache 2.0 (pesos) | Hugging Face |
| Solstice 62M (base) | 62M | No disponible | Cualitativo (sin metricas) | No disponible en la informacion | Hugging Face |
| Alternativas externas | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Las vistas traseras son inconsistentes: algunos prompts de espalda generan al personaje mirando al frente o de lado; conviene probar varias semillas.
- A fuerza 0.5 suele perderse el pelo rubio; se recomienda usar fuerza 1.0.
- Deriva en algunos prompts: la model card menciona drift en prompts ajenos al personaje (texto truncado en la informacion disponible: "On 256 he...").
- El LoRA solo encaja con los pesos `d62-1211` del modelo base; no es compatible con otras versiones.
- En las variantes Turbo del modelo base el efecto puede ser mas fuerte y sobrepasar el estilo; hay que reducir la fuerza.
- Los retratos se entrenaron sin palabra clave de proporciones; incluirla en retratos puede degradar el resultado.
- Riesgo de derechos sobre el personaje: la licencia Apache 2.0 cubre los pesos, pero la model card remite a la seccion "Sources and rights" para los derechos del personaje Cloud Strife (propiedad de Square Enix); el uso comercial del personaje puede estar restringido.
- Sesgos conocidos: no disponibles.
- Riesgo de alucinacion: no aplica en el sentido de texto, pero si en la fidelidad del personaje y del vestuario en prompts no vistos.
- Limitaciones de idioma: los prompts de ejemplo estan en ingles; no se documenta soporte para otros idiomas.
- El repo figura con 0.0 GB de tamano y 0 descargas/0 likes en el momento de la consulta; verificar la disponibilidad real de los archivos.

## Enlaces

- Hugging Face del LoRA: https://huggingface.co/ThalisAI/solstice-cloud-lora
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Codificador de texto Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Repositorio Pixel Art Nodes para ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Listado de LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
