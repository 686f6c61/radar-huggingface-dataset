# thasaladev/rangsiman-tts

## Resumen

Rangsiman TTS es un ajuste fino (fine-tune) en tailandés del modelo de síntesis de voz Supertone/supertonic-3, un sistema TTS ONNX diseñado para ejecución en dispositivo. Lo desarrolla el usuario thasaladev y resuelve el problema de dotar de voces tailandesas naturales y con control de tonos a un modelo originalmente pensado para otros idiomas. La relevancia actual radica en que mantiene intacto el grafo ONNX y el runtime original de Supertonic-3, por lo que se puede cargar con el paquete estándar `supertonic` sin modificar la infraestructura de inferencia.

El modelo incorpora un front-end G2P específico para tailandés (`rangsiman_g2p.py`, basado en FastThaiG2P de PyThaiTTS) que convierte texto tailandés en fonemas con tonos, y ofrece doce voces nombradas en tailandés construidas sobre los presets de Supertonic-3. El repositorio ocupa 0,3 GB y se distribuye en formato ONNX con cuantización int8 para el vector estimator en la versión web.

La licencia es openrail pero con restricción explícita de uso no comercial según la model card. El modelo conserva los idiomas originales de Supertonic-3 (inglés, coreano y vietnamita, además del tailandés añadido) y está pensado para despliegue ligero, incluyendo ejecución en navegador mediante ONNX Runtime Web.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS neuronal basada en Supertonic-3 (ONNX, vector estimator + vocoder con latentes de 144 canales) |
| Parámetros totales | no disponible (el vector field ajustado en Stage B tiene 14,8 M de parámetros) |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS, no modelo de contexto) |
| Tipos de cuantización | int8 weight-only para `onnx_web/vector_estimator.onnx`; el runtime Python usa `onnx/` sin cuantizar |
| Idiomas soportados | th, en, ko, vi |
| Licencia | openrail (con restricción de uso no comercial indicada en la model card) |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

El modelo parte de Supertonic-3 y congela el vocoder y el espacio latente de voz. El entrenamiento se organiza en varias etapas: la Stage A ajusta las filas de embedding de caracteres tailandeses y el estilo de hablante; la Stage B entrena el text encoder, el duration predictor y las capas de atención y normalización del vector field (14,8 M de parámetros); la Stage C mezcla datos de tres fuentes por lote (TSync2 con 4,1 h de un único hablante de estudio, Porjai central con 21,7 h de crowdsourcing y latentes de rehearsal de 1,5 h generados por Supertonic-3 original con sus diez voces preset para preservarlas).

La Stage D introduce el G2P: el texto tailandés se convierte a IPA con FastThaiG2P (PyThaiTTS, Apache-2.0) y se divide en 50 unidades (21 consonantes iniciales, 3 oclusivas finales, 21 vocales y 5 tonos), mapeando cada unidad a un codepoint no usado ya presente en la tabla de caracteres de Supertonic-3, de modo que el grafo ONNX y el runtime permanecen sin cambios. Frente a la entrada por letras, la precisión de tonos subió de 0,38 a 0,57 y el CER cayó alrededor del 20 %. La Stage F (v1.1) añade Common Voice 17.0 tailandés (28.422 clips validados, ≈26 h) y continúa el entrenamiento 6.000 pasos con una mezcla por lote del 60 % Porjai + Common Voice, 20 % TSync2 y 20 % latentes de rehearsal. Las voces jóvenes fahsai y tawannoi se obtienen congelando la red y aprendiendo solo un estilo a partir de tomas de fah o tawan desplazadas 3 semitonos con WORLD y mezcladas con el estilo original (50 % y 70 % respectivamente).

## Capacidades

- Síntesis de voz en tailandés con conversión de texto a fonemas y control de tonos mediante G2P incluido.
- Doce voces tailandesas nombradas: mali, fah, dao, pim, nam (femeninas), tawan, khun, krit, nont, chai (masculinas), más fahsai y tawannoi (voces jóvenes).
- Soporte de los idiomas originales de Supertonic-3: inglés, coreano y vietnamita, con paso de texto plano y su propio `lang`.
- Normalización de texto tailandés (números, abreviaturas) y división en frases antes de la síntesis.
- Control de velocidad de habla mediante el parámetro `speed` (recomendado 1.0 para tailandés).
- Ejecución en navegador con ONNX Runtime Web y G2P en JavaScript.
- Compatibilidad con el runtime estándar `supertonic` sin modificar el grafo ni las E/S.
- No se menciona soporte de tool calling, agentes ni razonamiento multi-paso (no es un modelo de lenguaje).

## Casos de uso

