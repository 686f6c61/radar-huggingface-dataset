# nextbigapp/Nilly-Nano-TTS

## Resumen
Nilly Nano TTS es un sistema de síntesis de voz (text-to-speech) en turco desarrollado por NextBigApp, diseñado para ejecutarse íntegramente en el dispositivo sin conexión a red. El modelo cuenta con 996.823 parámetros (889.749 en el módulo lector y 107.074 en el vocoder) y un archivo de voz cuantizado en INT8 de 1.051.880 bytes (aproximadamente 1,05 MB), lo que lo sitúa entre los sistemas TTS más compactos disponibles para turco. El runtime está escrito en Rust y cubre desde la normalización de texto y la conversión a pronunciación hasta la generación de la onda, sin dependencias de Python, frameworks de ML ni GPU.

La propuesta de valor es la inferencia totalmente local en dispositivos con recursos muy limitados (móviles, relojes inteligentes, ordenadores de placa única). El modelo genera una única voz neutra en turco a 24 kHz, mono, en PCM de 16 bits con signo o WAV, y no ofrece clonación de voz ni control de emociones. La información disponible no especifica la arquitectura interna del lector ni del vocoder más allá de su descomposición en dos módulos.

Su relevancia radica en cubrir un nicho poco atendido: TTS offline en turco con huella mínima. La model card reporta mediciones de error de palabra (WER) del 0,964 % con variantes aceptadas y del 5,01 % en modo estricto sobre 150 frases de call center, además de pruebas en cinco dispositivos físicos, aunque los autores advierten de que son mediciones de desarrollo y no de preferencia de oyente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (descomposición en lector de características acústicas y vocoder; runtime en Rust) |
| Parametros totales | 996.823 (889.749 lector + 107.074 vocoder) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (TTS por frases; no se especifica ventana de tokens) |
| Tipos de cuantizacion | INT8 con escalas FP16 y pesos FP16 adicionales; inferencia en FP32 tras carga |
| Idiomas soportados | Turco (tr) |
| Licencia | nilly-nano-community-1.0 (categoría "other") |
| Formato de pesos | Binario propietario (`nilly-nano-int8.bin`, 1.051.880 bytes); no cargable con Transformers |

## Arquitectura y entrenamiento
El sistema se organiza en tres etapas encadenadas dentro de un runtime nativo en Rust: un frontend que expande formas escritas (horas, cantidades, porcentajes) y convierte el texto en entradas de pronunciación y temporización; un lector que predice características acústicas (889.749 parámetros); y un vocoder que convierte esas características en muestras de onda (107.074 parámetros). El archivo de voz almacena pesos cuantizados en INT8 con escalas FP16 y pesos FP16 adicionales, y se carga en FP32 para la inferencia.

No se dispone de información en la model card sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Los autores indican que las 150 frases de call center usadas en la evaluación "ayudaron a dar forma al lector", lo que sugiere que ese conjunto influyó en el desarrollo, aunque no se detalla el procedimiento. La salida es audio de 24.000 Hz, mono, PCM de 16 bits con signo o WAV.

## Capacidades
- Síntesis de voz en turco con una única voz neutra y velocidad por defecto.
- Normalización de texto en Rust: expansión de horas (por ejemplo, "14:30'da"), cantidades y porcentajes ("%25 indirim") con sufijos turcos.
- Generación de audio a 24.000 Hz, mono, en PCM de 16 bits con signo o WAV.
- Ejecución completamente offline y en el dispositivo, sin red, servidor, Python, framework de ML ni GPU.
- Servidor HTTP local para streaming de audio y CLI en Rust.
- No dispone de clonación de voz, control de emociones, tool calling ni capacidades de visión o audio de entrada.
- No se describe soporte de agentes ni razonamiento multi-paso (no es un modelo de lenguaje conversacional).

