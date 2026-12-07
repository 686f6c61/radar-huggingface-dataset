# sentiuminc/holler-0.6b

## Resumen

Holler 0.6B es un modelo de síntesis de voz (text-to-speech) en inglés americano desarrollado por sentiuminc, consistente en un ajuste fino de Qwen3-TTS 0.6B (variante de 12 Hz) que añade seis voces predefinidas y un motor de inferencia optimizado para Apple Silicon. El modelo se distribuye en formato MLX y está pensado para ejecutarse íntegramente en local sobre Macs con chip de la serie M, sin depender de servicios en la nube. Su propuesta de valor es la latencia: según el autor, alcanza 133 ms hasta el primer audio y un factor de tiempo real de 2,2x en un M1 Pro con la variante de 6 bits, arrancando a hablar unas seis veces antes que el streaming estándar de mlx-audio.

El repositorio contiene la variante en precisión completa bf16 (2,3 GB), con 905.788.672 parámetros reales según los pesos safetensors, lo que lo sitúa en la categoría de modelos TTS ligeros. La arquitectura subyacente es la de Qwen3-TTS, un modelo de decodificación de códecs de audio basado en transformer con cuantización vectorial de 12 codebooks a 12 Hz, del que este modelo hereda el backbone y sobre el que se aplica un ajuste fino supervisado para incorporar las voces.

Es relevante para desarrolladores que necesitan TTS de baja latencia y completamente on-device en el ecosistema Apple: el proyecto incluye un CLI, un servidor Python con API HTTP y un paquete Swift (HollerKit) para integrarlo en aplicaciones macOS. La licencia Apache 2.0 facilita su uso comercial, aunque el soporte idiomático se limita al inglés.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer de decodificación de códecs de audio (Qwen3-TTS, 12 Hz, 12 codebooks) |
| Parámetros totales | 905.788.672 |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | bf16 (esta variante); 6 bits (variante holler-0.6b-6bit) |
| Idiomas soportados | Inglés (americano) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (formato MLX) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-TTS-12Hz-0.6B-Base, un TTS de Qwen basado en transformer que opera sobre una representación de audio tokenizada a 12 Hz con 12 codebooks, y que se decodifica de forma autorregresiva para generar la onda de audio a 24 kHz. Holler aplica un ajuste fino supervisado (finetune) sobre esa base para incorporar seis voces con estilos definidos (Nora, Tessa, Kit, Dakota, Joe y Oliver), manteniendo el backbone original. No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO.

La innovación destacable no está tanto en el modelo como en el motor de inferencia que lo acompaña: el proyecto Holler implementa un streaming que reduce el tiempo hasta el primer audio (133 ms en M1 Pro con la variante de 6 bits) frente al streaming estándar de mlx-audio, y ofrece un modo de simulación de streaming de LLM (`--session`) pensado para encadenar la salida de un modelo de lenguaje con la síntesis de voz. El motor está escrito para MLX y compila shaders Metal, lo que exige Xcode 26 o superior para su construcción.

## Capacidades

- Síntesis de voz en inglés americano con seis voces predefinidas: Nora (femenina, pulida y cálida), Tessa (femenina, brillante y seca), Kit (neutra, analítica y profesional), Dakota (masculina, natural y terrosa), Joe (masculina, enérgica y casual) y Oliver (masculina, profunda y pausada).
- Generación de audio a 24 kHz con salida en streaming (PCM float32 por chunked transfer encoding) o como archivo WAV completo.
- Control de voz mediante el parámetro `--voice` en el CLI y el parámetro `voice` en la API HTTP.
- Modo de simulación de sesión (`--session`) para imitar el streaming incremental de un LLM y medir la latencia percibida en pipelines de conversación.
- Inferencia completamente on-device en Apple Silicon, sin llamadas a servicios externos.
- Integración mediante CLI, servidor Python con endpoints REST (`/speak`, `/tts`, `/health`, `/benchmark`) y paquete Swift HollerKit para apps macOS.
- No se documentan capacidades de clonación de voz, control de emoción por prompt, multilingüismo ni tool calling; el modelo es exclusivamente TTS.

## Casos de uso

