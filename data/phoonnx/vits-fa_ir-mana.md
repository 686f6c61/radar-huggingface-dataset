# Phoonnx/vits-fa_ir-mana

## Resumen

vits-fa_ir-mana es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por MahtaFetrat como parte del proyecto Mana-Persian-Piper y empaquetado por Phoonnx para su librería ONNX de TTS. El modelo convierte texto en persa (fa-IR) en audio inteligible, tomando como entrada fonemas generados por espeak-ng en alfabeto IPA. Su propósito es proporcionar una voz en persa de código abierto, ligera y ejecutable en local, dentro del ecosistema phoonnx y del asistente OVOS.

El modelo se distribuye en formato ONNX con un tamaño de repositorio de aproximadamente 0,1 GB, lo que lo hace adecuado para despliegues en dispositivos con recursos limitados. Está publicado bajo licencia MIT y cuenta con 109 descargas en Hugging Face, sin likes registrados. La relevancia actual radica en la escasez de voces TTS de calidad para persa en formatos portables y con licencias permisivas.

Al tratarse de un modelo VITS, combina un codificador de texto, un predictor de duración y un decodificador acústico con un vocoder integrado en un único paso de inferencia, lo que simplifica el despliegue frente a pipelines de dos etapas. No se dispone de información sobre el número de parámetros ni la longitud de contexto en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | VITS |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | fa-IR (persa) |
| Licencia | MIT |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech), un modelo generativo condicional que integra en un solo sistema el codificador de texto, el predictor de duración, el decodificador acústico basado en flujos normalizadores y un vocoder de dominio temporal. Esta integración permite la síntesis en un único paso de inferencia, sin necesidad de un vocoder externo, lo que reduce la latencia y la complejidad del despliegue.

La entrada de texto no es directa: el modelo espera fonemas en alfabeto IPA generados por espeak-ng, que phoonnx obtiene a través de la librería scriptconv mediante el fonemizador `EspeakPhonemizer`. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF o DPO. El modelo original proviene de MahtaFetrat/Mana-Persian-Piper, que a su vez se basa en el formato Piper, aunque la model card no detalla el proceso de entrenamiento.

## Capacidades

- Síntesis de voz a partir de texto en persa (fa-IR), con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante espeak-ng, con normalización previa del texto a través de scriptconv.
- Ejecución en Python mediante la librería phoonnx y en el asistente de voz OVOS a través del plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js, con entrada por espeak o Unicode.
- No soporta tool calling, function calling ni razonamiento multi-paso, al ser un modelo puramente de TTS.
- Capacidad multilingüe limitada al persa; no se documentan otras lenguas.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz en persa: integración en OVOS mediante el plugin `ovos-tts-plugin-phoonnx`, configurando la voz en `mycroft.conf` para que el asistente responda en fa-IR con síntesis local y sin dependencia de servicios en la nube.
- Lectura de contenido web en persa: conversión de artículos o noticias a audio para aplicaciones de accesibilidad o consumo en movilidad, aprovechando el reducido tamaño del modelo (0,1 GB) para ejecución en servidores modestos.
- Sistemas de navegación por voz: generación de instrucciones habladas en persa para aplicaciones de mapas o transporte, con baja latencia al tratarse de un modelo VITS de un solo paso.
- Audiolibros y podcasts automatizados: síntesis por lotes de textos largos en persa, con la salvedad de que la calidad depende de la fonemización correcta por espeak-ng.
- Integración en aplicaciones de escritorio o web: uso de phoonnx.js para ejecutar la voz directamente en el navegador, sin backend, útil para demos o herramientas educativas.
- Prototipado de interfaces conversacionales: pruebas de concepto de IVR o chatbots de voz en persa con licencia MIT, que permite uso comercial sin restricciones adicionales.
- Investigación en TTS para lenguas de bajos recursos: punto de partida para experimentos de fine-tuning o comparación de arquitecturas VITS en persa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB) se infiere un modelo ligero, pero no se confirma el consumo exacto.
- GPU recomendadas: no disponible; al ser un modelo ONNX de pequeño tamaño, es probable que funcione en CPU, pero no se documenta.
- Compatibilidad con GPU de consumo: no confirmada; el tamaño reducido sugiere que cabría en GPUs de gama baja, pero no hay datos oficiales.
- Opciones de despliegue: phoonnx (Python), phoonnx.js (navegador), plugin `ovos-tts-plugin-phoonnx` para OVOS. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|
| vits-fa_ir-mana | VITS | fa-IR | MIT | ONNX | 0,1 GB |
| MahtaFetrat/Mana-Persian-Piper (upstream) | VITS (Piper) | fa-IR | MIT | no disponible | no disponible |
| Otras voces VITS de la colección Phoonnx | VITS | varios | según modelo | ONNX | variable |

No se dispone de datos de benchmarks ni de parámetros para establecer una comparación cuantitativa con alternativas. El modelo upstream Mana-Persian-Piper es la referencia directa, del que este empaquetado deriva.

## Limitaciones y advertencias

- El modelo solo sintetiza persa (fa-IR); no soporta otros idiomas.
- La calidad de la síntesis depende de la fonemización de espeak-ng; si se usa el port espyak, algunos fonemas difieren y el modelo puede pronunciar mal ciertas palabras, según advierte la model card.
- No se dispone de información sobre sesgos, riesgo de alucinación (no aplica a TTS en el sentido habitual) ni evaluación de calidad subjetiva (MOS).
- La licencia MIT permite uso comercial, pero se recomienda verificar la licencia del modelo upstream y de espeak-ng, que se distribuye bajo GPL.
- El modelo requiere instalar espeak-ng o el extra `phoonnx[espeak]`; sin esta dependencia no funciona.
- No hay datos sobre robustez ante texto con números, abreviaturas o caracteres especiales; la normalización depende de scriptconv.
- El repo tiene 0 likes y 109 descargas, lo que indica una validación comunitaria muy limitada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-fa_ir-mana
- Modelo upstream: https://huggingface.co/MahtaFetrat/Mana-Persian-Piper
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
