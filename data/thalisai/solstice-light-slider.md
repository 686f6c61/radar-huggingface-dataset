# ThalisAI/solstice-light-slider

## Resumen

Solstice Light Slider es un adaptador LoRA para el modelo de generacion de imagenes pixel art Solstice 62M, desarrollado por ThalisAI. Su funcion es actuar como un control deslizante bidireccional de luminosidad: con fuerzas negativas oscurece el sprite y con fuerzas positivas lo aclara, manteniendo la forma, el contorno y los colores del sujeto. No requiere palabra gatillo; la propia intensidad del LoRA es el control.

El adaptador se entrenó con transformaciones exactas de color sobre los propios sprites del modelo base (239 sujetos, cada uno con una version mas oscura y otra mas clara), lo que garantiza que las parejas solo difieran en luminosidad. Con 2,5 millones de parametros y rango 16, es un adaptador ligero que se aplica sobre los pesos del modelo Regular d62-1211 de Solstice 62M.

Es relevante ahora porque demuestra un enfoque de control fino y determinista sobre modelos generativos pequenos de pixel art: un unico LoRA cubre ambos extremos del rango con cambios casi lineales, lo que facilita el ajuste de iluminacion en pipelines de generacion de sprites sin reentrenar el modelo base ni anadir prompts especiales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre modelo de difusion text-to-image (Solstice 62M) |
| Parametros totales | 2,5 millones (LoRA); modelo base de 62 millones |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (no es un modelo de texto) |
| Tipos de cuantizacion | no disponible; el LoRA se distribuye en fp32 y bf16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (fp32 y bf16) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 16 aplicado a todas las capas lineales de atencion y MLP, ademas de las capas de pixeles del modelo base Solstice 62M. Se entrenó un unico adaptador que cubre los dos extremos del rango: los sprites claros con el adaptador a +1 y los oscuros a -1, mitad de cada batch, emparejados por sujeto con el mismo ruido. Se usó AdamW con tasa 2e-4, batch de 16, 750 pasos (guardado de una ejecucion de 1.500 pasos), con mirroring activado y sin prior set, de modo que la fuerza 0 equivale por construccion al modelo base.

Los datos de entrenamiento consisten en los propios sprites del modelo base para 239 sujetos, cada uno editado dos veces mediante una transformacion exacta de color: cada color se mapea a uno nuevo con la luminosidad rebajada o elevada en un espacio de color perceptual, manteniendo el tono y fijando negro y blanco. Ambas versiones conservan el caption plano del sprite. Se reservaron 24 sujetos para validacion y ninguno de los 16 sujetos mostrados en las imagenes forma parte del conjunto de entrenamiento.

## Capacidades

- Control bidireccional de luminosidad sobre sprites pixel art mediante fuerza de LoRA de -1,5 a +1,5.
- Preservacion de forma, contorno y colores del sujeto dentro del rango de -1 a +1.
- Cambio casi lineal y equilibrado entre los dos lados del rango (medido sobre 16 captions de prueba en dos semillas).
- Funcionamiento sin palabra gatillo: la fuerza del LoRA es el unico control.
- Compatibilidad con los modelos student y turbo de Solstice 62M, con restricciones en el lado claro segun el modelo.
- Integracion con ComfyUI mediante el nodo LoRA de Pixel Art Nodes (rango de -8 a 8).
- Generacion text-to-image heredada del modelo base (pixel art de 32 px con prefijo anadido por `generate.py`).

## Casos de uso

