# wmoto-ai/glassvoice-japanese

## Resumen

Glassvoice Japanese v14 es un modelo de sintesis de voz en japones que controla un sintetizador biomecanico 3D del tracto vocal llamado Glassvoice, inspirado a su vez en Chimera. A diferencia de un TTS convencional, no incluye vocoder neuronal: una red motora de 3,22 millones de parametros genera a 100 Hz las senales de control de los musculos laringeos y articulatorios, y el audio se produce mediante una simulacion fisica del tracto vocal a 48 kHz ejecutada en WebAssembly (`live-sim.wasm`).

Lo desarrolla el usuario `wmoto-ai` como una extension no oficial para el japones, sin vinculacion con los autores originales. Se compone de dos redes: un controlador motor (172 -> 256 -> 66 a 100 Hz) y un modelo de duracion de fonemas (72 -> 128 -> 1), ambos entrenados con Mozilla Common Voice 22.0 en japones (4,52 h, 5.081 enunciados).

Es relevante porque demuestra una via alternativa a los TTS neuronales para despliegue en navegador o entornos con recursos muy limitados, con pesos en FP32 e int8 compatible con el runtime WASM upstream. No obstante, el propio autor lo describe como una demo de investigacion y no como un TTS de produccion, ya que la inteligibilidad medida es baja (STOI 0,573, eSTOI 0,377).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Red de control motor (MLP 172 -> 256 -> 66 a 100 Hz) + red de duracion de fonemas (MLP 72 -> 128 -> 1), con sintetizador fisico del tracto vocal Glassvoice a 48 kHz |
| Parametros totales | 3.222.082 (motor) + 273.921 (duracion) = 3.496.003 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de sintesis por fonemas; sin ventana de contexto) |
| Tipos de cuantizacion | FP32 (PyTorch `state_dict`) e int8 (formato CHNN, cargado por `chimera-nn.wasm`) |
| Idiomas soportados | japones (`ja`) |
| Licencia | MIT, con avisos de copyright de Chimera y Glassvoice |
| Formato de pesos | PyTorch `state_dict` (`.pt`, FP32) y binario int8 CHNN (`.bin`) |

## Arquitectura y entrenamiento

El modelo es una pareja de redes densas ligeras que actuan como controladores discretos, no como un transformer autoregresivo. La red motora recibe 172 entradas y produce 66 salidas a 100 Hz, correspondientes a los controles de los musculos de la laringe y del tracto articulatorio que alimentan al simulador fisico Glassvoice. La red de duracion recibe 72 entradas y predice una unica salida (la duracion de cada fonema). El audio final no proviene de ningun vocoder neuronal: el simulador del tracto vocal, codificado en WebAssembly (`live-sim.wasm`), renderiza la senada a 48 kHz.

El entrenamiento emplea Mozilla Common Voice 22.0 en japones (CC0-1.0): 5.081 enunciados (2.067 voces femeninas y 3.014 masculinas), 4,52 h en total, con particion de 5.017 muestras de entrenamiento y 64 de desarrollo reservadas. El frontend usa el inventario de 44 fonemas de OpenJTalk (via `pyopenjtalk`, BSD-3-Clause) con caracteristicas de acento tonal de Tokio (13 dimensiones), y los objetivos de alineamiento se obtuvieron con `torchaudio` MMS_FA. Las etiquetas motoras provienen del FastInverseConformer de Glassvoice (MIT). No se menciona el uso de RLHF ni DPO. Los presets de voz (`sakura`, `haruka`, `kenji`, `takumi`) corresponden a medianas morfologicas de los grupos femenino y masculino, no a hablantes individuales.

## Capacidades

- Sintesis de voz en japones a partir de texto con conversion grafema-fonema (G2P) propia, con inventario de 44 fonemas y rasgos de acento tonal de Tokio.
- Prediccion de duracion de fonemas y generacion de controles articulatorios y laringeos a 100 Hz.
- Renderizado de audio a 48 kHz mediante simulacion fisica 3D del tracto vocal (Glassvoice, WebAssembly).
- Ejecucion de pesos int8 en el runtime `chimera-nn.wasm`, con paridad casi exacta respecto a FP32 (r = 0,999995).
- Modelado de cuatro presets de voz (dos femeninos, dos masculinos) basados en medianas de medidas del tracto y las cuerdas vocales.
- No incluye tool calling, function calling, razonamiento multi-paso, vision ni audio de entrada.

## Casos de uso