- Asistentes de voz locales en macOS: el modelo puede sintetizar respuestas de un LLM en tiempo real gracias a sus 133 ms hasta el primer audio en M1 Pro, integrándose con el modo `--session` para simular el streaming del modelo de lenguaje y ofrecer una experiencia conversacional sin latencia de red.
- Lectura de notificaciones y accesibilidad: aplicaciones macOS pueden usar HollerKit para leer en voz alta correos, mensajes o contenido de pantalla con una de las seis voces, eligiendo el timbre según el contexto (por ejemplo, Kit para avisos profesionales y Joe para mensajes informales).
- Generación de audiolibros y pódcasts: el CLI permite sintetizar textos largos a archivos WAV con una voz consistente, y el servidor Python facilita el procesamiento por lotes de capítulos completos sin depender de APIs externas.
- Prototipado de interfaces conversacionales: el servidor HTTP en el puerto 8100 expone `/speak` y `/tts`, lo que permite conectar un frontend web o un bot de pruebas en minutos y validar la latencia real del pipeline antes de invertir en infraestructura.
- Sistemas de megafonía o avisos en entornos sin conectividad: al ejecutarse íntegramente en local sobre un Mac, el modelo es adecuado para kioscos, recepciones o instalaciones donde no se permite enviar texto a la nube por motivos de privacidad.
- Investigación en TTS y evaluación de motores: el endpoint `/benchmark` y el modo `--benchmark` del CLI permiten medir TTFA y RTF de forma reproducible, útil para comparar configuraciones de hardware o cuantizaciones en estudios de latencia.
- Integración en apps Swift: HollerKit permite cargar el modelo y llamar a `synthesize` directamente desde código Swift, lo que encaja en aplicaciones de notas de voz, aprendizaje de idiomas o herramientas de productividad que necesiten TTS nativo sin procesos externos.

## Benchmarks y rendimiento

Los únicos datos de rendimiento publicados en la información disponible son los del motor de inferencia, no métricas de calidad de voz:

| Métrica | Valor | Condiciones |
|---|---|---|
| Tiempo hasta el primer audio (TTFA) | 133 ms | M1 Pro, variante 6 bits, 12 codebooks |
| Factor de tiempo real (RTF) | 2,2x | M1 Pro, variante 6 bits |
| Mejora de arranque frente a mlx-audio estándar | ~6x antes | Streaming comparado |

No se han publicado resultados de benchmarks de calidad (MOS, WER, similitud de hablante) en la información disponible.

## Requisitos de hardware

- VRAM/unified memory estimada: la variante bf16 ocupa 2,3 GB de pesos (repo de 2,5 GB); la variante de 6 bits reduce el tamaño y es la recomendada por el autor para latencia. En Apple Silicon la memoria es unificada, por lo que se necesita al menos 4 GB libres para bf16 y algo menos para 6 bits, además del margen del sistema.
- GPU recomendadas: chips Apple M1 Pro o superiores para las cifras publicadas; el autor no documenta rendimiento en M1, M2, M3 o M4 base, ni en GPUs NVIDIA.
- Cabe en GPU de consumo: sí, en cualquier Mac con Apple Silicon; no se documenta soporte para GPUs NVIDIA o AMD en esta ficha.
- Opciones de despliegue: CLI nativo (`./holler`), servidor Python (`inference/server.py`) y paquete Swift HollerKit. No se mencionan vLLM, llama.cpp, Ollama ni TGI; el modelo está empaquetado para MLX y depende de Metal.
- Latencia y throughput: 133 ms de TTFA y 2,2x de tiempo real en M1 Pro con 6 bits, según el autor; no hay datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Holler 0.6B | 905,8 M | No disponible | Inglés | Apache 2.0 | safetensors MLX | 6 voces, motor MLX optimizado, on-device Apple Silicon |
| Qwen3-TTS-12Hz-0.6B-Base | ~0,6 B (según denominación) | No disponible | No disponible | No disponible | No disponible | Modelo base del que deriva Holler; sin voces predefinidas |
| Holler 0.6B 6 bits | 905,8 M | No disponible | Inglés | Apache 2.0 | safetensors MLX | Variante cuantizada del mismo modelo, más rápida y ligera |

No se dispone de datos de benchmarks comparativos con otros TTS de la misma categoría (por ejemplo, Kokoro, Piper o XTTS) en la información proporcionada, por lo que la comparación se limita a las variantes del propio proyecto y su modelo base.

## Limitaciones y advertencias

- Solo soporta inglés americano; no se documenta multilingüismo ni acentos distintos del estadounidense.
- El número de voces es fijo (seis); no se describe clonación de voz ni control fino de prosodia o emoción por prompt.
- El modelo está empaquetado para MLX y depende de Metal: no es portable a GPUs NVIDIA, AMD o entornos Linux sin un port adicional, y su construcción requiere Xcode 26 o superior.
- No se han publicado métricas de calidad de voz (MOS, WER, similitud de hablante) ni evaluaciones de sesgo; el riesgo de artefactos o alucinaciones acústicas en textos complejos no está cuantificado.
- El repositorio tiene un volumen de descargas bajo (37) y una sola interacción, lo que sugiere poca validación comunitaria; conviene evaluar la calidad de audio en el caso de uso concreto antes de producción.
- La licencia Apache 2.0 permite uso comercial, pero al derivar de Qwen3-TTS conviene verificar las condiciones del modelo base y de los datos de entrenamiento originales.
- No se documentan límites de longitud de texto por petición ni comportamiento con entradas muy largas; el streaming y el servidor están pensados para fragmentos cortos o medianos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sentiuminc/holler-0.6b
- Variante 6 bits: https://huggingface.co/sentiuminc/holler-0.6b-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Repositorio GitHub (motor, pipeline de entrenamiento y documentación): https://github.com/sentiuminc/holler
- Releases con binario precompilado: https://github.com/sentiuminc/holler/releases/latest