## Casos de uso
- Asistentes offline en dispositivos móviles: el modelo se integra en una app nativa para leer avisos y respuestas sin conexión, aprovechando el archivo de voz de 1,05 MB y la ausencia de dependencias de Python o GPU.
- Kioscos locales de información: en puntos de atención presencial sin red, el servidor HTTP local permite reproducir anuncios y respuestas a partir de prompts cortos y predecibles en turco.
- Anuncios embebidos en relojes y wearables: las mediciones reportadas en cinco dispositivos físicos (8 minutos y 17,8 segundos de habla en 194 peticiones; 2,37 s de síntesis en iPhone y 13,95 s en reloj) indican viabilidad en hardware muy restringido, siempre que los textos sean breves.
- Lectura de horas, fechas y porcentajes en contextos de call center: la evaluación sobre 150 frases de call center con WER del 0,964 % (variantes aceptadas) y 420 de 500 prompts aprobados tras filtro telefónico (300–3400 Hz, G.711 A-law) respalda su uso para mensajes con cantidades y fechas, no así para identificadores.
- Automatización de avisos en placas como Raspberry Pi: aunque no hay mediciones para Raspberry Pi 5, el runtime en Rust sin GPU y el tamaño del archivo de voz lo hacen candidato para anuncios locales; conviene validar latencia en el hardware objetivo.
- Sustitución de servicios TTS en la nube para privacidad: al ejecutarse sin red, el texto nunca sale del dispositivo, lo que encaja en entornos con requisitos de confidencialidad.
- Prototipado de interfaces de voz en turco: la demo estática y el repositorio de GitHub permiten probar la voz sin infraestructura antes de integrarla.

## Benchmarks y rendimiento
Evaluación de lectura sobre 150 frases de call center, transcritas con faster-whisper large-v3 en turco (FP32, beam size 5):

| Regla de puntuación | WER | CER | Sin errores de palabra |
|---|---:|---:|---:|
| Variantes aceptadas | 0,964 % | 0,216 % | 139 / 150 |
| Estricta | 5,01 % | 2,37 % | 128 / 150 |

Evaluación telefónica sobre los primeros 500 prompts críticos de TR-TTS-Bench (filtro 300–3400 Hz y G.711 A-law):

| Métrica | Resultado |
|---|---|
| Prompts con todos los detalles correctos | 420 / 500 |
| Importes correctos | 207 / 233 |
| Fechas correctas | 144 / 156 |
| Números de teléfono correctos | 65 / 86 |
| IBAN correctos | 4 / 25 |
| Entradas con audio generado (5.000 entradas) | 3.832 (76,64 %) |

Pruebas en cinco dispositivos físicos: 29 prompts, 194 peticiones y 8 minutos y 17,8 segundos de habla por dispositivo; 2,37 s de síntesis en iPhone y 13,95 s en reloj. No hay mediciones para iPad, Android ni Raspberry Pi 5.

Advertencias de los propios autores: son mediciones de desarrollo, los errores de reconocimiento afectan a WER y CER, los sistemas de comparación usan resultados archivados con voces y ajustes distintos, y las cifras no miden preferencia del oyente. No se han publicado resultados de MMLU, HumanEval, GSM8K ni benchmarks de razonamiento, por no ser aplicables a un sistema TTS.

## Requisitos de hardware
- VRAM: no requiere GPU; la inferencia se ejecuta en CPU con el runtime en Rust en FP32 tras carga.
- Almacenamiento: archivo de voz `nilly-nano-int8.bin` de 1.051.880 bytes (aproximadamente 1,05 MB); el ejecutable incluye las reglas de lectura y necesita memoria adicional en tiempo de ejecución (cantidad no especificada).
- GPU recomendadas: no aplica; el sistema está pensado para CPU y dispositivos embebidos.
- ¿Cabe en GPU de consumo? Sí, pero no es su objetivo ni aprovecha GPU; funciona por completo en CPU.
- Opciones de despliegue: CLI nativa en Rust y servidor HTTP local con streaming; no hay soporte de vLLM, llama.cpp, Ollama ni TGI (el formato binario propio no es compatible con Transformers).
- Latencia y throughput: en cinco dispositivos físicos, 194 peticiones generaron 8 minutos y 17,8 segundos de audio; 2,37 s de síntesis en iPhone y 13,95 s en reloj. No se reporta throughput ni latencia para Raspberry Pi 5, Android o iPad.

