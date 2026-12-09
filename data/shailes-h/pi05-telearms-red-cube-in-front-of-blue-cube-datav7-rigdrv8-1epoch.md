# shailes-h/pi05-telearms-red-cube-in-front-of-blue-cube-datav7-rigdrv8-1epoch

## Resumen

pi05-telearms-red-cube-in-front-of-blue-cube-datav7-rigdrv8-1epoch es un ajuste fino completo (full fine-tune) del modelo base lerobot/pi05_base, desarrollado por el usuario shailes-h. Se trata de una politica robotica de tipo vision-language-action (VLA) entrenada para una tarea bimanual concreta sobre el robot YAM: colocar un cubo rojo directamente delante de un cubo azul, alineando sus posiciones en el eje Y y manteniendo ambos cubos apoyados sobre la mesa. El modelo resuelve el problema de control motor fino en manipulacion bimanual a partir de instrucciones en lenguaje natural e imagenes de tres camaras.

La arquitectura subyacente es pi0.5 (pi05) de LeRobot, que combina un backbone PaliGemma gemma_2b como codificador vision-lenguaje con un experto de accion gemma_300m, sumando 4.143.404.816 parametros en total. Emplea flow matching para generar chunks de 50 acciones (n_action_steps 50) con 10 pasos de denoising en inferencia, y consume un estado de 32 dimensiones junto con tres vistas RGB de 224x224 (frontal, muneca izquierda y muneca derecha).

