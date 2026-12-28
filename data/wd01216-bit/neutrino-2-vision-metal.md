# wd01216-bit/Neutrino-2-Vision-Metal

## Resumen

Neutrino-2-Vision-Metal es un paquete de pesos y metadatos publicado por el usuario wd01216-bit que reúne la torre de visión Inkling-2-Mini (318 millones de parámetros en BF16, 607 MiB) junto con la configuración de preprocesado de imágenes y un script de despliegue para ejecutar el modelo multimodal Neutrino-2 (`FV51MAC1`) con visión nativa y decodificación especulativa DFlash2 sobre Apple Silicon mediante el motor `neutrino-metal`. El repositorio no aloja los pesos principales de texto: el script `stage_bundle.py` descarga en tiempo de preparación el modelo objetivo `FermionResearch/Neutrino-2` (unos 4,84 GB, bajo Fermion Community License 1.1), el borrador DFlash2 `incoai/Inkling-2-Mini-DFlash2` (unos 0,99 GB en BF16, Apache-2.0) y ensambla localmente la configuración de visión.

El problema que resuelve es la puesta en marcha de un pipeline image-text-to-text completo sobre Metal 4 en macOS 26.4 o superior, con atención al presupuesto de tokens visuales, cuantización de la caché KV (`q4rot`) y verificación de integridad mediante manifiesto SHA-256. La relevancia actual radica en que permite ejecutar un modelo MoE multimodal con decodificación especulativa en un Apple M4 Max de 36 GB sin depender de CUDA, alcanzando 140,5 tok/s en streaming SSE según los benchmarks incluidos.

El repositorio ocupa 0,6 GB, se publica bajo licencia Apache-2.0 y tiene cero descargas y cero "likes" en el momento de la consulta (creado y actualizado el 28 de diciembre de 2026).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal con mezcla de expertos (MoE) en el modelo de texto objetivo y torre de visión dedicada; decodificación especulativa DFlash2 |
| Parametros totales | Torre de visión: 318M (BF16). Modelo de texto objetivo: no disponible en detalle |
| Parametros activos | No disponible |
| Longitud de contexto | Hasta 65.536 tokens (`--max-context 65536` en `neutrino-serve`) |
| Tipos de cuantizacion | `int8` para prefill, `q4rot` para caché KV; pesos en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 para este paquete; Fermion Community License 1.1 para los pesos Neutrino-2 descargados en tiempo de preparación |
| Formato de pesos | safetensors (BF16) |

## Arquitectura y entrenamiento

La torre de visión procede de `gatilin/inkling-2-mini-vision-encoder`, a su vez derivada de `thinkingmachines/Inkling-2-Mini`, con 318 millones de parámetros en BF16 y un fichero `vision/model.safetensors` de 636.563.616 bytes. El modelo de texto objetivo Neutrino-2 se ejecuta como MoE según las etiquetas del repositorio, aunque la model card no detalla número de expertos, dimensión oculta ni composición del dataset. La configuración de visión se fusiona en la raíz del modelo en el momento del staging (`vision_config`), y el procesador se define con `image_token=<|unused_200054|>`.

El pipeline de inferencia emplea dos innovaciones destacables: la decodificación especulativa DFlash2, que usa un borrador de aproximadamente 0,99 GB en BF16 descargado desde `incoai/Inkling-2-Mini-DFlash2`, y un presupuesto adaptativo de tokens visuales (`--vision-budget auto`) que puntúa en CPU la complejidad de los bordes de la imagen en menos de 2 ms antes del redimensionado, fijando topes de 576 tokens fusionados para fotos y gráficos simples, 1.024 para interfaces y documentos, hasta 2.048 o más para OCR denso y capturas de código, 256 para `image_url.detail: "low"` y un suelo de 256 tokens por imagen en turnos con varias imágenes. La caché KV admite formato `q4rot` y el prefill `int8`. No se documentan detalles sobre RLHF, DPO ni número de tokens de entrenamiento.

