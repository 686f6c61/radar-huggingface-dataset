# Respair/Nichijou_TTS

## Resumen

Nichijou 500M es un modelo de síntesis de voz (TTS) desarrollado por Respair, publicado en Hugging Face bajo el identificador Respair/Nichijou_TTS. Se trata de un diffusion transformer con arquitectura "hourglass" (DiT) de aproximadamente 500 millones de parámetros, diseñado específicamente para generar habla en japonés e inglés, incluyendo conversaciones completas de extremo a extremo con separación de hablantes.

El modelo aborda la generación de voz natural en japonés partiendo de conversaciones cotidianas reales en lugar de doblaje anime, lo que le permite capturar prosodia y entonación más naturales. Es relevante porque combina un objetivo de difusión sobre latentes de códec de voz (Fish codec) con soporte de etiquetas de control, generación condicionada por prefijo e infilling, lo que abre la puerta a edición de habla y diálogos multi-turno.

La relevancia actual del modelo radica en su enfoque de entrenamiento a gran escala (entre 110.000 y 150.000 horas estimadas de audio japonés más unas 22.000 horas de inglés) y en el uso de transcripciones en IPA para controlar pronunciaciones ambiguas del kanji, algo poco habitual en modelos TTS abiertos. Su licencia CC BY-NC-SA 4.0 restringe el uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Diffusion transformer (DiT) con estructura "hourglass"; objetivo de difusión sobre latentes de códec de voz |
| Parametros totales | Aproximadamente 500 M (según nombre "Nichijou 500M") |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Hasta 60 s de audio con el checkpoint extendido; el checkpoint base soporta ventanas menores (valor exacto no disponible) |
| Tipos de cuantizacion | No disponible (repo incluye ONNX y safetensors; no se detallan cuantizaciones) |
| Idiomas soportados | Japonés (ja) e inglés (en), con soporte de code-switching |
| Licencia | CC BY-NC-SA 4.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

Nichijou emplea un diffusion transformer con topología "hourglass", en la que la mayor parte del cómputo se realiza a la mitad de la resolución temporal. Esto reduce el coste de entrenamiento y permite lotes más grandes. El modelo no opera directamente sobre audio, sino sobre latentes del códec Fish tras una proyección PCA y cuantización, y aprende a eliminarlos mediante difusión.

El entrenamiento se llevó a cabo en una única GPU H100 durante una semana, con un total de 520.000 pasos que cubren tres objetivos: TTS completo, generación condicionada por prefijo e infilling. El infilling podría habilitar edición de habla, aunque el autor indica que esta capacidad no se ha evaluado. Los datos principales son conversaciones cotidianas en japonés (entre 110.000 y 150.000 horas estimadas, parte curada mediante un pipeline interno) más unas 22.000 horas de inglés para reforzar el code-switching. Las transcripciones japonesas usan IPA para permitir ajustar pronunciaciones, incluidas lecturas ambiguas de kanji. Se proporcionan dos checkpoints: uno base y otro afinado para extensión de contexto hasta 60 s.

## Capacidades

- Generación de voz (TTS) en japonés e inglés a partir de texto.
- Generación de conversaciones de extremo a extremo con separación de hablantes (checkpoint experimental de separación de dos canales, `2ch_separator_step_0035500`).
- Generación condicionada por prefijo (continuación de audio previo).
- Infilling de audio, con posible uso para edición de habla (no evaluado).
- Control de pronunciación mediante transcripciones en IPA y etiquetas de control.
- Soporte de code-switching japonés-inglés.
- Generación de audio de hasta 60 s con el checkpoint extendido.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso (no aplica a un modelo TTS).

## Casos de uso

