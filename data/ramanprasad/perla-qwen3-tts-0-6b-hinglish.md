# ramanprasad/perla-qwen3-tts-0.6b-hinglish

## Resumen

Perla Qwen3-TTS 0.6B Hinglish es un ajuste fino mediante LoRA fusionado del modelo base Qwen/Qwen3-TTS-12Hz-0.6B-Base, adaptado para sintesis de voz (text-to-speech) en hindi escrito en alfabeto latino (roman-script Hindi / Hinglish) con una voz femenina denominada `perla`. Lo publica el usuario ramanprasad y se orienta a un asistente personal de IA de codigo abierto llamado Perla.

El modelo resuelve un caso concreto: convertir texto Hinglish en audio con una voz femenina estable, partiendo del checkpoint base de 0,6B parametros de Qwen3-TTS con tokenizador de audio a 12 Hz. Se entreno con 1.200 clips femeninos limpios extraidos del subconjunto Hindi del dataset ai4bharat/Rasa, en una GPU de consumo (Tesla T4 de Colab, 16 GB), lo que lo hace relevante como ejemplo reproducible de ajuste de un TTS de ultima generacion en hardware limitado.

El repositorio ocupa 2,5 GB e incluye pesos en safetensors. Es un modelo de investigacion temprana (v1), con 0 descargas y 0 likes en el momento de redactar la ficha, e incluye correcciones tecnicas documentadas sobre el script de entrenamiento oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS de Qwen3-TTS (Talker autoregresivo con `code_predictor`, proyeccion de texto de 2048 a 1024 y decodificador de audio a 12 Hz); ajuste fino LoRA fusionado |
| Parametros totales | 0,6B segun la nomenclatura del modelo base (recuento sin verificar) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (entrenado y documentado en FP32; no se publican pesos cuantizados) |
| Idiomas soportados | hi, en (en la practica, solo hindi romanizado; el ingles sufre olvido catastrofico) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (configuracion `qwen3_tts`) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen3-TTS del checkpoint base `Qwen/Qwen3-TTS-12Hz-0.6B-Base`: un modulo Talker autoregresivo junto a un `code_predictor` que predicen tokens de audio a 12 Hz, con una proyeccion de texto (`model.talker.text_projection`) que reduce la dimension de 2048 a 1024 y es necesaria en la variante 0.6B-Base. El ajuste se realizo con LoRA de rango 64 y alpha 128 aplicado a las capas de atencion y MLP, dejando sin congelar la proyeccion de texto, con tasas de aprendizaje diferenciadas (3e-5 para el Talker y 5e-6 para el `code_predictor`), decaimiento coseno de la tasa de aprendizaje con warmup, `batch_size=1`, acumulacion de gradiente de 4 y 3 epocas.

Los datos provienen de `ai4bharat/Rasa` (subconjunto Hindi, licencia CC-BY-4.0). El proceso de preparacion uso decodificacion perezosa de audio (`Audio(decode=False)`) para descartar filas no objetivo antes de leer los bytes WAV (mejora de velocidad citada de 20x), filtrado de estilos emocionales distorsionados (`whisper`, `anger`, `fear`, `cry`, `sad`) y normalizacion a WAV mono a 24 kHz con pico normalizado, hasta 1.200 clips femeninos limpios. El entrenamiento se llevo a cabo en FP32 sobre una Tesla T4 para evitar desbordamientos de rango dinamico en FP16 con Qwen3.

