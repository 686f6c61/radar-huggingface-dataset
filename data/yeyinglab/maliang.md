# YeyingLab/MaLiang

## Resumen

MaLiang es un modelo de generacion de video condicionado por mapas semanticos numericos, desarrollado conjuntamente por Tencent, la National University of Singapore y la Nanyang Technological University. Su proposito es convertir el estado interno de un videojuego (terreno, edificios, vegetacion, partes del cuerpo del jugador y del jefe, efectos de ataque) en un mundo visual jugable en tiempo real. El juego rasteriza su estado en un unico identificador de clase `uint8` por pixel, y el modelo "pinta" el fotograma correspondiente sin necesidad de un motor de renderizado tradicional.

Tecnicamente es un fine-tuning de Wan-AI/Wan2.2-TI2V-5B, un modelo de difusion image-to-video de 5B parametros, al que se anade un codificador de agrupacion de clases de solo 9,4M parametros que transforma cada bloque de 4x4 pixeles en proporciones de clase que se suman al patch embedding del modelo base. Mediante una destilacion en tres etapas (teacher forcing, consistency distillation y DMD) se obtiene un estudiante causal de cuatro pasos que genera a 22 fotogramas por segundo en una sola GPU.

Su relevancia radica en que demuestra una via alternativa a la renderizacion de videojuegos: en lugar de rasterizar geometria y materiales, el modelo aprende a traducir directamente el estado logico del juego a imagen fotorrealista o estilizada, lo que abre la puerta a mundos generativos donde una misma secuencia de estados puede reproducirse desde cualquier primer fotograma para producir un mundo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion image-to-video basado en Wan2.2-TI2V-5B, con codificador de agrupacion de clases (9,4M parametros) y estudiante causal destilado de 4 pasos |
| Parametros totales | No disponible (el modelo base Wan2.2-TI2V-5B tiene 5B; el codificador adicional aporta 9,4M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (clips de 81 fotogramas en el pipeline de entrenamiento) |
| Tipos de cuantizacion | bf16 (pesos publicados); no se documentan otras cuantizaciones |
| Idiomas soportados | Ingles (en) |
| Licencia | Research-only (other) |
| Formato de pesos | safetensors (bf16) |

## Arquitectura y entrenamiento

MaLiang parte de Wan2.2-TI2V-5B, un transformer de difusion para image-to-video. La innovacion principal es la condicion numerica nativa: en lugar de codificar una imagen de condicion con un VAE visual, el juego rasteriza su estado en un mapa de identificadores de clase `uint8` (vocabulario `parts_fx`) y un codificador de agrupacion de clases de 9,4M parametros convierte cada bloque de 4x4 pixeles en proporciones de clase que se suman al patch embedding del modelo base. El vocabulario cubre siete clases estaticas de escena (cielo/fondo, terreno, pavimento, arquitectura, roca, vegetacion, prop), las partes del cuerpo del jugador y del jefe, cuatro clases de efectos de ataque de dos jefes y el valor 255 para desconocido.

El entrenamiento se realizo en dos fases. Primero, un teacher bidireccional con teacher forcing durante 10.667 pasos de SFT (batch global 16, `lr=1e-5`, `cond_lr=1e-4`). Despues, una destilacion en tres etapas: teacher forcing 8.000 pasos, consistency distillation 8.000 pasos y DMD 500 pasos, que produce el estudiante causal de cuatro pasos desplegado. Los datos de entrenamiento son grabaciones de juego en bruto: 256 partidas, 1.228.800 fotogramas y 21,3 horas, con RGB, mapa de clases enteras, whitebox, imagen de condicion, acciones y metadatos por fotograma. La resolucion de trabajo es 832x480.

## Capacidades

- Generacion de video image-to-video condicionada por mapas semanticos numericos (un identificador de clase por pixel).
- Renderizado en tiempo real: el estudiante causal de 4 pasos genera a 22 fotogramas por segundo en una sola GPU.
- Pintado de cualquier elemento que una regla de juego escriba en el mapa (terreno, edificios, vegetacion, partes del cuerpo, efectos de ataque) en el siguiente paso.
- Reproduccion de un mismo mapa desde cualquier primer fotograma para generar un mundo nuevo (numerical canvas).
- Generacion de secuencias largas mediante rollout en streaming sobre clips retenidos.
- Soporte de prompts de texto junto con el mapa de clases (fichero `prompts.json` en el ejemplo de uso).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan tool calling, function calling, agentes ni modo thinking.

## Casos de uso

- Prototipado rapido de videojuegos: un equipo puede escribir el estado logico de una escena en un mapa `uint8` y obtener un fotograma visual coherente sin construir un pipeline de renderizado, lo que acelera la iteracion de arte conceptual y niveles.
- Mundos generativos en tiempo real: el estudiante de 4 pasos a 22 fps permite integrar el modelo en un bucle de juego donde el estado se actualiza cada fotograma y el modelo pinta la imagen resultante, habilitando experiencias interactivas con estetica variable.
- Reestilizacion de partidas grabadas: a partir de las grabaciones de `MaLiang-Data` (RGB, mapa de clases, acciones), se puede reejecutar la misma secuencia de estados desde un primer fotograma distinto para producir una version visual alternativa del mismo gameplay.
- Investigacion en world models: el modelo sirve como banco de pruebas para estudiar condicionamiento numerico frente a condicionamiento visual (las ablaciones `abl_color_vae`, `abl_color_light` y `abl_v3_ids` permiten comparar interfaces).
- Generacion de video condicionada por semantica para simulacion: en entornos de robotica o agentes, un mapa de clases podria representar el estado del entorno y el modelo generar la observacion visual correspondiente.
- Evaluacion de destilacion para difusion: los cinco checkpoints publicados (teacher, estudiante y tres ablaciones) permiten reproducir y comparar tecnicas de destilacion (teacher forcing, consistency distillation, DMD) sobre un modelo de 5B.
- Docencia y divulgacion: el par mapa numerico-video generado es un ejemplo didactico de como un modelo de difusion puede aprender una interfaz no visual entre logica y pixel.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente reporta el rendimiento de generacion del estudiante desplegado: 22 fotogramas por segundo en una sola GPU con cuatro pasos de muestreo, a resolucion 832x480.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio pesa 50,1 GB (5 checkpoints de 10 GB en bf16), por lo que cargar un unico checkpoint en bf16 requiere del orden de 10 GB de pesos mas activaciones y cache del VAE.
- GPU recomendadas: una sola GPU de gama alta; la model card indica "one GPU" para los 22 fps, sin especificar modelo. Por el tamano (5B en bf16) son adecuadas A100, H100 o RTX 4090.
- Cabe en GPU de consumo: probablemente en RTX 4090 (24 GB) con un unico checkpoint en bf16; no confirmado en la informacion disponible.
- Opciones de despliegue: el codigo oficial del repositorio GitHub (`code/gc25d/sample_user.py`, `gcdistill/eval_rollout.py`) sobre la libreria `diffsynth`; requiere descargar aparte `Wan-AI/Wan2.2-TI2V-5B` en `models/Wan2.2-TI2V-5B`. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 22 fps con el estudiante causal de 4 pasos en una GPU; el teacher bidireccional requiere mas pasos y no esta pensado para tiempo real.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MaLiang | 5B (base) + 9,4M (codificador) | clips de 81 fotogramas, 832x480 | Difusion image-to-video condicionada por mapa de clases numerico, estudiante causal de 4 pasos a 22 fps | Research-only | Pesos en HF, codigo en GitHub |
| Wan-AI/Wan2.2-TI2V-5B | 5B | No disponible en la informacion | Difusion image-to-video generalista | No disponible en la informacion | Pesos en HF |
| Modelos de world model para juegos (p. ej. aproximaciones tipo GameNGen) | No disponible | No disponible | Generacion de gameplay condicionada por acciones | No disponible | No disponible |

La comparativa con alternativas concretas de world models para videojuegos no esta disponible en la informacion proporcionada; MaLiang se distingue por usar un mapa de clases entero por pixel como condicion en lugar de un codificador visual.

## Limitaciones y advertencias

- Licencia research-only: no permite uso comercial sin autorizacion explicita; cualquier despliegue en produccion requiere negociar una licencia aparte.
- Idiomas: solo se declara soporte de ingles; los prompts en otros idiomas no estan garantizados.
- Dependencia del vocabulario `parts_fx`: el modelo solo pinta las clases definidas (siete de escena, partes del jugador y del jefe, cuatro efectos de ataque y 255 para desconocido); estados fuera de ese vocabulario no se representan correctamente.
- Dependencia del modelo base: requiere descargar Wan2.2-TI2V-5B por separado y usar la libreria `diffsynth`; no es un modelo autonomo.
- Riesgo de alucinacion visual: al ser un modelo generativo, puede producir texturas o geometrias no presentes en el mapa de entrada, especialmente en clases poco representadas.
- Sesgos: los datos provienen de 256 partidas de un juego concreto (21,3 horas), por lo que el estilo visual y la distribucion de escenas estan sesgados hacia ese titulo y sus jefes.
- Resolucion y duracion limitadas: 832x480 y clips de 81 fotogramas en entrenamiento; secuencias mas largas dependen del rollout en streaming y pueden degradarse.
- Sin benchmarks publicados: no hay numeros de calidad (FVD, FID ni metricas de jugabilidad) en la informacion disponible para validar afirmaciones de rendimiento.
- Requisitos de hardware no detallados: la model card no especifica VRAM minima ni GPU exacta para los 22 fps.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/YeyingLab/MaLiang
- Dataset de entrenamiento: https://huggingface.co/datasets/YeyingLab/MaLiang-Data
- Codigo en GitHub: https://github.com/YeyingLab/MaLiang
- Paper en arXiv: https://arxiv.org/abs/2611.35782
- Pagina del proyecto: https://sylvana20.github.io/maliang/
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-TI2V-5B
