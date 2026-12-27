# nuhmanpk/mozhi-tts-v1

## Resumen
Mozhi-TTS v1 es un modelo de síntesis de voz (text-to-speech) en malabar, desarrollado por nuhmanpk como proyecto personal y entrenado íntegramente en máquinas gratuitas de Kaggle (2× Tesla T4, 85 horas de sesión de GPU en total, 41 de ellas para la versión v4). El modelo parte de un ajuste fino de hexgrad/Kokoro-82M, una arquitectura TTS ligera de 82 millones de parámetros, y su objetivo declarado es ofrecer una voz en malabar completamente gratuita y abierta que pueda sustituir a voces comerciales de pago.

La propuesta diferencial es la inferencia en dispositivo: el modelo se distribuye con pesos en ONNX y safetensors y está diseñado para ejecutarse sin GPU, sin nube y sin coste por carácter, lo que lo hace apto para vídeos, reels, anuncios, e-learning, audiolibros y aplicaciones móviles con funcionamiento offline. La model card menciona además el tratamiento de manglish (malabar escrito con alfabeto latino), múltiples voces (Thara, Arjun, Kannan, Vishnu) y un flujo de trabajo orientado a agentes de código para generar guiones y vídeos verticales 9:16.

El proyecto se encuentra en una fase temprana de desarrollo y su relevancia actual radica en cubrir un hueco poco atendido: TTS de calidad para un idioma de bajos recursos como el malabar, con licencia CC BY-SA 4.0 y sin dependencia de servicios propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | derivada de Kokoro-82M (modelo base hexgrad/Kokoro-82M); arquitectura interna detallada no disponible |
| Parametros totales | 82 millones (heredados del modelo base Kokoro-82M; el recuento del repo no está verificado) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (no aplica en el sentido habitual de contexto de texto; es un modelo TTS) |
| Tipos de cuantizacion | no disponible (se distribuyen pesos ONNX y safetensors; no se detallan variantes cuantizadas) |
| Idiomas soportados | malabar (ml); admite manglish según la model card |
| Licencia | cc-by-sa-4.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento
El modelo es un ajuste fino (finetune) de hexgrad/Kokoro-82M, un sistema TTS de 82 millones de parámetros conocido por su ligereza y su capacidad de ejecución en CPU. La model card no detalla la arquitectura interna (tipo de decoder, vocoder, representación de fonemas o tokens de audio), por lo que este apartado no puede concretarse más allá de la filiación con Kokoro-82M.

El entrenamiento se realizó en 2× Tesla T4 mediante sesiones gratuitas de Kaggle, con un total de 85 horas de GPU, de las cuales 41 corresponden a la versión v4. Los conjuntos de datos declarados son nuhmanpk/mozhi-malayalam-speech y ai4bharat/Rasa. No se especifican el número de tokens, la composición exacta del dataset ni si se aplicaron técnicas de alineamiento por preferencias (RLHF/DPO). Tampoco se documentan innovaciones técnicas propias más allá de la integración de voces y del flujo de generación de guiones y vídeos descrito en la model card.

## Capacidades
- Síntesis de voz en malabar a partir de texto, con salida en WAV y generación asociada de subtítulos SRT y metadatos JSON con marcas de inicio y fin por fragmento.
- Soporte de manglish (malabar transliterado al alfabeto latino).
- Múltiples voces: Thara, Arjun, Kannan y Vishnu (según los ejemplos de la model card).
- Ejecución offline y en CPU, sin GPU ni cuenta ni token de acceso.
- Funcionamiento en tiempo real y orientado a voz en off para vídeo.
- Generación de guiones para reels con estructura de beats, hook, pasos numerados y llamada a la acción mediante la herramienta `mozhi-tts`.
- Etiquetas opcionales de efectos de sonido, ambiente y música en el guion (`[sfx: ...]`, `[bed: ...]`, `[music: ...]`) procesadas con la opción `--sfx`.
- Herramienta de corrección de pronunciación (`mozhi-tts --fix WORD SAY_AS`).
- No se declaran capacidades de tool calling, agentes autónomos, visión, audio de entrada ni razonamiento multi-paso propias del modelo; el flujo con agentes de código es externo al modelo.

