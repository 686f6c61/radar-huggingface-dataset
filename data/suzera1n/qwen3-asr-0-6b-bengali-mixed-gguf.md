# Suzera1n/Qwen3-ASR-0.6B-Bengali-mixed-GGUF

## Resumen
Qwen3-ASR-0.6B-Bengali-mixed-GGUF es una cuantización en formato GGUF (Q8_0) de un fine-tuning LoRA orientado a reconocimiento automático del habla (ASR) en bengalí con mezcla de inglés (*code-mixed*). El modelo parte de SayedShaun/Qwen3-ASR-0.6B-Bengali, a su vez un ajuste en bengalí de Qwen/Qwen3-ASR-0.6B-hf, y ha sido desarrollado por el usuario Suzera1n. Resuelve un problema concreto: transcribir audio en el que aparecen palabras inglesas dentro de frases en bengalí, conservando esas palabras en alfabeto latino en lugar de transliterarlas al bengalí.

El modelo es relevante porque ejecuta ASR multilingüe *offline* sobre CPU con llama.cpp, con un tamaño de repo de 0,9 GB y 596 millones de parámetros. La licencia Apache 2.0 y la compatibilidad con endpoints permiten su integración en servicios locales sin depender de infraestructura en la nube.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Arquitectura Qwen3-ASR con módulo de audio multimodal (mmproj) y decodificador transformer; cuantización GGUF Q8_0 |
| Parámetros totales | 596.049.920 (~0,6 B) |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada; la card sugiere `-c 12288` en llama-server |
| Tipos de cuantización | GGUF Q8_0 (decodificador) y mmproj Q8_0 para el proyector de audio |
| Idiomas soportados | bengalí (bn) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (incluye archivo `mmproj-*.gguf`) |

## Arquitectura y entrenamiento
El modelo sigue la arquitectura Qwen3-ASR de 0,6 B parámetros, con un codificador de audio (congelado durante el ajuste) y un proyector multimodal (*mmproj*) que alimenta al decodificador transformer. Sobre el modelo base bengalí SayedShaun/Qwen3-ASR-0.6B-Bengali se aplicó un LoRA de rango 16 sobre las capas de atención y MLP del decodificador, tras lo cual el LoRA se fusionó y el resultado se convirtió a GGUF Q8_0.

Los datos de entrenamiento son 2.815 clips únicos, repartidos así: 1.315 de CMWhisper (dataset de código-mixto bengalí-inglés, licencia MIT), 1.000 de Ben-10 (Bengali.AI, CC0 1.0) y 500 de FLEURS `bn_in` train (Google, CC BY 4.0). Se entrenó hasta la época 3 y se conservó la época 2. No se incluye audio ni transcripciones en el repositorio. La card no especifica número de tokens de entrenamiento ni si se aplicó RLHF/DPO.

## Capacidades
- Reconocimiento automático del habla (ASR) en bengalí con palabras en inglés intercaladas, manteniendo las palabras inglesas en alfabeto latino.
- Funcionamiento *offline* mediante llama.cpp, con un build que soporte Qwen3-ASR (probado con b11182).
- Servicio HTTP compatible con endpoints de transcripción (`/v1/audio/transcriptions`).
- Salida con prefijo `language Bengali<asr_text>` que debe eliminarse en postprocesado.
- Idiomas limitados a bengalí e inglés; no se declaran otras capacidades (visión, tool calling, razonamiento multi-paso, etc.).

## Casos de uso
- Transcripción de reuniones laborales bilingües bengalí-inglés: el modelo conserva términos inglés como "meeting" o "lab" en latino, lo que facilita búsquedas y actas técnicas.
- Subtitulado local de vídeos en bengalí urbano: se ejecuta con llama.cpp sin conexión a internet y con 0,9 GB de artefactos, adecuado para entornos con ancho de banda limitado.
- Asistentes de voz *on-device* en aplicaciones móviles o de escritorio orientadas a Bangladés o Bengala Occidental, donde el usuario cambia entre ambos idiomas en una misma frase.
- Sistemas de dictado para desarrolladores de la región: comandos técnicos en inglés dentro de narrativas en bengalí, con la ventaja de no transliterar identificadores.
- Análisis de llamadas de atención al cliente en centros de contacto de Bangladés, donde los agentes introducen términos ingleses habituales; permite calcular métricas sobre transcriptciones sin servidor remoto.
- Prototipado de pipelines ASR en CPU: al estar cuantizado en Q8_0 y ser compatible con llama.cpp, permite validar calidad bilingüe en portátiles antes de invertir en modelos mayores.
- Investigación en ASR *code-switching*: base reproducible para comparar con TinyASR Bengali y con el modelo bengalí sin ajuste en el mismo conjunto de evaluación.