Se documentan correcciones al script oficial `sft_12hz.py` (incidencias QwenLM/Qwen3-TTS #371, #278 y #188): aplicar `text_projection` (2048 a 1024), sustituir las llamadas implicitas a `ForCausalLMLoss` por `F.cross_entropy` explicito tanto en el Talker principal como en `code_predictor.forward_finetune` para eliminar el bug de doble desplazamiento, y alinear `past_hidden` (`codec_mask[:, 1:]`) con la generacion autoregresiva de `generate()`. La progresion de perdida tras las correcciones fue de 3,07 a 2,54 (epoca 1), 2,34 (epoca 2) y 2,09 (epoca 3), con `main_loss` entre 0,45 y 0,77. Antes de la correccion, el paso 1 marcaba 13,5167 y generaba estatico ininteligible.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en hindi romanizado (Hinglish) con la voz femenina `perla`.
- Generacion mediante la API `generate_custom_voice` del paquete `qwen_tts`, con parametro `speaker="perla"`, `language="Auto"` y `max_new_tokens` configurable (200 en el ejemplo).
- Audio de salida a 24 kHz mono (frecuencia de muestreo derivada del decodificador a 12 Hz del modelo base).
- Idioma principal: hindi en alfabeto latino; soporte nominal de ingles en la etiqueta del modelo, aunque con limitaciones graves (ver advertencias).
- No hay soporte documentado de tool calling, function calling, agentes, modo de razonamiento ni otras modalidades distintas del audio de salida.

## Casos de uso

- Asistente personal por voz en Hinglish: es el uso previsto del proyecto Perla; el modelo puede leer respuestas cortas del asistente (por ejemplo, avisos de alarma o recordatorios) con una voz femenina consistente gracias al speaker entrenado `perla`.
- Lectura de notificaciones y avisos de sistema en hindi romanizado: frases cortas del tipo "aaj subah chhah baje ka alaarm" se generan con `max_new_tokens=200`, adecuado para mensajes breves de 5 a 15 palabras.
- Integracion en aplicaciones multiplataforma que usan el paquete `qwen_tts`: el ejemplo de uso con `Qwen3TTSModel.from_pretrained`, `device_map="cuda:0"` y `attn_implementation="sdpa"` sirve como plantilla directa para servicios TTS en aplicaciones de escritorio o movil del ecosistema Perla.
- Prototipado de sistemas de lectura de contenido educativo en hindi: el modelo permite convertir articulos o apuntes escritos en hindi latinizado en audio de estudio, aunque su calidad queda limitada por el volumen de entrenamiento (1.200 clips) y la tasa de alucinacion de un ajuste tan pequeno.
- Investigacion sobre ajuste fino de TTS en GPU de consumo: las recetas documentadas (LoRA r=64/alpha=128, FP32 en T4, correcciones a `sft_12hz.py`) sirven de referencia reproducible para otros desarrolladores que quieran adaptar Qwen3-TTS a un hablante o idioma especifico.
- Base para un sistema multimodal de asistente regional: el modelo puede actuar como modulo de salida de voz en pipelines que combinan STT en hindi y un LLM de texto, siempre que se restringa el contenido a hindi romanizado y se valide la salida por audio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El modelo solo documenta la evolucion de la funcion de perdida de entrenamiento (3,07 a 2,09 entre las epocas 1 y 3, con `main_loss` de 0,45 a 0,77) y una observacion cualitativa previa a las correcciones (estatico ininteligible con perdida de 13,5167).

## Requisitos de hardware

- El ajuste fino se realizo en una Tesla T4 de 16 GB (Colab), en FP32 y con batch 1 y acumulacion de gradiente de 4. Esa cifra corresponde al entrenamiento, no a una medicion de inferencia publicada.
- Para inferencia, el repositorio ocupa 2,5 GB en disco en safetensors; el modelo base es de 0,6B parametros y la documentacion indica `dtype=torch.float32`, por lo que debe preverse memoria suficiente para los pesos en FP32 mas las activaciones del Talker y el decodificador de audio. No se publica una cifra de VRAM concreta de inferencia.
- No se indica una lista de GPU recomendadas (A100, H100, RTX 4090, etc.) ni se confirma el ajuste en GPUs de consumo distintas de la T4 empleada para entrenar.
- Opciones de despliegue: la unica ruta documentada es el paquete Python `qwen_tts` con `Qwen3TTSModel.from_pretrained` y `attn_implementation="sdpa"` sobre CUDA. No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI, ni pesos GGUF.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| Perla Qwen3-TTS 0.6B Hinglish (este) | 0,6B (sin verificar) | no disponible | solo perdida de entrenamiento (2,09 final) | Apache-2.0 | Hugging Face, 0 descargas, 0 likes | LoRA fusionado para voz femenina en hindi romanizado |
| Qwen/Qwen3-TTS-12Hz-0.6B-Base | 0,6B | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base oficial) | Modelo generalista sin la voz `perla` ni ajuste Hinglish |
| Otras variantes de Qwen3-TTS (12Hz y otras tallas) | no disponible | no disponible | no disponible | Apache-2.0 | Hugging Face | Solo se referencia el checkpoint 0.6B-Base en la informacion disponible |

No se dispone en la informacion proporcionada de otros modelos comparables con datos de parametros, contexto o benchmarks que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Olvido catastrofico del ingles: al entrenarse exclusivamente con voz hindi (ai4bharat/Rasa), las palabras de prestamo en ingles (`python`, `machine learning`) presentan deriva fonetica hacia el hindi, segun reconoce el autor. Esto contradice en la practica la etiqueta `en` del modelo.
- Ajuste con datos muy limitados (1.200 clips y 3 epocas): el riesgo de alucinacion de audio, inestabilidad prosodica y artefactos en frases largas no esta evaluado con metricas objetivas (MOS, WER, CER), que no se publican.
- La correccion del bug de doble desplazamiento y la alineacion de `past_hidden` son documentadas por el autor; no existe informe independiente que valide la calidad del audio resultante.
- Modelo de investigacion con 0 descargas y 0 likes: se ha publicado sin validacion comunitaria. No debe desplegarse en produccion sin una evaluacion propia y escucha de muestras generadas.
- No se documentan sesgos ni evaluacion de diversidad de hablantes: la voz `perla` es una unica voz femenina derivada del subconjunto filtrado; el modelo no cubre voces masculinas ni variedades regionales del hindi.
- La licencia Apache-2.0 permite uso comercial, pero el dataset de entrenamiento `ai4bharat/Rasa` es CC-BY-4.0, por lo que deben conservarse las atribuciones correspondientes.
- El repositorio filtra estilos emocionales (`whisper`, `anger`, `fear`, `cry`, `sad`): no se espera capacidad de expresividad emocional controlada.
- No se publican datos de contexto, cuantizacion ni benchmarks, lo que dificulta la planificacion de despliegues en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ramanprasad/perla-qwen3-tts-0.6b-hinglish
- Modelo base: https://huggingface.co/Qwen/Qwen3-TTS-12Hz-0.6B-Base
- Dataset de entrenamiento: https://huggingface.co/datasets/ai4bharat/Rasa
- Repositorio Qwen3-TTS con las incidencias citadas (#371, #278 y #188): https://github.com/QwenLM/Qwen3-TTS
