# rjxl/magenta-realtime-2-litert

## Resumen

Magenta RealTime 2 (small) para LiteRT es una conversión comunitaria del modelo `google/magenta-realtime-2` de Google DeepMind al formato `CompiledModel` de LiteRT, realizada por el usuario rjxl. Se trata de un modelo de generación de música instrumental en tiempo real (audio estéreo a 48 kHz, 25 fotogramas por segundo) que puede controlarse mediante indicaciones de texto o audio y ejecutarse en el dispositivo con el acelerador GPU (WebGPU) o CPU de LiteRT. El generador procede del checkpoint `mrt2_small` (230 millones de parámetros).

La relevancia de esta conversión radica en que lleva un modelo de generación musical de difusión/transformer (Depthformer con códecs RVQ) a un formato de borde, cuantizado a int8 en pesos (`dyn8`), que corre en tiempo real en hardware modesto como una GTX 1050. El objetivo es habilitar funciones musicales interactivas locales, como la integrada en la aplicación `litert-super-app`.

Esta ficha no describe un modelo oficial de Google, sino el artefacto derivado publicado en el repositorio `rjxl/magenta-realtime-2-litert`, con licencia CC-BY-4.0 heredada del original y con los cambios de conversión documentados por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Depthformer (transformer generativo con 12 niveles RVQ) + decoder SpectroStream en streaming |
| Parametros totales | 230M (variante `small` del modelo base) |
| Parametros activos | No es MoE; no aplica |
| Longitud de contexto | No disponible (estado de atención expuesto como entradas/salidas por fotograma; sin longitud de contexto documentada) |
| Tipos de cuantizacion | int8 dinámico en pesos (`dyn8`) y fp32; decoder solo fp32 |
| Idiomas soportados | No disponibles (el modelo base es de generación instrumental, no de texto) |
| Licencia | CC-BY-4.0 (código base de Google Apache-2.0) |
| Formato de pesos | LiteRT `.tflite` (`CompiledModel`) |

## Arquitectura y entrenamiento

La arquitectura procede del modelo original `google/magenta-realtime-2` de Google DeepMind. El generador es un Depthformer con 12 niveles de cuantización vectorial residual (RVQ); en esta conversión, el paso temporal, los 12 niveles RVQ y el muestreo (top-k + Gumbel-max con ruido proporcionado por el host) se fusionan en un único grafo por fotograma de 40 ms. El estado de atención se expone explícitamente como entradas y salidas. El decoder SpectroStream se reimplementa como un grafo en streaming de un solo fotograma en fp32. Los encoders de indicaciones (MusicCoCa) no se redistribuyen en este repositorio y deben tomarse del repositorio original.

Los pesos proceden del checkpoint `mrt2_small.safetensors`, revisión `mrt2-2.1.0`, y la paridad con la referencia JAX se verificó de forma teacher-forced (error relativo <= 2e-6 en los grafos fp32). La variante `small` es CFG-distilled, por lo que el tamaño de lote es 1 y las escalas CFG se agrupan en el grafo. El modelo base emplea generación estéreo a 48 kHz con 25 fotogramas por segundo. No se dispone en la información proporcionada del número de tokens de entrenamiento, la composición del dataset ni del uso de RLHF/DPO.

## Capacidades

- Generación de música instrumental en tiempo real a 48 kHz en estéreo, 25 fotogramas por segundo.
- Control mediante indicaciones de texto (text-to-audio) y de audio, a través de los tokenizadores MusicCoCa del repositorio original.
- Generación condicionada por pitch (128 estados de pitch por fotograma) y token de batería (drum token).
- Muestreo con top-k + Gumbel-max y ruido Gumbel suministrado por el host, lo que permite reproducibilidad con la misma semilla.
- Inferencia local en el dispositivo con LiteRT (GPU vía WebGPU o CPU).
- Integración con la aplicación `litert-super-app` (función de música estilo Jam/Collider).
- Dos variantes de precisión con el mismo contrato de E/S: int8 (`dyn8`) y fp32.
- No dispone de capacidades de texto, razonamiento, código, visión ni tool calling: el pipeline es `text-to-audio`.

## Casos de uso

- Música generativa interactiva en aplicaciones de escritorio o navegador con WebGPU: el modelo emite 12 códigos RVQ por cada fotograma de 40 ms, que el decoder convierte en 1920 muestras estéreo, permitiendo improvisación musical en tiempo real en el dispositivo sin conexión a la nube.
- Integración en la aplicación `litert-super-app`: los grafos se descargan a `~/.litert-lm/models/mrt2-small/` y se ejecutan mediante el acelerador LiteRT, siendo esta la ruta de uso oficial documentada por el autor.
- Prototipado de música controlada por indicaciones de texto o audio: los 141 identificadores de condicionamiento por fotograma (12 tokens MusicCoCa, 128 estados de pitch y 1 token de drum) permiten dirigir la generación con prompts musicales descriptivos o referencias de audio.
- Acompañamiento musical guiado por pitch: el condicionamiento por 128 estados de pitch por fotograma permite generar armonías o líneas que siguen una melodía de entrada en tiempo real.
- Generación de bucles y frases musicales reproducibles: al admitir ruido Gumbel externo, es posible reproducir exactamente la misma salida para la misma semilla, útil para pruebas A/B o para fijar variaciones en producción.
- Despliegue en hardware de gama baja o sin GPU dedicada: la variante `dyn8` rinde en tiempo real en una GTX 1050 (31,6 ms por fotograma de 40 ms, 1,24x tiempo real), lo que permite ofrecer música generativa en equipos moderados.
- Uso en aplicaciones de borde sin conexión: al ser un modelo LiteRT de ~236 MB (int8) y ejecutarse localmente, es adecuado para escenarios con requisitos de privacidad o sin acceso a red.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento aportados por el autor son de inferencia:

| Variante | Tamaño | Precisión | Rendimiento observado |
|---|---|---|---|
| `mrt2_small_fused_b1_dyn8.tflite` | ~236 MB | int8 (pesos) | 31,6 ms por fotograma de 40 ms en GTX 1050 (1,24x tiempo real) |
| `mrt2_small_fused_b1.tflite` | ~930 MB | fp32 | No disponible (pendiente de medir en GPU más reciente) |
| `spectrostream_decoder_step_v3.tflite` | ~159 MB | fp32 | No disponible |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 236 MB para el generador `dyn8` y 159 MB para el decoder, más las estructuras de estado de atención; no se indica una cifra total de VRAM medida.
- GPU recomendadas: el autor documenta ejecución en tiempo real en una GTX 1050 para la variante `dyn8`; la variante fp32 (~930 MB de generador) está destinada a GPU con mayor ancho de banda de memoria y VRAM. No se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: sí, según la documentación del autor cabe en una GTX 1050 con la variante int8.
- Opciones de despliegue: LiteRT (`CompiledModel`), con acelerador GPU vía WebGPU o CPU. La ruta de integración documentada es la aplicación `litert-super-app`. No se documentan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este pipeline de audio.
- Latencia y throughput: 40 ms por fotograma de salida; 31,6 ms de cómputo por fotograma en GTX 1050 con `dyn8`, lo que supone 1,24x tiempo real. Para la variante fp32 los datos medidos no están disponibles.

## Comparativa con modelos similares

No se ha proporcionado información sobre modelos comparables en la documentación disponible. Los únicos puntos de comparación documentados son entre las dos variantes de precisión del propio modelo:

| Variante | Tamaño | Precisión | Comportamiento | Uso recomendado |
|---|---|---|---|---|
| `mrt2_small_fused_b1_dyn8.tflite` | ~236 MB | int8 | ~4x más pequeña y rápida; diverge del fp32 tras unas notas para el mismo ruido, calidad musical aceptable | Por defecto en hardware modesto (GTX 1050) |
| `mrt2_small_fused_b1.tflite` | ~930 MB | fp32 | Calidad de referencia, bit-comparable con el original para el mismo ruido | GPU con mayor VRAM y ancho de banda |

## Limitaciones y advertencias

- No es una publicación oficial de Google: es una conversión comunitaria de `google/magenta-realtime-2`; toda la autoría del modelo y de los pesos corresponde a Google DeepMind.
- Los encoders MusicCoCa no se redistribuyen aquí; es obligatorio obtener los archivos `.tflite` sin modificar del directorio `musiccoca/` del repositorio original para el condicionamiento por texto o audio.
- La cuantización int8 (`dyn8`) diverge de la salida fp32 para el mismo ruido tras unas notas; si se requiere paridad exacta, debe usarse la variante fp32.
- El decoder SpectroStream no se ofrece en int8 porque la cuantización medida dio 12 dB de SNR, insuficiente.
- No hay datos de sesgos, alucinación ni idiomas documentados en la información disponible; el modelo no genera texto ni habla.
- Licencia CC-BY-4.0: exige atribución a Magenta RealTime 2, Google DeepMind, tal como figura en la model card, incluyendo la mención de la conversión y cuantización LiteRT; puede usarse comercialmente con atribución, pero el código base de Google es Apache-2.0.
- Responsabilidad de uso: el usuario es responsable de la música que genere y de no infringir derechos de terceros.
- El repositorio registra 0 descargas y 0 likes en la fecha de consulta, y el tamaño total de los archivos (~1,3 GB) incluye ambas variantes del generador y el decoder, no una única descarga.
- No se documentan requisitos medidos de VRAM total ni latencia para la variante fp32.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/rjxl/magenta-realtime-2-litert
- Modelo base original: https://huggingface.co/google/magenta-realtime-2
- LiteRT: https://ai.google.dev/edge/litert
- Aplicación de referencia (litert-super-app, rama de música): https://github.com/rongjiecomputer/litert-super-app/tree/music
- Repositorio de la aplicación: https://github.com/rongjiecomputer/litert-super-app/
- Código base Apache-2.0 de Google: https://github.com/magenta/magenta-realtime
- Licencia CC-BY-4.0: https://creativecommons.org/licenses/by/4.0/legalcode
- Paper "Live Music Models" (NeurIPS Creative AI, 2025): arXiv 2508.04651
- Paper SpectroStream: arXiv 2508.05207