## Capacidades

- Generación de texto y respuestas multimodales a partir de imagen y texto (pipeline `image-text-to-text`).
- Torre de visión nativa con preprocesado configurable y token de imagen dedicado.
- Presupuesto adaptativo de tokens visuales según tipo de imagen (fotos, diapositivas, documentos, OCR denso, múltiples imágenes).
- Decodificación especulativa DFlash2 para acelerar la generación con borrador de ~0,99 GB.
- Caché KV cuantizada en `q4rot` y prefill en `int8` para reducir el uso de memoria.
- Servidor HTTP compatible con API OpenAI en `127.0.0.1:8088` con streaming SSE.
- Ventana de contexto de hasta 65.536 tokens.
- Compatibilidad con moderación a nivel de fila (`--verify-rows auto`) y verificación SHA-256 de los pesos.
- No se documenta soporte explícito de tool calling, agentes o razonamiento multi-paso, ni capacidad de audio.

## Casos de uso

- **OCR de capturas de código y documentos densos**: con `--vision-budget auto` el sistema asigna hasta 2.048 o más tokens visuales fusionados a capturas densas, lo que permite extraer texto de código o formularios con un presupuesto de tokens ajustable y sin penalizar el resto de turnos.
- **Asistentes de escritorio en macOS con privacidad local**: el servidor `neutrino-serve` expone una API compatible con OpenAI en bucle local, de modo que aplicaciones nativas pueden consultar imágenes sin enviar datos a la nube.
- **Análisis de diapositivas y documentos de oficina**: el tope de 1.024 tokens fusionados para interfaces y documentos cubre el caso habitual de resúmenes de presentaciones o páginas escaneadas en una sola llamada.
- **Procesado por lotes de fotos con descripción breve**: las fotos y gráficos simples se limitan a 576 tokens, reduciendo latencia y coste computacional en tareas de clasificación o etiquetado.
- **Turnos multi-imagen**: el presupuesto se reparte entre imágenes con un mínimo de 256 tokens por imagen, útil para comparar visualmente dos capturas o responder preguntas sobre varios diagramas en una conversación larga.
- **Integración continua con verificación de integridad**: el manifiesto `SHA256SUMS.txt` y `stage_bundle.py` permiten automatizar la descarga y comprobación de pesos en un pipeline de despliegue sobre Apple Silicon.
- **Modo de bajo coste para previsualización**: con `image_url.detail: "low"` el presupuesto baja a 256 tokens fusionados (la model card cita 446 a 309 tokens de prompt en la prueba `CODE 749` preservando el reconocimiento), adecuado para comprobaciones rápidas en producción.

## Benchmarks y rendimiento

Mediciones publicadas en la model card sobre Apple M4 Max (GPU de 32 núcleos, 36 GB, macOS 27.0.1) con el motor `neutrino-metal`:

| Carga de trabajo | Modo | Resultado | Notas |
|---|---|---|---|
| Prefill `p397` | `int8` | 716,4 tok/s (554,2 ms) | 1,06x frente a Fermion 0.3.39, 2,47x frente a Splash #1489; greedy 32/32 |
| Prefill `p2048` | `int8` | 853,8 tok/s (2.398,6 ms) | 1,29x frente a Fermion 0.3.39, 2,87x frente a Splash #1489; greedy 16/16 |
| Prefill `p8192` | `int8` | 828,3 tok/s (9.890,3 ms) | 1,35x frente a Fermion 0.3.39, 2,80x frente a Splash #1489; greedy 4/4 |
| Paso único `B1` (`text_397_m1`) | `--step-rows 1`, `int8` | 56,6 tok/s (17,66 ms) | 926 dispatches; más lento que Fermion 0.3.39 (13,5-13,9 ms de mediana) |
| DFlash2 HTTP SSE (127.0.0.1:8088) | `auto`, `q4rot` | 140,5 tok/s | Prefijo en frío (`cached_tokens=0`); el valor de TTFT se corta en la información disponible |

