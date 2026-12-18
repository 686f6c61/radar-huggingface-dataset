# Piecrust/Spike-Audio-Adapter-V4.1-Flash

## Resumen

Spike-Audio-Adapter-V4.1-Flash es un adaptador multimodal de audio desarrollado por Piecrust que conecta el codificador de audio `audio_tower` de Qwen3-ASR-1.7B (314M parametros) con el espacio de embeddings de 5.120 dimensiones del modelo de lenguaje DeepSeek-V4.1-Flash, permitiendo entrada de audio nativa en un LLM de texto. El adaptador, de tan solo 36,73M parametros (73,5 MB en BF16), actua como proyector: recibe representaciones acusticas a 12,5 Hz, aplica un apilamiento temporal 2x para reducirlas a 6,25 Hz y las proyecta mediante un MLP de dos capas a la dimension del LLM.

Su relevancia radica en que el backbone DeepSeek-V4.1 (40 capas, FP4/FP8) permanece 100% congelado durante el entrenamiento, lo que garantiza un drift del 0,000% en las capacidades de texto, codigo, razonamiento y vision del modelo base. Ademas, el adaptador es drop-in compatible tanto con la version Abliterated como con el modelo stock de DeepSeek-V4.1-Flash, ya que `embed.weight` es bit-identico. El modelo soporta 8 idiomas (de, en, fr, es, it, nl, pl, pt) y esta orientado a comandos de voz, transcripcion y Q&A directo desde audio sin roundtrip de STT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador MLP sobre codificador de audio Qwen3-ASR-1.7B (audio_tower, 314M) conectado a DeepSeek-V4.1-Flash (40 capas, LLM congelado) |
| Parametros totales | 36,73M (solo el adaptador); el LLM base y el codificador de audio no estan incluidos en el repo del adaptador |
| Parametros activos | No aplica (el adaptador no es MoE; el LLM base es MoE pero no se detalla su configuracion en la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 para el adaptador; el LLM base usa FP4/FP8; no se detallan otras cuantizaciones del adaptador |
| Idiomas soportados | de, en, fr, es, it, nl, pl, pt |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador de 73,5 MB en BF16) |

## Arquitectura y entrenamiento

El adaptador sigue un pipeline de tres etapas. Primero, la forma de onda de audio a 16 kHz pasa por el `audio_tower` congelado de Qwen3-ASR-1.7B (314M parametros, arquitectura AuT), que produce representaciones de dimension 1.024 a 12,5 Hz. Despues, se aplica un apilamiento temporal 2x (sin right-pad si la longitud es impar) que reduce la tasa a 6,25 Hz y duplica la dimension a 2.048. Finalmente, el AudioAligner (36,73M parametros) aplica LayerNorm(2048), Linear(2048→5120), GELU, Linear(5120→5120) y RMSNorm en fp32, calibrado al RMS de `embed.weight` de DeepSeek (0,0831). Se anaden embeddings aprendidos de delimitadores `audio_start` y `audio_end`, y las representaciones se inyectan en el span `<|place_holder_mm_span_0436|>` (ID 129265) del LLM.

El entrenamiento se realizo de extremo a extremo con el backbone DeepSeek-V4.1 100% congelado (`requires_grad=False` en las 40 capas), usando 4x RTX PRO 6000 Blackwell, kernel Triton Grouped-FP4-MoE fusionado y 4-GPU Async 1F1B. Se aplico aumento de datos con audio Bluetooth/AirPods (banda ancha y estrecha) y ruido de sala. El modelo paso por dos fases: Phase 1 (`step_005000`) y Phase 2 Omni (`step_000300`), siendo esta ultima la version v1.0 publicada. La tasa de tokens de audio es de 6,25 Hz, lo que supone aproximadamente 12-15 tokens para un comando de voz de 2 segundos (mas 2 tokens de frontera).

## Capacidades

