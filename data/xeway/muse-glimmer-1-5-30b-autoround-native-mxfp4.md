# XeWay/Muse-Glimmer-1.5-30B-AutoRound-Native-MXFP4

## Resumen

Muse-Glimmer-1.5-30B-AutoRound-Native-MXFP4 es un empaquetado propietario del modelo multimodal Muse Glimmer 1.5 30B, publicado por XeWay para su motor de inferencia local XeWay orientado a GPUs Intel Arc (Alchemist y Battlemage). El paquete deriva del checkpoint cuantizado `intel-ai/Muse-Glimmer-1.5-30B-MXFP4-Mixed-W4A16` (revision `cad6c568aa63f1a37557d90f265d6437f72c6c19`) y del drafter `meta-models/Muse-Glimmer-1.5-30B-assistant`, ambos bajo licencia Apache-2.0.

El modelo base es un transformer denso de 30B parámetros con 52 capas SWA/NoPE, dimensión oculta de 6656, FFN de 19968 y hasta 1M de contexto, capaz de procesar imágenes y vídeo de pares de fotogramas. El empaquetado nativo en formato `xeway-native-plain-v1` evita GGUF y ofrece cuantización MXFP4 sin pérdida (BlockX8, 4,25 bits por peso) para todas las capas de lenguaje más `token_embd` y `lm_head`, junto con una torre de visión de 50 capas y decodificación especulativa DFlash2 integrada.

