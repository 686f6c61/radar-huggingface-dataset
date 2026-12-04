# YeyingLab/GameDirector

## Resumen

GameDirector es un conjunto de checkpoints entrenados para actuar como agente autonomo en videojuegos, desarrollado por YeyingLab. El repositorio agrupa tres familias de modelos: AttackNet (detector de impactos), SituationNet (estimador de estado espacial) y un modelo de mundo autorregresivo causal basado en un transformer de difusion (DiT). El modelo de mundo genera predicciones visuales del entorno de juego y se usa como componente central del agente, mientras que los otros dos modulos aportan percepcion especializada.

El modelo de mundo contenido en este repositorio es unicamente el DiT entrenado (9,4 GB en safetensors); requiere descargar por separado el VAE de Wan, el codificador UMT5 y el tokenizer para poder ejecutarse. Los checkpoints estan entrenados sobre tres juegos (NRFTW, Hollow Knight y V Rising), aunque solo los splits de entrenamiento de los dos primeros son publicos.

La relevancia del proyecto reside en su enfoque de model-based agent: en lugar de mapear directamente observaciones a acciones, el agente aprende un modelo del mundo que predice la evolucion del entorno y lo utiliza para planificar. El repositorio tiene un uso muy bajo (25 descargas, 2 likes) y esta publicado bajo licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (diffusion transformer) autorregresivo causal para el modelo de mundo; redes especializadas para AttackNet y SituationNet |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de video/agente, no de texto) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (modelo de mundo), .pt (AttackNet y SituationNet) |

## Arquitectura y entrenamiento

El componente principal es un modelo de mundo autorregresivo causal implementado como DiT, es decir, un transformer de difusion que genera fotogramas condicionados por el historial de observaciones y acciones. Al ser causal y autorregresivo, predice el siguiente estado visual del juego a partir de los anteriores, lo que permite al agente simular trayectorias futuras antes de actuar. El checkpoint incluye solo el DiT; el pipeline completo necesita el VAE de Wan para codificar y decodificar imagenes, el codificador de texto UMT5 y el tokenizer correspondiente.

AttackNet es un detector de impactos entrenado para los tres juegos, y SituationNet un estimador de estado espacial. El entrenamiento se realizo sobre datos de juego de NRFTW, Hollow Knight y V Rising; los splits publicos de los dos primeros estan disponibles en el dataset GameDirector-Training-Data, mientras que el de V Rising no se ha publicado. No se especifican en la informacion disponible el numero de tokens o fotogramas de entrenamiento, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o ajuste por preferencias.

## Capacidades

- Generacion de video condicionada por acciones: el DiT predice fotogramas futuros del entorno de juego a partir del historial, habilitando planificacion basada en modelo.
- Percepcion de impactos: AttackNet detecta eventos de golpe en los tres juegos entrenados.
- Estimacion de estado espacial: SituationNet infiere la posicion y el estado del entorno relevantes para la toma de decisiones.
- Razonamiento multi-paso implicito: el agente puede simular varios pasos futuros usando el modelo de mundo antes de seleccionar una accion.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multilingues: no disponibles; el modelo opera sobre senales visuales y de estado, no sobre texto libre.
- Modo thinking explicito: no disponible.

## Casos de uso

- Investigacion en agentes basados en modelo: usar el DiT como simulador del entorno para comparar planificacion con modelo frente a politicas reactivas en los juegos entrenados.
- Desarrollo de agentes de juego: integrar AttackNet y SituationNet como modulos de percepcion en un bucle de control que consulte al modelo de mundo para anticipar consecuencias de acciones.
- Generacion de video sintetico de gameplay: emplear el DiT para producir secuencias de fotogramas condicionadas por acciones, util para aumentar datos de entrenamiento de otros agentes.
- Evaluacion de robustez de world models: medir la deriva de prediccion a lo largo de horizontes largos en entornos con dinamica compleja como Hollow Knight.
- Prototipado de entornos simulados: usar el modelo como sustituto barato de un emulador durante fases de desarrollo, reduciendo el coste de interaccion real con el juego.
- Docencia y divulgacion: ilustrar el funcionamiento de un modelo de mundo causal en un caso concreto y reproducible con checkpoints publicos y hashes verificables.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El checkpoint del modelo de mundo ocupa 9,4 GB en safetensors, por lo que la inferencia en precision nativa requiere al menos 10-12 GB de VRAM solo para los pesos, mas la memoria del VAE de Wan y del codificador UMT5.
- Para ejecucion comoda en fp16 se recomienda una GPU con 24 GB o mas (RTX 3090, RTX 4090, A100 40 GB, H100).
- En GPUs consumer de 8-12 GB seria necesario cuantizar o descargar modulos por etapas; no se documentan recetas de cuantizacion en la informacion disponible.
- Opciones de despliegue: al ser un unico archivo safetensors con libreria diffusion-single-file, se puede cargar con PyTorch directamente; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI (no son aplicables a un DiT de video).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GameDirector (YeyingLab) | DiT de mundo + modulos de percepcion | no disponible (checkpoint de 9,4 GB) | no disponible | Apache 2.0 | Hugging Face, 25 descargas |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- El checkpoint del modelo de mundo no es autonomo: sin el VAE de Wan, el codificador UMT5 y el tokenizer no puede ejecutarse.
- Entrenado solo en tres juegos concretos (NRFTW, Hollow Knight, V Rising); la generalizacion a otros titulos no esta documentada.
- El split de entrenamiento de V Rising no es publico, lo que limita la reproducibilidad completa.
- Al ser un modelo de difusion autorregresivo, es propenso a acumular error y deriva en predicciones de horizonte largo.
- No hay datos publicados de benchmarks, sesgos, tasas de alucinacion visual ni evaluacion cuantitativa del agente.
- La licencia Apache 2.0 permite uso comercial, pero el uso de los pesos de Wan, UMT5 y el tokenizer queda sujeto a sus propias licencias, que deben verificarse por separado.
- Proyecto con adopcion muy baja (25 descargas, 2 likes); no hay evidencia de uso en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/YeyingLab/GameDirector
- Paper: https://arxiv.org/abs/2609.25652
- Codigo: https://github.com/YeyingLab/GameDirector
- Dataset de entrenamiento: https://huggingface.co/datasets/YeyingLab/GameDirector-Training-Data
