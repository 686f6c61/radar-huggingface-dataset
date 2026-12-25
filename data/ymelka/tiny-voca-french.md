# ymelka/tiny-voca-french

## Resumen

tiny-voca-french es un sistema de síntesis de voz (text-to-speech) en francés desarrollado por ymelka, construido sobre el proyecto open source tiny-voca. Combina un modelo acústico de 2,53 millones de parámetros con cinco voces (F1, M1, GF2, NM y SW) entrenado desde cero con 55,6 horas de audio en francés a 24 kHz mono, y un módulo neuronal de conversión grafema-fonema (FrenchG2P) que elimina por completo la dependencia de eSpeak NG.

La relevancia del proyecto reside en su huella mínima: el paquete completo acústico más G2P cabe en un único archivo GGUF de 7,47 MB que se ejecuta íntegramente en JavaScript puro a unas 20-24 veces el tiempo real, con un arranque en frío de 21 ms, sin WASM, sin ONNX Runtime Web y sin componentes con licencia GPL. Esto lo hace apto para entornos de navegador, dispositivos con recursos muy limitados y despliegues donde el tamaño y las licencias son restrictivos. Todo el proyecto se publica bajo licencia Apache-2.0.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Acústica `pulse_vocos` (vocoder neural) + G2P neuronal CTC no autorregresivo (ConvNeXt + RoPE Stack) |
| Parametros totales | 2.530.726 (acústica) + 1.249.789 (G2P v2 ancho) = ~3,78 millones en total; variante compacta con G2P de 903.357 parámetros |
| Parametros activos | No es una arquitectura MoE; no aplica |
| Longitud de contexto | No disponible (procesamiento a nivel de frase en el G2P, sin ventana de contexto definida) |
| Tipos de cuantizacion | GGML Q8_0; ONNX FP32, ONNX INT8 dinámico per-channel; PyTorch float32 |
| Idiomas soportados | Francés (fr) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (all-in-one y standalone G2P), ONNX, PyTorch (.pt) |

## Arquitectura y entrenamiento

El sistema se divide en dos componentes. El modelo acústico v2 (`pulse_vocos`) tiene 2.530.726 parámetros, con configuración `synth_fft=512`, `synth_hop=128` y `vocos_band=[8, 42]`, y genera audio a 24 kHz mono. Se entrenó desde cero con 55,6 horas de voz en francés y produce cinco voces: F1 (femenina), M1 (masculina), GF2 (femenina) y NM (masculina), todas voces sintéticas diseñadas a partir de descripción textual mediante Qwen3-TTS y Gemini TTS, más SW (femenina), aprendida de grabaciones de una hablante real procedentes de la base SIWIS French Speech Synthesis Database bajo CC BY 4.0.

El módulo FrenchG2P v2, de 1.249.789 parámetros (`g2p_4blk_wide_v2`, C=192, FF=512), emplea CTC no autorregresivo a nivel de frase con 125 clases conjuntas de fonema, acento, puntuación y pausa, combinado con un sistema determinista de normalización textual (Micro-TN v4). Existe una variante compacta de 903.357 parámetros (C=160, FF=448). Según la model card, la versión G2P más ancha alcanza 270/272 (99,26 %, PER 0,10 %) en el benchmark adversarial E01, PER 0,049 % y exact_full 98,42 % sobre 4.996 frases naturales no vistas, y 98,89 % sobre el consenso CNRS Lexique383 y IPA-Dict de Wiktionary. La variante compacta obtiene 266/272 (97,79 %) en E01.

## Capacidades

- Síntesis de voz en francés con cinco voces seleccionables.
- Conversión grafema-fonema neuronal con manejo de puntuación, acentos y pausas a nivel de frase.
- Normalización textual determinista (Micro-TN v4) previa al G2P.
- Ejecución completamente offline en JavaScript puro sobre un único GGUF de 7,47 MB.
- Inferencia en el navegador sin eSpeak NG, sin WASM, sin ONNX Runtime Web y sin Pyodide.
- Ejecución en Python con `--g2p` sin dependencias de eSpeak NG.
- Exportación a ONNX FP32/INT8 para integración en pipelines con runtimes estándar.
- Rendimiento aproximado de 20-24 veces el tiempo real en JS puro, con arranque en frío de 21 ms.
- No es un modelo de lenguaje: no ofrece tool calling, razonamiento ni agentes.

## Casos de uso

- Narración en el navegador: el GGUF de 7,47 MB y la ejecución en JS puro permiten reproducir textos en francés dentro de una página web sin servidor ni peticiones de red, manteniendo el tiempo de arranque en 21 ms.
- Lectura de noticias o artículos en aplicaciones web de accesibilidad: el modelo vocodea texto a 24 kHz dentro del propio cliente, útil para usuarios con discapacidad visual en sitios francófonos.
- Generación de audio para contenidos educativos o de e-learning en francés: las cinco voces y la salida mono a 24 kHz permiten producir material de audio desde guiones de texto sin servicios externos.
- Asistentes offline en dispositivos empotrados: el tamaño combinado inferior a 8 MB y la ausencia de dependencias pesadas permiten desplegar TTS en hardware muy restringido.
- Pruebas automáticas de calidad de pronunciación: el G2P standalone en ONNX o GGUF puede compararse contra transcripciones de referencia para validar pipelines de voz.
- Evaluación de CFG/TTS en investigación: al ser Apache-2.0 y ofrecer checkpoints PyTorch, el sistema sirve como línea base reproducible para experimentos de síntesis en francés.
- Subtitulado y locución en tiempo real para aplicaciones francófonas: el rendimiento de 20-24 veces el tiempo real en JS permite transcodificar lotes de texto en cliente sin GPU.

