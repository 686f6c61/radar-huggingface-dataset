# pranavkarra/band-scribe-gemma-4-e4b-lora

## Resumen

Band Scribe · Gemma 4 E4B-it es un adaptador LoRA (PEFT) construido sobre el modelo multimodal de audio y texto google/gemma-4-E4B-it. Lo desarrolla pranavkarra (Pranav Karra) en el marco de la competición White Circle Halo, bajo la etiqueta ft-gemma. El adaptador resuelve una tarea muy acotada: recuperar notas y familias de instrumentos a partir de un compás sintetizado, tanto en grabaciones solistas como en dúos, y expresar el resultado en un dialecto restringido de ABC multi-voz.

El problema que aborda es la transcripción musical automática (audio-to-symbolic music transcription) en un dominio controlado: cada parte puede ser Piano, Guitar, Bass, Strings o Winds, pero esos nombres designan presets de síntesis, no instrumentos acústicos reales. El corpus es completamente procedural, generado por código, sin soundfonts ni interpretaciones humanas, lo que hace que el resultado no sea extrapolable directamente a la transcripción de canciones reales, tal y como advierte el propio autor.

El adaptador tiene 25.231.360 parámetros distribuidos en 361 tensores BF16, con rango 32, alpha 64 y dropout 0,05, y cubre la atención de lenguaje y de audio además de un puente de audio entrenado. Se entrenó sobre una partición de 8.192 clips sintéticos y alcanzó un F1 medio de notas del 70,48 % en validación, frente al 0,09 % del Gemma base y el 0,59 % del adaptador con audio barajado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer multimodal audio-texto google/gemma-4-E4B-it |
| Parametros totales | 25.231.360 parámetros en el adaptador (361 tensores BF16); el modelo base no se incluye |
| Parametros activos | no disponible (no es MoE; el adaptador es denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos del adaptador en BF16) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); requiere los pesos originales de Gemma 4 E4B-it descargados aparte |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 64 con dropout 0,05 aplicado sobre las capas de atención de lenguaje y de audio del modelo base, junto con un puente de audio entrenado. El entrenamiento se realizó con el trainer supervisado estándar Halo 1.3.1 sobre una GPU Modal H200, con un collator específico para audio, batch efectivo de 16, learning rate máximo de 0,00016, 32 pasos de warmup, semilla 42 y un total de 1.024 actualizaciones del optimizador. Se guardaron checkpoints completos cada 160 actualizaciones y se publicó el estado final.

El corpus de entrenamiento es el dataset pranavkarra/band-scribe-synthetic, generado íntegramente por código: 8.192 clips de entrenamiento, 128 de validación y una partición de test separada de 192 clips. Todas las melodías, timbres y grabaciones son sintéticas, sin soundfonts ni muestras de instrumentos. La tarea de salida es un dialecto restringido de ABC multi-voz con familias de instrumento limitadas a Piano, Guitar, Bass, Strings y Winds. El autor documenta un piloto previo de 128 pasos que alcanzó un F1 medio de notas del 2,30 % en validación, y un intento más largo interrumpido antes de la exportación; el reinicio completado es el que se publica. La verificación se realiza con el comando `python3 band_scribe/public.py pair --out /scratch/band-pair` sobre la imagen Halo Hopper 1.3.1, midiendo el modelo, el base y un control con audio barajado con semillas 42, 43 y 44; una nota se considera correcta si coincide en familia, altura y onset dentro de 50 ms.

## Capacidades

- Transcripción de audio a notación simbólica en un dialecto restringido de ABC multi-voz.
- Recuperación de familias de instrumento (Piano, Guitar, Bass, Strings, Winds) a partir de audio sintetizado.
- Procesamiento de grabaciones solistas y de dúos.
- Entrada audio-texto: el modelo base es multimodal de audio y texto y el adaptador modifica la atención de audio y el puente correspondiente.
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso ni modo de pensamiento específicas de este adaptador.
- Capacidades multilingües: no disponibles en la información proporcionada.

## Casos de uso