- Ajuste de iluminacion en sprites de videojuegos: con la misma semilla y caption, el desarrollador puede obtener versiones diurna y nocturna de un mismo sprite moviendo la fuerza de -1 a +1, sin redibujar ni cambiar el prompt.
- Generacion de variantes de ambiente en un pipeline de assets: aplicar fuerzas de -0,5 y +0,5 sobre un lote de sprites permite producir variantes de sombra y luz para escenas interiores y exteriores manteniendo el estilo coherente.
- Control de tono para interfaces y fondos: sprites oscurecidos para fondos oscuros o aclarados para fondos claros, evitando contraste deficiente sin editar manualmente cada imagen.
- Prototipado rapido de personajes: generar un sprite base y derivar rapidamente versiones mas palidas o mas profundas para explorar paletas antes de fijar el arte final.
- Efectos de transicion y animacion de luz: interpolar la fuerza entre -1 y +1 con la misma semilla para simular cambios de iluminacion en animaciones de sprites en pixel art.
- Produccion en ComfyUI: incorporar el nodo LoRA entre el cargador de modelo y el sampler para automatizar variaciones de luz dentro de grafos de generacion por lotes.
- Evaluacion de robustez de paletas: usar ±1,5 para explorar los extremos del rango (pastel o muy oscuro) sabiendo que el dibujo cambia mas, util para estudiar limites del modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La unica metrica reportada es la perdida de validacion sobre los sprites claros reservados a fuerza +1, que bajo de 0,1234 (modelo base) a 0,1124. El dato correspondiente a los sprites oscuros reservados aparece truncado en la model card.

## Requisitos de hardware

- El LoRA pesa 2,5 millones de parametros en fp32 (y la mitad en bf16), por lo que su huella en VRAM es minima; el requisito dominante es el del modelo base Solstice 62M.
- No se especifica VRAM estimada para inferencia en la informacion disponible.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible de forma explicita; al tratarse de un modelo base de 62 millones de parametros, es previsible que quepa en GPU de consumo, pero no se confirma en la documentacion.
- Opciones de despliegue: script `generate.py` del repositorio del modelo base y ComfyUI mediante Pixel Art Nodes.
- Latencia y throughput: no disponibles.
- Nota sobre modelos turbo: las fuerzas negativas (hasta -1,5) funcionan en todos los student; en el lado claro, el modelo de 2 pasos se lava y pierde contornos por encima de +1,0 aproximadamente, el de 5 pasos se desvanece por encima de +1,25 y los de 10 y 20 pasos admiten +1,5.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de LoRA de control de iluminacion para pixel art.

## Limitaciones y advertencias

- Cualquier fuerza distinta de cero modifica todos los prompts, ya que el LoRA no tiene palabra gatillo; debe cargarse solo cuando se desee el cambio.
- En ±1,5 se redibujan mas detalles (por ejemplo, un escudo se desplaza o cambia el respaldo de una silla); para ediciones fieles al sprite base conviene usar ±1.
- El extremo oscuro emplea menos colores distintos porque las sombras se funden; el extremo claro usa unos pocos mas.
- El LoRA solo encaja con los pesos d62-1211 del modelo base; no es compatible con otras versiones.
- En modelos turbo, el lado claro presenta saturacion o perdida de contornos segun el numero de pasos (ver requisitos de hardware).
- Riesgo de alucinacion y sesgos: no se documentan sesgos conocidos ni evaluaciones de alucinacion en la informacion disponible.
- Idiomas soportados: no disponibles; el modelo trabaja con captions en ingles en los ejemplos.
- Licencia Apache 2.0: permite uso comercial con las obligaciones habituales de atribucion y distribucion de la licencia.
- El repositorio figura con 0,0 GB y 0 descargas en el momento de la consulta; la disponibilidad de los ficheros y la comunidad de usuarios es muy limitada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ThalisAI/solstice-light-slider
- Modelo base: https://huggingface.co/ThalisAI/solstice-62m-pixel-art
- Text encoder Solstice Prism 60M: https://huggingface.co/ThalisAI/solstice-prism-60m-t5gemma2b
- LoRA Atlas: https://thalismind.github.io/solstice-lora-atlas/#lora=light
- Embedding Atlas: https://thalismind.github.io/solstice-embedding-atlas/
- Nodos ComfyUI: https://github.com/thalismind/comfyui-pixel-art-nodes
- Perfil del autor: https://github.com/thalismind
- Todos los LoRA para Solstice 62M: https://huggingface.co/models?other=base_model:adapter:ThalisAI/solstice-62m-pixel-art
