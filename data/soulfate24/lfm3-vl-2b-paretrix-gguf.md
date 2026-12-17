# Soulfate24/LFM3-VL-2B-Paretrix-GGUF

## Resumen

LFM3-VL-2B-Paretrix-GGUF es una coleccion de cuantizaciones GGUF del modelo multimodal LiquidAI/LFM3-VL-2B, publicada por el usuario Soulfate24 bajo el marco metodologico Paretrix Quantization Suite. El modelo base, desarrollado por Liquid AI, es un modelo de vision-lenguaje de aproximadamente 1.728 millones de parametros (1,73 B) orientado a despliegue en el borde (edge), con arquitectura hibrida de la familia LFM3 y capacidad de procesamiento image-text-to-text en 16 idiomas, incluido el espanol.

La aportacion principal de esta publicacion no es el modelo base, sino el conjunto de niveles de cuantizacion planificados de forma empírica y consciente de las activaciones. En lugar de aplicar una unica familia de bitwidth a toda la red, Paretrix mide la respuesta de cada clase de tensor frente a los logits de referencia en BF16 y reparte el presupuesto de bits mediante un problema de mochila exacto, generando niveles con nombres como Fidelity-48pc, Quality-36pc, Compact-33pc, Nano-27pc o Femto-21pc. El repositorio incluye ademas un borrador de decodificacion especulativa (Lite DSpark) entrenado sobre las respuestas del propio modelo, lo que permite acelerar la inferencia en GPU de consumo.

Es relevante ahora porque demuestra una via practica para llevar modelos multimodales de 2 B a hardware de 8 GB de VRAM manteniendo una fidelidad medible (KLD, RMS delta-p, top-p) frente al modelo original, con tasas de generacion declaradas de en torno a 222-229 tokens por segundo en una RTX 4060 8 GB usando el borrador especulativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida de la familia LFM3 (modelo base LiquidAI/LFM3-VL-2B), con modulo de vision; detalles internos no disponibles |
| Parametros totales | 1.728.801.600 (1,73 B) segun metadatos del Hub |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada; el borrador DSpark se evalua con prefijo de 16.000 tokens y readout sobre 32.768 tokens |
| Tipos de cuantizacion | GGUF: Q8_0, Q6_K-imx, Q5_K_M-imx, IQ4_XS-imx, IQ3_M-imx (stock) y niveles Paretrix: Fidelity-48pc, Precision-42pc, Quality-36pc, Compact-33pc, Mini-30pc, Nano-27pc, Pico-24pc, Femto-21pc |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl (16 idiomas) |
| Licencia | lfm1.0 (etiquetada como "other" en el Hub) |
| Formato de pesos | GGUF (compatible con llama.cpp); el modelo base usa transformers con custom_code |

## Arquitectura y entrenamiento

El modelo base pertenece a la familia LFM3 de Liquid AI, descrita en los tags como "liquid" y "edge", lo que apunta a una arquitectura hibrida disenada para inferencia eficiente en dispositivos con recursos limitados. La informacion disponible no detalla la composicion exacta de capas (atencion, estado espacial o mezcla de expertos), el numero de tokens de entrenamiento ni si se aplicaron etapas de RLHF o DPO; estos datos deben consultarse en la model card del modelo base LiquidAI/LFM3-VL-2B.

La innovacion tecnica documentada en esta publicacion es el proceso de cuantizacion Paretrix. Alrededor de cuatro bases (Q8_0, Q6_K-imx, IQ4_XS-imx y Q4_K-pure), cada clase de tensor se mueve de forma aislada a cada tipo de cuantizacion y se mide frente a los logits BF16; un problema de mochila exacto planifica cada nivel a partir de esas mediciones y un duelo en el regimen de veredicto (contexto 4096 x 8) decide si el plan sustituye al campeon. El resultado son niveles que dominan estrictamente a las cuantizaciones uniformes de llama.cpp en el compromiso tamano-fidelidad. Ademas, el repositorio incluye un borrador Lite DSpark (`dspark-lite32K-Paretrix-Balanced.gguf`, 142 MiB) entrenado a partir del borrador Lite de LFM3-1.7B sobre las respuestas del propio modelo a prompts de texto, con un readout sobre los 32.768 tokens mas frecuentes, pensado para decodificacion especulativa con llama.cpp.

## Capacidades

