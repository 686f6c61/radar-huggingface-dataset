# thasaladev/rangsiman-tts

## Resumen

Rangsiman TTS es un modelo de síntesis de voz (text-to-speech) en tailandés desarrollado por thasaladev, consistente en un ajuste fino del modelo base Supertone/supertonic-3. Su objetivo es ofrecer TTS en tailandés de alta calidad ejecutable en dispositivo (on-device), con entrada fonémica que incluye tonos y doce voces tailandesas con nombre propio. El modelo mantiene intactos los idiomas originales del modelo base (inglés, coreano y vietnamita, entre otros).

Técnicamente se distribuye como grafos ONNX, lo que permite inferencia en CPU y en navegador mediante ONNX Runtime Web. Con un CER medio de 0,078 en tailandés (int8) y un factor de tiempo real de 0,064 en Apple M4 Pro, está orientado a despliegues ligeros sin GPU. Su licencia OpenRAIL-M restringe el uso a fines no comerciales, lo que condiciona su aplicabilidad en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo TTS neural en ONNX (basado en Supertone/supertonic-3); arquitectura interna no disponible |
| Parametros totales | No disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo TTS) |
| Tipos de cuantizacion | int8 (weight-only int8 para el vector estimator en ONNX Web) |
| Idiomas soportados | Tailandés (th), inglés (en), coreano (ko), vietnamita (vi) y los idiomas originales de Supertonic-3 |
| Licencia | BigScience OpenRAIL-M, solo uso no comercial |
| Formato de pesos | ONNX (Python y Web) |
| Voces | 12 voces tailandesas con nombre (10 basadas en presets de Supertonic-3 + 2 voces jóvenes: fahsai y tawannoi) |
| Tamano del repositorio | 0,3 GB |
| Version | v1.1 |
| Entrada | Texto normalizado convertido a fonemas con tonos mediante G2P incluido (rangsiman_g2p.py) |
| Runtime | ONNX Runtime (Python, Web) |

## Arquitectura y entrenamiento

El modelo es un ajuste fino de Supertone/supertonic-3, un modelo TTS en ONNX diseñado para ejecución en dispositivo. La arquitectura interna del modelo base no se detalla en la información disponible. La innovación principal del ajuste es la entrada fonémica con tonos: un módulo G2P (rangsiman_g2p.py) construido sobre FastThaiG2P de PyThaiTTS convierte texto tailandés en símbolos fonémicos y de tono antes de la síntesis. El pipeline de inferencia normaliza números y abreviaturas, divide en frases y sintetiza a velocidad 1,0.

Los datos de entrenamiento incluyen CMKL/Porjai-Thai-voice-dataset-central y mozilla-foundation/common_voice_17_0, además del corpus TSync2 (licenciado CC BY-NC-SA, motivo de la restricción no comercial). No se dispone de información sobre el número de tokens, composición exacta del dataset ni si se empleó RLHF o DPO. El grafo ONNX, las entradas, salidas y el runtime son idénticos a los de Supertonic-3, de modo que el paquete estándar `supertonic` carga el modelo sin cambios.

## Capacidades

- Síntesis de voz en tailandés con doce voces con nombre (femeninas: mali, fah, dao, pim, nam, fahsai; masculinas: tawan, khun, krit, nont, chai, tawannoi).
- Entrada fonémica con tonos para tailandés mediante G2P incluido.
- Soporte de los idiomas originales del modelo base: inglés, coreano, vietnamita y otros.
- Ejecución en CPU y en navegador (ONNX Runtime Web con G2P en JavaScript).
- Control de velocidad de síntesis mediante el parámetro `speed` (recomendado 1,0 para tailandés).
- No incluye tool calling, agentes, visión ni modos de razonamiento (es un modelo TTS).

## Casos de uso