Es relevante como referencia para despliegues locales multiusuario sobre hardware Intel Arc, un nicho habitualmente desatendido por los ecosistemas más habituales basados en CUDA.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso con 52 capas SWA/NoPE, vision tower de 50 capas y drafter DFlash2 de 5 capas |
| Parametros totales | 30B aproximados (según nombre del modelo base; dato exacto no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | Hasta 1M tokens |
| Tipos de cuantizacion | MXFP4 BlockX8 (4,25 bpw, sin pérdida); variante INT3 disponible en otro repo |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | XeWay Native (`xeway-native-plain-v1`, sin GGUF): `tensors.bin` + `vision.bin` + `dflash2.pack` + `xeway_model.json` |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 52 capas con combinación de atención de ventana deslizante (SWA) y ausencia de RoPE en ciertas capas (NoPE), dimensión oculta 6656 y FFN de 19968, con ventana de contexto declarada de hasta 1M tokens. La torre de visión añade 50 capas empaquetadas en `vision.bin` con slabs temporales divididos para imágenes y vídeo de pares de fotogramas. El drafter DFlash2 es un módulo de 5 capas empaquetado en `dflash2.pack` que se usa para decodificación especulativa nativa.

El empaquetado de XeWay aplica una despermutación sin pérdida de filas RoPE en Q/K para que las matrices cuantizadas en MXFP4 mantengan fidelidad respecto al checkpoint original. Todas las capas densas del lenguaje, más `token_embd` y `lm_head`, se cuantizan en MXFP4 BlockX8 con 136 bytes por cada 256 valores (4,25 bits por peso). Según la model card, no se publicó una variante INT2 porque la cuantización 2-bit derivada de MXFP4 falló el control de calidad de XeWay: 0/5 en sanity y colapso por repetición. No hay información disponible sobre número de tokens de entrenamiento, composición del dataset, RLHF o DPO del modelo base.

## Capacidades

- Generación de texto y razonamiento multiuso
- Procesamiento de imagen (single y multi-imagen con visión dinámica en GPU)
- Procesamiento de vídeo por pares de fotogramas (paired-frame video)
- Tool calling mediante el formato ATEM de XeWay
- Decodificación especulativa nativa con `dflash2.pack` (aceptación de borrador del 60,3% en la verificación publicada)
- Compatible con API estilo OpenAI y Anthropic a través del motor XeWay
- Capacidades multilingües: no disponible (idiomas no declarados)

## Casos de uso

- Inferencia local sobre GPUs Intel Arc: el paquete está pensado para ejecutarse en 1 a 8 tarjetas Intel Arc, permitiendo desplegar un modelo de 30B en un nicho de hardware históricamente mal cubierto por los formatos GGUF y CUDA-first.
- Asistente multimodal de escritorio: al aceptar imágenes y vídeo de pares de fotogramas, puede usarse en aplicaciones locales que describen capturas de pantalla, vídeos cortos o imágenes de documentos sin enviar datos a la nube.
- Automatización de tool calling en flujos agénticos: el soporte ATEM y la API compatible con OpenAI/anthropic permite integrar el modelo en pipelines que llaman a herramientas externas desde un bucle controlado por el motor XeWay.
- Exploración de contexto largo: la ventana de hasta 1M tokens lo habilita para resumir o consultar repositorios, expedientes o transcripciones extensas, siempre que la VRAM disponible lo permita.
- Investigación en cuantización MXFP4: el empaquetado sirve como caso de estudio reproducible de cuantización sin pérdida en modelos densos de 30B, con SHA-256 y tamaños de cada fichero documentados.
- Despliegue en clúster pequeño Intel Arc: múltiples tarjetas Arc Pro B70 de 32 GB permiten repartir el modelo y ofrecer servicio multiusuario con API local, útil en entornos con hardware Intel ya adquirido.
- Verificación de decodificación especulativa: el drafter DFlash2 integrado permite medir throughput real de especulación (57,2 tok/s publicados en una tarjeta B70) en producción, útil para estudios de latencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card reporta resultados de verificación del motor sobre el paquete, no de benchmarks académicos:

| Prueba | Resultado | Condiciones |
|---|---|---|
| Sanity check | 5/5 PASS | 1× Intel Arc Pro B70 32 GB, XeWay 2.0.0 |
| Verificación matemática / repetibilidad | PASS (391) | 1× B70 |
| ATEM tool call | PASS | 1× B70 |
| Visión dinámica multi-imagen | PASS | 1× B70 |
| Tiempo de carga | 24,0 s | NVMe local |
| Decode throughput | 57,2 tok/s (76-97 tok/s en ráfagas cortas) | Con `dflash2.pack`, aceptación de borrador 60,3% |

## Requisitos de hardware

- VRAM residente: 15,4 GiB (pesos + DFlash2) según la model card; el repositorio ocupa 20,4 GB (19,0 GiB) completos.
- Componentes: 14,80 GB de pesos de lenguaje MXFP4 + 3,85 GB de `vision.bin` + 1,71 GB de `dflash2.pack`.
- GPU verificada: 1× Intel Arc Pro B70 32 GB. También soportado según el autor en Intel Arc Alchemist y Battlemage, de 1 a 8 tarjetas.
- Cabe en una GPU consumer si dispone de unos 16 GB de VRAM libres, pero solo con hardware Intel Arc; no está pensado para GPUs NVIDIA/AMD, cuyo soporte no se documenta.
- Opciones de despliegue: exclusivamente el motor XeWay 2.0.0 o superior, con API compatible con OpenAI y Anthropic; no hay conversión a GGUF publicada en este repo (existe una variante INT3 del mismo autor).
- Latencia y throughput: carga en 24,0 s con NVMe local; 57,2 tok/s en decodificación con el drafter DFlash2 en una única B70 (ráfagas cortas de 76-97 tok/s). No hay mediciones para configuraciones multi-GPU ni para otros modelos de Arc.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| XeWay Muse-Glimmer-1.5-30B Native MXFP4 (este) | ~30B denso | hasta 1M | MXFP4 BlockX8 4,25 bpw | Apache-2.0 | XeWay 2.0.0, Intel Arc |
| XeWay Muse-Glimmer-1.5-30B Native INT3 | ~30B denso | hasta 1M | MXFP4 boundary + AutoRound3 | Apache-2.0 | XeWay 2.0.0, Intel Arc |
| intel-ai/Muse-Glimmer-1.5-30B-MXFP4-Mixed-W4A16 | ~30B denso | no disponible | MXFP4 mixto W4A16 | Apache-2.0 | Hugging Face (formato del repo base) |
| meta-models/Muse-Glimmer-1.5-30B | ~30B denso | hasta 1M (herencia del pack) | no disponible (probablemente BF16) | Apache-2.0 | Hugging Face |

No se han encontrado comparativas de rendimiento oficiales entre estas variantes en la información disponible. Modelos equivalentes de otros fabricantes (por ejemplo, de 30B densos multimodales) no aparecen en la búsqueda.

## Limitaciones y advertencias

- Formato propietario: los pesos están en `xeway-native-plain-v1`, exclusivo del motor XeWay; no son directamente utilizables con llama.cpp, vLLM, TGI ni Ollama.
- Dependencia de hardware Intel Arc: no hay soporte documentado para NVIDIA, AMD ni CPU; el alcance del despliegue queda limitado a ese ecosistema.
- Autores con menos trayectoria: el repositorio pertenece a un usuario (XeWay) con 0 descargas y 0 likes en la fecha de la ficha; conviene validar la calidad en el propio entorno antes de adoptarlo en producción.
- La variante INT2 no se ofrece por el propio autor al fallar el control de calidad; pese a ello, el paquete MXFP4 no tiene verificación independiente publicada más allá de lo que reporta la model card.
- Idiomas soportados no declarados; no se puede garantizar cobertura multilingüe, en particular para castellano.
- Riesgo de alucinación y sesgos propios del modelo base: no hay información específica sobre bias, refuerzo con datos de seguridad ni mitigación de alucinaciones.
- Restricciones de licencia: el paquete y el modelo base son Apache-2.0 (permite uso comercial), mientras que el motor XeWay es MIT; aun así, cualquier redistribución debe conservar los avisos de ambas licencias y las referencias a los checkpoints base.
- Tamaño del contexto: aunque la arquitectura declara 1M tokens, no se ofrece evidencia de que la calidad se mantenga en todo el rango; la ventana efectiva puede ser menor.
- Verificación con una sola GPU: los números de throughput (57,2 tok/s) proceden de una B70 concreta y no escalan necesariamente a configuraciones multi-GPU ni a otros modelos Arc.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/XeWay/Muse-Glimmer-1.5-30B-AutoRound-Native-MXFP4
- Variante INT3 del mismo autor: https://huggingface.co/XeWay/Muse-Glimmer-1.5-30B-AutoRound-Native-INT3
- Checkpoint base cuantizado (Intel): https://huggingface.co/intel-ai/Muse-Glimmer-1.5-30B-MXFP4-Mixed-W4A16
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Drafter: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant
- Motor XeWay (GitHub): https://github.com/WelcomeToTheWeb/XeWay
- Guía de cuantización Intel Arc de XeWay: https://github.com/WelcomeToTheWeb/XeWay/blob/main/docs/INTEL_QUANTIZATION_PLAYBOOK.md
