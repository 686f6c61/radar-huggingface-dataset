# WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-v3

## Resumen

Tess-4.5-26B-A3B-NVFP4-NInfer-v3 es un artefacto cuantizado en formato `.ninfer` del modelo Tess-4.5-26B-A3B de Migel Tissera, un ajuste fino orientado a agentes y programación sobre Inkling 2 Mini de Thinking Machines. El paquete lo publica WaveCut y agrupa en un único archivo de 17,7 GiB el modelo principal, su torre de visión y dos borradores de decodificación especulativa (DSpark y DFlash2).

Se trata de un transformer con mezcla de expertos (MoE) y arquitectura "looped": 24 capas almacenadas que se ejecutan como 48 visitas, con 26,4B parámetros totales y 3,4B activos por token. El modelo combina capacidad de razonamiento, generación de código, tool calling y entrada imagen-texto, lo que lo hace relevante para despliegues agénticos con visión en GPU NVIDIA.

El artefacto está pensado exclusivamente para NInfer-all, un fork de NInfer mantenido por el propio autor del paquete. Las builds estándar de NInfer rechazan el archivo, por lo que la adopción exige usar ese fork o su imagen Docker.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con arquitectura looped (24 capas almacenadas ejecutadas como 48 visitas; capas 6-17 repetidas tres veces) |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B por token |
| Longitud de contexto | Hasta 65.536 tokens según el ejemplo de arranque (`--max-context 65536`) |
| Tipos de cuantizacion | NVFP4 (expertos enrutados en capas 0-19), Q8_0 (atención, head, tabla de tokens y expertos de capas 20-23), FP32 (router, convoluciones, controladores de bucle y normas), Q8_G32 y BF16 (proyecciones, convoluciones y codebooks), IQ4_NL (borrador DSpark), Q8_0 en la torre de visión |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` v3 (archivo único de 18.995.885.056 bytes, SHA-256 `244f32d55a02407dbcf55857e99df8c9383267968ac37d28196b94cdd3214b28`); derivado de GGUF NVFP4 |

## Arquitectura y entrenamiento

El modelo base es Tess-4.5-26B-A3B, un fine-tune agéntico y de código de Inkling 2 Mini (Thinking Machines) con 26,4B parámetros y 3,4B activos por token. La arquitectura es un transformer MoE con diseño looped: 24 capas se almacenan y se ejecutan como 48 visitas, repitiendo tres veces las capas centrales 6-17, lo que incrementa la profundidad efectiva sin aumentar el número de pesos. Los expertos enrutados de las capas 0-19 se almacenan en NVFP4; las capas 20-23 usan Q8_0; el router, las convoluciones, los controladores de bucle y las normas se mantienen en FP32.

El artefacto es únicamente una cuantización: los pesos del modelo son idénticos byte a byte a los del GGUF NVFP4 de origen. La torre de visión proviene de `mmproj-Inkling-2-Mini-Q8_0.gguf` de ggml-org, con matrices Q8_0, vectores FP32 y proyección de parches en BF16 (346 MB frente a 642 MB en BF16). El borrador DSpark se recuantiza de BF16 a IQ4_NL con cuantización ponderada por entrada y tablas de Markov en BF16 (373 MB frente a 749 MB). El segundo borrador, DFlash2, es `incoai/Inkling-2-Mini-DFlash2`, entrenado para el modelo base, con proyecciones Q8_G32 y convoluciones y codebooks en BF16. El tokenizador, la plantilla de chat y la configuración de generación son los de Tess (revisión `aa468276`). No se han publicado en la información disponible datos sobre volumen de tokens de entrenamiento, composición del dataset ni si se emplearon RLHF o DPO.

## Capacidades

- Generación de texto en inglés con modo de razonamiento (la model card declara la etiqueta `reasoning`).
- Generación y edición de código, orientada a flujos agénticos.
- Tool calling y function calling (etiqueta `tool-calling`).
- Razonamiento multi-paso y operación como agente.
- Entrada multimodal imagen-texto a través de la torre de visión integrada en el archivo (pipeline `image-text-to-text`).
- Decodificación especulativa con dos borradores alternativos: DSpark (activo por defecto mientras hay una única petición en curso) y DFlash2 (seleccionable con `--spec dflash2 --draft-min-p 0.5`); desactivable con `--spec none`.
- Servidor compatible con las APIs de OpenAI y Anthropic en el puerto 8080 mediante `ninfer-serve`.

## Casos de uso

- Asistente de código agéntico en local: integrando el servidor `ninfer-serve` con las APIs de OpenAI o Anthropic, el modelo puede encadenar llamadas a herramientas y editar repositorios con un contexto de hasta 65.536 tokens, suficiente para introducir varios ficheros y el historial de conversación.
- Automatización de CI/CD asistida: como endpoint compatible con OpenAI, puede insertarse en pipelines para generar parches, revisar diffs o resumir errores de compilación sin depender de servicios en la nube.
- Atención al cliente técnica con imágenes: al aceptar entradas imagen-texto, puede analizar capturas de pantalla de errores o interfaces enviadas por el usuario y responder con diagnósticos y pasos de resolución.
- Análisis documental con visión: procesamiento de capturas de facturas, gráficos o diagramas junto a texto dentro de una misma ventana de contexto para extraer información estructurada.
- Agentes de automatización de escritorio o navegador: las capacidades de tool calling y multi-paso permiten orquestar acciones sobre herramientas externas a partir de instrucciones y estado visual.
- Servidor de desarrollo personal en GPU de consumo: al cuantizarse a NVFP4 y empaquetarse en 17,7 GiB, cabe en GPUs NVIDIA de gama alta para uso individual con aceleración por decodificación especulativa.
- Experimentación con borradores especulativos: al incluir DSpark y DFlash2 en el mismo archivo, es un banco de pruebas directo para medir el efecto de la decodificación especulativa en este tipo de MoE.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: el archivo completo ocupa 17,7 GiB, por lo que la inferencia requiere al menos aproximadamente 18 GiB de memoria de GPU más el margen de activaciones y caché de contexto; la model card menciona la opción `--expert-r…` para reducir memoria en GPUs con menos VRAM, pero el detalle quedó truncado en la información disponible.
- El borrador DSpark ocupa 373 MB y DFlash2 (Q8_G32, BF16 en convoluciones y codebooks) añade carga adicional; con `--spec none` se elimina ese coste.
- GPUs recomendadas: la imagen Docker se ofrece para `cuda13.4`, con variante `cuda12.9` destinada a Pascal y Volta (se menciona explícitamente Tesla V100). No se han publicado recomendaciones específicas para A100, H100 o RTX 4090.
- GPUs de consumo: no disponible de forma explícita; cabe esperar que quede limitado a modelos con al menos 18 GiB de VRAM libres, como la clase RTX 4090.
- Sistemas operativos: Linux y Windows con GPUs NVIDIA.
- Opciones de despliegue: exclusivamente NInfer-all (rama `master` de `iamwavecut/ninfer-all`, release `2026-11-27.5` o posterior), binario `ninfer-serve` o imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (o `cuda12.9`). Las builds estándar de NInfer rechazan el archivo.
- Latencia y throughput: no se han publicado cifras concretas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato / despliegue | Notas |
|---|---|---|---|---|---|
| Tess-4.5-26B-A3B-NVFP4-NInfer-v3 (este) | 26,4B totales, 3,4B activos | Hasta 65.536 tokens (rango de arranque) | Apache 2.0 | `.ninfer` v3, solo NInfer-all | Incluye visión y dos borradores especulativos |
| migtissera/Tess-4.5-26B-A3B | 26,4B totales, 3,4B activos | No disponible | Apache 2.0 | Peso completo del modelo base | Modelo original del que este deriva |
| migtissera/Tess-4.5-26B-A3B-GGUF | 26,4B totales, 3,4B activos | No disponible | Apache 2.0 | GGUF NVFP4 | Origen byte a byte de los pesos de este artefacto |
| thinkingmachines/Inkling-2-Mini | No disponible | No disponible | No disponible | No disponible | Modelo base de Inkling sobre el que se entrenó Tess |

## Limitaciones y advertencias

- Compatibilidad restringida: el archivo solo funciona con NInfer-all; las builds estándar de NInfer lo rechazan (confirmado para la release `2026-11-27.5`, las anteriores no se probaron).
- Idioma: solo inglés declarado; puede degradar en castellano y otros idiomas.
- Requiere GPU NVIDIA y Linux o Windows; no hay soporte indicado para CPU, Apple Silicon u otras plataformas.
- Riesgo de alucinación habitual en modelos generativos; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- No hay datos publicados sobre sesgos, composición del dataset o evaluación de seguridad.
- Consumo de VRAM alto para uso en consumo: 17,7 GiB solo de pesos, sin contar activaciones, caché de contexto y borradores.
- Licencia Apache 2.0, permisiva para uso comercial; conviene verificar las licencias y condiciones de los componentes incluidos por separado (torre de visión de ggml-org, DFlash2 de incoai y pesos base de Thinking Machines).
- El proyecto depende de un fork mantenido por una sola persona, con petición abierta de financiación; el soporte a largo plazo no está garantizado.
- La model card menciona una opción `--expert-r…` para GPUs con menos memoria cuyo detalle no está disponible en la información consultada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Tess-4.5-26B-A3B-NVFP4-NInfer-v3
- Modelo base: https://huggingface.co/migtissera/Tess-4.5-26B-A3B
- GGUF de origen: https://huggingface.co/migtissera/Tess-4.5-26B-A3B-GGUF
- Modelo base de Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Borrador DFlash2: https://huggingface.co/incoai/Inkling-2-Mini-DFlash2
- NInfer-all (GitHub): https://github.com/iamwavecut/ninfer-all
- Release `2026-11-27.5`: https://github.com/iamwavecut/ninfer-all/tree/2026-11-27.5
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Contacto del autor del paquete (patrocinio): https://selit.ski/#contact