- Transcripcion de audio a texto (speech-to-text) en 8 idiomas europeos.
- Q&A directo desde audio sin roundtrip de STT: el LLM responde directamente a la entrada de audio.
- Ejecucion de comandos de voz y acciones en vivo (tool/action execution) en DE, EN, FR y NL.
- Code-switching (mezcla de idiomas, p. ej. DE/EN) en comandos de voz.
- Inyeccion de audio nativa en el espacio de embeddings del LLM mediante tokens de marcador de posicion.
- Capacidades heredadas del LLM base DeepSeek-V4.1-Flash: generacion de texto, codigo, razonamiento y vision (no modificadas, drift 0,000%).
- Soporte de tool calling y function calling (heredado del LLM base, no verificado especificamente para la modalidad de audio en la informacion disponible).
- Modo de razonamiento y agentes multi-paso (heredado del LLM base; no se detalla comportamiento especifico con audio).

## Casos de uso

- **Asistentes de voz para escritorio**: el adaptador permite emitir comandos como "abre YouTube en la segunda pantalla" o "activa el modo oscuro en ajustes" con WER del 0,0% en DE y EN, integrándose en aplicaciones de escritorio que ya usen DeepSeek-V4.1-Flash como backend.
- **Automatizacion de acciones por voz**: al soportar ejecucion directa de acciones desde audio (sin STT intermedio), es adecuado para agentes que interpretan ordenes habladas y disparan tool calls en sistemas operativos o aplicaciones.
- **Transcripcion multilingue en tiempo real**: con 6,25 Hz de tasa de tokens de audio, un comando de 2 segundos ocupa unos 12-15 tokens, lo que reduce el coste computacional en pipelines de transcripcion continua en 8 idiomas europeos.
- **Aplicaciones de accesibilidad**: entrada por voz para usuarios con movilidad reducida, con respuestas directas del LLM sin depender de un motor STT separado.
- **Integracion en pipelines existentes de DeepSeek-V4.1**: al ser drop-in compatible y no alterar el backbone (drift 0,000%), se puede anadir capacidad de audio a un despliegue existente sin reentrenar ni degradar las tareas de texto, codigo o vision.
- **Prototipado de interfaces omni**: para desarrolladores que quieran experimentar con entrada de audio nativa en un LLM de 40 capas sin asumir el coste de entrenar un modelo multimodal completo, el adaptador de 73,5 MB es un punto de partida ligero.
- **Comandos con code-switching**: escenarios donde el usuario mezcla idiomas (p. ej. aleman e ingles) en una misma frase, con WER del 2,38% agregado en pruebas zero-shot DE+EN.

## Benchmarks y rendimiento