- Generacion de texto conversacional en 16 idiomas, incluido el espanol.
- Comprension de imagenes y texto combinados (pipeline image-text-to-text): descripcion, respuesta a preguntas visuales y dialogos con imagenes.
- Razonamiento multimodal de un solo turno y multi-turno dentro de la ventana de contexto del modelo base.
- Decodificacion especulativa mediante el borrador DSpark incluido, con soporte en llama.cpp (`--spec-type draft-dspark`).
- Compatible con endpoints del Hub (`endpoints_compatible`) y con la libreria transformers para el modelo base.
- No se documentan en la informacion disponible capacidades de tool calling, function calling, agentes, modo de razonamiento explicito ni audio.

## Casos de uso

- Asistente visual en el borde: desplegar el nivel Compact-33pc (1116 MiB) o Nano-27pc (927 MiB) en un portatil o mini-PC con GPU integrada para responder preguntas sobre capturas, documentos escaneados o fotos, manteniendo un KLD bajo respecto al modelo BF16.
- Atencion al cliente con imagenes: el modelo puede gestionar conversaciones multi-turno en las que el usuario adjunta capturas de error o productos; el soporte de 16 idiomas permite atender consultas en espanol, ingles, frances o aleman con el mismo binario.
- Clasificacion y extraccion de informacion de documentos: usar el nivel Fidelity-48pc (1586 MiB) para tareas de lectura de formularios o tickets donde la fidelidad frente al modelo original es critica (KLD 0.0037, top-p 96,8 %).
- Prototipado rapido de aplicaciones VLM: con llama.cpp y el nivel Quality-36pc (1210 MiB) se puede iterar sobre prompts y plantillas de chat en una RTX 4060 8 GB sin necesidad de infraestructura de servidor.
- Aceleracion de inferencia en produccion: integrar el borrador DSpark con `--spec-type draft-dspark --spec-draft-n-max 5` para casi duplicar el throughput (x1,95 con KV q8_0, x2,12 con KV q5_1) en tareas de texto.
- Evaluacion comparativa de cuantizaciones: el repositorio sirve como banco de pruebas para investigadores que quieran medir el impacto de distintos planes de cuantizacion sobre un VLM de 2 B, con metricas PPL, KLD, RMS delta-p y top-p ya publicadas por nivel.
- Despliegue en entornos sin GPU: los niveles Femto-21pc (738 MiB) y Pico-24pc (832 MiB) permiten ejecucion en CPU con llama.cpp para tareas de baja latencia no critica.

## Benchmarks y rendimiento

Los datos publicados corresponden a metricas de fidelidad de cuantizacion frente a los logits BF16, no a benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.), que no se han publicado en la informacion disponible.

| Modelo | MiB | PPL | Delta PPL | KLD | RMS delta-p | top-p | Pareto |
|---|---:|---:|---:|---:|---:|---:|:---|
| Q8_0 (stock) | 1761 | 72,5538 | -0,2753 | 0,0023 | 1,01 % | 97,6 % | Si |
| Fidelity-48pc | 1586 | 72,3604 | -0,4688 | 0,0037 | 1,24 % | 96,8 % | Si |
| Precision-42pc | 1397 | 72,7719 | -0,0572 | 0,0067 | 1,70 % | 95,6 % | Si |
| Q6_K-imx (stock) | 1362 | 71,6176 | -1,2116 | 0,0105 | 2,06 % | 94,9 % | Si |
| Quality-36pc | 1210 | 72,6525 | -0,1766 | 0,0174 | 2,70 % | 93,2 % | Si |
| Q5_K_M-imx (stock) | 1200 | 74,2463 | +1,4172 | 0,0292 | 3,58 % | 91,7 % | Si |
| Compact-33pc (recomendado) | 1116 | 70,1715 | -2,6577 | 0,0304 | 3,67 % | 91,4 % | Si |
| Mini-30pc | 1021 | 71,9673 | -0,8619 | 0,0559 | 4,86 % | 88,4 % | Si |
| IQ4_XS-imx (stock) | 957 | 81,4097 | +8,5806 | 0,1524 | 7,95 % | 82,0 % | No |
| Nano-27pc | 927 | 68,1664 | -4,6627 | 0,0879 | 6,24 % | 85,4 % | Si |
| Pico-24pc | 832 | 69,7715 | -3,0576 | 0,1687 | 8,71 % | 80,3 % | Si |
| IQ3_M-imx (stock) | 829 | 77,6518 | +4,8226 | 0,2685 | 10,71 % | 75,6 % | Si |
| Femto-21pc | 738 | 68,7865 | -4,0426 | 0,2755 | 10,74 % | 74,3 % | Si |