## Comparativa con modelos similares

| Modelo | Parametros | Idioma | Licencia | Formato | Notas |
|---|---:|---|---|---|---|
| Nilly Nano TTS | 996.823 | Turco | nilly-nano-community-1.0 | Binario propio + runtime Rust | Offline, CPU, INT8, voz única |
| Comparativas de TR-TTS-Bench | No disponible | Turco | No disponible | No disponible | Usadas con resultados archivados y ajustes distintos; no hay tabla comparable en la información |
| Alternativas TTS multilingües de tamaño similar | No disponible | No disponible | No disponible | No disponible | No hay datos proporcionados |

La model card menciona sistemas de comparación con resultados archivados de TR-TTS-Bench, pero no ofrece datos concretos ni comparaciones numéricas con modelos de la misma categoría. No hay disponible una comparativa cuantitativa fiable con alternativas.

## Limitaciones y advertencias
- Una única voz neutra sin clonación ni control de emociones; la model card no establece cobertura de acentos, edades o dialectos.
- Riesgo alto con identificadores: solo 4 de 25 IBAN correctos y 65 de 86 números de teléfono en la prueba telefónica; los autores recomiendan verificación separada para identificadores.
- Cobertura del 76,64 % en el conjunto de 5.000 entradas (se generó audio para 3.832); las entradas rechazadas no tienen salida y deben gestionarse explícitamente.
- Debe usarse con prompts turcos cortos y predecibles; conviene escribir de forma explícita lecturas ambiguas y probar nombres propios, códigos y puntuación antes del despliegue.
- Las métricas de WER y CER se obtuvieron con faster-whisper large-v3 y son mediciones de desarrollo influidas por errores de reconocimiento; no miden preferencia del oyente.
- Licencia "nilly-nano-community-1.0" bajo categoría "other": las condiciones de uso comercial deben consultarse en el archivo LICENSE enlazado, no se detallan en la model card.
- El formato de pesos es binario propietario y no es cargable con Transformers; requiere el runtime Nilly Nano.
- Las mediciones móviles provienen de una app de pruebas nativa y no implican la existencia de una app instalable o SDK.
- No hay mediciones en iPad, Android ni Raspberry Pi 5; el tamaño de memoria en tiempo de ejecución del ejecutable no está cuantificado.
- Riesgo de alucinación o lecturas incorrectas en textos no previstos; el sistema no tiene mecanismo de razonamiento ni de verificación.

## Enlaces
- Hugging Face: https://huggingface.co/nextbigapp/Nilly-Nano-TTS
- Licencia: https://huggingface.co/nextbigapp/Nilly-Nano-TTS/blob/main/LICENSE
- Repositorio GitHub: https://github.com/nextbig-app/nilly-nano-tts
- Demo en vivo: https://nextbigapp-nilly-nano.static.hf.space/
- Sitio del autor: https://nextbig.app
- README en turco: https://huggingface.co/nextbigapp/Nilly-Nano-TTS/blob/main/README.tr.md
- Muestras de audio: https://huggingface.co/nextbigapp/Nilly-Nano-TTS/resolve/main/samples/welcome.wav
- Muestras de audio (hora): https://huggingface.co/nextbigapp/Nilly-Nano-TTS/resolve/main/samples/time.wav
- Muestras de audio (descuento): https://huggingface.co/nextbigapp/Nilly-Nano-TTS/resolve/main/samples/discount.wav
