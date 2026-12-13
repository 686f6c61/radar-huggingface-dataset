# notmax123/BlueV3-onnx

## Resumen

BlueV3-onnx es un paquete de inferencia en formato ONNX del modelo de síntesis de voz BlueV3, desarrollado por notmax123. Se trata de un sistema de text-to-speech (TTS) multilingüe zero-shot a 44,1 kHz que combina un modelo de flujo (flow-matching) de texto a latente, un predictor de duración y un autoencoder de audio. El paquete permite ejecutar el modelo sin PyTorch, únicamente con onnxruntime, e incluye 15 voces predefinidas (8 femeninas y 7 masculinas) y un codificador de referencia para crear voces nuevas a partir de una grabación.

La relevancia de esta versión radica en su enfoque de despliegue: al distribuir los grafos en ONNX, facilita la integración en entornos de producción ligeros y en navegador (el autor ofrece una demo en bluetts.com). La versión v3.0.1 (checkpoint 702000) incorpora 500 iteraciones adicionales de RL (FlowTTS-GRPO) orientadas a mejorar la naturalidad de las pausas, un nuevo modelo de duración que ralentiza el hebreo hacia un ritmo de lectura y una calibración de la velocidad (`speed=1.0` equivale a ritmo natural de lectura para cada voz e idioma).

El modelo cubre siete idiomas entrenados (hebreo, inglés, alemán, español, italiano, ruso y yiddish) y emplea front-ends G2P específicos por idioma (RenikudPlus para hebreo, polyg2p para el resto). La licencia es MIT, lo que facilita su uso comercial, aunque el repo ocupa 4,9 GB y no se han publicado resultados de benchmarks estándar en la información disponible.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Flow-matching texto-a-latente + predictor de duración + autoencoder de audio (decodificador estilo Supertonic-3) |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (procesa frases empaquetadas en trozos de ≤300 tokens de fonemas) |
| Tipos de cuantización | no disponible (pesos distribuidos en ONNX; no se detallan variantes cuantizadas) |
| Idiomas soportados | he, en, de, es, it, ru, yi (7 idiomas entrenados); francés no entrenado |
| Licencia | MIT |
| Formato de pesos | ONNX (grafos en `onnx/`); pesos PyTorch originales en `notmax123/BlueV3`; códec en `model.safetensors` |
| Frecuencia de muestreo | 44,1 kHz |
| Voces incluidas | 15 (maya, noa, lily, adam, daniel, tamar, shira, yael, emma, sara, david, jonathan, ethan, michael, ariel) |
| Tamaño del repo | 4,9 GB |
| Versión | v3.0.1 (checkpoint 702000) |

## Arquitectura y entrenamiento

BlueV3 es un sistema TTS zero-shot compuesto por tres módulos: un modelo de flujo (flow-matching) que transforma texto en latentes, un predictor de duración que determina la longitud de cada fragmento y un autoencoder de audio que decodifica los latentes a波形 de 44,1 kHz. La identidad de la voz se condiciona mediante un clip de referencia: los primeros 129 fotogramas latentes (unos 9,0 s) condicionan la voz y los primeros 144 alimentan al predictor de duración. Cada voz se almacena como un JSON con sus tokens de estilo y un campo `speed_scale` por idioma.

El entrenamiento combina varias fases. El modelo texto-a-latente se entrenó desde cero sobre el nuevo espacio latente del autoencoder (EMA en 700k), con etiquetas de idioma, relleno de borde en tiempo de entrenamiento y referencias de mismo hablante de 3-10 s a partir de 200k pasos, aplicando la corrección Robust Speech Flow (forma L1). Posteriormente se aplicaron 1.500 iteraciones de FlowTTS-GRPO (arXiv 2606.23190) con recompensas de similitud de hablante, 1 - WER/PER y DNSMOS OVRL (pesos 1/1/0,4), aumentación de casos difíciles y rollouts SDE de 5-8 pasos sobre prompts en hebreo, inglés, alemán, español, italiano y ruso. La versión v3.0.1 añade 500 iteraciones más de RL con una recompensa de pausas, y un nuevo predictor de duración entrenado sobre etiquetas polyg2p. El front-end G2P migró de eSpeak a polyg2p para en, de, es e it, y usa RenikudPlus 0.5.0 para hebreo.

## Capacidades

- Síntesis de voz multilingüe zero-shot en siete idiomas (he, en, de, es, it, ru, yi) a partir de texto plano.
- Clonación de voz zero-shot mediante un clip de referencia de 3-10 s y el codificador `reference_encoder.onnx`.
- Control de velocidad calibrado por voz e idioma (`speed=1.0` = ritmo natural de lectura).
- Gestión de pausas naturalizadas gracias al RL con recompensa de pausas (v3.0.1).
- Procesamiento por fragmentos: empaqueta frases en trozos de ≤300 tokens de fonemas con 0,1 s de silencio entre ellos.
- Soporte de variante de español castellano (por defecto) y latinoamericano (`BLUE_ES_VARIANT=es-419`).
- Normalización de texto para hebreo (números, fechas, moneda, acrónimos, URLs) y eliminación de puntos diacríticos en la entrada.
- Ejecución sin PyTorch mediante onnxruntime; grafos ONNX compatibles con el motor `blue_onnx` de BlueTTS.
- No se mencionan capacidades de tool calling, agentes, visión ni audio de entrada en la información disponible.

## Casos de uso

