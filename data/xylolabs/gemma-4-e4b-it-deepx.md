# Xylolabs/gemma-4-E4B-it-DEEPX

## Resumen

Xylolabs/gemma-4-E4B-it-DEEPX es una conversión cuantizada y empaquetada del modelo multimodal google/gemma-4-E4B-it, adaptada para ejecutarse en la NPU DEEPX DX-M1 mediante el runtime dx-open-runtime. El proyecto lo mantiene Xylolabs como iniciativa comunitaria independiente, no afiliada a DEEPX, y su objetivo es llevar un modelo de visión, audio y texto al hardware de borde con gráficos DXNN precompilados.

La distribución incluye 243 gráficos de decodificación de texto en 6 bits y codificadores de visión y audio en 8 bits, con un peso total de repositorio de 11,2 GB. El texto decodificado ocupa 3,27 GiB de DRAM de la NPU, lo que permite ejecutar inferencia completamente en el acelerador de borde DX-M1, tarjetas M.2 conectadas por PCIe 3.0 x4.

Es relevante porque demuestra la portabilidad de un modelo Gemma 4 multimodal a NPUs de bajo consumo con cuantización agresiva y una degradación mínima frente a FP32: KL de 0,0173 y top-1 del 93,8 % en WikiText-2. La licencia Apache 2.0 heredada del modelo base facilita el uso comercial, aunque la madurez del ecosistema dx-open-runtime y el soporte limitado de entradas (solo imágenes cuadradas) obligan a evaluar el coste de integración.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: google/gemma-4-E4B-it, multimodal texto+visión+audio) |
| Parametros totales | no disponible (denominación E4B del modelo base; la model card no indica el recuento) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (los benchmarks usan prompts y salidas de 128 tokens) |
| Tipos de cuantizacion | decodificador de texto en 6 bits; codificadores de visión y audio en 8 bits (gráficos DXNN) |
| Idiomas soportados | no disponible (la validación de respuestas usa inglés y coreano, EN/KO) |
| Licencia | Apache 2.0 |
| Formato de pesos | gráficos DXNN para dx-open-runtime (pack + graphs); no son safetensors ni GGUF |
| Pipeline | image-text-to-text |
| Libreria | dxrt |
| Tamano del repositorio | 11,2 GB |
| Hardware objetivo | DEEPX DX-M1 (PCIe 3.0 x4) |
| Huella en NPU (texto) | 3,27 GiB de DRAM |
| Huella en NPU (visión 448x448) | 152 MiB (vision/); vision-shared/ con 66 gráficos |
| Huella en NPU (audio) | 285 MiB |

## Arquitectura y entrenamiento

No se dispone de datos de entrenamiento ni de detalles arquitectónicos del modelo base en la información proporcionada. La model card describe únicamente la conversión: 243 gráficos de decodificación de texto en 6 bits que caben en 3,27 GiB de DRAM de la NPU DX-M1, y codificadores separados para visión (`vision/` con 114 gráficos, `vision-shared/` con 66 gráficos y `audio/` con 123 gráficos) en 8 bits.

La innovación técnica destacable es la compilación a gráficos DXNN para ejecución en NPU con el runtime de código abierto dx-open-runtime. El pipeline multimodal se resuelve empalmando embeddings visuales o de audio en el prompt mediante los tokens 258880 y 258881 (`--splice-token`). Se ha añadido una versión optimizada del codificador de visión en `vision-shared/` (actualización del 24 de diciembre de 2026) que reduce el número de gráficos de 114 a 66 y el tiempo de pared de 2,86 s a 1,58 s.

## Capacidades

