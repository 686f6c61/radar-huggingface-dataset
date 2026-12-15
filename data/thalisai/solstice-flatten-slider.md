# ThalisAI/solstice-flatten-slider

## Resumen

Solstice Flatten Slider es un adaptador LoRA de un solo eje diseñado para el modelo de generación de imágenes pixel art Solstice 62M (release d62-1211) de ThalisAI. Su funcion principal es controlar el nivel de sombreado (shading) de los sprites generados: a fuerza 0 el modelo base se comporta exactamente igual que sin LoRA, y a fuerza +1 el sprite resultante mantiene las mismas formas y contornos pero reduce el sombreado a rellenos planos de un solo color por area. El adaptador fue entrenado con pares de sprites editados mediante una transformacion exacta de color sobre 239 sujetos del propio modelo base.

El LoRA tiene rango 16, 2,5 millones de parametros en fp32 (con version bf16 de la mitad de tamano) y se publica en formato safetensors. No requiere trigger word: la fuerza del adaptador es el unico control. El efecto es asimetrico: el lado positivo (aplanado) es el fuerte, mientras que el lado negativo (mas sombreado) es debil y a partir de -1,5 las formas empiezan a deformarse. Esta pensado para flujos de trabajo de pixel art en ComfyUI mediante el nodo LoRA de Pixel Art Nodes, o via el script `generate.py` del repositorio base.

La relevancia actual es limitada pero concreta: es una herramienta de post-procesado estilistico para un modelo pequeno (62M) de pixel art, con licencia Apache 2.0 y sin datos de descargas ni likes en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (Low-Rank Adaptation) sobre modelo de difusion text-to-image Solstice 62M |
| Parametros totales | 2,5M (adaptador LoRA, rango 16) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp32 y bf16 (dos ficheros safetensors) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`flatten-slider.safetensors` fp32, `flatten-slider.bf16.safetensors` bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado sobre todas las capas lineales de atencion y MLP del modelo base, ademas de las capas de pixel. Se entreno sobre el modelo Regular (teacher) de Solstice 62M, release d62-1211. El entrenamiento utilizo 239 sujetos generados por el propio modelo base, cada uno editado dos veces mediante una transformacion exacta de color: una version aplanada (fusion de tonos dentro de cada area delimitada por contornos) y otra sombreada (mismos grupos de tonos con mayor dispersion de luminosidad). Cada pixel permanece en su posicion original y las leyendas (captions) no cambian. Se reservaron 24 sujetos para validacion y ninguno de los 16 sujetos mostrados en las imagenes de ejemplo pertenece al conjunto de entrenamiento.

La receta de entrenamiento uso AdamW con learning rate 2e-4, batch de 16 (8 aplanados + 8 sombreados emparejados por sujeto y con el mismo ruido), 750 pasos (guardado de una ejecucion de 1.500 pasos), mirroring activado y sin prior set, de modo que la fuerza 0 reproduce el modelo base por construccion. Las matrices de salida del adaptador se invirtieron de signo en el fichero publicado para que la fuerza positiva corresponda al extremo aplanado. La perdida de validacion en sprites aplanados retenidos bajo de 0,1039 (modelo base) a 0,1015, y en sombreados de 0,1252 a 0,1230; la perdida combinada minima se alcanzo a los 750 pasos.

## Capacidades

- Control de sombreado en sprites pixel art: a fuerza +1 reduce el numero de colores distintos en aproximadamente 58 colores de media (sobre 16 captions de test y dos semillas), manteniendo contornos y formas.
- Control continuo de intensidad sin trigger word: la fuerza del LoRA (rango recomendado 0 a +1, maximo +1,25) es el unico parametro de control.
- Preservacion de color y luminosidad: la luminosidad media del sprite cambia aproximadamente 0,01 en escala 0-1 a fuerza +1, y el tono de color no cambia.
- Preservacion de identidad del sujeto: el mismo sprite se mantiene entre fuerza 0 y +1.
- Compatibilidad con ComfyUI mediante el nodo LoRA de Pixel Art Nodes (rango de fuerza -8 a 8) y con el script `generate.py` del modelo base (`--lora`, `--lora-strength`).
- No soporta tool calling, agentes, vision, audio ni capacidades multilingues: es un adaptador de generacion de imagen.

## Casos de uso

