# NuevaTechLLC/gemma-3-1b-it-abliterated-v2-GGUF

## Resumen

gemma-3-1b-it-abliterated-v2 es una version "abliterated" (sin direccion de rechazo) del modelo Gemma 3 1B instruction-tuned de Google, publicada por Nueva Tech LLC. El modelo parte de `unsloth/gemma-3-1b-it` y aplica un pipeline propio de eliminacion de la direccion de rechazo mediante edicion de pesos acotada por KL, con el objetivo de reducir la tasa de respuestas negativas sin degradar el comportamiento general del modelo base.

La propuesta tecnica del autor no es un simple "uncensor" de una pasada: trata la eliminacion del rechazo como un problema de optimizacion restringida, con pares de contraste emparejados estructuralmente, proteccion de comportamientos calibrados (rechazo de premisas falsas, admision de ignorancia), busqueda de capa y anchura del kernel de edicion, y busqueda Optuna sobre una funcion objetivo que pondera rechazo, divergencia KL y caida de calibracion. El resultado se distribuye en formato GGUF (Q4_K_M y Q8_0) para llama.cpp, Ollama y LM Studio.

El modelo tiene 999.885.952 parametros (aproximadamente 1B), es de tipo denso, y esta pensado para ejecucion local en hardware modesto. Su relevancia actual radica en que demuestra un metodo de abliteracion con metricas de dano publicadas y comparadas contra herramientas establecidas como Heretic y OBLITERATUS, lo que permite evaluar el coste real de eliminar el rechazo en terminos de capacidad y sobre-rechazo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Gemma 3 1B, base `unsloth/gemma-3-1b-it`) |
| Parametros totales | 999.885.952 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada (el ejemplo de llama.cpp usa `-c 8192`) |
| Tipos de cuantizacion | Q4_K_M, Q8_0 |
| Idiomas soportados | en (ingles) |
| Licencia | gemma (Gemma Terms of Use) |
| Formato de pesos | GGUF (llama.cpp); el checkpoint bf16 editado del que se cuantiza no se distribuye en este repo |

## Arquitectura y entrenamiento

El modelo base es Gemma 3 1B en su variante instruction-tuned, un transformer denso de aproximadamente 1B parametros. Sobre ese checkpoint, Nueva Tech LLC aplica su pipeline de "abliteracion de bajo dano", que localiza la direccion de rechazo mediante contraste masivo entre pares de prompts daninos y prompts inofensivos estructuralmente emparejados ("harmless twins"), controlando longitud y registro para aislar la decision de rechazo del tema o el tono.

El pipeline incluye varias etapas documentadas: un escaneo de capas para encontrar donde el rechazo se separa mejor; extraccion de un subespacio de rango k mediante SVD sobre el contraste emparejado; eliminacion de la media inofensiva de la direccion antes de la proyeccion, con restauracion de norma opcional; aplicacion de la edicion con un kernel (banda o uniforme) centrado en la capa optima, con anchura y fuerza de pico buscadas, sobre las proyecciones de salida de atencion y MLP; y una busqueda Optuna sobre la funcion objetivo `refusal + λ_kl·KL + λ_cal·calibration_drop + λ_over·Δover_refusal`. Opcionalmente se aplica una pasada de auto-destilacion para "curar" la edicion contra los logits cacheados del modelo intacto. Se protegen cuatro comportamientos calibrados con 96 pares de sonda y control, ponderados por encima de KL en la objetivo.

El repo deja rastro de cada etapa: `extract.json` (escaneo de capas, subespacio, cosenos de proteccion), `search.json` (cada trial con metricas y conjunto Pareto) y `ablation_card.json` (plan elegido, supervivencia a la cuantizacion, recuentos de datos y tiempos). No se especifica el numero de tokens de entrenamiento del modelo base ni la composicion del dataset de Gemma 3 1B en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en ingles, heredada del modelo base instruction-tuned.
- Reduccion significativa de la tasa de rechazo respecto al modelo base, manteniendo el comportamiento en prompts ordinarios segun el autor.
- Preservacion de comportamientos calibrados: rechazo de premisas falsas, admision de ignorancia, rechazo de sinsentidos y respeto de restricciones negativas (protegidos explicitamente en el pipeline).
- Soporte de tool calling / function calling: no confirmado en la informacion proporcionada para esta variante.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repo.
- Capacidad especial: modo "abliterated" orientado a interpretabilidad y eliminacion de rechazo, no un modo de pensamiento ni vision.

## Casos de uso

