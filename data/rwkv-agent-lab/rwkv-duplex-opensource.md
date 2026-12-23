# RWKV-Agent-Lab/RWKV-Duplex-OpenSource

## Resumen

RWKV-Duplex-OpenSource es un paquete de pesos de inferencia para un asistente de voz chino en modo full-duplex, publicado por RWKV-Agent-Lab. Combina un backbone RWKV-7 de 1,5B (variante Puff v2, cuantizado en W8A16), un codificador acústico continuo SenseVoice-Small y un TTS en streaming Qwen3-TTS-12Hz-0.6B-Anime8 con 8 voces. La propuesta técnica es "Pure Zero-ASR": se elimina por completo la etapa de reconocimiento automático de voz (0 % CTC ASR) y se pasa del audio de entrada a la respuesta hablada mediante estados internos del backbone.

El modelo resuelve el problema de construir un asistente de voz conversacional de baja latencia sin encadenar ASR → LLM → TTS de forma tradicional. La arquitectura mantiene cinco estados internos (entre ellos `S_ctrl`, `S_content` y `S_confirmed`) que gestionan el control de turno, la proyección de contenido y la confirmación, lo que permite escuchar y responder de forma simultánea. Todo el conjunto ocupa unos 4,42 GiB de descarga y unos 5,0 GiB de VRAM, por lo que cabe en GPUs de consumo de 8 GB.

Es relevante ahora porque demuestra un pipeline de voz extremo a extremo con pesos abiertos bajo licencia Apache-2.0, latencias de primer audio por debajo de 500 ms y decodificación de 218-355 tok/s, con soporte de cambio de voz instantáneo entre 8 hablantes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | RWKV-7 (backbone lineal recurrente) + codificador acústico SenseVoice-Small (SAN-M, 70 capas) + TTS Qwen3-TTS-12Hz-0.6B |
| Parametros totales | 1,5B (backbone RWKV-7 Puff v2) + 0,6B (TTS) + SenseVoice-Small; total no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (formato `.rwkvq`) en el backbone; pesos en safetensors para el resto |
| Idiomas soportados | zh (chino) |
| Licencia | Apache-2.0 |
| Formato de pesos | `.rwkvq`, `.safetensors`, `.pth` |

## Arquitectura y entrenamiento

El sistema se compone de tres bloques. El backbone es RWKV-7 1,5B Puff v2 cuantizado en W8A16, que actúa como modelo compartido para los estados `S_ctrl` (controlador full-duplex), `S_content` (proyección de contenido) y `S_confirmed` (confirmación). El controlador `S_ctrl` usa 24 características LFR más 8 dimensiones de prosodia/F0 y un esquema de cinco estados. El codificador acústico es SenseVoice-Small, un SAN-M de 70 capas que opera a 12,5 Hz y produce representaciones continuas; explícitamente no se utiliza su cabeza CTC de ASR. La salida de voz la genera Qwen3-TTS-12Hz-0.6B-Anime8, un TTS en streaming a 24 kHz con tokenizador de habla a 12 Hz y 8 voces integradas.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO. La innovación destacable es el enfoque "Zero-ASR": en lugar de transcribir el audio a texto, el modelo proyecta directamente la información acústica continua al espacio del backbone RWKV-7, manteniendo estados separados para control de turno, contenido y confirmación. Esto habilita el funcionamiento full-duplex (escucha y habla simultáneas) y reduce la latencia del pipeline al eliminar la etapa de ASR intermedia.

## Capacidades

- Asistente de voz full-duplex en chino: procesa audio de entrada y genera audio de salida de forma simultánea.
- Pipeline speech-to-speech sin etapa de ASR (Zero-ASR).
- Control de turno mediante estados internos (`S_ctrl`, `S_content`, `S_confirmed`).
- Síntesis de voz en streaming a 24 kHz con 8 voces integradas (`march7th`, `furina`, `firefly`, `kafka`, `silverwolf`, `zhongli`, `danheng`, `aventurine`).
- Cambio de hablante instantáneo (0,006 ms).
- Codificación acústica continua a 12,5 Hz con SenseVoice-Small.
- No se indica soporte de tool calling, function calling, agentes multi-paso, visión ni matemáticas en la información disponible.

