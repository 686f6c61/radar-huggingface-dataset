# YeyingLab/MaLiang

## Resumen

MaLiang es un modelo de generacion de video condicionado por mapas semanticos numericos, desarrollado por YeyingLab con participacion de Tencent, la National University of Singapore y la Nanyang Technological University. Su proposito es convertir el estado interno de un videojuego, rasterizado como un identificador de clase `uint8` por pixel, en fotogramas de video fotorrealistas en tiempo real. Se presenta como un world model: el juego escribe numeros en un lienzo y el modelo pinta el mundo resultante.

Tecnicamente es un fine-tuning de Wan-AI/Wan2.2-TI2V-5B, un DiT de 5.000 millones de parametros para image-to-video, al que se anade un codificador de pooling de clases de 9,4 millones de parametros que transforma cada bloque de 4x4 pixeles en proporciones de clase que se suman al patch embedding. La innovacion central es prescindir de un pase de renderizado y de un codificador visual: la condicion es directamente numerica.

El modelo desplegado es un estudiante causal de cuatro pasos obtenido mediante una destilacion en tres etapas (teacher forcing, consistency distillation y DMD), que genera a 22 fotogramas por segundo en una sola GPU. La relevancia actual esta en el ambito de los world models para juegos y simulacion interactiva, donde el coste de renderizado tradicional se sustituye por inferencia generativa. La licencia es exclusivamente de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Wan2.2-TI2V-5B) con codificador de pooling de clases de 9,4 M de parametros |
| Parametros totales | 5.000 millones (modelo base) + 9,4 millones (codificador de condicion) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en tokens; clips de 81 fotogramas, resolucion 832x480 |
| Tipos de cuantizacion | no disponible (checkpoints en bf16) |
| Idiomas soportados | en |
| Licencia | research-only (other) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

El modelo parte de Wan2.2-TI2V-5B, un transformer de difusion (DiT) para image-to-video. Sobre el se incorpora un codificador de condicion de 9,4 millones de parametros que agrupa por clases cada bloque de 4x4 pixeles del mapa entero y produce proporciones de clase que se suman al patch embedding del DiT. El vocabulario `parts_fx` incluye siete clases estaticas de escena (cielo/fondo, terreno, pavimento, arquitectura, roca, vegetacion, prop), las partes del cuerpo del jugador y del jefe, cuatro clases de efectos de ataque (ataques ligeros y pesados de dos jefes) y el valor 255 para desconocido.

El entrenamiento se realizo en dos fases. Primero, un SFT de 10.667 pasos con batch global 16, `lr=1e-5` y `cond_lr=1e-4`, que produce el profesor bidireccional `sft_fxcond_v1_step-10667`. Despues, una destilacion en tres etapas: teacher forcing durante 8.000 pasos, consistency distillation durante 8.000 pasos y DMD durante 500 pasos, dando lugar al estudiante causal de cuatro pasos `fxcond_v1_stage3_ema_step500`. El profesor se entreno con DeepSpeed ZeRO-2 en 8 GPUs y la etapa 3 de destilacion con FSDP. El dataset de entrenamiento son grabaciones de juego: 256 partidas, 1.228.800 fotogramas y 21,3 horas, con RGB, mapa de clases enteras, whitebox, imagen de condicion, acciones y metadatos por fotograma.

## Capacidades

- Generacion de video image-to-video condicionada por mapas semanticos numericos (`uint8` por pixel).
- Renderizado implicito de escenas de juego: terreno, arquitectura, vegetacion, props, partes del cuerpo del jugador y del jefe, y efectos de ataque.
- Generacion en tiempo real: 22 fotogramas por segundo en una sola GPU con el estudiante de cuatro pasos.
- Generacion causal en streaming: rollouts largos sobre clips no vistos.
- Rejugabilidad de mapas: un mismo mapa puede reproducirse desde cualquier primer fotograma para dar lugar a un mundo nuevo.
- Condicionamiento por texto mediante prompts (el ejemplo de inferencia acepta `prompts.json`).
- Capacidad multilingue limitada al ingles (`en`).
- Soporte de tool calling, function calling, agentes, vision general, audio o modo thinking: no disponible.

## Casos de uso

