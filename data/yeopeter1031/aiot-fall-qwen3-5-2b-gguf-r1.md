# yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r1

## Resumen

El modelo `yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r1` es una cuantización GGUF Q4_K_M de un ajuste fino LoRA sobre Qwen3.5-2B, publicada por el usuario yeopeter1031 como artefacto de investigación para un proyecto de diálogo de comprobación de caídas (fall-check-in) en coreano. El modelo recibe como entrada un estado de sensor observado, la pregunta de un dispositivo y el historial de transcripciones ASR en formato de texto, y produce como salida una cadena de evidencia, una llamada propuesta y una ruta de siguiente pregunta.

Se trata de un artefacto muy específico y de alcance estrecho: no es un detector de caídas ni un sistema de decisión de emergencias validado, sino un componente conversacional que genera predicciones de llamada en formato JSON estructurado. El autor lo publica con fines de reproducibilidad, incluyendo scripts de fusión, sumas de verificación SHA-256 y una prueba de humo (smoke test) reproducible sobre llama.cpp.

Con 1.942.653.248 parámetros (aproximadamente 1,94 mil millones) en el modelo base, el GGUF resultante ocupa 1.312.164.192 bytes y está empaquetado para ejecución en CPU mediante llama.cpp. Su relevancia actual es limitada fuera del nicho de investigación IoT/asistencia, pero resulta útil como ejemplo de pipeline completo de ajuste fino LoRA, fusión, conversión a GGUF y cuantización reproducible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5), ajustado con LoRA de rango 16 en 186 matrices de lenguaje |
| Parámetros totales | 1.942.653.248 (modelo base Qwen3.5-2B) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (configurado en el smoke test con `-c 2048`); contexto nativo del base no disponible |
| Tipos de cuantización | Q4_K_M (único publicado); BF16 disponible solo en el proceso de reconstrucción |
| Idiomas soportados | Coreano (`ko`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); adaptador LoRA original en safetensors |
| Tamaño del artefacto | 1.312.164.192 bytes (1,3 GB) |
| SHA-256 | `24f8ce0e390c0c254616579b3aaf0fefd1f33f734e15f43a898f3280bd4dcbad` |
| Librería | llama.cpp (build b10000, commit `47a39665`) |
| Modelo base | Qwen/Qwen3.5-2B (revisión `15852e8c`) |
| Adaptador origen | yeopeter1031/aiot-fall-qwen3.5-2b-lora-r1 (revisión `acd4d0a7`, paso 592) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un transformer decoder-only de aproximadamente 1,94 mil millones de parámetros. Sobre él se aplicó un ajuste fino con LoRA de rango 16 que modifica 186 matrices de lenguaje; cada matriz cambió tras el redondeo a BF16, según indica la model card. El adaptador final corresponde al paso 592 del entrenamiento y se fusionó con los pesos base mediante el script `merge.py`, que verifica los hashes de ambos pesos fuente y rechaza tensores del adaptador no utilizados.

La conversión a GGUF se realizó con `convert_hf_to_gguf.py` en tipo BF16 y posteriormente se cuantizó a Q4_K_M con `llama-quantize` usando 3 hilos, sin matriz de importancia (importance matrix). El pipeline está completamente documentado y es reproducible: se fijan las revisiones exactas del modelo base, del adaptador y de llama.cpp (build b10000). No se dispone de información sobre el volumen de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO; la model card no los detalla. La innovación técnica destacable es la reproducibilidad byte a byte del artefacto mediante SHA-256, aunque el propio autor advierte que distintas bibliotecas matemáticas, CPUs o flags de compilación pueden producir un checksum de reconstrucción diferente.

## Capacidades

- Generación de texto conversacional en coreano orientada a diálogo de comprobación de caídas.
- Salida estructurada en JSON compacto con tres campos: cadena de evidencia, llamada propuesta y ruta de siguiente pregunta.
- Procesamiento de historial de transcripciones ASR como entrada de texto.
- Interpretación de estados de sensor y preguntas de dispositivo en formato textual.
- Generación con decodificación greedy y sin gramática ni herramientas (según el smoke test).
- Soporte de etiquetas think con prefijo vacío y cerrado, según los delimitadores de chat upstream.
- Capacidad multilingüe limitada al coreano; no se documentan otras lenguas.
- No soporta tool calling, function calling, agentes multi-paso, visión ni audio de forma nativa en este artefacto.

## Casos de uso

