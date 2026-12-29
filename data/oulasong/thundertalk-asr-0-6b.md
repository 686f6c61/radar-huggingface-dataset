# Oulasong/ThunderTalk-ASR-0.6B

## Resumen

ThunderTalk ASR 0.6B es un modelo de reconocimiento automático del habla (ASR) desarrollado por Oulasong, afinado a partir de Qwen/Qwen3-ASR-0.6B. Está especializado en habla con mezcla de idiomas (code-switching) chino-inglés dentro de una misma frase y en la transcripción precisa de nombres propios técnicos del ámbito del software, la IA y las finanzas, como Claude Code, Supabase o PyTorch. Es el modelo por defecto de ThunderTalk, una aplicación gratuita de dictado por voz para Mac que se ejecuta localmente.

El modelo acepta audio mono a 16 kHz y devuelve texto con puntuación. Se distribuye en versión v4 (actualización de diciembre de 2026) y con perturbaciones de ruido de ventilador, donde el error en el conjunto de pruebas propio bajó del 10,2 % al 9,2 %. Su relevancia actual radica en que cubre un nicho poco atendido: dictado bilingüe técnico en local, con un tamaño compacto de 0,6B parámetros que permite ejecución en portátiles con Apple silicon mediante MLX.

El modelo tiene 938.008.576 parámetros según los metadatos del Hub y un tamaño de repositorio de 6,6 GB. La licencia es propia (thundertalk-model-license), gratuita para uso personal, educativo, de investigación y no comercial, con condiciones específicas para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder de audio + decoder de texto basado en Qwen3-ASR (transformer), afinado con LoRA |
| Parametros totales | 938.008.576 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Float16 (rama main) y 8 bits (ramas v2 a v4 y tag v1, builds MLX de la app) |
| Idiomas soportados | Chino, inglés y mezcla chino-inglés en una misma frase |
| Licencia | thundertalk-model-license (uso gratuito personal, educativo, investigación y no comercial; uso comercial con licencia escrita) |
| Formato de pesos | safetensors (MLX); también utilizable con PyTorch mediante el paquete qwen-asr |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-ASR-0.6B, un sistema ASR de tipo encoder-decoder: un encoder de audio que procesa la señal de entrada y un decoder de texto que genera la transcripción con puntuación. Sobre esta base, Oulasong aplicó un ajuste fino con LoRA en el decoder de texto, manteniendo el encoder con una mejora específica: el encoder de audio aprendió a producir la misma salida con ruido de ventilador que sin él, lo que redujo el error del 10,2 % al 9,2 % en 344 grabaciones de prueba con ruido añadido.

Los datos de entrenamiento incluyeron grabaciones públicas de ASCEND (CC BY-SA 4.0) y FLEURS (CC BY 4.0), así como habla sintética de frases redactadas específicamente para dictado, incluyendo texto dictado por el propio autor con contenido privado eliminado. Según la model card, no se utilizaron grabaciones ni texto de otros usuarios de ThunderTalk. Los clips de entrenamiento de FLEURS formaron parte de los datos de ajuste fino, pero no los de test. No se detalla el número total de tokens de entrenamiento ni si hubo RLHF o DPO.

## Capacidades

- Reconocimiento de voz en chino, inglés y mezcla de ambos en una misma frase (code-switching).
- Transcripción precisa de nombres propios técnicos de software, IA y finanzas, incluidos proyectos, herramientas y modelos.
- Salida de texto con puntuación a partir de audio mono de 16 kHz.
- Robustez frente a ruido de fondo de tipo ventilador.
- Detección automática de idioma cuando se invoca con language=None en el paquete qwen-asr.
- No devuelve marcas de tiempo por palabra ni etiquetas de hablante.
- No soporta tool calling, agentes ni razonamiento multi-paso (es un modelo puramente ASR).
- No soporta visión ni audio como salida; solo entrada de audio y salida de texto.

## Casos de uso

- Dictado bilingüe en entornos técnicos: desarrolladores que dictan frases mezclando chino e inglés con nombres de herramientas (Supabase, PyTorch, Claude Code) obtienen transcripciones con puntuación y nombres correctos, aprovechando el ajuste fino específico en terminología técnica.
- Aplicación de dictado local en Mac: integración como modelo por defecto de ThunderTalk, ejecutándose en el propio equipo con una build de 8 bits y sin enviar audio a la nube.
- Transcripción de reuniones de ingeniería con términos técnicos: al estar entrenado con nombres de software e IA, reduce errores en actas donde aparecen frameworks, APIs y modelos.
- Subtitulado y documentación de contenido técnico bilingüe: útil para generar transcripciones de tutoriales o charlas donde se alterna chino e inglés, con la salvedad de que no produce marcas de tiempo.
- Entrada de voz para asistentes de desarrollo: como capa ASR en pipelines de CI/CD o herramientas de escritura de prompts, donde el usuario dicta instrucciones con nombres de proyecto.
- Procesado por lotes de grabaciones en entornos con ruido ambiental: gracias al encoder robustecido frente a ruido de ventilador, es adecuado para oficinas o salas con ventilación.
- Investigación en code-switching: como modelo de referencia compacto (0,6B) para experimentos de ASR bilingüe en entornos con recursos limitados.

## Benchmarks y rendimiento