- Prototipado rapido de videojuegos: a partir del mapa de clases que ya genera el motor del juego, el modelo produce una previsualizacion visual del mundo sin necesidad de un pase de renderizado, lo que acelera la iteracion de diseno de niveles.
- World models para investigacion en simulacion interactiva: permite estudiar como un modelo generativo aprende la dinamica de un juego a partir de su estado discreto, con rollouts causales de hasta 241 celdas de cadena en el script de evaluacion.
- Renderizado alternativo en tiempo real: con 22 fps en una GPU y cuatro pasos de inferencia, puede integrarse en prototipos donde el coste de un pipeline de render tradicional es prohibitivo.
- Generacion de variantes de escena: al poder rejugar un mapa desde cualquier primer fotograma, sirve para producir multiples versiones visuales de un mismo nivel manteniendo la logica de juego intacta.
- Investigacion en destilacion de modelos de difusion: los cinco checkpoints publicados (profesor, estudiante y tres ablaciones de interfaz) permiten reproducir y comparar estrategias de condicionamiento numerico frente a codificacion por VAE o por codificador ligero.
- Evaluacion de interfaces de condicionamiento: las ablaciones `abl_color_vae`, `abl_color_light` y `abl_v3_ids` permiten medir el impacto de representar el estado como video coloreado frente a mapa entero.
- Docencia y divulgacion sobre world models: el dataset publico de 482 GB con RGB, mapas enteros, whitebox y acciones facilita experimentos reproducibles en entornos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card unicamente reporta el rendimiento de inferencia del estudiante desplegado: 22 fotogramas por segundo en una sola GPU, con cuatro pasos de difusion y resolucion 832x480.

## Requisitos de hardware

- VRAM estimada para inferencia: suficiente para alojar el DiT de 5B en bf16 en una sola GPU; la model card indica que la inferencia corre en una GPU "con espacio para el DiT de 5B en bf16". La cifra exacta de VRAM no esta disponible.
- GPU recomendadas: no se especifican modelos concretos; el entrenamiento del profesor uso 8 GPUs con DeepSpeed ZeRO-2 y la destilacion etapa 3 uso FSDP.
- Ajuste en GPU de consumo: no disponible; un DiT de 5B en bf16 requiere del orden de decenas de GB, por lo que probablemente no cabe en GPUs de consumo sin cuantizacion, pero no se confirma en la informacion.
- Opciones de despliegue: libreria `diffsynth`; scripts `code/gc25d/sample_user.py` para inferencia con primer fotograma y mapas enteros, y `code/gc25d/gcdistill/eval_rollout.py` para rollouts largos en streaming. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22 fps con el estudiante de cuatro pasos en una GPU; el profesor bidireccional y las ablaciones no tienen cifras publicadas.
- Almacenamiento: el repo pesa 50,1 GB (cinco checkpoints de aproximadamente 10 GB cada uno); el dataset ocupa 482 GB.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaLiang | 5B + 9,4 M (condicion) | clips de 81 fotogramas, 832x480 | DiT image-to-video condicionado por mapa entero | research-only | Hugging Face, GitHub, dataset publico |
| Wan-AI/Wan2.2-TI2V-5B | 5B | image-to-video | DiT base sin condicion numerica | no disponible en la informacion | Hugging Face (modelo base) |
| Alternativas de world models para juegos | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con otros world models de juegos no esta disponible en la informacion proporcionada. El unico punto de referencia directo es el modelo base Wan2.2-TI2V-5B, del que MaLiang hereda la arquitectura y al que anade el canal de condicionamiento numerico y la destilacion para tiempo real.

## Limitaciones y advertencias

- Licencia `research-only`: no permite uso comercial. Cualquier despliegue en produccion requiere contacto con los autores.
- Solo soporta ingles como idioma declarado; no hay evidencia de capacidades multilingues.
- Entrenado exclusivamente sobre grabaciones de un unico juego y un vocabulario cerrado de clases (`parts_fx`); la generalizacion a otros juegos o vocabularios no esta documentada.
- La resolucion esta fijada en 832x480 y los clips en 81 fotogramas; no se documenta soporte para otras resoluciones o duraciones.
- Riesgo de alucinacion visual: al ser un modelo generativo, puede inventar contenido no presente en el mapa de clases, especialmente en regiones con clases desconocidas (255).
- Dependencia de la calidad del mapa entero: errores en la rasterizacion del estado del juego se propagan directamente al video generado.
- El estudiante causal de cuatro pasos puede presentar deriva acumulada en rollouts largos; la model card no reporta metricas de estabilidad a largo plazo.
- No se documentan sesgos demograficos, culturales o de otro tipo; al tratar escenas de juego sinteticas, el riesgo de sesgo social es bajo pero no evaluado.
- El dataset de entrenamiento (21,3 horas, 256 partidas) es relativamente pequeno para estandares de video generativo, lo que puede limitar la diversidad de escenas.
- No hay informacion sobre cuantizaciones oficiales ni sobre despliegue en GPUs de consumo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YeyingLab/MaLiang
- Dataset: https://huggingface.co/datasets/YeyingLab/MaLiang-Data
- Codigo en GitHub: https://github.com/YeyingLab/MaLiang
- Pagina del proyecto: https://sylvana20.github.io/maliang/
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
- Perfil del autor principal: https://teawhite.cn/
- GitHub de Shushan Xu: https://github.com/sylvana20
- GitHub de Yeying Jin: https://github.com/jinyeying