## Benchmarks y rendimiento

| Conjunto de evaluación | Resultado | Observaciones |
|---|---|---|
| E01 adversarial francés (G2P v2 ancho) | 270/272 (99,26 %) | PER 0,10 %; 9 de 10 categorías al 100 % |
| E01 adversarial francés (G2P v2 compacto) | 266/272 (97,79 %) | Variante de 903k parámetros |
| 4.996 frases naturales no vistas | exact_full 98,42 % | PER 0,049 %, acento 99,98 %, puntuación 100,0 % |
| Consenso Lexique383 + IPA-Dict (3.868 palabras) | 98,89 % | Referencia independiente CNRS/Wiktionary |
| Comparativa frente a eSpeak NG 1.51 + reglas v4 | 267/272 en E01 | El G2P v2 lo supera (270/272) |
| Paridad ONNX/GGUF/PyTorch (E01) | 0/272 diferencias | FP32, INT8 y Q8_0 sin divergencias |

No se han publicado resultados de benchmarks acústicos (MOS, WER de ASR sobre la síntesis) en la información disponible.

## Requisitos de hardware

- Inferencia acústica + G2P: menos de 50 MB de memoria en cuantización Q8_0 (el GGUF combinado pesa 7,47 MB y el PyTorch FP32 10,18 MB).
- No requiere GPU: la ejecución en JS puro se documenta a 20-24 veces el tiempo real sin aceleración.
- Cabe holgadamente en cualquier GPU de consumo (RTX 3090, RTX 4090, RTX 2080, integradas, etc.), aunque no necesita ninguna.
- Cabe en CPU, teléfonos móviles y microcontroladores con asignación de memoria superior a ~10 MB.
- Opciones de despliegue: JavaScript puro (demo en Hugging Face Spaces), Python con `--g2p`, ONNX Runtime (FP32 o INT8), llama.cpp/GGUF con soporte GGML Q8_0.
- Latencia: 21 ms de arranque en frío en JS puro; throughput de 20-24 veces el tiempo real en JS; no se informan cifras concretas de latencia por frase en Python o ONNX.
- No se dispone de cifras de vLLM, TGI ni llama.cpp en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| tiny-voca-french | ~3,78 M (acústica + G2P) | No aplica (frase) | E01 99,26 % (G2P v2) | Apache-2.0 | HF + demo JS |
| eSpeak NG 1.51 + reglas v4 | Reglas deterministas | No aplica | E01 267/272 | GPL-3.0 | Open source |
| Sistemas TTS neuronales grandes (p. ej. VITS, XTTS) | Decenas a cientos de millones | Variable | No disponible en esta ficha | Apache/MIT u otras | Varía por proyecto |

No se proporcionan datos suficientes para comparar con modelos TTS neuronales de tamaño similar (Piper, Mimic3, etc.) en la información disponible.

## Limitaciones y advertencias

- Solo admite francés; no hay soporte multilingüe documentado.
- No es un modelo de lenguaje: no genera texto ni razona.
- Cuatro de las cinco voces (F1, M1, GF2, NM) son sintéticas y no imitan a personas reales; la voz SW se aprende de una hablante real bajo CC BY 4.0, por lo que es necesario mantener la atribución correspondiente.
- El G2P compacto tiene una tasa de acierto inferior (266/272 frente a 270/272 en E01); elegir la variante compacta implica una pérdida medible de precisión.
- Riesgo de alucinación fonética en palabras técnicas, siglas o extranjerismos no cubiertos por Micro-TN v4 o el G2P; no se han documentado tasas de error específicas para esos casos.
- El proyecto depende del ecosistema tiny-voca y de su rama `french`; cambios en el código base pueden afectar la reproducibilidad.
- Aunque la licencia del modelo es Apache-2.0, la voz SW arrastra la obligación de atribución de CC BY 4.0 por el audio de origen.
- El modelo acústico v1 (4,53 M, cepstral, paso 90.351) queda solo disponible en la revisión `v1` de Hugging Face y no se recomienda para nuevos despliegues.
- No hay métricas de calidad perceptual (MOS) publicadas, por lo que la calidad subjetiva de las voces no puede evaluarse objetivamente con los datos disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/ymelka/tiny-voca-french
- Demo en Hugging Face Spaces: https://huggingface.co/spaces/ymelka/tiny-voca-french
- Repositorio de código (rama `french`): https://github.com/yoch/tiny-voca
- Proyecto base tiny-voca: https://github.com/n4ze3m/tiny-voca
- Revisión v1 en Hugging Face: https://huggingface.co/ymelka/tiny-voca-french/tree/v1
- Base de datos SIWIS French Speech Synthesis Database (fuente de la voz SW, CC BY 4.0; enlace no incluido en la información proporcionada)
- Lexique383 e IPA-Dict (referencias de evaluación; enlaces no incluidos en la información proporcionada)