- Generación de texto y decodificación autoregresiva con gráficos precompilados de 6 bits.
- Comprensión de imágenes mediante el codificador de visión en 8 bits, con entradas cuadradas prerredimensionadas a 448x448 y posterior procesado por el image processor de Hugging Face con `max_soft_tokens=280` (reescalado a 768x768).
- Comprensión de audio mediante el codificador de audio en 8 bits.
- Procesamiento multimodal conjunto texto+visión+audio, integrado por sustitución de embeddings en secuencias de tokens.
- Inferencia en modo `--fast --spin-us 2000 --fast-math --threads 4` con parada configurable por tokens de parada.
- No hay información sobre tool calling, función calling, agentes, razonamiento multi-paso ni modo de razonamiento extendido.

## Casos de uso

- Asistencia visual en dispositivos de borde: el modelo recibe una imagen cuadrada de 448x448 y la procesa totalmente en la NPU DX-M1, lo que permite clasificar, describir o responder preguntas sobre capturas de cámaras en equipos industriales sin depender de la nube.
- Transcripción y resumen local de audio: el codificador `audio/` se ejecuta en 42-126 ms de NPU, útil para notas de voz, resúmenes de reuniones o etiquetado en dispositivos con recursos limitados.
- Pruebas de concepto de IA multimodal en NPU: permite validar modelos tipo Gemma 4 en hardware DX-M1 sin reentrenar ni convertir manualmente, usando los gráficos DXNN listos para usar.
- Investigación en cuantización: el paquete sirve como referencia reproducible de cuantización 6 bits de decodificador y 8 bits de codificadores, con métricas KL/top-1 frente a FP32 para cuantificación de estudios sobre técnicas de cuantización.
- Procesamiento de documentos locales: empalmando embeddings visuales de capturas o páginas escaneadas en el prompt se pueden extraer respuestas de texto sin enviar datos a servicios externos.
- Evaluación de latencia en M.2: con 9,42 tok/s en decodificación de 128+128 tokens sobre PCIe 3.0 x4, el modelo es adecuado para aplicaciones de borde con requisitos de baja potencia y flujo interactivo moderado.
- Integración en pipelines Linux embebidos: el runtime se compila con Cargo y se invoca desde línea de comandos con `--pack` y `--graphs`, lo que facilita su incrustación en scripts de automatización o servicios locales.

## Benchmarks y rendimiento

Los datos provienen de la model card (medidos en una tarjeta DX-M1 M.2, PCIe 3.0 x4, con host Ryzen 5 9600X y `dxm1-open 3.2.2`; 128 tokens de prompt y 128 tokens de salida, `--fast --spin-us 2000 --fast-math --threads 4`, mediana de 5 ejecuciones en frío):

| Metrica | Valor |
|---|---:|
| Decodificacion de texto (128 in / 128 out) | 9,42 tok/s (106,1 ms/tok) |
| Huella en DRAM de la NPU (texto) | 3,27 GiB |
| WikiText-2 KL / top-1 / top-5 | 0,0173 / 93,8 % / 100,0 % |
| Verificacion de respuestas (33 items, EN/KO) | 31/33 (FP32: 31/33) |
| `vision/` 448x448 (114 graficos, runtime v0.5.0) | 251 ms NPU / 2,86 s de pared (152 MiB, cos 0,997-0,998) |
| `vision-shared/` (66 graficos, runtime v0.6.0) | 184 ms NPU / 1,58 s de pared (cos 0,998) |
| `audio/` (123 graficos) | 42-126 ms NPU / 0,21-0,72 s de pared (285 MiB, cos 0,976-0,991) |

