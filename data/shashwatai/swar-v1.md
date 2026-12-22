# shashwatai/Swar-V1

## Resumen

Swar-V1 es un normalizador de texto Hinglish (hindi escrito con alfabeto latino) a script mixto, afinado a partir de Qwen/Qwen3.5-0.8B mediante LoRA all-linear y GRPO, y empaquetado junto con el modelo acústico Kokoro-82M en un estudio de voz local. Resuelve un problema concreto de los sistemas TTS para hindi e inglés: el texto Hinglish crudo contiene mezclas de alfabetos, homógrafos ambiguos y préstamos del inglés que degradan la síntesis, y el normalizador convierte esa entrada en una representación limpia en devanagari y latín que Kokoro puede pronunciar correctamente.

El modelo tiene 752.393.024 parámetros (aproximadamente 0,75B), se distribuye bajo licencia Apache-2.0 y soporta hindi e inglés. Su relevancia actual radica en que demuestra que un modelo pequeño (sub-1B) puede actuar como componente de preprocesado especializado en una pipeline TTS, con mejoras medibles de inteligibilidad (CER del 24,64 % al 11,94 % en la evaluación del autor) frente a enviar el texto crudo al sintetizador, y con despliegue local vía GGUF y Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3.5 text), afinado con LoRA all-linear + GRPO |
| Parametros totales | 752.393.024 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q8_0 (~850 MB) y Q4_K_M (~500 MB); pesos completos en safetensors |
| Idiomas soportados | hi, en (y Hinglish como registro mixto) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

Swar-V1 parte de Qwen/Qwen3.5-0.8B, un transformer decoder-only de 0,75B parámetros, y se afina con LoRA all-linear seguido de GRPO (Group Relative Policy Optimization). El objetivo de entrenamiento es la normalización de texto Hinglish a script mixto: conversión de préstamos del inglés, resolución de homógrafos (`main`, `pass`, etc.), normalización de puntuación y nukta, y pureza de script sin mezcla intra-palabra. La model card documenta una ablación sobre 300 frases no vistas que compara el modelo base, el modelo solo con SFT y el modelo con SFT + GRPO.

El sistema completo no es solo el normalizador: el estudio local integra el normalizador con Kokoro-82M (hexgrad/Kokoro-82M, Apache-2.0), el modelo acústico que genera el audio. La pipeline admite dos modos de G2P (single-G2P y dual-G2P) y voces curadas para Hinglish/hindi (`hf_alpha`, `hf_beta`, `hm_omega`, `hm_psi`) e inglés (`af_heart`, `am_michael`).

## Capacidades

- Normalización de texto Hinglish a script mixto (devanagari + latín) para TTS.
- Resolución de homógrafos y normalización de puntuación y nukta.
- Pureza de script: 100 % sin mezcla intra-palabra según la evaluación del autor.
- Generación de texto en hindi e inglés (heredada del modelo base Qwen3.5-0.8B).
- Integración con Kokoro-82M para síntesis de voz local en Hinglish, hindi e inglés.
- Despliegue local vía GGUF y Ollama, con Modelfile incluido.
- Soporte de dos modos de G2P (single y dual) en la pipeline TTS.
- No se documenta soporte explícito de tool calling, agentes o visión en la información disponible.

## Casos de uso

- Síntesis de voz local para asistentes en Hinglish: el normalizador convierte la entrada mixta en texto pronunciable y Kokoro-82M genera el audio sin depender de servicios en la nube, con un RTF de 0,031-0,033 según la evaluación del autor.
- Atención al cliente en hindi/inglés: la pipeline puede leer respuestas generadas por un LLM en Hinglish con inteligibilidad mejorada (CER del 11,94 % frente al 24,64 % del texto crudo), reduciendo errores de pronunciación de préstamos del inglés.
- Locución de contenidos educativos o informativos: normalización de homógrafos y puntuación para que la síntesis respete pausas y pronunciación correcta en frases con términos ingleses embebidos en hindi.
- Integración en pipelines de accesibilidad: conversión de texto a voz en dispositivos con poca RAM mediante GGUF Q4_K_M (~500 MB) y Ollama, para lectores de pantalla o avisos hablados.
- Prototipado de estudios de voz: el paquete incluye lanzadores para Windows, Mac y Linux que crean un entorno Python 3.12 aislado con `uv`, útil para evaluar voces y modos G2P sin configurar dependencias manualmente.
- Evaluación reproducible de TTS: el repositorio incluye 30 frases de test, script de reproducción y métricas (CER, WER, UTMOS, PESQ, RTF) para comparar configuraciones locales frente a gTTS y Edge-TTS.
- Preprocesado para otros TTS: el normalizador puede usarse como etapa independiente antes de cualquier sintetizador que consuma hindi/inglés, no solo Kokoro.

## Benchmarks y rendimiento

Evaluación end-to-end sobre 30 frases Hinglish no vistas (ASR: whisper-large-v3-turbo; UTMOS como proxy de naturalidad; SQUIM PESQ; RTF):