- **Locución automatizada multilingüe:** el modelo puede generar audio en siete idiomas con una única voz de referencia, útil para doblaje o contenido editorial que requiera coherencia de identidad vocal entre idiomas.
- **Clonación de voz para accesibilidad:** a partir de una grabación de 3-10 s, se puede crear una voz personalizada con `reference_encoder.onnx` y usarla en lectores de pantalla o asistentes personales, sin necesidad de PyTorch.
- **Integración en navegador:** al distribuirse en ONNX y ejecutarse con onnxruntime, permite TTS en cliente (la demo oficial funciona en bluetts.com), reduciendo la dependencia de servidores y la latencia de red.
- **Producción de audiolibros y pódcasts:** el control de velocidad calibrado y la gestión de pausas por RL facilitan un ritmo de lectura natural, adecuado para narraciones largas fragmentadas en trozos de ≤300 tokens.
- **Atención al cliente por voz:** con 15 voces predefinidas y velocidad ajustable, se puede asignar una voz por marca o por idioma en sistemas IVR o asistentes conversacionales.
- **Prototipado rápido de TTS:** el paquete ONNX y el motor `blue_onnx` permiten desplegar un pipeline completo (G2P, duración, flujo, decodificación) sin entrenamiento, ideal para validar productos de voz antes de invertir en infraestructura.
- **Localización de contenido para hebreo:** el front-end RenikudPlus y el nuevo modelo de duración ajustado al ritmo de lectura hebreo lo hacen adecuado para medios y e-learning en ese idioma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible, ya que se trata de un modelo TTS y no de un modelo de lenguaje. La model card menciona una tabla de puntuaciones comparando `701500` (v3.0.0) y `702000` (v3.0.1) sobre un conjunto de test no visto (200 frases en hebreo y 100 en inglés, voces no vistas en entrenamiento, 8 pasos, CFG 4, semilla 11), pero los valores numéricos no se incluyen en la información proporcionada.

## Requisitos de hardware

- **VRAM estimada:** no disponible con precisión; el repo completo ocupa 4,9 GB, por lo que la inferencia en FP32 requerirá varios GB de memoria, dependiendo de los grafos cargados simultáneamente (front-end, codificador de referencia, predictor de duración, modelo de flujo y decodificador).
- **GPU recomendadas:** no especificadas en la información disponible. Por el tamaño del paquete, es plausible su ejecución en GPUs consumer con suficiente VRAM, pero no se confirma.
- **Compatibilidad con GPU consumer:** no confirmada; el diseño ONNX sugiere que puede ejecutarse en CPU y en GPUs de gama media, pero no hay datos oficiales.
- **Opciones de despliegue:** onnxruntime (requerido), motor `blue_onnx` de BlueTTS (con el parche `bluetts/blue-release.patch`), y ejecución en navegador vía la demo oficial. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- **Latencia y throughput:** no disponibles. Se conoce el punto de operación (8 pasos Euler, CFG 4,0 con cond y uncond en una sola llamada al campo vectorial por paso) y el tamaño de los trozos (≤300 tokens de fonemas, 0,1 s de silencio entre ellos), pero no se publican cifras de latencia.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones comparables de otros modelos TTS en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas como XTTS, Bark, StyleTTS 2 o F5-TTS. Se indica "no disponible".

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Formato |
|---|---|---|---|---|---|
| BlueV3-onnx | no disponible | no disponible | 7 | MIT | ONNX |
| Alternativas TTS | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- **Idiomas no soportados:** el francés no es un idioma entrenado; el modelo solo cubre he, en, de, es, it, ru y yi.
- **Compatibilidad de voces:** las voces JSON son válidas únicamente para esta release (v3.0.1); las voces y checkpoints de Blue 2.6 no son compatibles debido al nuevo autoencoder y a las nuevas estadísticas latentes.
- **Dependencia del front-end:** un front-end que elimine las etiquetas `<lang>` produce duraciones incorrectas (medido: 9,75 s en lugar de 3,62 s para una frase). Es necesario usar el motor `blue_onnx` parcheado.
- **Requisito de versión:** la calibración de velocidad requiere BlueTTS `main` desde 2026-11-15; versiones anteriores ignoran `speed_scale` y reproducen a ritmo no calibrado. Yiddish requiere onnxruntime 1.27-1.29 para una salida idéntica.
- **Riesgo de alucinación y artefactos:** no se documentan tasas de error ni métricas de fidelidad en la información disponible; como todo TTS generativo, puede producir pronunciaciones incorrectas o artefactos en entradas fuera de distribución.
- **Sesgos:** no se documentan sesgos conocidos de género, acento o idioma en la información proporcionada.
- **Licencia:** MIT permite uso comercial, pero los lexicones de alemán e italiano derivados de Wiktionary están bajo CC BY-SA, lo que puede imponer obligaciones de atribución y compartir igual si se redistribuyen.
- **Tamaño del paquete:** 4,9 GB pueden ser excesivos para despliegues en dispositivos con almacenamiento limitado; no se ofrecen variantes cuantizadas en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/notmax123/BlueV3-onnx
- Pesos PyTorch originales: https://huggingface.co/notmax123/BlueV3
- Códec de audio: https://huggingface.co/notmax123/blue-codec
- Código BlueTTS: https://github.com/maxmelichov/BlueTTS
- Demo en navegador: https://bluetts.com
- Paper FlowTTS-GRPO: arXiv 2606.23190 (referenciado en la model card)
