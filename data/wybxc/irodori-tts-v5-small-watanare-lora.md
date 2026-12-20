# wybxc/Irodori-TTS-v5-Small-Watanare-LoRA

## Resumen

Irodori-TTS v5-Small Watanare LoRA es una coleccion de seis adaptadores PEFT (LoRA) sobre el modelo base de sintesis de voz Aratako/Irodori-TTS-v5-Small, publicados por el usuario wybxc. Cada adaptador reproduce la voz de un personaje distinto de la coleccion Watanare (玲奈子, 真唯, 紫阳花, 纱月, 香穗 y 遥奈) y se ha entrenado de forma independiente con clips de dialogo en japones transcritos.

El proyecto es no oficial y no tiene relacion con los creadores originales ni con los interpretes. Su relevancia radica en que demuestra un flujo de trabajo reutilizable de adaptacion de voz (fine-tuning con LoRA de rango bajo) sobre un TTS japones, con adaptadores pequenos que se pueden intercambiar sin duplicar el checkpoint base. El repo ocupa 0,8 GB e incluye el predictor de duracion en cada adaptador.

Al tratarse de un adaptador y no de un modelo completo, las capacidades de sintesis, prosodia y control de emocion dependen del modelo base Irodori-TTS v5-Small.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (PEFT) sobre Irodori-TTS v5-Small; incluye predictor de duracion |
| Parametros totales | no disponible (adaptador LoRA con rango 16 y alpha 32) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | japones (ja) |
| Licencia | no disponible |
| Formato de pesos | safetensors (PEFT) |

## Arquitectura y entrenamiento

Cada uno de los seis adaptadores se entreno por separado sobre el modelo base Aratako/Irodori-TTS-v5-Small mediante LoRA con rango 16 y alpha 32, aplicado a las proyecciones de atencion del modulo de difusion. El entrenamiento uso AdamW, tasa de aprendizaje maxima de 5e-5, precision BF16 y tamano de lote efectivo de 16. El control de emocion y estilo de habla recae en los controles del modelo base.

Los datos proceden de clips de dialogo japones transcritos de la coleccion Watanare. De 1.656 segmentos se excluyeron 23 con transcripcion vacia y se reservo aproximadamente un 5% de cada subconjunto para validacion. El checkpoint publicado de cada adaptador corresponde al menor loss de validacion entre cinco evaluaciones. Los volumenes por personaje varian mucho: renako (469 clips, 28,62 min), mai (321 clips, 19,82 min), ajisai (400 clips, 21,41 min), satsuki (288 clips, 14,8 min), kaho (126 clips, 7,49 min) y haruna (29 clips, 1,67 min). Haruna solo tuvo un clip de validacion, por lo que su seleccion de checkpoint es especialmente incierta. Las transcripciones originales no se corrigieron manualmente.

## Capacidades

- Sintesis de voz (text-to-speech) en japones a partir de texto y un audio de referencia.
- Clonacion de voz condicionada por audio de referencia (el runtime exige un WAV de referencia con permiso de uso).
- Seis voces diferenciadas mediante adaptadores intercambiables (renako, mai, ajisai, satsuki, kaho, haruna).
- Control de emocion y estilo de habla heredado de los controles del modelo base.
- Prediccion de duracion incluida en cada adaptador.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo japones.
- Capacidades especiales: adaptador ligero PEFT compatible con el runtime Irodori-TTS.

## Casos de uso

- Prototipado de voces de personaje en proyectos de doblaje o videojuegos: se carga el adaptador del personaje deseado sobre el checkpoint base y se genera dialogo japones con un audio de referencia, sin necesidad de reentrenar el modelo completo.
- Audiolibros y narracion en japones: el adaptador de un personaje permite dar voz consistente a pasajes largos, aunque el autor advierte que las pruebas cortas no garantizan el rendimiento en textos extensos.
- Investigacion en adaptacion de voz con LoRA: el repo sirve como referencia reproducible de hiperparametros (rango 16, alpha 32, lr 5e-5, BF16, batch 16) para fine-tuning de TTS.
- Generacion de audio sintetico para prototipos de asistentes conversacionales en japones, usando el modelo base para prosodia y el adaptador para timbre.
- Evaluacion comparativa de tecnicas de clonacion de voz: los seis adaptadores permiten medir el efecto del volumen de datos (desde 1,67 min de haruna hasta 28,62 min de renako) sobre la calidad percibida.
- Demostraciones locales en Apple Silicon: el autor verifico los seis adaptadores en hardware Apple Silicon con audio de referencia, lo que facilita pruebas en portatiles sin GPU dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo indica que los adaptadores se probaron localmente en Apple Silicon con audio de referencia y que las pruebas de frases cortas no establecen similitud de voz ni rendimiento en pasajes largos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repo del adaptador ocupa 0,8 GB, pero el consumo real depende del checkpoint base Irodori-TTS v5-Small y del runtime.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: el autor verifico los adaptadores en Apple Silicon (no se especifica el chip ni la memoria).
- Opciones de despliegue: runtime oficial Irodori-TTS (script infer.py con argumentos --checkpoint, --lora-adapter, --ref-wav, --text y --output-wav). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni comparativas con otros modelos TTS o adaptadores LoRA de voz.

## Limitaciones y advertencias

- Proyecto no oficial, sin afiliacion con los creadores originales ni con los interpretes; hay que respetar las guias de uso del modelo base y los derechos aplicables.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido.
- Solo soporta japones.
- Las transcripciones de entrenamiento no se corrigieron manualmente, lo que puede introducir errores en la alineacion texto-audio.
- Haruna se entreno con solo 29 clips (1,67 min) y un unico clip de validacion, por lo que su calidad y seleccion de checkpoint son especialmente inciertas.
- Las pruebas de frases cortas no garantizan similitud de voz ni estabilidad en pasajes largos.
- El control de emocion y estilo depende del modelo base, no de los adaptadores.
- Riesgo de uso indebido: el autor pide divulgar que el audio es sintetico y evitar suplantaciones enganosas.
- Sesgos conocidos: no disponible.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-Watanare-LoRA
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Runtime Irodori-TTS: https://github.com/Aratako/Irodori-TTS