- Doblaje y locución en japonés: el modelo genera habla natural a partir de texto con control de pronunciación vía IPA, adecuado para producir locuciones con lecturas de kanji ajustadas manualmente.
- Asistentes de voz en japonés: puede integrarse en pipelines de TTS para respuestas habladas, con la ventaja de que fue entrenado sobre conversación cotidiana real y no sobre doblaje.
- Generación de diálogos multi-hablante: el checkpoint de separación de dos canales permite sintetizar conversaciones completas de extremo a extremo, útil para prototipos de podcasts o audiolibros dialogados.
- Code-switching japonés-inglés: al haberse mezclado unas 22.000 horas de inglés, es adecuado para contenidos donde se alternan ambos idiomas, como formación bilingüe o vídeos técnicos.
- Edición de habla experimental: el objetivo de infilling podría permitir reemplazar fragmentos de audio manteniendo coherencia, aunque el autor no lo ha evaluado; útil como base de investigación.
- Investigación en TTS y difusión: al ser un modelo abierto con pesos safetensors y ONNX, sirve como base para experimentos de difusión sobre latentes de códec y para estudiar control fonético con IPA.
- Prototipado de experiencias de voz para anime o videojuegos: el modelo está etiquetado como "anime" y puede generar voces estilizadas, aunque entrenado principalmente con habla cotidiana.

## Benchmarks y rendimiento

Resultados en el benchmark Joyo Kanji Yomi de 13.095 ítems, con EMA paso 20.000, sin audio de referencia, 32 pasos de muestreo y guidance 3 (menor es mejor):

| Ejecución | Kana-CER objetivo | Kana-CER por frase | CER de texto |
|---|---:|---:|---:|
| Baseline (fonemizador simple por defecto) | 4,74 % | 2,38 % | 5,62 % |
| Con correcciones IPA | 1,19 % | 2,12 % | 5,61 % |

No se han publicado otros resultados de benchmarks (por ejemplo, MMLU, HumanEval o GSM8K) en la información disponible, ya que no aplican a un modelo TTS.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con ~500 M de parámetros, la inferencia en precisión completa requiere del orden de 2-4 GB, y en cuantizaciones menores podría caber en GPUs de consumo, aunque el autor no publica cifras.
- GPU recomendadas: el entrenamiento se realizó en una H100; para inferencia se recomienda compilar con `torch.compile`. No se especifican GPUs mínimas.
- Cabe en GPU de consumo: probablemente sí en modelos con 8 GB o más, pero no confirmado por el autor.
- Opciones de despliegue: el repo incluye pesos ONNX y safetensors, y un notebook de inferencia (`inference_cleaned.ipynb`); hay una demo en Hugging Face Spaces. No se documenta soporte de vLLM, llama.cpp, Ollama o TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles; el autor menciona "trucos del lado de la inferencia" que aumentan el throughput sin dar cifras.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Nichijou 500M | ~500 M | Hasta 60 s de audio (checkpoint extendido) | ja, en | CC BY-NC-SA 4.0 | Hugging Face, ONNX y safetensors |
| Alternativas TTS abiertas comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de benchmarks ni especificaciones de modelos alternativos en la información proporcionada, por lo que no es posible una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Licencia CC BY-NC-SA 4.0: prohíbe el uso comercial y exige compartir bajo la misma licencia las obras derivadas.
- El autor advierte que el proyecto es un experimento y que los checkpoints "pueden o no ser adecuados para trabajo serio por sí solos".
- Riesgo de imitación de voz: el modelo puede clonar voces; es obligatorio obtener permiso antes de imitar a otra persona y cumplir la legislación aplicable.
- El checkpoint de separación de hablantes es una prueba de concepto temprana y no está validado.
- La capacidad de edición de habla vía infilling no ha sido evaluada.
- El rendimiento depende del fonemizador: sin correcciones IPA, el Kana-CER objetivo sube al 4,74 % frente al 1,19 % con correcciones.
- Idiomas limitados a japonés e inglés; no se documenta soporte de otros idiomas.
- No se dispone de información sobre sesgos, alucinaciones o limitaciones de contexto más allá de los 60 s del checkpoint extendido.
- El autor señala dificultades personales para continuar el proyecto solo y busca colaboradores en Japón, lo que puede afectar al mantenimiento futuro.

## Enlaces

- Hugging Face: https://huggingface.co/Respair/Nichijou_TTS
- Demo en Spaces: https://huggingface.co/spaces/Respair/Nichijou_demo
- GitHub: https://github.com/Respaired/Nichijou
- Notebook de inferencia: `inference_cleaned.ipynb` (en el repo)
- Guía de uso y etiquetas de control: `docs/usage.md` (en el repo)
- Guía de entrenamiento y dataset: `docs/training.md` (en el repo)
- Notebook de separación de dos canales: `separation_2ch.ipynb` (en el repo)
