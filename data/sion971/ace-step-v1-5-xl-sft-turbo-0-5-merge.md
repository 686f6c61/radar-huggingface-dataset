# Sion971/ACE-Step-v1.5-XL-SFT-Turbo-0.5-Merge

## Resumen

ACE-Step v1.5 XL SFT + Turbo 0.5 Merge es un checkpoint de generacion de musica a partir de texto obtenido mediante la fusion aritmetica de pesos (task arithmetic, peso 0,5) de dos variantes del generador ACE-Step 1.5 XL: la version SFT (ajustada con supervision) y la version Turbo (destilada para pocos pasos). Lo publica el usuario Sion971, mientras que los pesos originales pertenecen a ACE Studio y StepFun. El resultado es un unico modelo de aproximadamente 4.987 millones de parametros que combina la calidad del SFT con parte de la velocidad del Turbo.

El modelo resuelve un compromiso practico: el SFT ofrece mejor calidad musical pero requiere mas pasos de muestreo, mientras que el Turbo genera en 8 pasos con artefactos y omisiones de palabras. La fusion al 50 % produce un checkpoint que, segun la prueba subjetiva del autor, alcanza una calidad de letra y pronunciacion notablemente superior cuando se ejecuta a 24 pasos con guidance 5, manteniendo tiempos de inferencia razonables en GPU de consumo.

Es relevante porque demuestra que la tecnica de merge de pesos, habitual en modelos de lenguaje, se traslada con exito a modelos de difusion para audio (DiT) y permite obtener variantes intermedias sin reentrenamiento. Se distribuye en bf16 con licencia MIT y es cargable directamente en ACE-Step Studio y en el repositorio ACE-Step 1.5.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DiT (Diffusion Transformer) para generacion de audio, ACE-Step 1.5 XL |
| Parametros totales | 4.987.310.726 (~4,99 mil millones) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (generacion de audio; el autor prueba con pistas de 144 s) |
| Tipos de cuantizacion | pesos publicados en bf16; no se documentan otras cuantizaciones |
| Idiomas soportados | no disponible (la prueba del autor usa letra en frances; el modelo base soporta texto multilingue segun ACE-Step) |
| Licencia | MIT |
| Formato de pesos | safetensors (bf16, 4 shards, ~9,3 GB) |

## Arquitectura y entrenamiento

El modelo es una fusion de pesos de dos checkpoints ACE-Step 1.5 XL de tipo DiT (Diffusion Transformer) con aproximadamente 4B de parametros segun la model card. Cada tensor en coma flotante se calcula como `0,5 × XL SFT + 0,5 × XL Turbo`, en float32 y se guarda en bf16; los buffers enteros se heredan del SFT. Las entradas son el checkpoint SFT en fp32 y una copia bf16 del Turbo (marcorez8/acestep-v15-xl-turbo-bf16). Ambos comparten 829 tensores con los mismos nombres y formas, y la mayor diferencia entre pesos de los dos modelos es de 0,033, lo que indica que la fusion es numericamente estable.

La configuracion heredada es la del SFT (`is_turbo: false`), con una entrada `_merge` que registra la receta. El modelo se ejecuta con el codigo del XL SFT, por lo que admite CFG (classifier-free guidance) y cualquier numero de pasos. La receta replica la del merge de jeankassio (task arithmetic con peso 0,5) y se genero con `merge-dit.py` de ACE-Step Studio. No se trata de un modelo reentrenado: no hay datos de entrenamiento nuevos ni RLHF/DPO adicionales; las capacidades provienen de los dos modelos base.

## Capacidades

- Generacion de musica a partir de texto (text-to-music), incluyendo letra cantada y acompanamiento instrumental.
- Control de la generacion mediante parametros de muestreo: numero de pasos, guidance (CFG) y shift.
- Generacion de pistas de duracion prolongada (la prueba del autor usa 144 s).
- Soporte de letras multilingues (probado con letra en frances).
- Compatible con el ecosistema ACE-Step 1.5 y con ACE-Step Studio como checkpoint listo para cargar.
- No dispone de tool calling, function calling ni capacidades de agente: es un modelo generativo de audio, no un LLM conversacional.
- No dispone de modo thinking, vision ni audio de entrada; la entrada es texto.

## Casos de uso

- Prototipado musical rapido: generar bocetos de canciones de unos dos minutos a partir de una descripcion textual y una letra, usando 24 pasos y guidance 5 para obtener la mejor calidad percibida.
- Produccion de bandas sonoras para videojuegos o video: crear variaciones instrumentales con semillas fijas y ajustar shift y guidance para explorar estilos sin reentrenar.
- Generacion de maquetas vocales: el merge mejora la pronunciacion y evita omisiones de palabras respecto al Turbo puro, lo que lo hace util para demos con letra antes de una grabacion profesional.
- Investigacion sobre fusion de modelos: sirve como caso de estudio reproducible de task arithmetic en arquitecturas DiT de audio, con receta y script publicados.
- Integracion en flujos ComfyUI o ACE-Step Studio: al ser un checkpoint estandar de ACE-Step 1.5, se puede insertar en pipelines existentes de generacion musical.
- Experimentacion en GPU de consumo: con streaming de bloques del DiT cabe en una RTX 5060 de 8 GB, lo que permite probar el modelo en estaciones de trabajo modestas.
- Generacion de contenido musical localizado: al aceptar letras en distintos idiomas, se puede usar para adaptar canciones a mercados concretos sin depender de servicios en la nube.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks objetivos (tipo MMLU, HumanEval o metricas de audio como FAD) en la informacion disponible. El autor aporta una prueba A/B subjetiva con una sola cancion y un solo oyente:

| Modelo | Pasos | Guidance | Shift | Tiempo DiT | Valoracion |
|---|---|---|---|---|---|
| XL Turbo bf16 | 8 | — | 3 | 9,3 s | referencia |
| Este merge | 8 | 0 | 3 | 8,6 s | algunos artefactos, palabras omitidas |
| Este merge | 8 | 1 | 3 | 9,2 s | mejor, aun omite palabras |
| Este merge | 24 | 3 | 1 | 37,2 s | letra y pronunciacion mucho mejores |
| Este merge | 24 | 5 | 1 | 37,7 s | preferido |

Tiempos medidos en una RTX 5060 de 8 GB con el DiT en streaming por bloques (19-23 de 32 bloques en la tarjeta); la decodificacion VAE anade unos 4 s. La muestra es de una sola cancion y un solo oyente, por lo que no constituye una evaluacion robusta.

## Requisitos de hardware

- VRAM estimada: el autor ejecuta el modelo en una RTX 5060 de 8 GB manteniendo solo 19-23 de los 32 bloques del DiT en la GPU y transmitiendo el resto por streaming. Sin streaming, un checkpoint bf16 de ~9,3 GB requiere del orden de 10-12 GB de VRAM para el modelo mas estados intermedios.
- GPU recomendadas: RTX 4090 (24 GB), A100 (40/80 GB) o H100 para ejecucion completa sin streaming; RTX 5060 8 GB funciona con streaming.
- Cabe en GPU de consumo: si, en tarjetas de 8 GB o mas con streaming de bloques; en 16-24 GB cabe sin streaming.
- Opciones de despliegue: ACE-Step Studio (menu "XL Merge SFT+Turbo"), repositorio ACE-Step 1.5 (carpeta `checkpoints/acestep-v15-xl-merge-sft-turbo`) y scripts de merge de ACE-Step Studio. No se documenta soporte nativo en vLLM, llama.cpp u Ollama, ya que no es un LLM.
- Latencia y throughput: ~37 s de DiT para 144 s de audio a 24 pasos en RTX 5060 8 GB, mas ~4 s de decodificacion VAE; ~9 s a 8 pasos.

## Comparativa con modelos similares

| Modelo | Parametros | Pasos tipicos | Calidad percibida | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este merge | ~4,99 B | 24 (guidance 5) | letra y pronunciacion buenas; preferido en la prueba del autor | MIT | Hugging Face |
| ACE-Step 1.5 XL SFT | ~4 B (DiT) | variable, admite CFG | calidad de referencia del SFT | MIT | Hugging Face |
| ACE-Step 1.5 XL Turbo | ~4 B (DiT) | 8 | rapido pero con artefactos y omisiones | MIT | Hugging Face |
| Merge de jeankassio (SFT+Turbo) | ~4 B (DiT) | no disponible | misma receta, publicada como archivo unico de ComfyUI | no disponible | Hugging Face |

## Limitaciones y advertencias

- La evaluacion de calidad es subjetiva y se basa en una sola cancion y un solo oyente; no hay metricas objetivas publicadas.
- A 8 pasos el merge omite palabras de la letra y genera artefactos; para calidad aceptable requiere 24 pasos, lo que multiplica el tiempo de inferencia.
- Al ser una fusion de pesos sin reentrenamiento, puede heredar sesgos y limitaciones de los modelos base, especialmente en pronunciacion de idiomas poco representados.
- Riesgo de letras mal pronunciadas o desincronizadas con la melodia, especialmente con guidance bajo.
- La configuracion hereda `is_turbo: false`, por lo que no se comporta como el Turbo original en cuanto a velocidad; usar los ajustes recomendados es importante para evitar resultados degradados.
- Licencia MIT, igual que ACE-Step 1.5, pero conviene revisar los terminos de uso del modelo base por si imponen condiciones adicionales al contenido generado.
- No apto para tareas de texto, razonamiento o codigo: es exclusivamente un modelo de generacion de audio.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que carece de validacion comunitaria independiente.

## Enlaces

- Hugging Face: https://huggingface.co/Sion971/ACE-Step-v1.5-XL-SFT-Turbo-0.5-Merge
- Modelo base SFT: https://huggingface.co/ACE-Step/acestep-v15-xl-sft
- Modelo base Turbo: https://huggingface.co/ACE-Step/acestep-v15-xl-turbo
- Copia bf16 del Turbo: https://huggingface.co/marcorez8/acestep-v15-xl-turbo-bf16
- Merge de referencia de jeankassio: https://huggingface.co/jeankassio/acestep_v1.5_merge_sft_turbo_xl
- Script de merge (ACE-Step Studio): https://github.com/Sion971/ace-step-studio/blob/master/merge-dit.py
- Repositorio ACE-Step 1.5: https://github.com/ace-step/ACE-Step-1.5
