# Phoonnx/vits-hf_community_systemofapwne_piper-de-glados_de_DE-glados-turret-low

## Resumen

El modelo `vits-hf_community_systemofapwne_piper-de-glados_de_DE-glados-turret-low` es un sintetizador de voz (text-to-speech) basado en la arquitectura VITS, empaquetado por el usuario Phoonnx para su librería ONNX `phoonnx`. El modelo original fue entrenado por systemofapwne como parte del proyecto Piper y deriva de la colección `piper-de-glados`, una serie de voces que imitan el timbre del personaje GLaDOS del videojuego Portal.

Se trata de una voz en alemán (`de-DE`) de calidad baja ("low"), pensada para inferencia ligera y despliegue en entornos con recursos limitados. El paquete incluye únicamente los pesos en formato ONNX y un front-end fonémico basado en espeak-ng (fonemas en alfabeto IPA), por lo que no requiere un tokenizador de texto completo ni un modelo de lenguaje auxiliar.

Su relevancia es acotada: es un artefacto de nicho dentro del ecosistema OVOS/Phoonnx, útil para quien necesite una voz alemana con timbre sintético concreto y quiera ejecutarla en CPU o en el navegador mediante `phoonnx.js`. No es un modelo de propósito general ni compite con sistemas TTS neuronales modernos de gran escala.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VITS (variational inference with adversarial learning for end-to-end TTS) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (pesos distribuidos en ONNX) |
| Idiomas soportados | aleman (`de-DE`) |
| Licencia | MIT |
| Formato de pesos | ONNX |
| Tamano del repositorio | 0,1 GB |
| Entrada de texto | fonemas espeak-ng en alfabeto IPA |
| Pipeline | text-to-speech |
| Libreria | phoonnx |

## Arquitectura y entrenamiento

VITS es una arquitectura de síntesis de voz end-to-end que combina un codificador de texto, un prior variacional, un decodificador basado en flujos normalizadores y un discriminador adversarial entrenado con pérdidas de reconstrucción, adversariales y de alineamiento monotónico. El resultado es un modelo que genera波形 de audio directamente a partir de fonemas, sin necesidad de un vocoder externo ni de un modelo acústico separado.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el hablante de referencia ni si se aplicaron técnicas de fine-tuning o adaptación. La model card solo indica que el modelo deriva del release upstream `systemofapwne/piper-de-glados/de/de_DE/glados-turret/low` y que la variante "low" corresponde a la configuración de menor calidad del proyecto Piper. El front-end de texto utiliza `EspeakPhonemizer` de `scriptconv_copyleft.phonemizers.mul`, que convierte el texto normalizado a fonemas IPA mediante espeak-ng.

## Capacidades

- Síntesis de voz en alemán (`de-DE`) a partir de texto plano.
- Generación de audio en formato WAV mediante la API de `phoonnx` (`voice.synthesize_wav`).
- Entrada fonémica basada en espeak-ng, con soporte para el port `espyak` (con posibles discrepancias fonéticas).
- Integración con el ecosistema OVOS mediante el plugin `ovos-tts-plugin-phoonnx`.
- Ejecución en navegador a través de `phoonnx.js` (voces VITS con entrada espeak o unicode).
- No soporta tool calling, agentes, razonamiento multi-paso, visión ni audio de entrada.
- No es un modelo multilingüe: solo alemán.

## Casos de uso

