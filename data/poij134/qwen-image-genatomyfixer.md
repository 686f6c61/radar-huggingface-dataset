# Poij134/Qwen-Image-GenatomyFixer

## Resumen

Qwen-Image-GenatomyFixer es un adaptador LoRA de bajo rango entrenado sobre el modelo de difusion texto-a-imagen Qwen-Image (Qwen/Qwen-Image), publicado por el usuario Poij134 en Hugging Face. No se trata de un modelo completo, sino de un modulo de pesos adicionales (9,4 GB en el repositorio) que se carga sobre el DiT base de Qwen-Image para corregir la representacion de anatomia explicita, un dominio donde el modelo base tiende a generar formas malformadas o confusas. El autor lo describe como un "fixer" apilable (stackable).

La relevancia tecnica del adaptador reside en su diseno para apilarse a baja intensidad (alpha entre 0,2 y 0,5) sobre un LoRA de edicion que opera sobre Qwen-Image-Edit-2511, aprovechando que ambos comparten los modulos objetivo del DiT. Se entreno con DiffSynth-Studio sobre 1170 recortes de anatomia en plano cercano y medio, con rango 64 y una tasa de aprendizaje de 7e-5.

El modelo emplea tokens desencadenantes propios: un token global (`n5fw`) que activa el dominio del fixer y una serie de tokens por parte anatomica que controlan elementos concretos. La model card advierte que la curva de perdida es plana y ruidosa, por lo que la seleccion del checkpoint debe hacerse por evaluacion visual y no por loss. No se dispone de informacion sobre licencia ni sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre DiT (Diffusion Transformer) de Qwen-Image |
| Parametros totales | no disponible (rango LoRA 64; numero de parametros entrenables no especificado) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo texto-a-imagen; sin ventana de contexto textual definida) |
| Tipos de cuantizacion | no disponible (pesos entrenados en bf16; el autor no documenta cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (checkpoints por epoca, p. ej. `epoch-N.safetensors`) |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 64 aplicado sobre los modulos objetivo del DiT de Qwen-Image en su variante texto-a-imagen. Al compartir dichos modulos con Qwen-Image-Edit-2511, el autor indica que puede apilarse sobre un LoRA de edicion cargado a fuerza 1,0, mientras que el fixer se carga a fuerza baja (alpha 0,2 a 0,5). El entrenamiento se realizo con DiffSynth-Studio en precision bf16 con gradient checkpointing, sobre 1170 imagenes de anatomia en plano cercano y medio, con un 20 % de captions duales cortas y repeticion 1.

La configuracion reportada es de 10 epocas por 1404 pasos, con resolucion maxima de 1763584 pixeles (aproximadamente 1328x1328). Las leyendas combinan lenguaje natural con tokens de anatomia personalizados y el token global `n5fw`. La perdida EMA minima global se registro en la epoca 7 (paso 10125) con 0,0478, aunque el autor senala que la curva es plana y ruidosa y recomienda elegir el checkpoint por evaluacion visual al apilar, no por el valor de loss.

## Capacidades

- Generacion y correccion de anatomia explicita en imagenes texto-a-imagen sobre Qwen-Image.
- Control granular mediante tokens por parte anatomica (p. ej. `z40peni`, `z41vagn`, `z42anus`, `z60erct`, `z61flac`, `z01vpen`), ademas del token global `n5fw`.
- Apilamiento (stacking) con LoRAs de edicion sobre Qwen-Image-Edit-2511 a baja intensidad.
- Ajuste de intensidad del efecto mediante el parametro alpha (barrido recomendado de 0,2 a 0,5).
- No dispone de tool calling, function calling, capacidades de agente ni razonamiento multi-paso: es un adaptador de generacion de imagen.
- Capacidades multilingues: no documentadas.

## Casos de uso

- Correccion de anatomia en flujos de generacion de imagen: cargar el LoRA a alpha bajo sobre Qwen-Image para reducir representaciones malformadas en prompts que describen figuras humanas con anatomia explicita.
- Post-procesado de ediciones: apilar el fixer sobre un LoRA de edicion en Qwen-Image-Edit-2511 para conservar el estilo y el parecido del sujeto mientras se corrige la anatomia, ajustando alpha para evitar interferencias.
- Iteracion creativa controlada: usar los tokens por parte anatomica para dirigir elementos concretos de la composicion sin reentrenar el modelo base.
- Investigacion sobre LoRAs apilables: servir como caso de estudio de stacking de adaptadores que comparten modulos objetivo en un DiT.
- Evaluacion comparativa de checkpoints: emplear los distintos `epoch-N.safetensors` publicados para comparar resultados visuales por epoca en un mismo pipeline.
- Integracion en pipelines de DiffSynth-Studio: incorporar el adaptador en flujos existentes de generacion texto-a-imagen basados en Qwen-Image mediante `pipe.load_lora`.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta la curva de perdida EMA por epoca:

| Epoca | Paso | Perdida EMA minima |
|---|---|---|
| 0 | 344 | 0,0513 |
| 1 | 2336 | 0,0531 |
| 2 | 2997 | 0,0488 |
| 3 | 4862 | 0,0531 |
| 4 | 6119 | 0,0494 |
| 5 | 7741 | 0,0490 |
| 6 | 9226 | 0,0502 |
| 7 | 10125 | 0,0478 (minimo global) |
| 8 | 11244 | 0,0490 |
| 9 | 12945 | 0,0499 |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma especifica; depende del modelo base Qwen-Image y del pipeline de difusion, no solo del LoRA. El repositorio ocupa 9,4 GB, lo que sugiere checkpoints en bf16 de gran tamano.
- GPU recomendadas: no documentadas por el autor. Al tratarse de un adaptador sobre un DiT de gran tamano, se requiere hardware capaz de ejecutar Qwen-Image completo.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: DiffSynth-Studio (libreria indicada en la model card, con `pipe.load_lora`); no se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo de difusion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye otros LoRAs de correccion anatomica ni datos comparativos con alternativas de la misma categoria.

## Limitaciones y advertencias

- Contenido explicito: el adaptador esta disenado para generar anatomia explicita; su uso conlleva implicaciones legales y de moderacion de contenido que deben evaluarse antes de cualquier despliegue.
- Licencia no disponible: no se puede confirmar si se permite el uso comercial; debe contactarse con el autor o consultarse la licencia del modelo base Qwen-Image.
- Dependencia del modelo base: requiere Qwen-Image y, para el caso de apilamiento, Qwen-Image-Edit-2511; no funciona de forma autonoma.
- Seleccion de checkpoint: la loss es plana y ruidosa, por lo que elegir por perdida puede dar resultados suboptimos; se recomienda evaluacion visual.
- Interferencia de estilo y parecido: el autor advierte que un alpha demasiado alto puede interferir con el estilo o la identidad del sujeto; hay que ajustar el parametro.
- Idiomas no documentados: no se especifica el soporte multilingue de los prompts.
- Sesgos y alucinacion: no documentados por el autor; al tratarse de un modelo de difusion, la fidelidad anatomica depende del prompt y del checkpoint elegido.
- Repositorio sin descargas ni likes en el momento de la consulta: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Poij134/Qwen-Image-GenatomyFixer
- Referencia de tokens: TRIGGERS.md (en el repositorio del modelo)
- Modelo base: https://huggingface.co/Qwen/Qwen-Image
- Libreria de entrenamiento: https://github.com/modelscope/DiffSynth-Studio
