# Phoonnx/coqui-vits-es-css10-vits

## Resumen

Phoonnx/coqui-vits-es-css10-vits es un modelo de sintesis de voz (text-to-speech) en espanol basado en la arquitectura VITS, originalmente entrenado por Coqui y empaquetado en formato ONNX por Phoonnx para su uso con la libreria phoonnx. El modelo convierte texto en espanol directamente en audio, tomando como entrada caracteres (graphemes) en lugar de fonemas, lo que simplifica la integracion en pipelines sin necesidad de un fonemizador externo.

El modelo procede del catalogo oficial de Coqui TTS (version 0.8.0), concretamente del checkpoint `tts_models--es--css10--vits`, entrenado sobre el corpus CSS10 (Common Voice Single Speaker 10), un conjunto de diez voces individuales en distintos idiomas. La version publicada aqui ha sido convertida a ONNX y empaquetada para el ecosistema phoonnx, que la expone tanto como libreria Python como a traves del plugin `ovos-tts-plugin-phoonnx` para asistentes OVOS.

Con apenas 0,1 GB de repositorio, es un modelo ligero orientado a sintesis de voz de un solo hablante en espanol, adecuado para despliegues en entornos con recursos limitados, asistentes de voz locales y aplicaciones de lectura en voz alta. Su licencia BSD-3-Clause permite uso comercial sin restricciones significativas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no aplica contexto de texto) |
| Tipos de cuantizacion | no disponible (pesos ONNX; cuantizacion no documentada) |
| Idiomas soportados | espanol (es) |
| Licencia | BSD-3-Clause |
| Formato de pesos | ONNX |
| Entrada de texto | caracteres (graphemes) |
| Voces | una sola voz (coqui/es-css10-vits) |
| Tamano del repositorio | 0,1 GB |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de sintesis de voz que combina un codificador de texto, un prior variacional condicionado por texto, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con perdidas de dominio temporal y espectral. Este diseno permite generar audio de forma directa desde texto sin necesidad de un modelo acustico y un vocoder separados, lo que reduce la latencia y simplifica el despliegue.

El modelo fue entrenado por Coqui sobre el corpus CSS10 en espanol, un conjunto de una sola hablante con audio transcrito. La entrada de texto se realiza a nivel de caracteres (graphemes) mediante el `GraphemePhonemizer` de la libreria scriptconv, que normaliza el texto y lo convierte en la secuencia de entrada del modelo. No se dispone de informacion sobre el numero exacto de tokens de entrenamiento, la composicion detallada del dataset ni si se aplicaron tecnicas de RLHF o DPO (no aplicables tipicamente a TTS). La innovacion principal de esta publicacion es el empaquetado en ONNX para phoonnx, que facilita la inferencia portable en Python y en OVOS.

## Capacidades

- Sintesis de voz en espanol a partir de texto plano.
- Entrada a nivel de caracteres (graphemes), sin necesidad de fonemizacion manual.
- Generacion de audio en formato WAV mediante la API `synthesize_wav`.
- Integracion con el ecosistema OVOS a traves del plugin `ovos-tts-plugin-phoonnx`.
- Normalizacion de texto previa mediante scriptconv.
- Modelo de un solo hablante (voz unica).
- Inferencia via ONNX, portable a distintos entornos.
- No soporta tool calling, agentes, vision, audio de entrada ni modo thinking (es un modelo TTS puro).

## Casos de uso

- Lectura en voz alta de articulos o documentos: el modelo convierte texto en espanol en audio WAV de forma directa, adecuado para aplicaciones de accesibilidad y lectores de pantalla.
- Asistentes de voz locales (OVOS): se integra mediante `ovos-tts-plugin-phoonnx` configurando la voz `coqui/es-css10-vits` en `mycroft.conf`, permitiendo respuestas habladas sin dependencia de servicios en la nube.
- Generacion de audiolibros o podcasts automatizados: al ser un modelo ligero (0,1 GB) y ONNX, puede ejecutarse en servidores modestos para sintetizar grandes volumenes de texto de forma por lotes.
- Sistemas de navegacion o avisos por voz: la baja huella del modelo permite desplegarlo en dispositivos embebidos o de borde para anuncios hablados en tiempo real.
- Prototipado rapido de interfaces conversacionales: la API Python de phoonnx permite integrar TTS en prototipos con pocas lineas de codigo.
- Educacion y aprendizaje de idiomas: sintesis de frases en espanol para ejercicios de pronunciacion o dictado.
- Automatizacion de contenidos multimedia: generacion de narraciones para videos o presentaciones a partir de guiones de texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; el repositorio ocupa 0,1 GB, por lo que la huella en memoria es reducida y probablemente inferior a 1 GB en FP32.
- GPU recomendadas: no disponible; al ser un modelo pequeno, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) deberia ser suficiente, aunque no se documentan requisitos oficiales.
- Cabe en GPU consumer: si, previsiblemente en cualquier GPU con al menos 1-2 GB de memoria, aunque no se confirma en la informacion disponible.
- Opciones de despliegue: phoonnx (Python), plugin `ovos-tts-plugin-phoonnx` para OVOS; al estar en ONNX, puede ejecutarse con ONNX Runtime. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Voces | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Phoonnx/coqui-vits-es-css10-vits | VITS | es | 1 | ONNX | BSD-3-Clause | Hugging Face |
| Coqui tts_models--es--css10--vits (original) | VITS | es | 1 | Checkpoint Coqui | BSD-3-Clause | GitHub Coqui TTS |
| Otros modelos VITS empaquetados por Phoonnx | VITS | varios | 1 | ONNX | segun modelo | Coleccion VITS en Hugging Face |

No se dispone de datos de rendimiento comparativo (MOS, latencia) en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo de un solo hablante: no permite seleccionar distintas voces ni estilos.
- Entrenado sobre CSS10, un corpus limitado; la naturalidad y cobertura prosodica pueden ser inferiores a modelos TTS mas recientes y de mayor tamano.
- Entrada a nivel de caracteres: puede producir errores de pronunciacion en palabras extranas, siglas o numeros no normalizados correctamente por scriptconv.
- Riesgo de artefactos o pronunciaciones incorrectas en texto con puntuacion atipica o mezcla de idiomas.
- Solo soporta espanol; no se documenta variante dialectal concreta.
- No se documentan sesgos especificos, pero al derivar de un corpus de una sola hablante puede reflejar caracteristicas de esa voz.
- Licencia BSD-3-Clause: permite uso comercial, pero conviene conservar el aviso de copyright y la atribucion a Coqui y Phoonnx.
- No se documentan limitaciones de longitud de texto; textos muy largos probablemente requieran segmentacion manual.
- Alucinacion no aplica en el sentido de LLM, pero si puede generar audio incoherente ante entradas mal formadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/coqui-vits-es-css10-vits
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Coleccion VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
- Checkpoint original de Coqui: https://github.com/coqui-ai/TTS/releases/download/v0.8.0_models/tts_models--es--css10--vits.zip
- Repositorio Coqui TTS: https://github.com/coqui-ai/TTS