- Investigación en diálogo de asistencia a personas mayores: el modelo genera rutas de siguiente pregunta y llamadas propuestas a partir de estados de sensor y transcripciones, útil para estudiar protocolos de check-in sin desplegar infraestructura de audio.
- Reproducción de experimentos de ajuste fino LoRA: sirve como referencia completa de pipeline (fusión, conversión a GGUF, cuantización Q4_K_M) para investigadores que quieran replicar el proceso con sus propios adaptadores.
- Prototipado de agentes IoT en CPU: al ejecutarse con `llama-server -ngl 0` en 3 hilos, permite validar lógica de enrutamiento conversacional en dispositivos sin GPU, como una Jetson o un mini-PC.
- Evaluación de salidas estructuradas: el formato JSON compacto con evidencia, llamada y ruta facilita la integración en sistemas de validación sintáctica y pruebas de consistencia.
- Docencia y demostraciones de cuantización: el artefacto ilustra el impacto de Q4_K_M sobre un modelo de ~2B y permite comparar salidas BF16 frente a cuantizadas en un entorno controlado.
- Investigación en ASR + LLM: el modelo consume historial de transcripciones y puede emplearse para estudiar la robustez frente a errores de reconocimiento de voz en dominios de emergencia.
- Base para experimentos de seguridad en IA aplicada a salud: al no ser un detector ni un sistema de decisión validado, resulta adecuado para analizar riesgos de alucinación en contextos sensibles sin exponer a usuarios reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que las puntuaciones de validación del adaptador origen no son puntuaciones del modelo cuantizado, y que el rendimiento en Jetson, el comportamiento real con sensores y audio, y la seguridad en campo no se han probado.

## Requisitos de hardware

- VRAM estimada para inferencia: no requiere GPU; el smoke test se ejecuta con `-ngl 0` (todo en CPU).
- RAM estimada: en torno a 1,5-2 GB para cargar el GGUF Q4_K_M de 1,3 GB más overhead de contexto (2048 tokens).
- GPU recomendadas: no disponibles ni necesarias; cualquier GPU con al menos 2 GB de VRAM podría alojar el modelo si se habilita offload, aunque no se documenta.
- Cabe en GPU de consumo: sí, en cualquier GPU con 2 GB o más de VRAM (GTX 1050, RTX 3050, etc.), aunque el autor solo valida ejecución en CPU.
- Opciones de despliegue: `llama-server` de llama.cpp build b10000 (pinneado); compatible con endpoints; también debería funcionar con `llama-cli`, Ollama u otros runtimes GGUF, aunque no se valida en la model card.
- Latencia y throughput: no disponibles. El smoke test usa generación greedy con 160 tokens nuevos, 3 hilos y contexto de 2048, pero no se publican tiempos.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r1 | ~1,94 B | 2048 (configurado) | ko | Apache-2.0 | GGUF Q4_K_M | Ajuste LoRA específico para diálogo de caídas |
| Qwen/Qwen3.5-2B | ~1,94 B | No disponible | Multilingüe | Apache-2.0 | Safetensors | Modelo base sin ajuste; capacidades generales |
| yeopeter1031/aiot-fall-qwen3.5-2b-lora-r1 | ~1,94 B (base) + LoRA r16 | No disponible | ko | Apache-2.0 | Safetensors (adaptador) | Adaptador origen en paso 592, sin cuantizar |

La comparativa con alternativas de la misma categoría (modelos de ~2B para diálogo estructurado) no está disponible en la información proporcionada. El artefacto es un derivado directo de Qwen3.5-2B, por lo que su comparación más directa es con el propio modelo base y con el adaptador LoRA del que proviene.

## Limitaciones y advertencias

- No es un detector de caídas ni un sistema de decisión de emergencias validado; las llamadas generadas son predicciones, no acciones a ejecutar.
- El rendimiento en campo con sensores y audio reales no se ha probado.
- El rendimiento en Jetson no se ha medido.
- Las puntuaciones de validación del adaptador origen no son aplicables al modelo cuantizado.
- El smoke test se limita a dos entradas sintéticas en CPU; no constituye una evaluación held-out.
- Riesgo de alucinación en la cadena de evidencia y en la llamada propuesta, especialmente fuera del dominio coreano de check-in.
- Idioma limitado al coreano; no se documenta soporte multilingüe.
- Contexto configurado de 2048 tokens; insuficiente para historiales ASR largos.
- Sin soporte de tool calling ni gramáticas en la validación publicada.
- La licencia Apache-2.0 permite uso comercial, pero el autor no garantiza idoneidad para producción en contextos de salud o emergencias.
- La reconstrucción puede producir checksums distintos según entorno; solo el artefacto publicado tiene el SHA-256 indicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeopeter1031/aiot-fall-qwen3.5-2b-gguf-r1
- Modelo base Qwen3.5-2B (revisión fijada): https://huggingface.co/Qwen/Qwen3.5-2B/tree/15852e8c16360a2fea060d615a32b45270f8a8fc
- Adaptador LoRA origen (revisión fijada): https://huggingface.co/yeopeter1031/aiot-fall-qwen3.5-2b-lora-r1/tree/acd4d0a750731a600386d27c3969deb789dc6f1e
- llama.cpp build b10000 (commit fijado): https://github.com/ggml-org/llama.cpp/tree/47a39665e7081dc482feec169961acc09750a5c4
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