| Sistema | Tipo | CER | WER | Eng Recall | UTMOS | PESQ | RTF |
|---|---|---:|---:|---:|---:|---:|---:|
| Raw Hinglish -> Kokoro-82M | Local | 24,64 % | 66,76 % | 50,0 % | 4,38 | 3,88 | 0,043 |
| Swar-V1 -> Kokoro-82M (Single-G2P) | Local | 11,94 % | 31,55 % | 54,2 % | 4,40 | 3,94 | 0,031 |
| Swar-V1 -> Kokoro-82M (Dual-G2P) | Local | 12,16 % | 31,83 % | 55,8 % | 4,40 | 3,92 | 0,033 |
| Raw Hinglish -> Google gTTS | Cloud | 11,83 % | 33,24 % | 53,3 % | 4,24 | 3,80 | 0,077 |
| Swar-V1 -> Google gTTS | Cloud | 10,44 % | 30,70 % | 58,3 % | 4,25 | 3,83 | 0,076 |
| Raw Hinglish -> MS Edge-TTS | Cloud | 12,64 % | 36,62 % | 50,0 % | 3,80 | 3,68 | 0,285 |
| Swar-V1 -> MS Edge-TTS | Cloud | 11,83 % | 34,08 % | 50,0 % | 3,78 | 3,68 | 0,265 |

Ablación del normalizador sobre 300 frases no vistas:

| Métrica | Base Qwen3.5-0.8B | SFT Only | Swar-V1 (SFT + GRPO) |
|---|---:|---:|---:|
| TTS Exact Match | — | 78,00 % | 78,67 % |
| Strict Exact Match | 1,33 % | 53,00 % | 53,00 % |
| Word-Level Accuracy | 34,77 % | 88,87 % | 88,91 % |
| Homograph Exact Match | 2,50 % | 46,25 % | 50,00 % |
| Script Purity | 96,67 % | 100,00 % | 100,00 % |

## Requisitos de hardware

- VRAM estimada para el normalizador: inferior a 2 GB en fp16 (0,75B parámetros); aproximadamente 850 MB con GGUF Q8_0 y 500 MB con Q4_K_M.
- El sistema completo requiere además Kokoro-82M (descargado en tiempo de ejecución), de tamaño reducido.
- Cabe en GPU de consumo: cualquier GPU con 4 GB o más de VRAM puede ejecutar el normalizador; en CPU funciona con los GGUF indicados (Q8_0 recomendado para Metal en Mac y CPU en Windows/Linux, Q4_K_M para portátiles con poca RAM).
- Opciones de despliegue: transformers, llama.cpp/GGUF y Ollama (Modelfile incluido: `ollama create swar-v1 -f Modelfile`).
- Throughput: RTF de 0,031-0,033 en la pipeline local Swar-V1 + Kokoro-82M según la evaluación del autor (menor es mejor); no se detalla la GPU empleada en la medición.
- Dependencias del sistema: `espeak-ng` para audio en hindi; el lanzador crea un entorno Python 3.12 aislado con `uv` (requerido por `kokoro>=0.9.4`).

## Comparativa con modelos similares

No se dispone de comparativas directas con otros normalizadores Hinglish en la información proporcionada. Como referencia del componente acústico y de los sistemas evaluados en la model card:

| Sistema | Tipo | CER (Hinglish) | Licencia | Despliegue |
|---|---|---:|---|---|
| Swar-V1 + Kokoro-82M | Local | 11,94 % (Single-G2P) | Apache-2.0 | Local (transformers, GGUF, Ollama) |
| Kokoro-82M sin normalizar | Local | 24,64 % | Apache-2.0 | Local |
| Google gTTS | Cloud | 11,83 % (30,70 % con Swar-V1) | Servicio propietario | API en la nube |
| MS Edge-TTS | Cloud | 12,64 % (34,08 % con Swar-V1) | Servicio propietario | API en la nube |

## Limitaciones y advertencias

- UTMOS está entrenado en habla inglesa y solo sirve como proxy de naturalidad acústica; no es una medida específica de calidad en hindi.
- El modelo está especializado en Hinglish/hindi/inglés; no se documenta rendimiento en otros idiomas.
- La evaluación se limita a 30 frases (audio) y 300 frases (normalizador); el tamaño de muestra es reducido y procede del propio autor.
- Riesgo de alucinación o normalización incorrecta en homógrafos no cubiertos: el Homograph Exact Match es del 50,00 %, lo que implica que la mitad de los casos de homógrafos no se resuelven exactamente.
- Strict Exact Match del 53,00 %: casi la mitad de las salidas no coinciden carácter a carácter con la referencia estricta.
- Licencia Apache-2.0 permite uso comercial, pero debe verificarse el cumplimiento de las licencias de Kokoro-82M y de las dependencias (espeak-ng, kokoro) en producción.
- La longitud de contexto del normalizador no está documentada; para entradas muy largas conviene trocear el texto.
- El pipeline depende de `espeak-ng` instalado en el sistema para el audio en hindi; su ausencia provoca fallos de pronunciación.
- Los lanzadores exigen Python 3.12 aislado vía `uv`; entornos con Python 3.13/3.14 del sistema no son compatibles directamente con `kokoro>=0.9.4`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shashwatai/Swar-V1
- Informe de benchmarks: https://huggingface.co/shashwatai/Swar-V1/blob/main/benchmarks/BENCHMARK_REPORT.md
- Frases de evaluación: https://huggingface.co/shashwatai/Swar-V1/blob/main/benchmarks/eval_30_sentences.json
- Script de reproducción: https://huggingface.co/shashwatai/Swar-V1/blob/main/benchmarks/reproduce_benchmark.py
- Dataset: https://huggingface.co/datasets/shashwatai/Swar-V1-Dataset
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Modelo acústico: https://huggingface.co/hexgrad/Kokoro-82M
- Lanzador Windows: https://huggingface.co/shashwatai/Swar-V1/resolve/main/run_windows.bat
- Lanzador Mac/Linux: https://huggingface.co/shashwatai/Swar-V1/resolve/main/run_mac_linux.sh
- Pesos GGUF: `gguf/swar-v1-q8_0.gguf`, `gguf/swar-v1-q4_k_m.gguf` y `gguf/Modelfile` en el repositorio del modelo