Rendimiento del borrador DSpark frente al objetivo Quality-36pc (RTX 4060 8 GB, prefijo de 16.000 tokens, `--spec-draft-n-max 5`, media de dos barridos):

| Objetivo | Borrador | Modulo | KV q8_0 | KV q5_1 |
|---|---|---|---|---|
| LFM3-VL-2B Quality-36pc | dspark-lite32K | 142 MiB | 222,3 t/s (x1,95) | 229,3 t/s (x2,12) |

## Requisitos de hardware

- VRAM estimada para inferencia: entre 738 MiB (Femto-21pc) y 1761 MiB (Q8_0) solo para los pesos; anadir el overhead de contexto KV, que con KV q8_0 y prefijo de 16.000 tokens ocupa unos cientos de MiB adicionales.
- GPU recomendadas: RTX 4060 8 GB es la referencia medida por el autor; cualquier GPU con 4-8 GB de VRAM puede ejecutar los niveles Compact-33pc o inferiores. Para Q8_0 o Fidelity-48pc se recomienda al menos 4 GB libres.
- Cabe en GPU de consumo: si, en RTX 3060 12 GB, RTX 4060 8 GB, RTX 4070 y superiores; tambien en GPUs integradas con 4 GB o mas para niveles Mini-30pc y menores.
- Opciones de despliegue: llama.cpp (build 13024 o superior con PR #31372 para DSpark), llama-server, Ollama (para niveles GGUF estandar) y gguf-py para conversion. El modelo base tambien es compatible con transformers.
- Latencia y throughput estimados: 222,3 t/s con KV q8_0 y 229,3 t/s con KV q5_1 usando el borrador DSpark en RTX 4060 8 GB; sin borrador, el throughput es aproximadamente la mitad (x1,95 y x2,12 de aceleracion respectivamente).
- Comando de referencia: `llama-server -m model-Paretrix-Compact-33pc.gguf -md dspark-lite32K-Paretrix-Balanced.gguf --spec-type draft-dspark --spec-draft-n-max 5`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| LFM3-VL-2B-Paretrix-GGUF (este) | 1,73 B | No disponible | lfm1.0 | GGUF en Hub | Cuantizaciones Paretrix + borrador DSpark |
| LiquidAI/LFM3-VL-2B (base) | 1,73 B | No disponible | lfm1.0 | transformers en Hub | Modelo original en BF16, sin cuantizar |
| LFM3-1.7B | 1,7 B | No disponible | lfm1.0 | Hub | Solo texto; su borrador Lite se uso como punto de partida para DSpark |
| Alternativas VLM de ~2 B (p. ej. familias Qwen2-VL-2B, SmolVLM) | ~2 B | No disponible en esta informacion | Variable | Hub | No se dispone de datos comparativos en la informacion proporcionada |

No se han publicado en la informacion disponible comparativas directas con otros modelos de la misma categoria; la comparativa se limita a los miembros de la propia familia LFM3.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada; al tratarse de un modelo base pequeno de 1,73 B, es previsible una mayor tasa de errores en tareas de razonamiento complejo que en modelos de mayor tamano.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion; los niveles con KLD alto (Pico-24pc, Femto-21pc, IQ3_M-imx) degradan la fidelidad frente al BF16 y pueden aumentar los errores.
- Limitaciones de contexto o idioma: la longitud de contexto no esta documentada en esta ficha; el soporte multilingue cubre 16 idiomas, pero no hay evaluaciones por idioma publicadas.
- Restricciones de licencia: la licencia lfm1.0 ("other") puede imponer condiciones para uso comercial; es necesario revisar el archivo LICENSE del repositorio antes de desplegar en produccion.
- Caveats para produccion: la cuantizacion Paretrix es una metodologia experimental del autor; los niveles recomendados (Compact-33pc) pueden cambiar entre versiones de la suite (la estrella paso de Quality-36pc a Compact-33pc en la version 3.4.0). El borrador DSpark fue medido en un unico hardware (RTX 4060 8 GB) y con una configuracion concreta de llama.cpp; los speedups pueden variar en otras GPUs o builds.
- El repositorio ocupa 19,6 GB por incluir todos los niveles; descargar solo el nivel deseado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Soulfate24/LFM3-VL-2B-Paretrix-GGUF
- Modelo base: https://huggingface.co/LiquidAI/LFM3-VL-2B
- Paretrix Quantization Suite: https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
- Script del borrador DSpark (`16_dspark-generator.py`): https://huggingface.co/Soulfate24/Paretrix_Quantization_Suite
- Licencia LFM1.0: archivo LICENSE dentro del repositorio