| Metrica | Phase 1 Final (step_005000) | v1.0 (phase2/step_000300) | Notas |
|---|---|---|---|
| Tamano del adaptador | 73,5 MB (36,73M params) | 73,5 MB (36,73M params) | MLP GELU de 2 capas + RMSNorm + delimitadores aprendidos |
| Drift del LLM DeepSeek-V4.1 | 0,000% | 0,000% | 40 capas congeladas (`requires_grad=False`) |
| Tasa de tokens de audio | 6,25 Hz (stack 2x) | 6,25 Hz (stack 2x) | ~12-15 tokens para comando de 2 s (+2 tokens de frontera) |
| WER zero-shot comandos en vivo (DE+EN) | 2,38% (0,0% EN, 4,55% DE) | 2,38% (0,0% EN, 4,55% DE) | 7/8 comandos exactos no vistos DE/EN |
| Perdida / PPL validacion EU-8 held-out | 0,1905 / 1,210 | 0,2018 / 1,224 | Retiene alineacion acustica |
| PPL por idioma (v1.0) | — | PL 1,088 · ES 1,119 · DE 1,150 · EN 1,192 · PT 1,204 · FR 1,290 · NL 1,299 · IT 1,491 | Validacion held-out |
| Q&A omni hablado y acciones en vivo | Solo transcripcion | Nativo DE/EN/FR/NL | Respuestas directas y ejecucion de acciones desde audio crudo |
| Hardware de entrenamiento | 4x RTX PRO 6000 Blackwell | 4x RTX PRO 6000 Blackwell | Kernel Triton Grouped-FP4-MoE + 4-GPU Async 1F1B |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- **VRAM del adaptador**: 73,5 MB en BF16, despreciable frente al LLM base y al codificador de audio.
- **VRAM total**: depende del LLM base DeepSeek-V4.1-Flash (40 capas, FP4/FP8) y del `audio_tower` de Qwen3-ASR-1.7B (314M parametros). No se detalla la VRAM exacta del modelo base en la informacion disponible.
- **GPU recomendadas**: el entrenamiento se realizo en 4x RTX PRO 6000 Blackwell; para inferencia no se especifican GPU recomendadas. El LLM base en FP4/FP8 sugiere hardware con soporte de precisiones bajas (Blackwell o similar).
- **Consumer GPU**: el adaptador en si cabe en cualquier GPU; el LLM base de 40 capas en FP4/FP8 no se detalla si cabe en GPU de consumo.
- **Opciones de despliegue**: libreria `transformers` (el repo es compatible con endpoints segun los tags). No se mencionan vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- **Latencia y throughput**: no disponibles. Se conoce la tasa de tokens de audio (6,25 Hz), pero no la latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spike-Audio-Adapter-V4.1-Flash | 36,73M (adaptador); LLM base no detallado | No disponible | WER 2,38% (DE+EN), PPL 1,224 EU-8 | Apache 2.0 | Hugging Face (Piecrust) |
| Spike-Omni-V4.1-Flash | Modelo completo: LLM base + audio_tower 629 MB + audio_aligner | No disponible | No disponible en esta ficha | Apache 2.0 (segun repo referenciado) | Hugging Face (Piecrust) |
| Qwen3-ASR-1.7B | 1.700M (audio_tower 314M) | No disponible | No disponible | No disponible en esta ficha | Hugging Face (Qwen) |
| DeepSeek-V4.1-Flash-1214 | No disponible | No disponible | No disponible | No disponible en esta ficha | Hugging Face (deepseek-ai) |

No se dispone de datos suficientes en la informacion proporcionada para una comparativa cuantitativa con alternativas de la misma categoria (adaptadores de audio para LLM).

## Limitaciones y advertencias

- **Dependencia del LLM base**: el adaptador no es un modelo autonomo; requiere cargar DeepSeek-V4.1-Flash (o su version Abliterated) y el `audio_tower` de Qwen3-ASR-1.7B. El repo del adaptador solo contiene 73,5 MB.
- **Idiomas**: el soporte nativo de Q&A omni y acciones en vivo se limita a DE, EN, FR y NL segun la model card; la transcripcion cubre 8 idiomas, pero el rendimiento en IT es notablemente peor (PPL 1,491 frente a 1,088 en PL).
- **Riesgo de alucinacion**: no se documenta en la informacion disponible; al heredar el LLM base, los riesgos de alucinacion de DeepSeek-V4.1-Flash aplican a las respuestas generadas.
- **Sesgos**: no se documentan sesgos conocidos en la informacion disponible.
- **Contexto**: la longitud de contexto del LLM base no se detalla; la tasa de 6,25 Hz de tokens de audio implica que audios largos consumen contexto proporcionalmente.
- **Licencia**: Apache 2.0 para el adaptador; deben verificarse las licencias del LLM base (DeepSeek-V4.1-Flash) y del codificador (Qwen3-ASR-1.7B) para uso comercial en produccion, ya que no se detallan en esta ficha.
- **Entrenamiento acustico**: el adaptador se entreno con aumento de audio Bluetooth/AirPods y ruido de sala; el rendimiento fuera de esas condiciones no esta documentado.
- **Version Abliterated**: el modelo base por defecto es la version Abliterated, que puede tener comportamiento alterado respecto al stock; el adaptador es compatible con ambos, pero no se detallan diferencias de rendimiento.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Piecrust/Spike-Audio-Adapter-V4.1-Flash
- Modelo base Abliterated: https://huggingface.co/Piecrust/DeepSeek-V4.1-Flash-1214-Abliterated
- Modelo base stock: https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1214
- Codificador de audio: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
- Modelo Omni completo: https://huggingface.co/Piecrust/Spike-Omni-V4.1-Flash
- Coleccion Spike Omni & Audio: https://huggingface.co/collections/Piecrust/spike-omni-and-audio-6b22b08654927132396d5678
