# wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA

## Resumen

Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA es un adaptador LoRA (PEFT) para el modelo de síntesis de voz Irodori-TTS v5 Small, desarrollado por el usuario wybxc. Su función es especializar el modelo base en ocho voces de personajes de la franquicia japonesa Bocchi the Rock!, permitiendo generar habla en japonés con identidades vocales concretas y cuatro presets de tono (daily, excited, soft y firm).

El adaptador se apoya en el modelo base Aratako/Irodori-TTS-v5-Small y se distribuye como pesos safetensors compatibles con la librería peft, con un tamaño de repositorio de 1,1 GB. Cada voz incluye su propio directorio con un fichero de referencia (reference.pt) que el pipeline utiliza para condicionar la síntesis.

Es relevante porque demuestra el uso de LoRA para clonación y personalización de voz sobre un TTS japonés de código abierto, con un flujo de uso reproducible mediante el script speak.py del proyecto Irodori-TTS. Se trata de un proyecto no oficial de fans, sin licencia declarada y con cero descargas en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo base Irodori-TTS v5 Small con adaptador LoRA (PEFT) |
| Parametros totales | No disponible (adaptador LoRA; el modelo base no detalla cifra en la información proporcionada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Japonés (ja) |
| Licencia | No disponible |
| Formato de pesos | safetensors (librería peft) |
| Tamano del repositorio | 1,1 GB |
| Modelo base | Aratako/Irodori-TTS-v5-Small |
| Dataset de entrenamiento | wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock |
| Pipeline | text-to-speech |
| Voces incluidas | 8 (hitori, nijika, ryo, ikuyo, seika, pa, kikuri, futari) |
| Presets de tono | daily, excited, soft, firm |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA entrenado sobre el TTS Irodori-TTS v5 Small. La relación con el modelo base es de tipo adapter, según los metadatos de Hugging Face. El adaptador se distribuye por voz: cada personaje tiene una carpeta propia con su adaptador LoRA y un fichero reference.pt que actúa como latente de referencia para condicionar la síntesis.

El entrenamiento se realizó sobre el dataset wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock, compuesto por datos de audio de los ocho personajes. No se detallan en la información disponible el número de tokens, la composición exacta del dataset, ni si se aplicaron técnicas de alineamiento como RLHF o DPO. Tampoco se especifican innovaciones técnicas del modelo base (por ejemplo, si emplea decodificación especulativa o atención lineal).

## Capacidades

- Síntesis de voz (text-to-speech) en japonés con ocho identidades vocales distintas.
- Control de tono mediante cuatro presets: daily (cotidiano), excited (emocionado), soft (suave) y firm (firme).
- Condicionamiento por voz de referencia (reference.pt) para cada personaje.
- Integración con el pipeline de Irodori-TTS v5 mediante el script speak.py o infer.py.
- Generación de audio a partir de texto libre (parámetro --text) o de una frase de ejemplo predefinida.
- No se dispone de información sobre soporte de tool calling, agentes, razonamiento multi-paso, visión o audio de entrada.

## Casos de uso

- Doblaje de fan projects y contenido derivado de anime: el adaptador permite generar diálogos en japonés con las voces de los ocho personajes, útil para vídeos, parodias o fandubs no comerciales.
- Prototipado de videojuegos y novelas visuales independientes: se pueden asignar voces concretas a personajes y alternar tonos (soft, excited, firm) según el contexto de la escena.
- Generación de audiolibros o narraciones con personajes diferenciados: el cambio de voice ID permite dar voz distinta a cada personaje de una historia.
- Investigación en personalización de TTS mediante LoRA: sirve como caso de estudio reproducible para evaluar adaptadores de bajo rango sobre modelos de voz japoneses.
- Creación de contenido para redes sociales y vídeos cortos: la generación rápida de frases con tono emocional (excited) encaja en formatos de clips breves.
- Pruebas de evaluación de calidad vocal y naturalidad: los ficheros preview.wav por voz y tono permiten comparar subjetivamente la fidelidad de cada personaje antes de integrarlo en un pipeline.
- Automatización de avisos o mensajes en japonés con voz de personaje: mediante el script speak.py se pueden generar avisos personalizados con un tono concreto (por ejemplo, firm para avisos serios).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio ocupa 1,1 GB, lo que sugiere que el adaptador y los ficheros de referencia son ligeros, pero no se detalla el consumo del modelo base.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible; no se especifica si el modelo base cabe en GPUs consumer.
- Opciones de despliegue: el flujo documentado utiliza el proyecto Irodori-TTS v5 (script speak.py e infer.py) en un entorno Python, con descarga vía hf download. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada. Como referencia estructural, el adaptador se apoya en Aratako/Irodori-TTS-v5-Small, que sería el punto de comparación natural (mismo modelo base sin especialización), pero no se han facilitado cifras de parámetros, contexto ni rendimiento de ninguno de los dos.

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA | No disponible | No disponible | No disponible | No disponible | Hugging Face (0 descargas) |
| Aratako/Irodori-TTS-v5-Small (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| Otros TTS japoneses | No disponible | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial está permitido; conviene contactar con el autor antes de utilizarlo en producción.
- Proyecto no oficial de fans: la model card indica explícitamente que es un proyecto no oficial y pide etiquetar el habla generada como sintética.
- Idioma único: solo soporta japonés (ja); no hay evidencia de capacidades multilingües.
- Voces basadas en personajes con derechos de autor: el uso de identidades vocales de Bocchi the Rock! puede tener implicaciones legales según la jurisdicción.
- Riesgo de alucinación y artefactos de audio: no se documentan métricas de calidad ni tasas de error; la naturalidad debe evaluarse con los previews.
- Sin datos de entrenamiento detallados: se desconoce el tamaño y la composición del dataset, lo que dificulta evaluar sesgos y cobertura.
- Cero descargas y sin likes: el modelo es muy reciente y no cuenta con validación de la comunidad.
- Dependencia del modelo base y del proyecto Irodori-TTS v5: requiere el entorno Python y los scripts del repositorio de Aratako, con una revisión concreta del proyecto (commit 671c62b).
- No se especifican requisitos de hardware ni latencia, por lo que el despliegue en producción requiere pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA
- Modelo base: https://huggingface.co/Aratako/Irodori-TTS-v5-Small
- Dataset de entrenamiento: https://huggingface.co/datasets/wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock
- Proyecto Irodori-TTS (GitHub, revisión referenciada): https://github.com/Aratako/Irodori-TTS/tree/671c62b078acc6477662488d12da8e5814029e45
- Previews de audio por voz (ejemplo, hitori): https://huggingface.co/wybxc/Irodori-TTS-v5-Small-Bocchi-the-Rock-LoRA/resolve/main/hitori/preview.wav
