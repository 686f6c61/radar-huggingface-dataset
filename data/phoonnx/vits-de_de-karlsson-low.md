# Phoonnx/vits-de_de-karlsson-low

## Resumen

vits-de_de-karlsson-low es un modelo de síntesis de voz (text-to-speech) basado en la arquitectura VITS, desarrollado originalmente por Rhasspy como parte de su colección de voces Piper y empaquetado por Phoonnx para su librería ONNX de TTS. El modelo genera audio a partir de texto en alemán (de-DE) utilizando fonemas espeak como entrada, lo que lo hace ligero y adecuado para despliegue en entornos con recursos limitados.

La relevancia de este modelo radica en su empaquetado específico para el ecosistema phoonnx, que permite su uso tanto en Python como en el asistente de voz OVOS (Open Voice OS). Al estar basado en VITS y distribuirse en formato ONNX, puede ejecutarse en CPU sin necesidad de GPU, lo que lo convierte en una opción práctica para asistentes de voz locales, sistemas embebidos y aplicaciones de domótica que requieren síntesis de voz en alemán con baja latencia.

El modelo se distribuye bajo licencia MIT, tiene un tamaño de repositorio de aproximadamente 0,1 GB y está etiquetado como variante "low" (baja calidad/recursos) dentro de la colección de voces Piper. Su entrada de texto se procesa mediante fonemización con espeak-ng, lo que introduce una dependencia externa que debe tenerse en cuenta en el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (Variational Inference with adversarial learning for end-to-end Text-to-Speech) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | no disponible (se distribuye en ONNX; variante "low" del upstream) |
| Idiomas soportados | aleman (de-DE) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Entrada de texto | fonemas espeak, alfabeto IPA |
| Tamano del repositorio | 0,1 GB |
| Autor original | Rhasspy (upstream: rhasspy/piper-voices) |
| Empaquetador | Phoonnx |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en normalizing flows y un discriminador adversarial para el entrenamiento. Este diseño permite generar audio de forma directa a partir de fonemas sin necesidad de un vocoder separado, lo que reduce la latencia y simplifica el pipeline de inferencia. La variante "low" del upstream Piper está optimizada para un menor consumo de recursos, a costa de una calidad de audio inferior a las variantes "medium" o "high".

No se dispone de información detallada sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO en la información proporcionada. El modelo es una conversión del checkpoint original de Rhasspy (rhasspy/piper-voices/de/de_DE/karlsson/low) al formato ONNX para su uso con phoonnx. La entrada de texto requiere fonemización previa mediante espeak-ng (o la implementación espyak incluida en el extra `phoonnx[espeak]`), y el front-end de texto se gestiona a través de la librería scriptconv.

## Capacidades

- Síntesis de voz a partir de texto en alemán (de-DE) con salida en formato WAV.
- Generación de audio mediante fonemas espeak en alfabeto IPA.
- Ejecución en CPU gracias al formato ONNX, sin requerir GPU.
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Uso en Python a través de `TTSModelManager` de la librería phoonnx.
- Disponibilidad en navegador mediante phoonnx.js (con entrada espeak o unicode).
- No soporta tool calling, function calling ni razonamiento multi-paso (es un modelo TTS puro).
- Capacidad multilingüe limitada exclusivamente al alemán.
- No dispone de modo thinking, visión ni audio de entrada.

## Casos de uso

- Asistentes de voz locales en alemán: el modelo puede integrarse en OVOS para sintetizar respuestas habladas en un asistente doméstico, funcionando en CPU y sin dependencia de servicios en la nube, lo que preserva la privacidad y reduce costes operativos.

- Domótica y control por voz: en sistemas de hogar conectado que requieren confirmaciones habladas en alemán (por ejemplo, "la luz del salón se ha encendido"), el modelo ofrece una latencia baja y un consumo de recursos mínimo adecuado para dispositivos embebidos como Raspberry Pi.

- Lectura de notificaciones y alertas: aplicaciones de monitorización o sistemas de alertas pueden convertir mensajes de texto en audio en alemán para notificar al usuario sin requerir interacción visual, aprovechando el reducido tamaño del modelo (0,1 GB).

- Accesibilidad para personas con discapacidad visual: el modelo puede narrar contenido textual en alemán en aplicaciones de lectura de pantalla o lectores de documentos, con la ventaja de ejecutarse localmente y sin coste por uso.