La comparación con PyTorch FP32 se hizo con `<bos>` y softcap final de logit de 30,0 sobre 6 ventanas de WikiText-2 (512 + 32 tokens). No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia de texto: 3,27 GiB de DRAM de la NPU DX-M1; el modelo está diseñado para correr íntegramente en la NPU, con host Linux para el runtime y preprocesado.
- Codificador de visión: 152 MiB de NPU (448x448, modo estándar); `vision-shared/` reduce a 66 gráficos y latencia de pared (1,58 s frente a 2,86 s).
- Codificador de audio: 285 MiB de NPU; latencia de pared 0,21-0,72 s según el segmento.
- Placa y bus: tarjeta M.2 DEEPX DX-M1 con PCIe 3.0 x4; host de referencia Ryzen 5 9600X. No cabe en GPU de consumo porque los gráficos son DXNN, no pesos estándar.
- Despliegue: `dx_open_vlm` y `dx_open_vision` compilados desde dx-open-runtime (Rust/Cargo), con el driver dxm1-open en Linux. Se requieren runtime v0.5.0 (o v0.6.0 para `vision-shared/`) y `tokenizers<1` en Python para tokenizar.
- Flujo recomendado en la model card: descargar con `hf download`, compilar `dx_open_vlm` con `--release --locked`, codificar imágenes con `dx_open_vision`, y ejecutar con `--pack`, `--graphs`, `--ctx`, `--max-new`, `--stop`, `--fast`, `--fast-math` y `--threads`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E4B-it-DEEPX | no disponible | no disponible | DXNN (pack + graphs) | Apache 2.0 | NPU DX-M1 |
| google/gemma-4-E4B-it | no disponible | no disponible | no disponible | Apache 2.0 | CPU/GPU/DX-M1 |
| Otros paquetes cuantizados de Gemma 4 | no disponibles | no disponibles | GGUF/safetensors/etc. | no disponible | CPU/GPU |

No hay datos suficientes en la información proporcionada para comparar rendimiento frente a otras implementaciones del mismo modelo o modelos equivalentes en otras plataformas; las cifras de la tabla reflejan lo que aparece en la model card o queda marcado como no disponible.

## Limitaciones y advertencias

- Validación limitada: los benchmarks de calidad se reducen a KL/top-1 en WikiText-2 y 33 preguntas de comprobación en inglés y coreano; no hay evaluación de razonamiento, código, matemáticas ni otros idiomas.
- Entradas visuales restringidas: solo imágenes cuadradas, obligatorias de redimensionar a 448x448 con Pillow y procesadas por el image processor con `max_soft_tokens=280` (reescalado a 768x768); no se menciona soporte de vídeo ni múltiples imágenes por prompt.
- Dependencias de versión: `vision-shared/` requiere runtime v0.6.0 o posterior; `tokenizers<1` en Python; driver dxm1-open específico; mediciones con firmware 2.8.1. Los cambios de versión pueden alterar el rendimiento.
- Licencia: Apache 2.0 heredada de google/gemma-4-E4B-it, con NOTICE y condiciones de atribución a cargo del usuario; además, las marcas DEEPX y DX-M1 pertenecen a DEEPX Co., Ltd. y el proyecto declara no estar afiliado.
- Ecosistema incipiente: descargas 0 y 1 like en el repositorio; documentación basada en BENCHMARKS.md y comandos de ejemplo; compatibilidad limitada a Linux.
- Riesgo de alucinación: no se han publicado tasas de alucinación ni evaluaciones de robustez; como cualquier modelo de lenguaje cuantizado a 6 bits, existe riesgo de respuestas incorrectas, agravado en idiomas no evaluados.
- Rendimiento: 9,42 tok/s en decodificación no es apto para aplicaciones interactivas de alta velocidad; el cuello de botella está en la comunicación PCIe 3.0 x4 y en la NPU de borde.
- Sesgos: no se documentan sesgos conocidos del modelo base ni del proceso de cuantización.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E4B-it-DEEPX
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it/tree/4ecc2ba63bcac23ba4a767fc87025b1450f84c9c
- Datos de benchmarks: https://huggingface.co/Xylolabs/gemma-4-E4B-it-DEEPX/blob/main/BENCHMARKS.md
- Runtime: https://github.com/XylolabsInc/dx-open-runtime
- Driver: https://github.com/XylolabsInc/dx-open-driver
- Repositorio Tensix BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Licencia y NOTICE: https://huggingface.co/Xylolabs/gemma-4-E4B-it-DEEPX/blob/main/LICENSE y https://huggingface.co/Xylolabs/gemma-4-E4B-it-DEEPX/blob/main/NOTICE
