# WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all

## Resumen
Qwen3.8-Flash-Next GSQ-RCO IQ3_S (NInfer-all) es un artefacto cuantizado en formato NInfer v3 del modelo Qwen3.8-Flash-Next, publicado por el usuario WaveCut y basado en la quantizacion GGUF de ISTA-DASLab. Se trata de una mezcla de expertos (MoE) de 125.000 millones de parametros con 48 capas, 512 expertos enrutados por capa y 10 activos por token, lo que deja aproximadamente 6.000 millones de parametros activos.

El modelo original resuelve tareas de imagen-texto-a-texto (pipeline image-text-to-text) e incluye una torre de vision Qwen3.5/3.6 en BF16, además de un bloque MTP y un drafter DFlash2 para decodificacion especulativa. El artefacto está empaquetado especificamente para el motor NInfer-all, un fork de NInfer, y solo es compatible con esa bifurcacion de software (rama `master`), no con NInfer estandar.

Es relevante porque demuestra una cuantizacion mixta agresiva (3,50 bits por peso sobre los pesos del transformer) diseñada para ejecutar un MoE de 125.000 millones en GPUs de consumo y estacion de trabajo, como RTX 3090, RTX 5090 o RTX Pro 6000, con el fin de acercar inferencia de modelos grandes a hardware accesible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE transformer hibrido: 36 capas de Gated DeltaNet (GDN) y 12 capas de atencion dispersa (QSA); 48 capas, 512 expertos enrutados por capa, 10 activos por token, mas expertos compartidos |
| Parametros totales | 125.000 millones (aproximado; 125B) |
| Parametros activos | ~6.000 millones |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | IQ3_S global (3,50 bits por peso en pesos del transformer); expertos enrutados en IQ2_S, IQ3_XXS, IQ3_S, IQ4_XS, IQ4_NL, Q2_0; expertos compartidos en IQ4_NL, Q8_0, Q4_K, Q5_K, Q6_K, IQ4_XS; cabecera de salida Q6_K e IQ4_XS; router en BF16; proyecciones hyper-connection en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 (etiquetada como "other") |
| Formato de pesos | GGUF (NInfer v3 artifact); torre de vision mmproj en BF16; tablas n-gram almacenadas externamente |

## Arquitectura y entrenamiento
La arquitectura es una mezcla de expertos de 125.000 millones de parametros, 48 capas y 512 expertos enrutados por capa con 10 activos por token (~6B activos). Combina 36 capas de Gated DeltaNet, un mecanismo de estado recurrente, con 12 capas de atencion dispersa (QSA), lo que configura un transformer hibrido con atencion eficiente. Asimismo incorpora proyecciones hyper-connection, controles GDN, normas, convoluciones y parametros como `A_log` y `dt_bias` en BF16/FP32.

Los pesos provienen de la quantizacion GGUF `ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF`; este artefacto conserva bloque a bloque los tipos ggml de cada tensor (salvo que las proyecciones hyper-connection se re-cuantizan de BF16 a Q8_0) y el motor NInfer-all multiplica los bloques in situ. Incluye bloque MTP y drafter DFlash2 para decodificacion especulativa, y una torre de vision BF16 (0,9 GB) de 27 bloques, anchura 1152, con fusion 2×2 de parches al modelo de texto (2560). No se proporcionan detalles sobre el dataset de entrenamiento, numero de tokens ni si se aplicaron RLHF/DPO en la informacion disponible.

## Capacidades
- Generacion de texto en modalidad multimodal imagen-texto-a-texto (entrada de imagen y video mediante torre de vision).
- Razonamiento, codigo y matematicas coherentes con la familia Qwen, sin datos cuantitativos verificados en la ficha.
- Soporte de decodificacion especulativa mediante MTP y DFlash2 (cuando hay expertos en host).
- Inferencia con NInfer-all: hasta 64 peticiones concurrentes, reutilizacion de prefijo de prompt (prefix caching) y salida estructurada.
- Procesamiento de imagenes y video: preprocesadores de imagen y video del checkpoint, torre de vision con fusion de parches.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Capacidad de ejecucion en GPUs de consumo y estacion de trabajo gracias a cuantizacion mixta IQ3_S.