## Benchmarks y rendimiento

Los resultados declarados en la model card (menor es mejor en las tasas de error; evaluaciones con la misma normalización de texto):

| Modelo | WER mixto | CER mixto | Palabras inglesas conservadas | FLEURS WER | FLEURS CER |
|---|---:|---:|---:|---:|---:|
| Este modelo (Q8_0) | 22,6 % | 15,3 % | 53,3 % | 11,9 % | 3,4 % |
| Modelo bengalí base (Q8_0) | 36,2 % | 28,9 % | 0,0 % | 7,9 % | 2,2 % |
| TinyASR Bengali (34 MB, CPU) | 33,8 % | 28,3 % | 5,7 % | 15,3 % | 4,8 % |

- Mixto: 126 clips reservados de CMWhisper. FLEURS: 100 frases de validación `bn_in`.
- "Palabras inglesas conservadas" mide la proporción de las 507 palabras de referencia en alfabeto latino escritas en latino; una palabra inglesa correcta en alfabeto bengalí cuenta como fallo y como error en el WER mixto.

## Requisitos de hardware
- VRAM o RAM estimada: entorno a 1 GB para el GGUF Q8_0 con su mmproj; ejecutable íntegramente en CPU.
- GPU recomendadas: no se especifican; el modelo está pensado para CPU con llama.cpp y cabría también en GPUs de consumo (por ejemplo RTX 3060 o superiores) si el build lo admite.
- Cabe en GPU de consumo: sí, dado el tamaño de los artefactos (0,9 GB en el repositorio).
- Despliegue: llama.cpp (build con soporte Qwen3-ASR, probado con b11182) usando `llama-server` y `--mmproj`; otros backends no se mencionan.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Licencia | Rendimiento mixto (WER/CER) | FLEURS WER | Disponibilidad |
|---|---|---|---|---|---|---|
| Qwen3-ASR-0.6B-Bengali-mixed-GGUF (Q8_0) | ~0,6 B | bn, en | Apache 2.0 | 22,6 % / 15,3 % | 11,9 % | GGUF en Hugging Face |
| SayedShaun/Qwen3-ASR-0.6B-Bengali (Q8_0) | ~0,6 B | bn | Apache 2.0 | 36,2 % / 28,9 % | 7,9 % | Safetensors/GGUF en Hugging Face |
| TinyASR Bengali | no disponible (repo de 34 MB) | bn | Apache 2.0 | 33,8 % / 28,3 % | 15,3 % | Código/proyecto TinyASR (GitHub) |
| Qwen/Qwen3-ASR-0.6B-hf (base original) | ~0,6 B | no disponible | Apache 2.0 | no evaluado en la card | no disponible | Hugging Face |

## Limitaciones y advertencias
- El bengalí sin inglés obtiene peor resultado que el modelo base bengalí; para texto solo en bengalí, la card recomienda usar SayedShaun/Qwen3-ASR-0.6B-Bengali.
- El habla conversacional regional no mejora: en 100 clips de validación de Ben-10, el WER fue 74,1 % frente a 72,5 % del modelo base sin cuantizar.
- Los clips mixtos de evaluación provienen del mismo dataset que el entrenamiento y se usaron para elegir el checkpoint; no hay IDs de hablante, por lo que pueden solaparse. En grabaciones propias es esperable un rendimiento peor.
- El modelo base bengalí se entrenó a su vez con FLEURS sin especificar los splits, por lo que sus métricas FLEURS pueden ser optimistas.
- Nombres propios, marcas y formas verbales coloquiales de Daca siguen siendo propensos a errores.
- Solo admite bengalí e inglés; no hay evidencia de soporte para otras lenguas.
- La salida puede incluir el prefijo `language Bengali<asr_text>`, que debe eliminarse antes de usar el texto.
- Licencia Apache 2.0: no constan restricciones específicas de uso comercial, aunque debe respetarse la atribución a los modelos padre y a los datasets (MIT, CC0 1.0, CC BY 4.0) listados en la card.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Suzera1n/Qwen3-ASR-0.6B-Bengali-mixed-GGUF
- Modelo base bengalí: https://huggingface.co/SayedShaun/Qwen3-ASR-0.6B-Bengali
- Modelo original Qwen3-ASR: https://huggingface.co/Qwen/Qwen3-ASR-0.6B-hf
- Dataset CMWhisper: https://huggingface.co/datasets/fayez94/code-mixed-bangla-english-asr
- Dataset Ben-10: https://huggingface.co/datasets/bengaliAI/Ben-10
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
- TinyASR (proyecto comparado, no incluido): https://github.com/dkaraush/tinyasr
