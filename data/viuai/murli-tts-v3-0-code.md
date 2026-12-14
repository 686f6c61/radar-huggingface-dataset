# ViuAI/Murli-TTS-V3.0-Code

## Resumen

Murli TTS V3.0 es un proyecto experimental de síntesis de voz (text-to-speech) orientado a hindi, inglés y hinglish (mezcla de hindi romanizado e inglés), desarrollado por ViuAI. A diferencia de un modelo publicado, este repositorio contiene únicamente el código fuente modular del sistema: no incluye ningún checkpoint entrenado de Murli. El primer piloto emplea un único hablante sintético y está pensado para ejecutarse en GPUs de Kaggle tanto en entrenamiento como en preparación de datos e inferencia.

El proyecto define una arquitectura de síntesis completa con un codificador de texto, un módulo de duración de enunciado, un entrenamiento basado en flow matching y un muestreador de punto medio, además de utilidades de normalización de texto para hindi, inglés y hindi romanizado. La configuración "pilot" usa un modelo pequeño con 96 clips y 300 actualizaciones; la configuración "full" describe aproximadamente 256 millones de parámetros, aunque solo se valida la arquitectura sobre la muestra pequeña.

Su relevancia es metodológica más que de producto: sirve como base reproducible para experimentar con síntesis bilingüe hindi-inglés, normalización de texto mixto y evaluación de calidad mediante pruebas de escucha a ciegas. No debe confundirse con un modelo listo para producción, ya que no hay pesos entrenados publicados y la salida de un piloto corto puede ser ruido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Codificador de texto + módulo de duración de enunciado + flow matching con muestreador de punto medio; decodificador vocoder Vocos preentrenado a 24 kHz |
| Parametros totales | Aproximadamente 256M en el perfil "full" (solo comprobación arquitectónica); el perfil "pilot" es un modelo pequeño sin cifra publicada |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Hindi (hi), inglés (en) y hinglish (hindi romanizado mezclado con inglés) |
| Licencia | No disponible |
| Formato de pesos | Checkpoints PyTorch (.pt); el decodificador Vocos se descarga por separado |

## Arquitectura y entrenamiento

El sistema se organiza en módulos: `murli/model.py` implementa el codificador de texto, la predicción de duración del enunciado, el entrenamiento por flow y el muestreador de punto medio; `murli/text.py` gestiona la normalización de hindi, inglés y hindi romanizado; `murli/data.py` fija el dataset, aplica cribado, comprueba duplicados y genera la partición de validación; `murli/train.py` cubre entrenamiento, validación, guardado y reanudación de checkpoints; `murli/infer.py` genera WAV desde un checkpoint; y `murli/checks.py` verifica tamaños de modelo, equivalencia de texto, gradientes y formas de inferencia.

Los datos del piloto proceden de audio sintético del dataset `nameissakthi/hindi-english-bilingual`, marcado como CC BY 4.0 y generado con la voz Rani de AI4Bharat Indic Parler-TTS. El perfil "pilot" usa 96 clips y 300 actualizaciones; el perfil "full" solo comprueba la arquitectura mayor sobre esa misma muestra, con cinco actualizaciones de ingeniería. La decodificación usa el vocoder Vocos de 24 kHz descargado aparte. No se documentan número de tokens de entrenamiento, composición detallada del dataset ni fases de RLHF/DPO.

## Capacidades

- Síntesis de voz en tres modos: `hi` (hindi), `en` (inglés) y `mix` (hinglish).
- Normalización de texto para hindi, inglés y hindi romanizado, incluida la desambiguación de frases como "main road" frente a "main kal office jaunga".
- Modo `--reading` para pronunciaciones revisadas de nombres y números.
- Generación de WAV a 24 kHz mediante el decodificador Vocos preentrenado.
- Entrenamiento y reanudación de checkpoints con almacenamiento opcional en un repositorio privado de Hugging Face.
- Validación automatizada de tamaños de modelo, equivalencia de texto, gradientes y formas de inferencia.
- Evaluación de calidad mediante pruebas de escucha a ciegas con al menos 30 prompts no vistos por modo y una historia de cinco minutos dividida en pasajes cortos.