- Audiolibros y narración en tailandés: el modelo permite elegir entre doce voces y ajustar la velocidad, con un CER bajo (≈0,04–0,05) en las voces recomendadas, adecuado para lectura de textos largos con normalización de números y abreviaturas.
- Asistentes de voz y atención al cliente en tailandés: la integración con el runtime `supertonic` y el G2P incluido permiten generar respuestas habladas en tiempo real en aplicaciones de chat o IVR, manteniendo los idiomas originales para usuarios multilingües.
- Accesibilidad y lectores de pantalla: al ejecutarse en ONNX, puede desplegarse en dispositivos de bajos recursos y en navegador, facilitando la lectura de contenido web tailandés para personas con discapacidad visual.
- Localización de contenidos multimedia: doblaje de vídeos o pódcasts del inglés al tailandés reutilizando el mismo modelo base y las voces ajustadas, con la posibilidad de conservar el inglés original para segmentos no traducidos.
- Pruebas de pronunciación y aprendizaje de idiomas: las voces con control de tonos y el G2P permiten generar ejemplos auditivos de palabras y frases tailandesas con entonación correcta, útil en herramientas educativas.
- Prototipado rápido en navegador: la demo del proyecto ejecuta el modelo en cliente con ONNX Runtime Web, lo que permite validar experiencias de voz sin infraestructura de servidor.
- Generación de avisos y anuncios automatizados: la normalización de números y abreviaturas y la velocidad ajustable facilitan la síntesis de mensajes con cifras (precios, fechas) en sistemas de megafonía o notificaciones.

## Benchmarks y rendimiento

La model card incluye una evaluación de inteligibilidad en tailandés del modelo int8 con el runtime `supertonic` a `speed=1.0`, sobre 20 frases de test y semilla 0. La tabla de la model card aparece truncada en el material proporcionado (solo se muestra el encabezado y el inicio de la fila de fah), por lo que no se dispone de la tabla completa de CER por voz.

| Voz | CER v1.1 |
|---|---|
| mali | no disponible en el material proporcionado |
| fah | no disponible en el material proporcionado (la model card indica CER ≈0,04–0,05 para las voces recomendadas) |
| dao | no disponible (la model card la señala como la más débil para tailandés) |
| fahsai | 0,037 (según descripción de la voz) |
| tawannoi | 0,049 (según descripción de la voz) |

Datos cualitativos citados en la model card: las voces recomendadas (mali, fah, fahsai, tawan, nam) tienen CER ≈0,04–0,05; todas las voces excepto dao están en o por debajo de 0,10; la precisión de tonos pasó de 0,38 a 0,57 con la entrada por fonemas frente a letras, con una reducción de CER de aproximadamente el 20 %.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 0,3 GB, por lo que la inferencia cabe holgadamente en GPUs de consumo.
- GPU recomendadas: no se especifican; al ser un modelo ONNX ligero, es apto para CPU y GPUs de gama baja. Para el vector estimator cuantizado a int8 en web, la model card indica que es aproximadamente 2 veces más rápido en WebAssembly con la misma precisión.
- Cabe en GPU de consumo: sí, por el tamaño del repositorio (0,3 GB) y la naturaleza ONNX del modelo; no se detallan modelos concretos.
- Opciones de despliegue: paquete `supertonic` (runtime Python), ONNX Runtime Web para navegador, y el propio paquete `rangsiman_tts` que envuelve el runtime estándar.
- Latencia y throughput: no disponibles; solo se indica la mejora relativa de velocidad del vector estimator int8 en WebAssembly (≈2x).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| Rangsiman TTS | no disponible (vector field 14,8 M) | no aplica | th, en, ko, vi | openrail (no comercial) | ONNX |
| Supertone/supertonic-3 (base) | no disponible | no aplica | en, ko, vi (sin th nativo) | no disponible en el material | ONNX |
| Alternativas TTS multilingües | no disponible | no aplica | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks comparativos con otros modelos TTS en la información proporcionada.

## Limitaciones y advertencias

- Restricción de uso no comercial: la model card indica explícitamente "Non-commercial use only", aunque la licencia figure como openrail; conviene verificar los términos antes de un despliegue comercial.
- La voz dao es la más débil para tailandés según la model card, con peor CER que el resto.
- La velocidad recomendada para tailandés es 1.0; el valor por defecto del runtime (1.05) es demasiado rápido y eleva el CER.
- Con el runtime `supertonic.TTS` estándar no se acepta `lang="th"`; es necesario convertir antes a fonemas y usar la etiqueta interna `lang="na"`. Las letras tailandesas en bruto no son la entrada prevista.
- Riesgo de alucinación y sesgos: no se documentan sesgos específicos ni tasas de alucinación en la información disponible; al ser un modelo TTS, el riesgo se traduce en pronunciaciones incorrectas o artefactos de audio.
- Cobertura de idiomas limitada a th, en, ko y vi; no se indica soporte de otros idiomas.
- El modelo depende de dependencias externas (`pythainlp`, `pythaitts`) para el front-end tailandés, lo que añade complejidad al despliegue.
- Los datos de entrenamiento incluyen Common Voice y corpus crowdsourced, con posibles sesgos de acento y calidad variables no cuantificados en la model card.

## Enlaces

- Hugging Face: https://huggingface.co/thasaladev/rangsiman-tts
- Página del proyecto: https://thasala-dev.github.io/rangsiman-tts
- Repositorio GitHub: https://github.com/thasala-dev/rangsiman-tts
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Dataset Porjai Thai voice: https://huggingface.co/datasets/CMKL/Porjai-Thai-voice-dataset-central
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