Los resultados publicados en la model card corresponden a 8.034 grabaciones (18 horas) en diez conjuntos de test públicos, medidos en un M3 Max con el código de dictado de ThunderTalk, detección de idioma activada y sin pistas de palabras. ThunderTalk ASR y los dos modelos Cohere se ejecutaron en builds MLX de 8 bits; Qwen3-ASR en float16. Inglés es WER con el normalizador de Whisper; chino es CER; en habla mixta cada carácter chino y cada palabra inglesa cuentan como uno. Los resultados son comparables entre sí, no con el leaderboard completo.

| Idioma | Conjunto | Clips | ThunderTalk ASR 0.6B | Qwen3-ASR 0.6B | Cohere Transcribe 2.0 (2B) | Cohere Transcribe 2.0 Nano (0.5B) |
|---|---|---|---|---|---|---|
| Mixto | SwitchLingua | 1.442 | **6,47** | 7,63 | 7,50 | 8,92 |
| Chino | AISHELL-1 | 2.000 | 2,70 | **2,21** | 3,03 | 5,87 |
| Chino | FLEURS zh | 945 | **6,34** | 6,86 | 6,86 | 8,75 |
| Chino | Media | | **4,52** | 4,54 | 4,95 | 7,31 |
| Inglés | FLEURS en | 647 | 5,31 | 5,93 | **4,44** | 5,50 |
| Inglés | VoxPopuli | 500 | 2,99 | 3,39 | **1,84** | 2,03 |
| Inglés | SPGISpeech | 500 | 3,89 | 3,35 | **2,39** | 2,68 |
| Inglés | URGENT 2024 | 500 | 5,49 | 5,45 | **5,31** | 5,74 |
| Inglés | GigaSpeech | 500 | 9,74 | **9,56** | 10,26 | 10,46 |
| Inglés | Earnings-22 | 500 | 10,48 | 11,08 | **9,86** | 10,38 |
| Inglés | AMI | 500 | 10,51 | 11,88 | **9,15** | 10,68 |
| Inglés | Media | | 6,92 | 7,23 | **6,18** | 6,78 |

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. Con 0,6B parámetros, una build en float16 ronda los 1,2-1,9 GB de pesos; la build de 8 bits que distribuye la app reduce la huella aproximadamente a la mitad.
- GPU recomendadas: Apple silicon (M3 Max es el equipo usado en la evaluación oficial) para las builds MLX; no se indican recomendaciones para GPU NVIDIA.
- Cabe en GPU de consumo: el modelo está pensado para ejecutarse localmente en Mac con Apple silicon; no hay datos de compatibilidad con GPUs NVIDIA de consumo.
- Opciones de despliegue: MLX (mlx-audio) y PyTorch con el paquete qwen-asr. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles. La model card no publica tiempos de transcripción.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas clave | Licencia | Rendimiento clave |
|---|---|---|---|---|
| ThunderTalk ASR 0.6B | 0,6B (938M en Hub) | Chino, inglés, mezcla | thundertalk-model-license (comercial con licencia) | Mejor en mezcla chino-inglés (6,47 SwitchLingua); media china 4,52 |
| Qwen3-ASR 0.6B (base) | 0,6B | Chino e inglés | Apache 2.0 | Mejor en AISHELL-1 (2,21); media china 4,54; peor en mezcla (7,63) |
| Cohere Transcribe 2.0 | 2B | Inglés (entre otros) | No disponible en la información | Mejor en inglés (media 6,18); peor en mezcla (7,50) |
| Cohere Transcribe 2.0 Nano | 0,5B | Inglés | No disponible en la información | Peor en todas las medias (chino 7,31; inglés 6,78) |

La longitud de contexto no está disponible para ninguno de los modelos en la información proporcionada.

## Limitaciones y advertencias

- En inglés puro, Cohere Transcribe 2.0 (2B) comete menos errores (media 6,92 frente a 6,18).
- En mandarín leído limpio, el modelo base Qwen3-ASR 0.6B es mejor en AISHELL-1 (2,21 frente a 2,70).
- Otros idiomas distintos del chino y el inglés no están soportados; el ajuste y las pruebas se hicieron solo sobre esos dos.
- Los nombres más recientes que sus datos de entrenamiento pueden transcribirse mal; hay que pasarlos como hotwords.
- Solo devuelve texto: no ofrece marcas de tiempo por palabra ni etiquetas de hablante.
- Como la mayoría de modelos de este tipo, puede generar palabras para grabaciones sin voz. Con la comprobación de voz de ThunderTalk, el 0,65 % de los 771 clips sin voz de Hush-Bench produjo texto; conviene anteponer un detector de voz si se usa de forma autónoma.
- Licencia: gratuita para uso personal, educativo, investigación, no comercial y organizaciones sin ánimo de lucro. Empresas con menos de 250 empleados y menos de 10 millones de dólares de ingresos anuales pueden usarlo dentro de la app ThunderTalk. Otro uso comercial requiere licencia escrita (song@entropinia.com).
- La model card no documenta sesgos específicos; no hay datos sobre riesgos de alucinación más allá del caso de grabaciones sin voz.

## Enlaces

- Hugging Face: https://huggingface.co/Oulasong/ThunderTalk-ASR-0.6B
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-0.6B
- Repositorio ThunderTalk: https://github.com/realAllenSong/ThunderTalk
- Aplicación ThunderTalk: https://thundertalk.entropinia.com
- Paquete qwen-asr (PyTorch): https://github.com/QwenLM/Qwen3-ASR
- Dataset ASCEND: https://huggingface.co/datasets/CAiRE/ASCEND
- Dataset FLEURS: https://huggingface.co/datasets/google/fleurs
