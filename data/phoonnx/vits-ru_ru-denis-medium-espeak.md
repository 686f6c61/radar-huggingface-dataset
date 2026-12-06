# Phoonnx/vits-ru_ru-denis-medium-espeak

## Resumen

vits-ru_ru-denis-medium-espeak es un modelo de sintesis de voz (text-to-speech) en ruso basado en la arquitectura VITS, empaquetado en formato ONNX para la libreria phoonnx. El modelo original procede de Rhasspy, concretamente de la voz `denis/medium` del repositorio piper-voices, y ha sido reempaquetado por Phoonnx para su uso con su libreria de TTS basada en ONNX. Se trata de una voz masculina de calidad media para ruso de Rusia (ru-RU).

El modelo resuelve el problema de la sintesis de voz local y ligera: al estar en formato ONNX y tener un tamano de repositorio de 0,1 GB, puede ejecutarse en entornos con recursos limitados sin depender de servicios en la nube. Es relevante para proyectos de asistentes de voz open source, especialmente en el ecosistema OVOS (Open Voice OS), donde se integra mediante el plugin `ovos-tts-plugin-phoonnx`. La entrada de texto se realiza a traves de fonemas espeak en alfabeto IPA, lo que requiere la instalacion de espeak-ng.

Cabe senalar que el autor indica que esta voz ha sido reentrenada por el upstream sobre los modelos base de Piper 1.5, y que la version reentrenada es `Phoonnx/vits-ru_ru-denis-medium-espeak-v2`, que reemplaza a este repositorio. El modelo se distribuye bajo licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica ventana de contexto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ruso (ru-RU) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo end-to-end que combina un encoder de texto, un prior variacional, un decoder basado en flujos normalizadores y un discriminador adversarial para el entrenamiento. VITS sintetiza waveform directamente a partir de fonemas, sin necesidad de un vocoder separado en inferencia. La voz `denis` es de calidad "medium" dentro de la taxonomia de Piper.

El entrenamiento original corresponde a Rhasspy, que segun la model card reentreno esta voz sobre los modelos base de Piper 1.5. No se dispone de informacion sobre el numero de tokens, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La entrada de texto se procesa mediante el fonemizador `EspeakPhonemizer` de la libreria scriptconv, que convierte el texto normalizado en fonemas espeak en alfabeto IPA antes de pasarlos al modelo.

## Capacidades

- Sintesis de voz (text-to-speech) en ruso de Rusia (ru-RU) a partir de texto.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Conversion de texto a fonemas espeak en alfabeto IPA como paso previo a la sintesis.
- Integracion con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecucion en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso (es un modelo puramente TTS).
- No dispone de modo thinking, vision ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en ruso: el modelo puede integrarse en OVOS como motor TTS para leer respuestas del asistente, gracias a su formato ONNX ligero y su plugin nativo.
- Lectura de notificaciones y alertas en aplicaciones de escritorio: al ocupar solo 0,1 GB, puede empaquetarse dentro de aplicaciones de escritorio que necesiten sintesis de voz offline en ruso sin dependencias de red.
- Accesibilidad para personas con discapacidad visual: permite leer en voz alta contenido de pantalla o documentos en ruso en tiempo real, ejecutandose localmente en el dispositivo del usuario.
- Sistemas de megafonia y anuncios automatizados: puede generar avisos pregrabados o dinamicos en ruso para estaciones, aeropuertos o comercios, con sintesis bajo demanda.
- Prototipado de interfaces conversacionales: los desarrolladores pueden usar la voz para probar flujos de dialogo en ruso antes de invertir en voces comerciales de mayor calidad.
- Generacion de audio para contenido educativo: permite crear locuciones en ruso para cursos, audiolibros o material de aprendizaje de idiomas, con control programatico desde Python.
- Integracion en navegador mediante phoonnx.js: permite ofrecer sintesis de voz en ruso en aplicaciones web sin backend, usando el demo de TigreGotico como referencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio ocupa 0,1 GB, por lo que el modelo es muy ligero y cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con soporte ONNX Runtime; no se requiere una GPU dedicada, ya que el modelo puede ejecutarse en CPU.
- Cabe en GPU consumer: si, en cualquier GPU consumer moderna (por ejemplo, GTX 1050, RTX 3060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| vits-ru_ru-denis-medium-espeak (este modelo) | VITS | ru-RU | ONNX | MIT | Hugging Face, phoonnx |
| vits-ru_ru-denis-medium-espeak-v2 | VITS | ru-RU | ONNX | MIT | Hugging Face, phoonnx (reemplaza a este) |
| Otras voces Piper ru_RU (por ejemplo, irina) | VITS | ru-RU | ONNX | MIT (upstream) | rhasspy/piper-voices |

No se dispone de datos de rendimiento comparativo entre estas voces en la informacion proporcionada.

## Limitaciones y advertencias

- El autor indica que este repositorio queda reemplazado por `Phoonnx/vits-ru_ru-denis-medium-espeak-v2`, reentrenado sobre los modelos base de Piper 1.5; se recomienda usar la version v2.
- La sintesis depende de espeak-ng para la fonemizacion; sin el instalado, phoonnx usa espyak, cuyos fonemas pueden diferir y provocar errores de pronunciacion en algunas palabras.
- Solo soporta ruso (ru-RU); no es multilingue.
- Es una voz de calidad "medium", por lo que la naturalidad y prosodia son inferiores a las de voces de mayor calidad o modelos neuronales mas grandes.
- Riesgo de pronunciacion incorrecta en palabras con grafia ambigua, nombres propios o terminos extranos al ruso, debido a la fonemizacion basada en reglas de espeak.
- No se dispone de informacion sobre sesgos del dataset de entrenamiento ni sobre el volumen y composicion de los datos usados.
- La licencia MIT del upstream permite uso comercial, pero se recomienda verificar los terminos del repositorio original rhasspy/piper-voices.
- No apta para tareas de razonamiento, generacion de texto, codigo ni agentes; su unico proposito es la sintesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-ru_ru-denis-medium-espeak
- Version reentrenada (v2): https://huggingface.co/Phoonnx/vits-ru_ru-denis-medium-espeak-v2
- Upstream en piper-voices: https://huggingface.co/rhasspy/piper-voices/tree/main/ru/ru_RU/denis/medium
- Libreria phoonnx: https://github.com/TigreGotico/phoonnx
- Libreria scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