Su relevancia es acotada pero clara: es un ejemplo reproducible de ajuste fino completo de un VLA sobre un dataset de teleoperacion de gran tamano (10.000 episodios, 3.767.756 frames a 30 fps), con receta de domain randomisation sobre el rig y variantes de prompt, orientado a investigadores que quieran replicar el pipeline o reutilizar los pesos como punto de partida para tareas de pick-and-place bimanual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | pi0.5 (pi05): PaliGemma gemma_2b + experto de accion gemma_300m, flow matching |
| Parametros totales | 4.143.404.816 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (tokenizer max length 200 para el prompt) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible (instrucciones en ingles en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors (bfloat16) |
| Acciones | 14-D absolutas (2 x 6 articulaciones + 2 pinzas), entrenadas como relativas, padding a 32 |
| Estado | 32-D (max_state_dim 32) |
| Camaras | base_0_rgb, left_wrist_0_rgb, right_wrist_0_rgb, 224x224, las tres obligatorias |
| Chunk de accion | chunk_size 50, n_action_steps 50, 10 pasos de denoising |
| Modelo base | lerobot/pi05_base |
| Dataset | shailes-h/telearms-red-cube-in-front-of-blue-cube-datav7-rigdrv8 (LeRobot v3.0, bimanual_yam, 30 fps) |
| Tamano del repo | 9.4 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura pi0.5 de LeRobot: un backbone vision-lenguaje PaliGemma gemma_2b acoplado a un experto de accion gemma_300m que genera trayectorias mediante flow matching. En inferencia se aplican 10 pasos de denoising para producir chunks de 50 acciones. El ajuste fino es completo: los 4.143.404.816 parametros son entrenables, sin congelar el codificador visual y sin LoRA ni PEFT. Se uso bfloat16 sin AMP, gradient checkpointing activado y atencion SDPA.

El entrenamiento se realizo sobre el dataset telearms-red-cube-in-front-of-blue-cube-datav7-rigdrv8, con 10.000 episodios y 3.767.756 frames a 30 fps, dividido en 9.000 episodios de entrenamiento y 1.000 de evaluacion. Se ejecuto 1 epoch (1.656 pasos de optimizador) con AdamW (beta 0.9/0.95, epsilon 1e-08, weight decay 0.01), recorte de gradiente por norma global 1.0, LR pico 0.0002 con warmup lineal de 165 pasos y schedule constante posterior, batch global 2048 (8 GPUs x 128 x acumulacion 2 en DDP) y semilla 1000. Se aplicaron aumentos de imagen (ColorJitter, SharpnessJitter, RandomAffine hasta 3 transformaciones), perturbacion de estado (dropout p=0.3, ruido gaussiano sigma 0.05, excluyendo pinzas) y 50 parafrasis del prompt de tarea. El computo fue de 8 NVIDIA B200 durante 299 minutos (~10,3 s/paso), con perdida final de entrenamiento de 0.025.

## Capacidades

- Generacion de acciones motoras bimanuales para el robot YAM: 14 dimensiones (12 articulaciones + 2 pinzas) en chunks de 50 pasos.
- Control guiado por instruccion en lenguaje natural (task instruction en ingles) y por tres vistas RGB simultaneas.
- Manipulacion bimanual coordinada: mover un cubo, alinearlo respecto a otro y liberar ambas pinzas.
- Percepcion visual multi-camara con resolucion 224x224 en camara frontal y ambas munecas.
- Condicionamiento sobre estado de 32 dimensiones con normalizacion por cuantiles.
- Robustez a variaciones visuales por domain randomisation del rig (mapa de sombras 2048) y aumentos de imagen.
- No soporta tool calling ni function calling: es una politica robotica, no un modelo de lenguaje conversacional.
- No dispone de modo thinking, vision general, audio ni capacidades multilingues declaradas.

## Casos de uso

- Pick-and-place bimanual en laboratorio: el modelo ejecuta la secuencia de colocar el cubo rojo delante del azul y alinearlos en Y, adecuado para experimentos de manipulacion coordinada con dos brazos sobre el robot YAM.
- Replicacion de experimentos de VLA: sirve como referencia reproducible de full fine-tune de pi0.5 con receta documentada (LR, batch, aumentos, parafrasis de prompt), util para investigadores que quieran comparar variantes de entrenamiento.
- Punto de partida para nuevas tareas: al no congelar el codificador visual, los pesos pueden reajustarse sobre otros datasets de teleoperacion con objetos o posiciones distintas.
- Generacion de datos sinteticos de politica: el modelo puede actuar como politica de referencia para evaluar pipelines de simulacion o de evaluacion offline con perdida de validacion.
- Estudio de robustez a domain randomisation: la receta incluye re-renderizado con rig domain randomisation v8, lo que permite analizar la transferencia sim-a-real en tareas de alineacion de objetos.
- Docencia y divulgacion en robotica: ejemplo compacto (9,4 GB) de como se estructura un modelo LeRobot con preprocesador, postprocesador, config y receta de entrenamiento.
- Integracion en bucles de control a 30 fps: el chunk de 50 acciones y 10 pasos de denoising permiten ejecutar politicas de accion por chunks en tiempo real sobre hardware YAM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. El autor unicamente reporta perdida de evaluacion sobre el conjunto held-out:

| Paso | Eval loss |
|---|---|
| 500 | 0.0408 |
| 1000 | 0.0387 |
| 1500 | 0.0413 |

Perdida final de entrenamiento: 0.025 (grad norm 0.042, LR 2.0e-04, epoch 0.99).

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 8,3 GB solo para pesos (4.143.404.816 parametros x 2 bytes), mas overhead de activaciones y buffers de las tres camaras; en la practica se recomienda 16-24 GB.
- GPU recomendadas para entrenamiento: 8 x NVIDIA B200 (configuracion usada por el autor, 299 minutos para 1 epoch).
- GPU para inferencia: A100, H100 o RTX 4090 son suficientes por VRAM; una RTX 4090 (24 GB) deberia acomodar el modelo en bfloat16.
- Cabe en GPU de consumo: si, previsiblemente en RTX 3090, RTX 4090 y modelos con 24 GB o mas; no se han publicado mediciones de latencia ni throughput.
- Opciones de despliegue: la libreria oficial es LeRobot (PI05Policy.from_pretrained); no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que es una politica robotica y no un LLM de texto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-telearms-red-cube-in-front-of-blue-cube-datav7-rigdrv8-1epoch | 4.143.404.816 | no disponible | Manipulacion bimanual YAM (cubo rojo delante de azul) | no disponible | Hugging Face (36 descargas) |
| lerobot/pi05_base | no disponible en la informacion | no disponible | VLA base pi0.5, proposito general | no disponible | Hugging Face |
| shailes-h/pi05-telearms-yam-cube-v5-s2r-red-left-of-blue-1epoch | no disponible en la informacion | no disponible | Manipulacion bimanual YAM (cubo rojo a la izquierda del azul) | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo altamente especializado: entrenado para una unica tarea (colocar el cubo rojo delante del azul) sobre un robot y rig concretos; no generaliza a otras tareas sin reajuste.
- Requiere exactamente tres camaras (frontal, muneca izquierda, muneca derecha) a 224x224; la ausencia de cualquiera de ellas impide la inferencia segun la configuracion descrita.
- Depende de un estado de 32 dimensiones y de la normalizacion por cuantiles incluida en los ficheros de preprocesador; usar estadisticas distintas degrada el rendimiento.
- Licencia no disponible: no puede confirmarse el uso comercial; debe contactarse con el autor antes de cualquier despliegue productivo.
- Idiomas no declarados: las instrucciones de entrenamiento estan en ingles y con 50 parafrasis; el comportamiento con instrucciones en castellano no esta validado.
- Riesgo de alucinacion motora: como politica generativa, puede producir trayectorias fisicamente invalidas ante distribuciones visuales fuera del dominio de entrenamiento.
- Solo 1 epoch de entrenamiento y perdida de evaluacion con minimo en el paso 1000 (0.0387) y repunte posterior (0.0413), lo que sugiere posible sobreajuste leve.
- Sin benchmarks estandar publicados; la evaluacion se limita a perdida de validacion sobre 128 muestras held-out.
- No es un modelo de lenguaje: no soporta tool calling, agentes multi-paso, vision general ni audio.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shailes-h/pi05-telearms-red-cube-in-front-of-blue-cube-datav7-rigdrv8-1epoch
- Dataset de entrenamiento: https://huggingface.co/datasets/shailes-h/telearms-red-cube-in-front-of-blue-cube-datav7-rigdrv8
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Receta de referencia citada por el autor: https://huggingface.co/shailes-h/pi05-telearms-yam-cube-v5-s2r-red-left-of-blue-1epoch