- Generacion de sprites planos para juegos 2D: aplicar fuerza +1 sobre el modelo base para obtener assets con rellenos planos de un color por area, ideales para estilos de pixel art minimalista o para reducir el coste de paleta en motores con limitaciones de color.
- Pipeline de post-procesado estilistico en ComfyUI: insertar el nodo LoRA entre el model loader y el sampler con fuerza configurable (0 a 1,25) para ajustar el nivel de detalle de sombreado sin regenerar el sprite desde cero.
- Reduccion de paleta automatica: usar fuerza +1 para disminuir el numero de colores distintos por sprite (aproximadamente 58 menos de media), util para cumplir restricciones de paleta de consolas retro o plataformas con limites de color.
- Exploracion de variantes de un mismo asset: mantener la misma semilla y caption y variar la fuerza del LoRA para generar una familia coherente de sprites con distinto nivel de sombreado, util en iteracion de direccion artistica.
- Generacion por lotes en scripts: integrar `--lora path/to/flatten-slider.safetensors --lora-strength 1` en `generate.py` para producir conjuntos de sprites aplanados de forma reproducible con semilla fija.
- Prototipado de UI o iconografia pixel art: generar iconos con relleno plano y contornos limpios a fuerza +1 para interfaces retro o mockups, evitando el ruido visual del sombreado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. Los unicos datos cuantitativos son las perdidas de validacion del entrenamiento:

| Metrica | Modelo base | LoRA (750 pasos) |
|---|---|---|
| Validation loss (sprites aplanados retenidos) | 0,1039 | 0,1015 |
| Validation loss (sprites sombreados retenidos) | 0,1252 | 0,1230 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 62M de parametros y el LoRA anade 2,5M, por lo que la huella es muy reducida y cabe en GPU consumer.
- GPU recomendadas: no disponible en la informacion proporcionada; por el tamano del modelo base (62M) es esperable que cualquier GPU consumer moderna sea suficiente, pero no se especifica.
- Cabe en GPU consumer: si, por el tamano reducido del modelo base y del adaptador (2,5M parametros).
- Opciones de despliegue: script `generate.py` del repositorio Solstice 62M, ComfyUI con Pixel Art Nodes (nodo LoRA), y el formato safetensors compatible con el propio release. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplican a un modelo de difusion).
- Latencia y throughput estimados: no disponible.
- Parametros de muestreo usados en las imagenes de ejemplo: 30 pasos Heun, guidance 4,0, semillas 42 y 43.

## Comparativa con modelos similares

No disponible. No se han proporcionado modelos comparables en la informacion. Como referencia interna, el unico modelo relacionado es el propio Solstice 62M (modelo base, sin LoRA) y el resto de LoRAs publicados para Solstice 62M, pero no se ofrecen datos de rendimiento de esos adaptadores.

## Limitaciones y advertencias

- Efecto asimetrico: el lado negativo (fuerza negativa) es debil y no constituye un control real de "mas sombreado"; a -1,5 las formas empiezan a deformarse (una silla pierde las patas, la copa de un arbol se fusiona). El rango recomendado es 0 a +1.
- A fuerza +1,25 el aplanado es mayor pero cambia mas el dibujo; mas alla las formas se deforman.
- Sin trigger word: cualquier fuerza distinta de 0 modifica todos los prompts, por lo que debe cargarse solo cuando se desea el efecto.
- Compatibilidad restringida: el LoRA solo encaja con los pesos d62-1211 del modelo Regular (teacher); los modelos Turbo no han sido probados.
- Sesgos conocidos: no disponible.
- Riesgo de alucinacion: no aplica en el sentido habitual de LLM; el riesgo es de deformacion de formas a fuerzas fuera de rango.
- Limitaciones de contexto o idioma: no disponible.
- Restricciones de licencia: Apache 2.0, permite uso comercial con atribucion y aviso de licencia.
- Caveat de produccion: el efecto se ha medido sobre 16 captions de test y dos semillas; la reduccion media de 58 colores y el cambio de luminosidad de 0,01 son estimaciones sobre esa muestra, no garantias por prompt individual.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, sin validacion de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThalisAI/solstice-flatten-slider
- Modelo base Solstice 62M: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Otros LoRAs para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
- Text encoder alternativo Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- Nodos ComfyUI Pixel Art Nodes: https://github.com/thalismind/comfyui-pixel-art-nodes
- Repositorio del autor: https://github.com/thalismind
- Documentacion de fine-tuning (LoRAs): https://huggingface.co/ThalisAI/solstice-62m-pixel-art/blob/main/docs/fine-tuning.md#loras