- Asistentes de voz locales en alemán: integración en OVOS o en pipelines propios mediante `phoonnx` para dar respuesta hablada en dispositivos con recursos limitados, aprovechando el tamaño reducido del paquete (0,1 GB) y la inferencia en CPU.
- Prototipado rápido de interfaces de voz: al ser un modelo ONNX ligero, permite iterar sobre guiones y textos en alemán sin depender de servicios en la nube ni de GPUs.
- Aplicaciones web con TTS en el navegador: `phoonnx.js` permite ejecutar la voz directamente en el cliente, útil para demos, juegos o accesibilidad sin backend de síntesis.
- Contenido de fans y mods: el timbre GLaDOS resulta adecuado para proyectos derivados de Portal, doblajes amateur o experiencias interactivas con temática del videojuego.
- Pruebas de regresión en pipelines TTS: sirve como voz de referencia fija para validar cambios en el front-end fonémico (`scriptconv`) o en el motor de inferencia.
- Generación de avisos y locuciones cortas: anuncios, alertas o mensajes de sistema en alemán donde la calidad "low" es suficiente y prima la latencia baja.
- Investigación sobre TTS ligero: comparación de calidad y latencia entre variantes "low" y "medium/high" del proyecto Piper.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; por el tamaño del repositorio (0,1 GB) se infiere que el modelo cabe holgadamente en memoria de CPU y en GPUs de gama baja, pero no se han publicado cifras oficiales.
- GPU recomendadas: no disponibles; el modelo está empaquetado en ONNX y pensado para ejecución en CPU.
- Compatibilidad con GPU de consumo: previsiblemente sí en cualquier GPU con al menos 1 GB de memoria, aunque no hay datos confirmados.
- Opciones de despliegue: `phoonnx` (Python), `ovos-tts-plugin-phoonnx` (OVOS), `phoonnx.js` (navegador). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a modelos TTS de este tipo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Arquitectura | Idiomas | Tamano | Licencia | Formato |
|---|---|---|---|---|---|
| Este modelo (GLaDOS turret low) | VITS | de-DE | 0,1 GB | MIT | ONNX |
| Otras voces Piper `de_DE` (p. ej. thorsten, eva_k) | VITS | de-DE | variable, típicamente < 0,2 GB | MIT / otras | ONNX |
| Coqui TTS (modelos VITS multilingües) | VITS / otros | varios | 0,1–1 GB | MPL-2.0 / otras | PyTorch, ONNX |
| Modelos TTS neuronales grandes (p. ej. XTTS) | GPT-based / VITS | multilingüe | varios GB | CPML / otras | PyTorch |

La comparación cuantitativa de calidad (MOS, latencia) no está disponible en la información proporcionada. Frente a otras voces Piper, este modelo se distingue por su timbre específico (GLaDOS) y su configuración "low", orientada a mínimo coste computacional.

## Limitaciones y advertencias

- Calidad de síntesis baja ("low"): esperable menor naturalidad y mayor artefactualidad que las variantes "medium" o "high" del mismo proyecto.
- Dependencia de espeak-ng: sin él, el front-end no funciona correctamente; el port `espyak` puede producir pronunciaciones erróneas en algunas palabras.
- Sesgos: al derivar de una voz sintética con timbre de personaje, no representa variación dialectal real del alemán; puede sonar artificial o estereotipada.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero sí puede producir prosodia o pronunciación incorrecta en textos no vistos.
- Cobertura lingüística limitada a `de-DE`; no soporta otros idiomas ni code-switching.
- Licencia MIT: permite uso comercial, pero el autor original (systemofapwne) establece sus propios términos en el release upstream; conviene revisarlos.
- El timbre está inspirado en un personaje de videojuego; su uso comercial puede plantear cuestiones de derechos de imagen o marca que la licencia MIT no cubre.
- No hay datos publicados de benchmarks, latencia ni MOS, lo que dificulta evaluar su idoneidad en producción sin pruebas propias.
- El repositorio tiene muy pocas descargas (102) y ningún "like", lo que sugiere escasa validación por parte de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Phoonnx/vits-hf_community_systemofapwne_piper-de-glados_de_DE-glados-turret-low
- Release upstream: https://huggingface.co/systemofapwne/piper-de-glados/tree/main/de/de_DE/glados-turret/low
- Librería phoonnx: https://github.com/TigreGotico/phoonnx
- Librería scriptconv: https://github.com/TigreGotico/scriptconv
- phoonnx.js: https://github.com/TigreGotico/phoonnx.js
- Demo en navegador: https://tigregotico.pt/demo
- Colección VITS de Phoonnx: https://huggingface.co/collections/Phoonnx/vits-6af8ea9ae9adb8b94ec31a65