- Generación de audio para pruebas y desarrollo: equipos que construyen pipelines de TTS en alemán pueden usar este modelo como referencia ligera para validar integraciones, comparar calidades entre variantes (low, medium, high) o realizar pruebas de regresión en CI/CD.

- Prototipado de interfaces conversacionales: desarrolladores que crean prototipos de chatbots de voz en alemán pueden emplear el modelo para generar respuestas habladas rápidamente, gracias a su instalación sencilla vía pip y su integración con phoonnx y scriptconv.

- Síntesis en navegador: mediante phoonnx.js, el modelo puede ejecutarse en el navegador para demos interactivas o aplicaciones web que requieran TTS en alemán sin backend, con la limitación de la calidad "low".

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; el modelo se ejecuta en CPU al distribuirse en formato ONNX. El tamaño del repositorio (0,1 GB) sugiere un consumo de memoria RAM del orden de cientos de MB.
- GPU recomendadas: no requeridas; el modelo está diseñado para inferencia en CPU. Cualquier GPU compatible con ONNX Runtime podría acelerar la inferencia, pero no se dispone de datos concretos.
- ¿Cabe en GPU consumer? Sí, con enorme holgura, pero su uso típico es en CPU.
- Opciones de despliegue: phoonnx (Python), OVOS mediante `ovos-tts-plugin-phoonnx`, phoonnx.js en navegador, y ONNX Runtime de forma directa.
- Latencia y throughput estimados: no disponibles en la información proporcionada. La variante "low" del upstream Piper está optimizada para baja latencia en CPU, pero no se han facilitado cifras concretas.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idioma | Licencia | Formato | Tamano | Notas |
|---|---|---|---|---|---|---|
| vits-de_de-karlsson-low (este) | VITS | de-DE | MIT | ONNX | 0,1 GB | Variante low, empaquetado para phoonnx |
| Otras voces Piper de_DE (medium/high) | VITS | de-DE | MIT | ONNX | Mayor | Mayor calidad a costa de más recursos; mismo upstream Rhasspy |
| Coqui TTS (modelos VITS) | VITS | Multilingüe | MPL-2.0 / otras | PyTorch | Variable | Ecosistema más amplio, pero mayor peso y dependencias |
| XTTS-v2 (Coqui) | Transformer + VITS | Multilingüe | Coqui Public Model License | PyTorch | ~1,8 GB | Calidad superior y clonación de voz, pero no comercial libre y mucho más pesado |

La comparativa se basa en características generales de la familia VITS y Piper; no se dispone de datos de benchmarks comparativos en la información proporcionada.

## Limitaciones y advertencias

- Calidad de audio limitada: la variante "low" del upstream Piper prioriza eficiencia sobre fidelidad, por lo que la naturalidad y claridad del audio serán inferiores a variantes medium o high.
- Dependencia de espeak-ng: la fonemización requiere espeak-ng instalado; la alternativa espyak incluida en phoonnx puede producir diferencias fonéticas y pronunciar mal algunas palabras.
- Idioma único: solo soporta alemán (de-DE); no es adecuado para otros idiomas sin un modelo distinto.
- Riesgo de pronunciación incorrecta: al depender de fonemas espeak, palabras extranjeras, siglas o neologismos pueden sintetizarse de forma errónea.
- Sin datos de sesgos: no se dispone de información sobre sesgos de género, acento o dialecto en el dataset de entrenamiento.
- Licencia MIT: permite uso comercial, pero se recomienda verificar la licencia del upstream (rhasspy/piper-voices) y de espeak-ng, que puede tener sus propias condiciones.
- No apto para clonación de voz ni control de estilo: es un modelo TTS de voz fija, sin capacidades de transferencia de estilo o emoción.
- Sin benchmarks publicados: no hay métricas objetivas (MOS, WER) disponibles en la información proporcionada para evaluar su calidad de forma cuantitativa.

## Enlaces

- Hugging Face: https://huggingface.co/Phoonnx/vits-de_de-karlsson-low
- Upstream (Rhasspy Piper voices): https://huggingface.co/rhasspy/piper-voices/tree/main/de/de_DE/karlsson/low
- Repositorio phoonnx: https://github.com/TigreGotico/phoonnx
- Repositorio scriptconv: https://github.com/TigreGotico/scriptconv
- Repositorio phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
