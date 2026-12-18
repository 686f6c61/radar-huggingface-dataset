# shashwatai/Swar-V1

## Resumen

Swar-V1 es un modelo de normalización de texto derivado de Qwen3.5-0.8B, desarrollado por el usuario shashwatai y publicado en Hugging Face bajo licencia Apache 2.0. Su propósito específico es convertir texto en *Hinglish* romanizado (hindi escrito con alfabeto latino) a texto en escritura mixta: las palabras hindi/urdu se transcriben a devanagari correcto mientras que los términos ingleses, acrónimos y palabras técnicas se mantienen en su grafía latina exacta. Está diseñado como paso previo a pipelines de texto-a-voz (TTS) como Kokoro-82M, donde una escritura mixta limpia mejora la pronunciación.

El modelo parte de la arquitectura híbrida Gated DeltaNet de Qwen3.5-0.8B, con aproximadamente 752 millones de parámetros. Se ha afinado en dos fases: primero con LoRA all-linear (SFT) sobre unos 20.400 pares Hinglish–escritura mixta, y después con RLVR mediante GRPO para optimizar pureza de escritura, preservación de palabras inglesas y desambiguación de homógrafos. Es relevante porque aborda un problema muy concreto y poco cubierto: la normalización fiable de texto mixto hindi-inglés para síntesis de voz en contextos indios.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida Gated DeltaNet (Qwen3.5) |
| Parámetros totales | 752.393.024 (~752M) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF (q8_0 incluido en el repo); safetensors en fp16 |
| Idiomas soportados | hi, en (entrada en Hinglish romanizado) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Swar-V1 hereda la arquitectura híbrida Gated DeltaNet de Qwen3.5-0.8B, que combina mecanismos de atención lineal con capas de tipo FFN. El entrenamiento se realizó en dos etapas sobre un conjunto de datos curado de aproximadamente 20,4k pares Hinglish → escritura mixta (unos 19,6k de entrenamiento, 500 de validación y 300 de test no visto, incluyendo 80 casos de homógrafos).

La primera etapa consistió en un ajuste supervisado (SFT) con LoRA all-linear (r=64, alpha=128) que cubre las capas Gated DeltaNet, atención y FFN, usando enmascaramiento de pérdida solo en la parte de completado. La segunda etapa aplicó RLVR mediante GRPO con una recompensa verificable en Python que premia la pureza de escritura (sin mezcla intra-palabra), la preservación exacta de palabras inglesas y la desambiguación de homógrafos como *main* o *pass*. El autor reporta 0 regresiones en el conjunto de test reservado tras la etapa de RL.

## Capacidades

- Normalización de texto Hinglish romanizado a escritura mixta devanagari/latina.
- Preservación exacta de palabras inglesas, términos técnicos y acrónimos en grafía latina.
- Desambiguación de homógrafos (por ejemplo, distinguir usos de *main*, *pass*).
- Generación de texto condicionada por prompt de sistema (formato chat).
- Salida limpia apta para pipelines TTS (puntuación y nukta normalizados).
- Soporte de inferencia en CPU mediante GGUF y Ollama.
- No dispone de tool calling, visión, audio ni modo de razonamiento extendido (el autor recomienda `enable_thinking=False`).

## Casos de uso

- Preprocesado para TTS en hindi/inglés: el modelo convierte entradas Hinglish como "Bhai mera wifi disconnect ho gaya" en escritura mixta correcta antes de pasarla a un sintetizador como Kokoro-82M, mejorando la pronunciación de palabras hindi sin perder los términos ingleses.
- Atención al cliente por voz en India: normalizar las transcripciones de entrada (procedentes de ASR que suele devolver Hinglish romanizado) antes de generar la respuesta hablada, manteniendo nombres de producto y siglas en su forma original.
- Subtitulado y doblaje automático: preparar guiones con mezcla hindi-inglés para locución sintética con pronunciación coherente de ambos idiomas.
- Asistentes conversacionales multilingües: integrar el modelo como módulo de normalización entre el ASR y el TTS en asistentes que operan en contextos urbanos indios donde el habla mezcla hindi e inglés.
- Generación de contenido educativo en hindi: convertir apuntes o transcripciones romanizadas a devanagari limpio para materiales de lectura o audio.
- Normalización de datos para entrenamiento: limpiar corpus de conversaciones Hinglish antes de usarlos en el entrenamiento de otros modelos o para anonimizar y estandarizar datasets.
- Despliegue en dispositivos de borde: al ser un modelo de 752M con versión GGUF q8_0, puede ejecutarse en CPU o en hardware modesto para normalización local sin depender de la nube.

## Benchmarks y rendimiento

Resultados publicados por el autor sobre 300 frases no vistas (N = 300):

| Métrica | Base (Qwen3.5-0.8B) | SFT Only | Swar-V1 (SFT + GRPO) |
|---|---:|---:|---:|
| TTS Exact Match (puntuación/nukta normalizados) | — | 78,00% | 78,67% |
| Strict Exact Match | 1,33% | 53,00% | 53,00% |
| Word-Level Accuracy | 34,77% | 88,87% | 88,91% |
| Homograph Exact Match (main/pass/etc.) | 2,50% | 46,25% | 50,00% |
| Script Purity (sin mezcla intra-palabra) | 96,67% | 100,00% | 100,00% |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 1,5 GB para los pesos (752M parámetros) más overhead de activaciones y contexto.
- VRAM estimada en GGUF q8_0: en torno a 0,8–1 GB, apto para CPU.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM (RTX 3060, RTX 4060, RTX 4090); también funciona en CPU.
- Cabe en GPU consumer sin problema por su tamaño reducido.
- Opciones de despliegue: transformers (safetensors), llama.cpp/Ollama (GGUF q8_0 incluido), y potencialmente vLLM/TGI aunque no se documentan en la model card.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Swar-V1 | ~752M | no disponible | Normalización Hinglish → escritura mixta para TTS | Apache 2.0 | Hugging Face (safetensors + GGUF) |
| Qwen3.5-0.8B (base) | ~752M | no disponible | Modelo generalista de texto | Apache 2.0 | Hugging Face |
| Kokoro-82M | ~82M | no disponible | TTS (consumidor del texto normalizado) | Apache 2.0 | Hugging Face |

No se dispone de otros modelos comparables directamente especializados en normalización Hinglish para TTS en la información proporcionada.

## Limitaciones y advertencias

- Modelo muy especializado: fuera de la tarea de normalización Hinglish → escritura mixta su rendimiento puede degradarse respecto al modelo base.
- Riesgo de alucinación en entradas ambiguas o fuera de dominio; el autor reporta un 53% de exact match estricto, lo que implica errores frecuentes a nivel de frase completa.
- Limitado a hindi/inglés; no cubre otros idiomas indios ni variantes regionales.
- La desambiguación de homógrafos alcanza el 50% de exact match, por lo que persisten errores en casos ambiguos.
- Requiere un prompt de sistema específico para funcionar correctamente; sin él, la salida puede no seguir el formato esperado.
- No se documenta la longitud de contexto soportada; entradas muy largas pueden truncarse o degradar la calidad.
- Licencia Apache 2.0 permite uso comercial, pero el modelo se distribuye sin garantías y con 0 descargas/0 likes en el momento de la consulta, lo que indica ausencia de validación comunitaria.
- Recomendado usar `enable_thinking=False` en la generación; el modo de razonamiento no está optimizado para esta tarea.

## Enlaces

- Hugging Face: https://huggingface.co/shashwatai/Swar-V1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio GGUF incluido en el propio repo: `gguf/swar-v1-q8_0.gguf` y `gguf/Modelfile`
