# yeqiao/zenreader-neutts-mini-1

## Resumen

ZenReader NeuTTS Mini 1 es un paquete de pesos para síntesis de voz (text-to-speech) en local, publicado por el usuario yeqiao como espejo sin modificar de neuphonic/neutts-mini-1. Incluye el backbone y el decoder en formato GGUF cuantizado a Q8_0, junto con 22 voces integradas en archivos .mtv y el código de configuración necesario, empaquetado para su descarga en un solo clic desde la aplicación ZenReader en Android.

El modelo resuelve el problema de la síntesis de voz offline en dispositivos con recursos limitados: el backbone ocupa 54,1 MB y el decoder 24,5 MB en Q8_0, con un total de 37.043.409 parámetros según los metadatos del Hub. Admite ocho idiomas (inglés, chino, alemán, español, francés, italiano, coreano y portugués) y se distribuye bajo la NeuTTS Open License v1.1, gratuita para uso personal, investigación y comercial por debajo de un millón de dólares de ingresos anuales.

Su relevancia actual reside en que demuestra que un sistema TTS completo puede ejecutarse íntegramente en CPU de móvil sin conexión a red, eliminando la dependencia de servicios en la nube y los costes asociados de latencia y privacidad en aplicaciones de lectura.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Backbone + decoder neuronales (GGUF); detalles internos no disponibles |
| Parametros totales | 37.043.409 (metadatos del Hub) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | en, zh, de, es, fr, it, ko, pt |
| Licencia | NeuTTS Open License v1.1 |
| Formato de pesos | GGUF (backbone y decoder); voces en .mtv |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de la separación en dos componentes: un backbone (`neutts-backbone-q8_0.gguf`, 54,1 MB) y un decoder (`neutts-decoder-q8_0.gguf`, 24,5 MB). Ambos se distribuyen en cuantización Q8_0. Parte de los archivos del modelo deriva de Qwen3-TTS, bajo licencia Apache 2.0. No se proporcionan datos sobre el corpus de entrenamiento, número de tokens, proceso de alineación o técnicas de ajuste.

Las voces integradas (22 archivos .mtv, entre ellas `wei`, `mei`, `hao`, `amelia` y `oscar`) derivan de FLEURS (Google, CC BY 4.0) y Mozilla Common Voice (CC0 1.0). El paquete excluye deliberadamente los modelos Core ML de Apple, el diccionario Open JTalk de japonés y el codificador de voz opcional (`neutts-voice-encoder-q8_0.gguf`), ya que no son necesarios para la reproducción en CPU de Android.

## Capacidades

- Síntesis de voz offline a partir de texto en ocho idiomas.
- Reproducción en CPU de dispositivo móvil (Android), sin conexión a red.
- 22 voces integradas preempaquetadas y disponibles mediante archivo de configuración de voces.
- Integración con ZenReader para lectura en voz alta de documentos.
- Compatibilidad con el ecosistema NeuTTS v2.0.1.
- No incluye clonación de voz (el codificador de voz opcional está excluido).
- No incluye soporte de japonés (diccionario Open JTalk excluido).
- Capacidades de generación de texto, razonamiento o tool calling: no disponibles (modelo específico de TTS).

## Casos de uso

- Lectura en voz alta en aplicaciones de lectura móvil: ZenReader emplea los archivos GGUF para narrar documentos sin conexión, aprovechando que el paquete completo ocupa aproximadamente 0,1 GB.
- Accesibilidad para personas con discapacidad visual en Android: la inferencia en CPU permite usar el TTS en dispositivos sin GPU dedicada y sin consumo de datos.
- Asistentes de voz privados en el dispositivo: al no enviar texto a servidores externos, se preserva la confidencialidad en aplicaciones de notas, correo o mensajería.
- Generación de audiolibros y pódcast de forma local: el soporte de ocho idiomas permite narrar contenidos multilingües con voces predefinidas.
- Subtitulado y doblaje de bajo coste: adecuado para prototipos en los que se requiere síntesis multilingüe sin infraestructura en la nube.
- Sistemas embebidos y kioscos sin conectividad: el reducido tamaño en Q8_0 facilita el despliegue en hardware con pocos recursos de memoria.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: el backbone ocupa 54,1 MB y el decoder 24,5 MB en Q8_0; el paquete completo del repositorio es de 0,1 GB, por lo que cabe en la memoria de cualquier dispositivo móvil actual.
- GPU recomendadas: la inferencia está orientada a CPU de Android; no se especifican GPU.
- Cabe en GPU de consumo: sí, en principio cualquier GPU con más de 1 GB de memoria libre; no se indica compatibilidad específica con RTX 4090, A100 o H100.
- Opciones de despliegue: ejecución en CPU de Android mediante ZenReader; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ZenReader NeuTTS Mini 1 | 37.043.409 | 8 | GGUF Q8_0 | NeuTTS Open License v1.1 | Hugging Face (espejo de neuphonic/neutts-mini-1) |
| neuphonic/neutts-mini-1 | No disponible | No disponible | No disponible | NeuTTS Open License v1.1 | Hugging Face (original) |
| Qwen3-TTS | No disponible | No disponible | No disponible | Apache 2.0 (según model card) | No disponible |

## Limitaciones y advertencias

- La licencia NeuTTS Open License v1.1 es gratuita para uso comercial solo por debajo de un millón de dólares de ingresos anuales; por encima, se requiere autorización de Neuphonic Limited.
- El paquete no incluye el codificador de voz, por lo que no admite clonación de voz ni voces nuevas sin archivos adicionales.
- El japonés está excluido (sin diccionario Open JTalk), pese a que la lista de idiomas no lo incluye explícitamente.
- No se documenta la calidad de la síntesis ni métricas MOS en la información disponible.
- Al ser un espejo sin modificar, la actualización y el mantenimiento dependen del proyecto original neuphonic/neutts.
- Riesgo de alucinación y sesgos del modelo: no evaluado en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yeqiao/zenreader-neutts-mini-1
- Modelo original: https://huggingface.co/neuphonic/neutts-mini-1
- Repositorio NeuTTS: https://github.com/neuphonic/neutts
- Licencia: LICENSE (incluida en el repositorio)