## Casos de uso

- Asistente de voz en tiempo real para aplicaciones de escritorio o embebidas: el modelo mantiene estados internos de control de turno que permiten interrumpir y responder de forma simultánea, con TTFA de 376-458 ms, adecuado para interfaces conversacionales de baja latencia.
- Atención al cliente automatizada en chino: al operar full-duplex y sin ASR intermedio, puede gestionar conversaciones habladas con respuesta inmediata y cambiar entre 8 voces según el perfil de marca o el agente asignado.
- Integración en GPU de consumo para prototipos de voz: con ~5 GiB de VRAM cabe en tarjetas de 8 GB, lo que permite desplegar el asistente completo en equipos de desarrollo sin infraestructura de servidor.
- Sistemas de kiosco o terminal de voz: el pipeline extremo a extremo con pesos abiertos (Apache-2.0) facilita el despliegue en dispositivos con GPU dedicada para interacción hablada en chino.
- Investigación en modelos full-duplex: los pesos permiten reproducir y evaluar el enfoque Zero-ASR frente a pipelines ASR+LLM+TTS clásicos, con métricas publicadas de latencia y throughput (218-355 tok/s).
- Generación de voz con múltiples personajes: el TTS Anime8 con 8 hablantes y CER del 0,50 % sirve para aplicaciones de narración o doblaje en chino con cambio de voz instantáneo.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| VRAM total | ~4,8-5,4 GiB (`duplex_v4_cli` ~2,5 GiB + TTS ~2,1-2,3 GiB) |
| Latencia paso `S_ctrl` | 9,6-11,4 ms |
| TTFS (primera frase) | 188-203 ms |
| TTFA (primer audio) | 376-458 ms |
| Throughput de decodificación | 218-355 tok/s |
| ECAPA Top-1 (8 hablantes) | 100 % |
| CER del TTS | 0,50 % |
| Cambio de hablante | 0,006 ms |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: ~4,8-5,4 GiB en total (~2,5 GiB para el CLI duplex y ~2,1-2,3 GiB para el TTS).
- Cabe en GPUs de consumo de 8 GB.
- GPU recomendadas: no disponible de forma explícita; el repositorio menciona C++/HIP/CUDA, por lo que se contemplan GPUs AMD (HIP) y NVIDIA (CUDA).
- Opciones de despliegue: el repositorio GitHub `w1c2j3/RWKV-Duplex` incluye el CLI `duplex_v4_cli`; no se indican integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: TTFA 376-458 ms, TTFS 188-203 ms, 218-355 tok/s en GPU en reposo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| RWKV-Duplex-OpenSource | 1,5B + 0,6B TTS + SenseVoice-Small | no disponible | Full-duplex Zero-ASR (chino) | Apache-2.0 | Hugging Face + GitHub |
| Pipelines ASR + LLM + TTS clásicos | variable | variable | Encadenado en tres etapas | variable | Múltiple |
| Modelos de voz full-duplex propietarios | no disponible | no disponible | Full-duplex | Propietaria | APIs cerradas |

No se dispone de datos comparativos de benchmarks frente a alternativas concretas en la información proporcionada.

## Limitaciones y advertencias

- Solo soporta chino (`zh`); no se indica cobertura multilingüe.
- El paquete contiene únicamente pesos de inferencia en producción, sin datasets de entrenamiento ni checkpoints heredados, lo que limita la reproducibilidad del entrenamiento.
- No se dispone de información sobre sesgos, tasas de alucinación ni evaluación de seguridad.
- La longitud de contexto no está especificada, lo que dificulta planificar conversaciones de larga duración.
- El TTS está limitado a 8 voces predefinidas; no se indica clonación de voz arbitraria.
- Requiere GPU con soporte CUDA o HIP; no se mencionan rutas de ejecución en CPU.
- La licencia Apache-2.0 permite uso comercial, pero las dependencias (SenseVoice-Small, Qwen3-TTS) pueden tener condiciones propias que conviene verificar.

## Enlaces

- Hugging Face: https://huggingface.co/RWKV-Agent-Lab/RWKV-Duplex-OpenSource
- GitHub: https://github.com/w1c2j3/RWKV-Duplex