## Casos de uso
- Voz en off para reels y vídeos verticales: el modelo genera el audio por fragmentos y exporta SRT y JSON con los tiempos de cada beat, lo que permite sincronizar escenas animadas en HTML y montar el vídeo con ffmpeg sin servicios de pago.
- Audiolibros y narración larga en malabar: al ejecutarse en CPU y offline, se pueden procesar capítulos completos por lotes en una máquina local sin coste por carácter ni límites de cuota.
- E-learning y contenido educativo: la pronunciación ajustable mediante `--fix WORD SAY_AS` permite corregir términos técnicos o nombres propios antes de publicar el material.
- Publicidad y anuncios locales: la disponibilidad de varias voces (Thara, Arjun, Kannan, Vishnu) facilita alternar locutores en una misma campaña y regenerar piezas rápidamente.
- Aplicaciones móviles o de escritorio con accesibilidad: al distribuirse en ONNX y funcionar sin conexión, puede integrarse para leer notificaciones o textos en malabar en dispositivos sin GPU.
- Contenido en manglish para redes: el soporte de malabar transliterado al alfabeto latino permite generar voz a partir de textos escritos informalmente por usuarios.
- Producción de vídeo asistida por agentes de código: la model card documenta un flujo completo (instalación, guion, voz, comprobación de audio y render) pensado para que un agente como Claude Code construya el vídeo de principio a fin.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma explícita; al derivar de un modelo de 82 millones de parámetros y distribuirse en ONNX, el modelo está pensado para ejecutarse en CPU sin GPU.
- GPU recomendadas: no se indican; el entrenamiento se realizó en 2× Tesla T4, pero la inferencia no requiere GPU según la model card.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo e incluso en CPU, aunque no se detallan modelos concretos.
- Opciones de despliegue: paquete `mozhi-tts` instalable con `pip install -U git+https://huggingface.co/nuhmanpk/mozhi-tts` y comando `mozhi-tts --setup`; pesos en ONNX y safetensors; la model card indica `inference: false` en la metadata de Hugging Face.
- Latencia y throughput estimados: no disponibles; la model card describe el funcionamiento como "real-time" en CPU, sin cifras concretas.

## Comparativa con modelos similares

| Modelo | Parámetros | Idioma | Licencia | Ejecución en CPU | Notas |
|---|---|---|---|---|---|
| Mozhi-TTS v1 | 82 M (base Kokoro-82M) | Malabar y manglish | CC BY-SA 4.0 | Sí, offline | Proyecto personal en desarrollo temprano |
| hexgrad/Kokoro-82M | 82 M | Inglés y otros | no disponible en la información proporcionada | Sí | Modelo base del que deriva Mozhi-TTS |
| Otros TTS para malabar | no disponible | Malabar | no disponible | no disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de información suficiente para comparar con alternativas comerciales o de código abierto específicas para malabar.

## Limitaciones y advertencias
- Proyecto personal en fase temprana de desarrollo, según declara el propio autor; la calidad y la estabilidad pueden variar entre versiones.
- Riesgo de alucinación o de pronunciación incorrecta en palabras poco frecuentes, nombres propios o términos técnicos; el autor recomienda revisar el audio y corregir con `--fix WORD SAY_AS`.
- Cobertura lingüística limitada al malabar y a manglish; no se declaran otros idiomas.
- Licencia CC BY-SA 4.0: permite uso comercial, pero exige atribución y compartir las obras derivadas bajo la misma licencia, lo que puede afectar a productos propietarios.
- El modelo se entrenó con recursos gratuitos de Kaggle y un presupuesto de cómputo reducido (41 horas de GPU para v4), lo que puede limitar la cobertura de acentos y estilos.
- La metadata de Hugging Face marca `inference: false`, por lo que no hay inferencia gestionada en la plataforma; el despliegue corre a cargo del usuario.
- No se documentan sesgos específicos ni evaluaciones de seguridad; conviene validar el audio en producción antes de publicar contenido sensible.
- Los tamaños de pesos y requisitos de VRAM no están verificados en la información disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/nuhmanpk/mozhi-tts-v1
- Repositorio del proyecto en Hugging Face: https://huggingface.co/nuhmanpk/mozhi-tts
- Guía para agentes de IA (AGENTS.md): https://huggingface.co/nuhmanpk/mozhi-tts-v1/blob/main/AGENTS.md
- Índice llms.txt: https://huggingface.co/nuhmanpk/mozhi-tts-v1/blob/main/llms.txt
- Modelo base: https://huggingface.co/hexgrad/Kokoro-82M
- Dataset propio: https://huggingface.co/datasets/nuhmanpk/mozhi-malayalam-speech
- Dataset ai4bharat/Rasa: https://huggingface.co/datasets/ai4bharat/Rasa
- Perfil del autor en Hugging Face: https://huggingface.co/nuhmanpk
- GitHub del autor: https://github.com/nuhmanpk
- LinkedIn del autor: https://www.linkedin.com/in/nuhmanpk
