# Phoonnx/vits-en_us-lessac-low

## Resumen

vits-en_us-lessac-low es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy dentro del proyecto Piper y empaquetado por Phoonnx para su librería ONNX de TTS. El modelo convierte texto en inglés estadounidense en audio, tomando como entrada fonemas IPA generados mediante espeak-ng en lugar de texto crudo, lo que reduce la ambigüedad de pronunciación y simplifica el front-end lingüístico.

La variante "low" hace referencia a la calidad de síntesis dentro de la escala de Piper (low, medium, high), lo que implica un modelo de menor tamaño y menor coste computacional, adecuado para despliegue en dispositivos con recursos limitados o para síntesis en tiempo real. El repositorio ocupa aproximadamente 0,1 GB y se distribuye en formato ONNX, lo que permite inferencia eficiente en CPU y GPU.

Su relevancia actual reside en su integración con el ecosistema OVOS (Open Voice OS) mediante el plugin `ovos-tts-plugin-phoonnx`, así como en la posibilidad de ejecutarlo directamente en el navegador a través de phoonnx.js. Está publicado bajo licencia MIT, lo que facilita su uso comercial y su incorporación en asistentes de voz autoalojados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no procesa contexto conversacional) |
| Tipos de cuantizacion | no disponible (los pesos se distribuyen en ONNX; la variante "low" implica menor tamaño) |
| Idiomas soportados | inglés estadounidense (en-US) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak en alfabeto IPA |
| Voz | lessac (femenina, en-US) |
| Calidad | low (escala Piper: low/medium/high) |
| Tamaño del repositorio | 0,1 GB |

## Arquitectura y entrenamiento

VITS es una arquitectura end-to-end de síntesis de voz que combina un codificador variacional, un prior normalizing flow, un decodificador generativo basado en HiFi-GAN y un discriminador adversarial entrenado con aprendizaje adversario. Este diseño permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el pipeline.

El modelo original fue entrenado por Rhasspy como parte de Piper, un sistema de TTS neuronal orientado a asistentes de voz locales. La entrada no es texto directo, sino fonemas IPA producidos por espeak-ng; el paquete de Phoonnx incluye el front-end `scriptconv`, que normaliza el texto y lo convierte a fonemas mediante `EspeakPhonemizer`. No se dispone de información sobre el número exacto de horas de audio, composición del dataset ni si se aplicaron técnicas de RLHF (no aplicables a TTS). La innovación destacable es el empaquetado ONNX listo para inferencia multiplataforma y la integración con OVOS y el navegador.

## Capacidades

- Síntesis de voz a partir de texto en inglés estadounidense, con salida en formato WAV.
- Conversión de texto a fonemas IPA mediante espeak-ng o el port espyak.
- Generación de audio de calidad "low", optimizada para velocidad y bajo consumo.
- Integración como plugin de TTS en OVOS mediante `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador mediante phoonnx.js, con demo en vivo disponible.
- No soporta tool calling, agentes, razonamiento multi-paso ni otras capacidades de modelos de lenguaje.
- No soporta visión ni audio de entrada; es exclusivamente TTS.
- Capacidad multilingüe limitada a en-US.

## Casos de uso

- Asistentes de voz autoalojados: el modelo se integra en OVOS como módulo TTS, permitiendo respuestas habladas en local sin depender de servicios en la nube, gracias a su licencia MIT y su reducido tamaño.
- Síntesis en tiempo real en dispositivos de borde: al ser la variante "low", su coste computacional es bajo y puede ejecutarse en Raspberry Pi u otros SBC para lectura de notificaciones o avisos.
- Lectura de textos en aplicaciones web: mediante phoonnx.js, se puede sintetizar voz directamente en el navegador sin backend, útil para accesibilidad o lectura de contenido.
- Generación de audiolibros o podcasts de bajo coste: el modelo permite convertir grandes volúmenes de texto en audio por lotes, con la ventaja de que la entrada fonémica produce pronunciaciones consistentes.
- Sistemas de megafonía o anuncios automatizados: para mensajes cortos y repetitivos en inglés, la latencia baja y el tamaño reducido facilitan el despliegue en hardware modesto.
- Pruebas y prototipado de pipelines TTS: sirve como referencia para comparar calidad y rendimiento frente a variantes medium/high de Piper o frente a otros modelos VITS dentro de la colección de Phoonnx.
- Integración en entornos educativos o de investigación: al ser ONNX y MIT, es adecuado para experimentar con front-ends fonémicos y comparar espeak-ng frente a espyak.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB) y la variante "low", se espera un consumo de memoria muy reducido, apto para CPU.
- GPU recomendadas: no se especifican; el formato ONNX permite ejecución en CPU y en GPU convencionales. Para despliegues masivos podría usarse cualquier GPU con soporte ONNX Runtime (por ejemplo, T4, A10, RTX 3060 o superiores).
- ¿Cabe en GPU de consumo? Sí, con alta probabilidad, dado el reducido tamaño del modelo; también en CPU.
- Opciones de despliegue: phoonnx (Python), ovos-tts-plugin-phoonnx (OVOS), phoonnx.js (navegador), ONNX Runtime directamente.
- Latencia y throughput estimados: no disponibles; la variante "low" está diseñada para síntesis rápida, pero no se aportan cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Calidad | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| vits-en_us-lessac-low (este modelo) | VITS | en-US | low | MIT | ONNX | Hugging Face (Phoonnx) |
| vits-en_us-lessac-medium | VITS | en-US | medium | MIT | ONNX | Colección VITS de Phoonnx / Piper |
| vits-en_us-lessac-high | VITS | en-US | high | MIT | ONNX | Colección VITS de Phoonnx / Piper |
| Piper voces en otros idiomas | VITS | varios | low/medium/high | MIT | ONNX | rhasspy/piper-voices |

La comparación se limita a variantes de la misma familia Piper/VITS, ya que no se dispone de datos de benchmarks frente a otros sistemas TTS. La diferencia principal entre ellas es la calidad de síntesis y el coste computacional, no la arquitectura ni la licencia.

## Limitaciones y advertencias

- Solo soporta inglés estadounidense (en-US); no es multilingüe.
- La calidad "low" puede producir artefactos o prosodia menos natural que las variantes medium y high.
- Requiere espeak-ng instalado para generar los fonemas; si se usa el port espyak, algunos fonemas difieren y pueden provocar pronunciaciones incorrectas.
- No es un modelo de lenguaje: no razona, no sigue instrucciones complejas ni soporta tool calling.
- Riesgo de alucinación no aplica en el sentido de LLM, pero puede generar pronunciaciones erróneas ante texto no normalizado o abreviaturas no contempladas por el front-end.
- Aunque la licencia es MIT, conviene verificar la licencia del modelo upstream en rhasspy/piper-voices y de espeak-ng para uso comercial.
- No se dispone de información sobre sesgos de voz (género, acento) más allá de la voz lessac femenina.
- El rendimiento en producción depende del front-end de normalización de texto; textos con números, siglas o símbolos pueden requerir preprocesado adicional.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-en_us-lessac-low
- Modelo upstream (Piper): https://huggingface.co/rhasspy/piper-voices/tree/main/en/en_US/lessac/low
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en vivo: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