- Lectura de noticias o artículos en tailandés: el modelo convierte texto normalizado (números, abreviaturas) en audio con voces naturales, adecuado para aplicaciones de accesibilidad en dispositivos sin GPU.
- Asistentes de voz en aplicaciones móviles o web en tailandés: la inferencia en CPU con factor de tiempo real de 0,064 permite respuestas habladas en tiempo real sin servidor dedicado.
- Audiolibros y contenido educativo: las doce voces permiten asignar voces distintas a personajes o secciones, con CER bajo (0,037 en las mejores voces).
- Sistemas de navegación o avisos por voz: la síntesis rápida por frase (0,19 s por frase en M4 Pro) y la ejecución on-device encajan en entornos con recursos limitados.
- Demos interactivas en navegador: el proyecto incluye una demo client-side con ONNX Runtime Web y G2P en JavaScript, útil para prototipos sin backend.
- Localización de contenido multilingüe: al conservar inglés, coreano y vietnamita, puede emplearse en aplicaciones que mezclan tailandés con esos idiomas.
- Investigación en TTS tailandés: el ajuste fino sobre Supertonic-3 y el G2P incluido sirven como base reproducible para experimentos académicos (uso no comercial).

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| CER medio en tailandés (10 voces, int8) | 0,078 |
| CER mejores voces | 0,037 |
| CER voces recomendadas (mali, fah, fahsai, tawan, nam) | ~0,04–0,05 |
| CER voz dao (la más débil) | >0,10 |
| Velocidad en CPU (Apple M4 Pro) | 0,19 s por frase |
| Factor de tiempo real (Apple M4 Pro) | 0,064 |
| Aceleración ONNX Web int8 vs. referencia | ~2× en WebAssembly con la misma precisión |

No se han publicado resultados de benchmarks comparativos con otros modelos TTS en la información disponible.

## Requisitos de hardware

- VRAM estimada: no aplica; el modelo está diseñado para inferencia en CPU mediante ONNX Runtime.
- GPU recomendadas: no se requieren; no hay datos de rendimiento en GPU en la información disponible.
- Cabe en cualquier equipo con CPU moderna; el repositorio ocupa 0,3 GB.
- Opciones de despliegue: ONNX Runtime en Python (paquete `supertonic`), ONNX Runtime Web en navegador (con `onnx_web/vector_estimator.onnx` en int8).
- Latencia y throughput: 0,19 s por frase y factor de tiempo real de 0,064 en Apple M4 Pro (CPU). En WebAssembly, el vector estimator int8 es aproximadamente 2× más rápido que la versión de referencia.

## Comparativa con modelos similares

| Modelo | Idiomas | Voces | Runtime | Licencia | Notas |
|---|---|---|---|---|---|
| Rangsiman TTS (este) | th, en, ko, vi | 12 voces tailandesas | ONNX (CPU/Web) | OpenRAIL-M no comercial | Ajuste fino de Supertonic-3 |
| Supertone/supertonic-3 | Múltiples (base) | Presets originales | ONNX | No disponible en la información | Modelo base |
| Rangsiman MOSS TTS | No disponible | No disponible | No disponible | No disponible | Modelo hermano del mismo autor |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos comparables en la información proporcionada.

## Limitaciones y advertencias

- Licencia OpenRAIL-M con restricción de uso no comercial: parte de los datos de entrenamiento (corpus TSync2) es CC BY-NC-SA, por lo que no puede usarse comercialmente.
- El texto tailandés sin procesar no es una entrada soportada: requiere el G2P incluido o la conversión previa a fonemas.
- La voz dao presenta el peor rendimiento en tailandés (CER superior a 0,10).
- La velocidad por defecto del runtime (1,05) es demasiado rápida para tailandés y aumenta el CER; se recomienda 1,0.
- El modelo base es Supertonic-3; no se detallan sesgos, riesgos de alucinación (no aplica en TTS) ni limitaciones de contexto.
- No hay información sobre latencia en GPU ni sobre otros idiomas distintos de los listados.
- El uso de `lang="th"` requiere el runtime `RangsimanTTS`; con `supertonic.TTS` estándar hay que usar el tag interno `lang="na"` tras convertir el texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thasaladev/rangsiman-tts
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Demo en navegador: https://thasala-dev.github.io/rangsiman-tts/tts/#demo
- Repositorio GitHub: https://github.com/thasala-dev/rangsiman-tts
- Modelo hermano (Rangsiman MOSS TTS): https://huggingface.co/thasaladev/rangsiman-moss-tts
- Dataset CMKL/Porjai-Thai-voice-dataset-central: https://huggingface.co/datasets/CMKL/Porjai-Thai-voice-dataset-central
- Dataset Common Voice 17.0: https://huggingface.co/datasets/mozilla-foundation/common_voice_17_0
