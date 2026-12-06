# Phoonnx/matcha-proxectonos_icia-matcha-phonemes

## Resumen

Matcha-proxectonos_icia-matcha-phonemes es un modelo de sintesis de voz (text-to-speech) de tipo Matcha-TTS, desarrollado originalmente por Proxecto Nós y empaquetado por Phoonnx en formato ONNX para su uso con la libreria phoonnx. El modelo genera audio a partir de texto en gallego (gl-ES) y resuelve el problema de la sintesis de voz en una lengua de bajos recursos como el gallego, ofreciendo una via de integracion sencilla en aplicaciones Python y en el asistente OVOS.

El modelo se distribuye como un artefacto ya convertido a ONNX (repo de 0,1 GB), lo que elimina la necesidad de disponer de PyTorch en produccion y facilita el despliegue en entornos ligeros. La entrada de texto no es texto plano directo, sino fonemas en alfabeto Cotovia, generados por el fonemizador `CotoviaPhonemizer` de la libreria scriptconv. Esto implica que el pipeline completo requiere tanto phoonnx como el extra `scriptconv[gl]`.

Es relevante ahora porque cubre una lengua con escasa oferta de TTS de calidad y porque su empaquetado ONNX lo hace directamente consumible desde Python y desde OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`. La licencia Apache 2.0 permite uso comercial, aunque conviene verificar la procedencia de los datos de entrenamiento del modelo original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Matcha-TTS (modelo acustico basado en flow matching, empaquetado en ONNX) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no procesa contexto conversacional) |
| Tipos de cuantizacion | no disponible (se distribuye como ONNX; no se documentan variantes cuantizadas) |
| Idiomas soportados | gallego (gl-ES) |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX (repo de 0,1 GB) |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura Matcha-TTS, un modelo acustico de sintesis de voz que emplea flow matching condicionado por fonemas para generar mel-espectrogramas, que posteriormente se convierten en forma de onda. El artefacto publicado por Phoonnx es una conversion a ONNX del modelo original de Proxecto Nós (`proxectonos/Nos_TTS-icia-matcha-phonemes`), orientada a inferencia sin dependencia de PyTorch.

No se dispone de informacion en la documentacion proporcionada sobre el numero de tokens de entrenamiento, la composicion del dataset, ni sobre si se aplicaron etapas de RLHF, DPO o ajuste fino especifico. Tampoco se detalla el vocoder utilizado para la conversion de mel-espectrograma a audio. La innovacion principal del empaquetado es la integracion con el front-end de texto de phoonnx: scriptconv normaliza el texto y lo convierte a fonemas Cotovia mediante `CotoviaPhonemizer`, que es el formato de entrada esperado por el modelo.

## Capacidades

- Sintesis de voz (text-to-speech) en gallego (gl-ES) a partir de fonemas en alfabeto Cotovia.
- Generacion de audio en formato WAV mediante la API `synthesize_wav` de phoonnx.
- Integracion con OVOS a traves del plugin `ovos-tts-plugin-phoonnx`, seleccionable en `mycroft.conf`.
- Normalizacion y fonemizacion de texto de entrada mediante scriptconv (extra `scriptconv[gl]`).
- Inferencia en ONNX, sin requerir PyTorch en tiempo de ejecucion.
- No soporta tool calling, function calling, agentes, vision, audio de entrada ni modo de razonamiento: es exclusivamente un modelo TTS.

## Casos de uso

- Asistentes de voz en gallego: el modelo se integra en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, permitiendo respuestas habladas en gl-ES en un asistente domestico o de escritorio.
- Lectura de contenido web o documentos en gallego: se puede canalizar texto de articulos, noticias o documentacion a traves de scriptconv y phoonnx para generar audio accesible.
- Accesibilidad para personas con discapacidad visual: sintesis de texto a voz en gallego para lectores de pantalla o aplicaciones de lectura asistida.
- Locuciones para contenido multimedia: generacion de narraciones en gallego para videos, podcasts o materiales educativos sin necesidad de grabacion humana.
- Sistemas de anuncios y avisos automatizados: integracion en aplicaciones de transporte, comercio o administracion publica que necesiten emitir mensajes hablados en gallego.
- Prototipado rapido de interfaces de voz: al ser un artefacto ONNX ligero (0,1 GB) y con licencia Apache 2.0, es adecuado para experimentar en entornos de desarrollo sin infraestructura GPU dedicada.
- Investigacion en TTS para lenguas de bajos recursos: sirve como base reproducible para comparar o ajustar modelos Matcha-TTS en gallego.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; al ser un modelo TTS de 0,1 GB en ONNX, es previsible que quepa en CPU y en GPU de gama baja, pero no se documentan cifras oficiales.
- GPU recomendadas: no disponible. Por el tamano del artefacto, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: previsiblemente si, dado el tamano del repo (0,1 GB), aunque no se confirma en la documentacion.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS. Al ser ONNX, es compatible con ONNX Runtime; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo TTS de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Phoonnx/matcha-proxectonos_icia-matcha-phonemes | Matcha-TTS (ONNX) | Gallego (gl-ES) | Apache 2.0 | ONNX | Hugging Face, via phoonnx/OVOS |
| proxectonos/Nos_TTS-icia-matcha-phonemes | Matcha-TTS | Gallego (gl-ES) | Apache 2.0 | no disponible en la informacion | Hugging Face (modelo upstream) |
| Otros modelos Matcha-TTS de la coleccion Phoonnx | Matcha-TTS (ONNX) | Multiples idiomas | segun modelo | ONNX | Hugging Face, via phoonnx |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo solo soporta gallego (gl-ES); no es multilingue.
- La entrada debe ser fonemas en alfabeto Cotovia, no texto plano; requiere el pipeline de scriptconv con el extra `scriptconv[gl]`.
- No se documentan sesgos especificos, pero al entrenarse en una lengua de bajos recursos puede presentar menor robustez ante variantes dialectales o vocabulario tecnico.
- Riesgo de alucinacion acustica o pronunciacion incorrecta en palabras fuera del dominio de entrenamiento; no se han publicado evaluaciones al respecto.
- La licencia declarada es Apache 2.0, pero conviene verificar la procedencia y licencia de los datos de entrenamiento del modelo upstream antes de un uso comercial a gran escala.
- El modelo tiene 106 descargas y 0 likes, lo que sugiere una validacion comunitaria muy limitada; no se han publicado benchmarks ni evaluaciones de calidad.
- No apto para tareas de generacion de texto, razonamiento, codigo o vision: es exclusivamente un modelo TTS.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/matcha-proxectonos_icia-matcha-phonemes
- Modelo upstream: https://huggingface.co/proxectonos/Nos_TTS-icia-matcha-phonemes
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion Matcha-TTS de Phoonnx: https://huggingface.co/collections/Phoonnx/matcha-tts-6af8ea8f6a5b1af4d985d2ad