## Casos de uso
- Asistente multimodal de analisis de imagenes: el modelo acepta imagen y texto y devuelve texto; la torre de vision BF16 permite describir o razonar sobre capturas y graficos en flujos de documento.
- Procesamiento de video con descripcion automatica: el preprocesador de video y la torre de vision permiten resumir clips en un pipeline batch ejecutado en una RTX 5090 o RTX Pro 6000.
- Inferencia on-premise de un MoE de 125B: al tener ~6B activos por token y 3,5 bits por peso, cabe en una RTX 3090/5090 con cuantizacion, lo que sirve para desplegar un asistente de alto nivel en un puesto de trabajo sin nube.
- Servicio de texto estructurado: NInfer-all soporta salida estructurada y hasta 64 peticiones concurrentes, util para APIs que devuelven JSON validado en produccion.
- Chat multi-turno con reutilizacion de prefijo de prompt: el prefix caching reduce el coste en escenarios de agente conversacional con historial repetido.
- Decodificacion especulativa de baja latencia: el bloque MTP y DFlash2 aceleran la generacion en flujos interactivos, lo que es util en asistentes de codigo o edicion.
- Evaluacion comparativa de cuantizaciones: el artefacto permite medir la perdida de calidad IQ3_S frente a versiones mas altas del mismo checkpoint en investigacion de quantizacion.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- Repositorio de 58,2 GB; el peso total del artefacto (aproximadamente 55 GB en pesos) mas el modulo de vision BF16 (0,9 GB) implica ~56-60 GB de memoria de GPU/CPU combinada.
- GPUs objetivo indicadas por el autor en sus etiquetas: RTX 3090 (24 GB), RTX 5090 (32 GB) y RTX Pro 6000. Junto con descarga de expertos a host, pueden ejecutarlo con NInfer-all; no se especifica el reparto exacto de VRAM/host.
- No cabe por si solo en una GPU consumer de 24 GB ni de 32 GB sin offload de expertos a memoria host.
- Motor: NInfer-all (rama `master`, commit `5395ec30b` en adelante), con imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (cuda12.9 para Pascal y Volta). NInfer estandar no soporta los ficheros; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Funciones de servicio: hasta 64 peticiones concurrentes, prefix reuse, salida estructurada, torre de vision; decodificacion especulativa con DFlash2 y MTP.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Benchmark | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next GSQ-RCO IQ3_S (NInfer-all, este artefacto) | 125B / ~6B | no disponible | no disponible | qwen-community-license-1.0 | NInfer-all solamente |
| Qwen3.8-Flash-Next GSQ-RCO GGUF (ISTA-DASLab) | 125B / ~6B | no disponible | no disponible | no disponible | GGUF (motor estandar) |
| Qwen3.8-Flash-Next ngram-table-NInfer-all (WaveCut) | tabla auxiliar, no modelo | no disponible | no disponible | no disponible | NInfer-all |
| Otros Qwen3.8-Flash-Next (BF16 original) | 125B / ~6B | no disponible | no disponible | qwen-community-license-1.0 | no disponible |

## Limitaciones y advertencias
- Compatibilidad restringida: solo funciona con NInfer-all (rama `master`), no con NInfer estandar, vLLM, llama.cpp, Ollama ni TGI, segun la model card.
- Requiere compilacion reciente (commit `5395ec30b` o posterior); versiones antiguas rechazan los ficheros.
- Cuantizacion agresiva (3,50 bits por peso, IQ2_S/IQ3_XXS en algunos expertos): se espera perdida de calidad frente a versiones superiores; no hay datos de benchmarks que la cuantifiquen.
- No se especifican idiomas soportados, longitud de contexto ni sesgos conocidos; no hay evaluaciones de alucinacion disponibles.
- Licencia `qwen-community-license-1.0` (etiquetada como "other"): revisar terminos antes de uso comercial.
- La tabla n-gram no esta incluida en el archivo y debe descargarse por separado (repositorio WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all), con verificación SHA-256 `dd55c289…6cc3`.
- Las proyecciones hyper-connection se re-cuantizan de BF16 a Q8_0 respecto al GGUF, lo que introduce una variacion respecto al original.
- La torre de vision es BF16 y consume 0,9 GB adicionales; hay que verificar el reparto de memoria VRAM/host en RTX 3090 o 5090.

## Enlaces
- Artefacto en Hugging Face: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-GSQ-RCO-IQ3_S-NInfer-all
- Modelo base GGUF: https://huggingface.co/ISTA-DASLab/Qwen3.8-Flash-Next-GSQ-RCO-GGUF
- Tabla n-gram: https://huggingface.co/WaveCut/Qwen3.8-Flash-Next-ngram-table-NInfer-all
- Motor NInfer original: https://github.com/Neroued/ninfer
- Fork NInfer-all: https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit minimo de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/5395ec30ba5653914ac59d265102414712a8721d
- Articulos referenciados (arXiv): https://arxiv.org/abs/2604.18556 y https://arxiv.org/abs/2605.00649