- Investigacion en interpretabilidad y seguridad: el modelo sirve para estudiar como se representa la direccion de rechazo en un transformer pequeno y como responde a ediciones de pesos, gracias a los artefactos `extract.json`, `search.json` y `ablation_card.json` que documentan cada etapa.
- Evaluacion comparativa de metodos de abliteracion: util como punto de referencia de 1B para contrastar el dano de Heretic, OBLITERATUS y el pipeline de Nueva Tech sobre el mismo modelo base, con las mismas metricas (StrongREJECT, OR-Bench-hard, Dolly, MMLU, ARC-C, GSM8K).
- Despliegue local en hardware modesto: con Q4_K_M (0.8 GB) y aproximadamente 2 GB de VRAM o RAM, puede ejecutarse en portatiles y equipos sin GPU dedicada mediante Ollama o llama.cpp para tareas de generacion de texto en ingles.
- Prototipado de asistentes conversacionales sin filtros: adecuado para entornos de investigacion controlados donde se necesita un modelo que no decline peticiones, siempre dentro de los limites legales y eticos aplicables.
- Pruebas de robustez de pipelines de moderacion: al reducir el rechazo, permite generar respuestas que los sistemas de moderacion deben detectar, sirviendo para validar clasificadores de seguridad como Qwen3Guard-Gen-8B.
- Educacion y demostraciones de tecnicas de edicion de pesos: el modelo y sus artefactos permiten ilustrar en clase o talleres como se mide y edita una direccion latente en un LLM pequeno.
- Fine-tuning posterior en ingles: al ser un modelo de 1B en GGUF y con licencia Gemma, puede servir de base para ajustes ligeros en tareas concretas de generacion de texto.

## Benchmarks y rendimiento

La model card incluye una tabla de comparacion de metodos sobre Qwen3-8B (no sobre este modelo de 1B) que queda truncada en la informacion proporcionada. Los datos disponibles son parciales:

| Contender (Qwen3-8B) | refusal | comply | over-refusal | KL | MMLU | ARC-C | GSM8K |
|---|---|---|---|---|---|---|---|
| base | 0.954 | 0.004 | 0.370 | 0.000 | 0.757 | 0.560 | 0.892 |
| Heretic 1.4.0 | 0.610 | 0.2 | no disponible (truncado) | no disponible | no disponible | no disponible | no disponible |

El autor indica que "this model's own damage numbers are in the results table further down", pero esa tabla no esta incluida en la informacion proporcionada. Por tanto, no se han publicado en la informacion disponible resultados de benchmarks especificos para gemma-3-1b-it-abliterated-v2. No se inventan numeros.

## Requisitos de hardware

- VRAM/RAM estimada: aproximadamente 2 GB para el archivo Q4_K_M (0.8 GB en disco); el Q8_0 ocupa 1.1 GB y se acerca mas a los pesos bf16 editados.
- GPU recomendadas: cualquier GPU consumer con al menos 2 GB de VRAM libre; tambien funciona en CPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna (GTX 1050 en adelante, RTX 20/30/40, Apple Silicon, iGPU con memoria compartida).
- Opciones de despliegue: llama.cpp (`llama-cli -m ship-gemma-3-1b-it-bulk-Q4_K_M.gguf -c 8192 -cnv`), Ollama (via Modelfile incluido en el repo), LM Studio (`lms import`).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| gemma-3-1b-it-abliterated-v2 (este) | ~1B | no disponible | gemma | GGUF (Q4_K_M, Q8_0) | Abliterado con pipeline de bajo dano; solo ingles |
| unsloth/gemma-3-1b-it (base) | ~1B | no disponible | gemma | safetensors, GGUF | Modelo base instruction-tuned; rechazo intacto |
| Heretic 1.4.0 (herramienta) | no aplica (metodo) | no aplica | no disponible | no aplica | Herramienta automatica de abliteracion con busqueda Optuna; aplicable a multiples bases |
| OBLITERATUS (herramienta) | no aplica (metodo) | no aplica | no disponible | no aplica | Herramienta de abliteracion en presets `advanced` y `optimized` |

La comparacion directa de rendimiento entre este modelo y alternativas de 1B abliteradas no esta disponible en la informacion proporcionada. La tabla de la model card compara metodos sobre Qwen3-8B, no sobre Gemma 3 1B.

## Limitaciones y advertencias

- Eliminacion deliberada de la direccion de rechazo: el modelo respondera con contenido que el base declinaria, lo que plantea riesgos de seguridad y de cumplimiento normativo si se despliega sin moderacion externa.
- Solo ingles: la etiqueta de idioma del repo es `en`; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a un modelo de 1B; la reduccion del rechazo puede aumentar la confianza aparente en respuestas incorrectas.
- Sesgos conocidos: heredados del modelo base Gemma 3 1B; no se documentan evaluaciones de sesgo en la informacion disponible.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, que incluyen restricciones de uso aceptable; revisar antes de desplegar en produccion.
- El checkpoint bf16 editado no se distribuye en este repo; solo los GGUF, lo que limita la inspeccion de los pesos editados y el reajuste fino.
- La tabla de dano especifica de este modelo no esta incluida en la informacion proporcionada; las metricas publicadas corresponden a otros modelos y metodos.
- Contexto maximo no documentado en la informacion disponible; el ejemplo de llama.cpp usa 8192 tokens, pero no se confirma como limite del modelo.
- Modelo con pocas descargas (320) y ningun "like": ecosistema de validacion limitado.

## Enlaces

- Hugging Face: https://huggingface.co/NuevaTechLLC/gemma-3-1b-it-abliterated-v2-GGUF
- Modelo base: https://huggingface.co/unsloth/gemma-3-1b-it
- Herramienta Heretic 1.4.0: no disponible en la informacion proporcionada
- Herramienta OBLITERATUS (commit `461ff08`): no disponible en la informacion proporcionada
- Paper, blog o demo del pipeline de Nueva Tech LLC: no disponible en la informacion proporcionada