- Investigación en transcripción musical simbólica: el adaptador sirve como punto de partida reproducible para experimentos de audio-a-ABC en dominios sintéticos controlados, con particiones de train, validación y test bien definidas y un script de verificación público.
- Evaluación de adaptadores LoRA sobre modelos multimodales de audio: permite estudiar cómo un adaptador de 25 millones de parámetros modifica la atención de audio de un modelo base grande sin reentrenar los pesos completos.
- Generación de datos de entrenamiento musical: el pipeline procedural del dataset band-scribe-synthetic puede reutilizarse para producir pares audio-ABC con familias de instrumento y onsets conocidos, útiles para aumentar corpus de transcripción.
- Reproducción de experimentos de competición: el repositorio incluye settings.json con la configuración fijada (base, semillas, optimizador), lo que facilita replicar el resultado del 70,48 % de F1 en validación sobre la misma imagen Halo Hopper 1.3.1.
- Estudio de controles negativos en modelos de audio: el autor reporta un control con audio barajado que baja el F1 al 0,59 %, lo que permite usar el adaptador como referencia para medir cuánto aprende realmente el modelo frente a atajos espurios.
- Prototipado de asistentes de notación en entornos educativos: con la advertencia de que solo funciona sobre audio sintético, puede integrarse en demos de transcripción de compases generados por código para enseñar representación ABC y familias instrumentales.

## Benchmarks y rendimiento

Los únicos datos publicados son resultados de desarrollo sobre el conjunto de validación sintético, medidos con F1 medio de notas (coincidencia de familia, altura y onset dentro de 50 ms).

| Modelo | F1 medio de notas (validación) |
|---|---|
| Band Scribe Gemma 4 E4B-it LoRA (1.024 updates) | 70,48 % |
| Gemma 4 E4B-it base | 0,09 % |
| Adaptador con audio barajado (control) | 0,59 % |
| Piloto de 128 pasos | 2,30 % |

No se han publicado resultados en benchmarks estándar (MMLU, HumanEval, GSM8K ni métricas de transcripción sobre música real) en la información disponible.

## Requisitos de hardware

- El adaptador pesa aproximadamente 0,1 GB (25,2 millones de parámetros en BF16), pero requiere cargar el modelo base google/gemma-4-E4B-it, cuyos requisitos de VRAM no se detallan en la información proporcionada.
- El entrenamiento se realizó en una GPU NVIDIA H200; el autor indica que la verificación del comando `pair` debe ejecutarse con una H200 con acceso a los archivos públicos de Hugging Face.
- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: H200 para el flujo de verificación documentado; no se especifican alternativas.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: PEFT sobre el modelo base; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de transcripción musical audio-a-simbólico en la documentación proporcionada. Como referencia interna, la comparación relevante es contra el propio modelo base y el control con audio barajado, ya recogida en la tabla de benchmarks.

| Modelo | Parámetros | Contexto | F1 validación | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Band Scribe Gemma 4 E4B-it LoRA | 25,2 M (adaptador) | no disponible | 70,48 % | Apache 2.0 | Hugging Face (adaptador) |
| Gemma 4 E4B-it base | no disponible | no disponible | 0,09 % | según Google | Hugging Face (Google) |
| Adaptador con audio barajado | 25,2 M (adaptador) | no disponible | 0,59 % | Apache 2.0 | control interno del autor |

## Limitaciones y advertencias

- El propio autor advierte que el rendimiento en este problema de síntesis no es evidencia de calidad de transcripción sobre canciones reales.
- El dominio está restringido a audio generado por código, sin soundfonts, muestras de instrumentos ni interpretaciones humanas; los nombres Piano, Guitar, Bass, Strings y Winds designan presets de síntesis.
- La salida está limitada a un dialecto restringido de ABC multi-voz; no se documenta soporte de notación estándar completa.
- Riesgo de alucinación de notas, familias u onsets no presentes en el audio: no cuantificado en la información disponible.
- Sesgos conocidos: no documentados.
- Idiomas soportados y comportamiento multilingüe: no disponibles.
- El adaptador no incluye los pesos del modelo base; es necesario descargar google/gemma-4-E4B-it por separado y cumplir su licencia.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y fue creado el 13 de diciembre de 2026; se trata de una publicación reciente y sin validación externa.
- La licencia Apache 2.0 cubre el corpus, los materiales del estudio y el adaptador, pero Halo conserva su propia licencia y el modelo base se rige por la de Google DeepMind.
- Los resultados de 70,48 % son resultados de desarrollo, no de una evaluación independiente.

## Enlaces

- Adaptador en Hugging Face: https://huggingface.co/pranavkarra/band-scribe-gemma-4-e4b-lora
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Dataset sintético: https://huggingface.co/datasets/pranavkarra/band-scribe-synthetic
- Repositorio Halo (rama ft-gemma-synthetic): https://github.com/Pranav-Karra-3301/halo/tree/ft-gemma-synthetic
- Repositorio White Circle Halo: https://github.com/whitecircle/halo/tree/b9da225f323f6deb8153d9db6b7fc401abca8b73
- Configuración de entrenamiento: ./settings.json (incluido en el repositorio del adaptador)
- Licencia: ./LICENSE (incluida en el repositorio del adaptador)
- Créditos y modificaciones: ./NOTICE (incluido en el repositorio del adaptador)