## Requisitos de hardware

- Entorno obligatorio: Apple Silicon con macOS 26.4 o superior y Metal 4.0; los benchmarks se hicieron en un M4 Max de 36 GB.
- Memoria total estimada del ensamblaje: torre de visión de 0,64 GB, borrador DFlash2 de ~0,99 GB y objetivo Neutrino-2 de ~4,84 GB, es decir, alrededor de 6,5 GB en disco antes de cachés y estado del motor.
- No hay datos publicados de requisitos de VRAM para GPUs NVIDIA ni de cuantizaciones alternativas a BF16 en pesos; la reducción de memoria documentada se aplica a la caché KV (`q4rot`) y al prefill (`int8`).
- Cabe en equipos Apple Silicon con al menos 16 GB de memoria unificada según el tamaño de los ficheros, aunque no se proporciona una cifra oficial de memoria en uso.
- Opciones de despliegue: `neutrino-metal` (compilación con `make -j all` y servidor `./bin/neutrino-serve`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y rendimiento: prefill entre 716,4 y 853,8 tok/s según longitud, paso único de 56,6 tok/s y 140,5 tok/s en streaming SSE con DFlash2.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Neutrino-2-Vision-Metal | Torre de visión 318M; resto no disponible | 65.536 tokens | Hasta 853,8 tok/s en prefill (M4 Max) | Apache-2.0 (paquete); Fermion Community License 1.1 (pesos objetivo) | Hugging Face y GitHub |
| Fermion 0.3.39 | No disponible | No disponible | Referencia 1,0x usada en los benchmarks | No disponible | Referenciado en la model card |
| Splash #1489 | No disponible | No disponible | 2,47x a 2,87x más lento que Neutrino-2 en prefill | No disponible | Referenciado en la model card |

No se dispone de datos suficientes para comparar contra otros modelos multimodales de código abierto de la misma categoría.

## Limitaciones y advertencias

- Este repositorio no contiene los pesos de texto ni los metadatos de Fermion; ejecutar el modelo requiere descargarlos en tiempo de preparación y aceptar la Fermion Community License 1.1, que no es Apache-2.0.
- La Fermion Community License 1.1 exige mostrar el texto "Powered by Neutrino, Fermion Research" donde el usuario lo vea, y el uso comercial por encima del nivel gratuito requiere licencia de Fermion Research.
- El motor solo funciona en Apple Silicon con macOS 26.4+ y Metal 4.0; no hay soporte documentado para Linux, Windows ni GPUs NVIDIA.
- La información sobre idiomas no está disponible, por lo que no se puede garantizar cobertura multilingüe.
- No se documentan sesgos conocidos, tasas de alucinación ni evaluaciones de seguridad.
- El presupuesto reducido de tokens visuales (`detail: "low"` a 256 tokens) puede perder detalle en documentos densos aunque la model card afirme preservar el reconocimiento en su prueba.
- No hay datos publicados sobre el número de parámetros activos ni la composición de entrenamiento del modelo de texto, lo que dificulta estimar calidad y coste de forma independiente.
- La licencia Apache-2.0 declarada cubre únicamente los ficheros alojados en este repositorio; la combinación con el modelo objetivo hereda restricciones adicionales.
- Cero descargas y cero interacciones en el momento de la consulta: el paquete es muy reciente y no cuenta con validación de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/wd01216-bit/Neutrino-2-Vision-Metal
- Repositorio del motor: https://github.com/wd041216-bit/neutrino-metal
- Modelo base de texto: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Torre de visión: https://huggingface.co/gatilin/inkling-2-mini-vision-encoder
- Borrador DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- Modelo objetivo Neutrino-2: https://huggingface.co/FermionResearch/Neutrino-2