## Casos de uso

- Investigación en síntesis bilingüe hindi-inglés: el código permite reproducir el pipeline completo (normalización, duración, flow matching, vocoder) y comparar variantes de pronunciación contextual frente a la alineación uniforme de texto actual.
- Prototipado de asistentes de voz para hinglish: el modo `mix` con normalización de hindi romanizado sirve para generar locuciones de prueba en escenarios de atención al cliente donde el usuario alterna idiomas.
- Generación de narraciones de prueba para audiolibros o contenidos formativos: el modo `--reading` permite fijar pronunciaciones de nombres propios y cifras antes de escalar el entrenamiento.
- Evaluación comparativa de TTS: las pruebas de escucha a ciegas descritas (30 prompts por modo, errores de pronunciación en cambios de idioma, deriva de voz y preferencia del oyente) permiten medir mejoras frente a una línea base.
- Docencia y experimentación en GPUs de Kaggle: el cuaderno `Murli_V3_Kaggle_Pilot.ipynb` y los perfiles `pilot.json`/`full.json` permiten ejecutar el ciclo completo sin infraestructura propia.
- Desarrollo de pipelines de datos de voz: `murli/data.py` aporta cribado, comprobación de duplicados y partición de validación reutilizables para otros corpus hindi-inglés.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo describe objetivos de calidad cualitativos (pruebas de escucha a ciegas, recuento de palabras omitidas, errores de pronunciación en cambios de idioma, deriva de voz y preferencia del oyente), sin cifras.

## Requisitos de hardware

- Entorno previsto: GPU de Kaggle con Internet habilitado y compilaciones compatibles de PyTorch y torchaudio.
- VRAM estimada para inferencia: no disponible; el perfil "full" ronda los 256M parámetros, pero no se publica huella de memoria.
- GPU recomendadas: no disponible; la model card solo indica GPUs de Kaggle.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: ejecución directa con `python -m murli.infer`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplica a un pipeline TTS de este tipo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Murli TTS V3.0 | ~256M (perfil full) | hi, en, hinglish | No disponible | No disponible | Solo código, sin checkpoint |
| AI4Bharat Indic Parler-TTS (voz Rani) | No disponible | Hindi e inglés (fuente del audio sintético) | No disponible | No disponible | Modelo preentrenado |
| Vocos mel-24kHz | No disponible | Agnóstico (vocoder) | No disponible | No disponible | Modelo preentrenado |

No se dispone de datos de rendimiento comparables entre estos sistemas en la información proporcionada.

## Limitaciones y advertencias

- No se incluye ningún checkpoint entrenado de Murli: el repositorio es solo código fuente.
- El piloto usa un único hablante sintético; no hay cobertura de voces reales ni de hablantes múltiples.
- Un piloto corto (96 clips, 300 actualizaciones) puede producir audio con ruido.
- El diccionario actual y la alineación uniforme de texto son líneas base; la pronunciación contextual y las duraciones aprendidas quedan como trabajo futuro.
- El dataset de origen es audio sintético generado con la voz Rani de AI4Bharat Indic Parler-TTS; deben revisarse grabaciones, transcripciones, licencias y permisos de hablante antes de escalar.
- La licencia del modelo no está disponible, lo que impide confirmar condiciones de uso comercial.
- Riesgo de errores en la desambiguación de hindi romanizado frente a frases inglesas y en cambios de idioma dentro de una misma oración.
- No se documentan sesgos, tasas de alucinación ni límites de longitud de contexto.

## Enlaces

- Repositorio del modelo: https://huggingface.co/ViuAI/Murli-TTS-V3.0-Code
- Dataset de audio sintético: https://huggingface.co/datasets/nameissakthi/hindi-english-bilingual
- Licencia CC BY 4.0 del dataset: https://creativecommons.org/licenses/by/4.0/
- Decodificador Vocos mel-24kHz: https://huggingface.co/charactr/vocos-mel-24khz