- Demo interactiva en navegador: al ejecutarse el runtime en WebAssembly, permite integrar la sintesis en una pagina web sin servidor, cargando los binarios int8 y `live-sim.wasm`.
- Pruebas de investigacion en sintesis articulatoria: sirve para experimentar con modelos biomecanicos del tracto vocal usados como banco de pruebas de control motor, comparando correlaciones por articulador.
- Generacion de audio en dispositivos muy limitados: con ~3,5 M de parametros totales y pesos int8, el coste de memoria y computo es minimo en entornos embebidos o clientes ligeros.
- Language learning e investigacion de prosodia japonesa: exponer el acento tonal de Tokio y la duracion de fonemas predicha permite analizar rasgos prosodicos de forma controlada.
- Prototipado rapido de frontends G2P japoneses: el modulo `japanese_g2p.py` sirve para validar tokenizacion de texto a fonemas antes de integrarla en otros pipelines.
- Evaluacion de modelos fisicos del tracto como sustituto de vocoders: util para estudios que comparan un sintetizador fisico frente a TTS neuronales en condiciones controladas.
- Base para extensiones de investigacion (otras lenguas o presets) reutilizando el formato CHNN int8 y el pipeline de entrenamiento descrito.

## Benchmarks y rendimiento

Evaluacion sobre 64 enunciados de desarrollo no vistos:

| Metrica | Valor |
|---|---|
| Paridad int8 WASM frente a FP32 | r = 0,999995 |
| Correlacion motora - Jaw | 0,81 |
| Correlacion motora - LipGap | 0,76 |
| Correlacion motora - Support | 0,71 |
| Correlacion motora - CT (F0) | 0,70 |
| Correlacion motora - TongueY | 0,68 |
| Perdida absoluta media de duracion (MAE) | 19,48 ms (r = 0,51) |
| Inteligibilidad STOI (24 enunciados) | 0,573 |
| Inteligibilidad eSTOI (24 enunciados) | 0,377 |

No se han publicado comparaciones con modelos TTS neuronales en la informacion disponible.

## Requisitos de hardware

- Memoria para pesos: minimos, dado el tamano (~3,5 M de parametros en total). En FP32 ocupa del orden de 14 MB; en int8, del orden de 3,5 MB, aunque el repositorio aparece con tamano 0,0 GB (posible truncado en la metadata).
- GPU: no se requiere GPU; la inferencia cabe en CPU y la ejecucion en navegador via WASM es compatible con un portatil modesto.
- Despliegue: runtime upstream `chimera-nn.wasm` para los binarios int8 y `live-sim.wasm` (Glassvoice) para el renderizado de audio a 48 kHz; en Python, PyTorch + NumPy + `pyopenjtalk` (o `pyopenjtalk-plus`) para G2P.
- Latencia y throughput: no disponibles.
- Compatible con `llama.cpp`, vLLM, Ollama o TGI: no aplica, no es un modelo de lenguaje.

## Comparativa con modelos similares

Los TTS japoneses de codigo abierto habituales (por ejemplo, modelos neuronales con vocoder) no son funcionalmente equivalentes a este enfoque fisico y no hay datos comparativos en la informacion disponible.

| Modelo | Enfoque | Parametros | Contexto | Inteligibilidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Glassvoice Japanese v14 | Control motor + simulacion fisica del tracto | ~3,5 M | no aplica | STOI 0,573 / eSTOI 0,377 | MIT | Pesos FP32 e int8 en HF |
| TTS neuronales japoneses genericos | Red neuronal + vocoder | no disponible | no aplica | no disponible | variable | no disponible |
| Chimera (upstream) | Simulacion biomecanica del tracto (inspiracion) | no disponible | no aplica | no disponible | MIT | Repositorio GitHub |
| Glassvoice (upstream) | Simulacion fisica 3D del tracto | no disponible | no aplica | no disponible | MIT | Repositorio GitHub y `live-sim.wasm` |

## Limitaciones y advertencias

- El autor indica explicitamente que la inteligibilidad es limitada y que el modelo debe tratarse como una demo de investigacion, no como un TTS de produccion.
- La correlacion de duracion es moderada (r = 0,51; MAE 19,48 ms), lo que puede provocar ritmos poco naturales.
- Solo soporta japones; no se documentan otros idiomas.
- Es una extension no oficial y no esta vinculada a los autores originales de Glassvoice ni de Chimera.
- Los presets de voz son medianas morfologicas de grupos femenino y masculino, no hablantes reales; pueden no representar variabilidad individual.
- El conjunto de entrenamiento es pequeno (4,52 h) y procede de Common Voice, con posibles sesgos de dominios de grabacion y de distribucion de hablantes.
- El audio requiere el binario upstream `live-sim.wasm`; sin el no hay renderizado de audio.
- Licencia MIT: permite uso comercial siempre que se conserven los avisos de copyright de Chimera y Glassvoice.
- Numero de descargas y likes a 0 en el momento de la consulta; el modelo es muy reciente (creado el 2026-12-27) y no hay validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/wmoto-ai/glassvoice-japanese
- Demo: https://glassvoice-ja.namabeer.workers.dev
- Repositorio Glassvoice: https://github.com/nicholaslocascio/glassvoice
- Repositorio Chimera: https://github.com/jamesondh/chimera-vocal-synth
- Dataset: https://huggingface.co/datasets/fsicoli/common_voice_22_0
