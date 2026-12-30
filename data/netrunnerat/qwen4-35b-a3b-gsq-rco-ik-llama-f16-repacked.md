# NetrunnerAT/Qwen4-35B-A3B-GSQ-RCO-ik-llama-F16-repacked

## Resumen

NetrunnerAT/Qwen4-35B-A3B-GSQ-RCO-ik-llama-F16-repacked es un repositorio de cuantizaciones GGUF derivadas de Qwen/Qwen4-35B-A3B, un modelo de mezcla de expertos (MoE) de 35.896.231.808 parámetros totales según los metadatos del Hub. El trabajo parte de las cuantizaciones GSQ-RCO publicadas por ISTA-DASLab y aplica dos optimizaciones orientadas a inferencia en CPU con `ik_llama.cpp`: la conversión de los tensores que permanecían en BF16 a F16 y el pre-empaquetado de todos los tensores cuantizados en disposiciones `_R4`/`_R8`.

La motivación es concreta: en procesadores con F16C y AVX-512 VNNI pero sin AVX-512 BF16 nativo (Ice Lake-SP, Cascade Lake, Skylake-SP, EPYC Zen 2 y Zen 3), `ik_llama.cpp` debe convertir BF16 a F32 por software en cada ejecución. Pasar esos tensores a F16 permite ejecución nativa con F16C sin alterar los bitrates de las cuantizaciones RCO. El pre-empaquetado, por su parte, elimina el coste de reempaquetado en el arranque y habilita carga rápida mediante `mmap`.

El resultado es un artefacto de 61,9 GB, con licencia Apache-2.0, publicado el 29 de diciembre de 2026 y actualizado el 30 de diciembre de 2026, con 0 descargas y 0 likes en el momento de la consulta. Su relevancia radica en que documenta un método reproducible (script de conversión más `llama-quantize --repack COPY`) con medidas A/B sobre hardware concreto, y en que advierte de una incompatibilidad total con `llama.cpp` convencional y con Ollama.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) según la nomenclatura A3B del modelo base; el detalle interno de capas no está disponible en la información proporcionada |
| Parametros totales | 35.896.231.808 (metadatos del Hub) |
| Parametros activos | No disponible de forma explícita; la denominación A3B del modelo base sugiere del orden de 3.000 millones, sin confirmación en la información disponible |
| Longitud de contexto | No disponible en la model card; el ejemplo de servidor usa `--ctx-size 32768` |
| Tipos de cuantizacion | IQ4_XS, Q4_K, Q3_K, Q2_K, Q5_K, Q6_K, Q8_0, IQ4_NL, en variantes pre-empaquetadas `_R4` y `_R8`; tensores sensibles en F16 (originalmente BF16) |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (disposición pre-empaquetada `_R4`/`_R8`, exclusiva de `ik_llama.cpp`) |

## Arquitectura y entrenamiento

El modelo base es un transformer de mezcla de expertos con 35.896.231.808 parámetros totales. Esta ficha no describe el proceso de entrenamiento del modelo base: la información disponible corresponde únicamente al trabajo de posprocesado y reempaquetado de los pesos, no a los datos de preentrenamiento, ajuste o alineación (RLHF/DPO) de Qwen4-35B-A3B.

La innovación técnica documentada afecta a la representación de los pesos y no a la arquitectura de la red. Las cuantizaciones GSQ-RCO de ISTA-DASLab mantienen en precisión BF16 un conjunto identificado de tensores sensibles: embeddings, proyecciones K/V de atención, hiperconexiones, parámetros SSM, indexadores y tablas de búsqueda de n-gramas. El repositorio convierte esos tensores a F16 (paso 1, con `bf16_to_f16_rco.py`) y después reempaqueta todos los tensores cuantizados en disposiciones `_R4`/`_R8` con `llama-quantize --repack COPY 32` (paso 2). El reempaquetado es bit-idéntico en los tensores cuantizados y solo cambia su disposición en memoria.

Las dependencias que se mencionan en la model card incluyen tensores SSM, indexadores, hiperconexiones y tablas de n-gramas, lo que indica que el modelo base incorpora componentes más allá de la atención estándar, aunque la información proporcionada no detalla su configuración. El ejemplo de servidor emplea además decodificación especulativa con `--spec-type ngram-mod` y `--spec-type mtp` (multi-token prediction), junto con `--reasoning-effort xhigh`, lo que confirma soporte de modo de razonamiento configurable y de MTP en el modelo base.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como `conversational` y el ejemplo de servidor activa la plantilla de chat con `--jinja`.
- Razonamiento con esfuerzo configurable: la opción `--reasoning-effort xhigh` del ejemplo indica niveles de esfuerzo de razonamiento ajustables. No se confirma el formato exacto de las etiquetas de razonamiento.
- Predicción de múltiples tokens (MTP): el ejemplo configura `--spec-type mtp:n_max=4,p_min=0.0`, lo que implica cabezas o módulos MTP en el modelo base.
- Decodificación especulativa basada en n-gramas: se documenta el uso de una tabla de n-gramas separada (`--ngram-file`) con `--spec-type ngram-mod:n_max=16,n_min=3,ngram_size_n=16`.
- Componentes SSM e indexadores: los tensores sensibles citados en la model card incluyen parámetros SSM e indexadores, lo que sugiere mecanismos de memoria de estado e indexación, sin detalle de su función en la información disponible.
- Ejecución en CPU sin AVX-512 BF16: capacidad técnica central del repositorio, con conversión BF16 a F16 para aprovechar F16C.
- Soporte de tool calling, visión, audio y multilingüismo: no disponible en la información proporcionada.

## Casos de uso

- Servicio de chat en CPU de gama alta sin aceleración BF16: el flujo documentado levanta `llama-server` con `--ctx-size 32768` y cuantización Q4_K_S más tabla de n-gramas en F16. Es adecuado para despliegues on-premise sobre Xeon Ice Lake-SP o EPYC Zen 2/3 donde no hay GPU con BF16 nativo y se quiere evitar la conversión software BF16 a F32.
- Inferencia con requisitos de arranque rápido: al estar los tensores pre-empaquetados en `_R4`/`_R8`, se elimina la fase de reempaquetado en el arranque (`-rtr` ya no es necesario) y se puede cargar por `mmap`. Útil en entornos con reinicios frecuentes de contenedor o escalado elástico.
- Evaluación reproducible de cuantizaciones: el repositorio incluye el protocolo completo (semilla 42, temperatura 0, 512 tokens máximo, `-ctk q8_0 -ctv q8_0`) y permite reproducir comparativas A/B entre el GGUF original de ISTA-DASLab y la versión F16 reempaquetada. Apropiado para equipos que validan cuantizaciones antes de fijar una versión en producción.
- Recuperación de rendimiento en servidores legacy: en un Xeon Platinum 8370C de 32 núcleos con DDR4-2400 de 8 canales, el repositorio reporta 41,62 tokens/s en evaluación de token frente a 39,11 tokens/s del original, y 299,07 tokens/s en evaluación de prompt frente a 282,42 tokens/s. Sirve para justificar la migración de un despliegue existente con un +5,9 % a +6,4 % medido en ese equipo.
- Procesamiento por lotes de prompts largos en CPU: la ganancia más alta medida en el estudio (de 132,33 a 152,64 tokens/s, +15,3 %) corresponde a la evaluación de prompt de un modelo secundario del benchmark, lo que indica que el pre-empaquetado beneficia especialmente fases de prefill. Aplicable a tareas de resumen o extracción sobre entradas de varios miles de tokens.
- Integración de razonamiento con esfuerzo alto: los ajustes de muestra (`--reasoning-effort xhigh`, `--temp 1.0 --top-p 0.95 --top-k 20`) permiten configurar el modelo para tareas de razonamiento en modo conservador de muestreo, aunque el repositorio no documenta una evaluación de calidad de razonamiento.

## Benchmarks y rendimiento

Los únicos datos disponibles son medidas de rendimiento de inferencia en CPU (no de calidad de tarea), obtenidas en un solo socket Intel Xeon Platinum 8370C, Ice Lake-SP, 32 núcleos físicos, AVX512=1, AVX512_VNNI=1, F16C=1, AVX512_BF16=0, THP=always, memoria DDR4-2400 de 8 canales (153,6 GB/s teóricos), con `-t 32 -tb 32 -cr 0-31 -fa on -ctk q8_0 -ctv q8_0 --ctx-size 32768`, temperatura 0, semilla 42 y 512 tokens máximos.

| Modelo y cuantizacion | Metrica | Original (BF16 + -rtr) | Optimizado (F16 + _R4/_R8) | Mejora |
|---|---|---|---|---|
| Qwen4-35B-A3B (Q4_K_S + n-gram F16, ngram-mod + mtp) | Evaluacion de prompt (117 tokens) | 282,42 t/s | 299,07 t/s | +5,9 % |
| Qwen4-35B-A3B (Q4_K_S + n-gram F16, ngram-mod + mtp) | Evaluacion de token (512 tokens) | 39,11 t/s | 41,62 t/s | +6,4 % |
| Qwen3.8-Flash-Next (IQ3_S, ngram-mod) | Evaluacion de prompt (142 tokens) | 132,33 t/s | 152,64 t/s | +15,3 % |
| Qwen3.8-Flash-Next (IQ3_S, ngram-mod) | Evaluacion de token (512 tokens) | 16,96 t/s | 18,00 t/s | +6,1 % |
| Qwen3.8-27B (IQ3_XXS + mtp, ngram-mod + mtp) | Evaluacion de prompt (142 tokens) | 108,09 t/s | 114,21 t/s | +5,7 % |
| Qwen3.8-27B (IQ3_XXS + mtp, ngram-mod + mtp) | Evaluacion de token (512 tokens) | 11,94 t/s | 12,60 t/s | +5,5 % |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- CPU: el estudio se ejecuta en Intel Xeon Platinum 8370C (Ice Lake-SP) con 32 núcleos físicos y soporte de AVX-512 y AVX-512 VNNI. La optimización está pensada para procesadores con F16C y AVX-512 VNNI sin AVX-512 BF16 (Ice Lake, Cascade Lake, Skylake-SP, AMD EPYC Zen 2 y Zen 3).
- Memoria: la configuración de referencia usa 8 canales DDR4-2400 (153,6 GB/s teóricos). El modelo tiene 35.896.231.808 parámetros totales y el tamaño del repo es de 61,9 GB, por lo que el requisito de RAM depende de la cuantización elegida y de la KV cache.
- VRAM estimada para inferencia: no disponible en la información proporcionada. El repositorio está orientado a inferencia en CPU con `ik_llama.cpp`.
- GPU recomendadas: no disponible. No se documentan pruebas con A100, H100 ni RTX 4090.
- Opciones de despliegue: exclusivamente `ik_llama.cpp` (`llama-server`, `llama-quantize`). La model card advierte de forma explícita de que estas GGUF no cargan en `llama.cpp` convencional ni en Ollama debido a las disposiciones `_R4`/`_R8`.
- Latencia y throughput: en la configuración de referencia, 299,07 tokens/s de prefill y 41,62 tokens/s de decodificación para Qwen4-35B-A3B con Q4_K_S, tabla de n-gramas F16, decodificación especulativa ngram-mod y MTP, con KV cache en q8_0 y 32.768 tokens de contexto.
- Requisitos de software: `ik_llama.cpp` con `gguf-py` y `numpy` para reproducir el flujo de dos pasos. El ejemplo de servidor usa `--cache-ram 8192` y `-muge`/`-mqkv`.

## Comparativa con modelos similares

| Modelo | Parametros | Disposicion | Contexto | Rendimiento en el estudio | Licencia | Donde se ejecuta |
|---|---|---|---|---|---|---|
| NetrunnerAT/Qwen4-35B-A3B-GSQ-RCO-ik-llama-F16-repacked (Q4_K_S) | 35,9 B totales | F16 para tensores sensibles + `_R4`/`_R8` preempaquetado | No disponible (ejemplo a 32.768) | 299,07 t/s prefill, 41,62 t/s token | Apache-2.0 | Solo `ik_llama.cpp` |
| ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF (Q4_K_S, original) | 35,9 B totales | BF16 para tensores sensibles + reempaquetado en arranque (`-rtr`) | No disponible | 282,42 t/s prefill, 39,11 t/s token | Apache-2.0 | `ik_llama.cpp`, con reempaquetado |
| Qwen/Qwen4-35B-A3B (base) | 35.896.231.808 | Pesos originales en precisión completa | No disponible | No evaluado en el estudio | No disponible | Requiere conversión a GGUF |

La comparativa se limita a las variantes del mismo modelo que aparecen en la información proporcionada. No se dispone de datos de alternativas de distinta familia, de modelos densos de 30-40 B ni de cuantizaciones estándar de Qwen4-35B-A3B, por lo que esa parte de la comparativa figura como no disponible.

## Limitaciones y advertencias

- Incompatibilidad de formato: las GGUF con disposiciones `_R4`/`_R8` solo cargan en `ik_llama.cpp`. No funcionan en `llama.cpp` convencional ni en Ollama. Cualquier infraestructura basada en esos runtimes queda excluida.
- Hardware específico: la optimización está justificada para CPUs con F16C y AVX-512 VNNI sin AVX-512 BF16. En hardware con AVX-512 BF16 nativo, la conversión de BF16 a F16 no aporta la misma ventaja y podría no ser la opción recomendada.
- Detalle de arquitectura no documentado: la model card no describe capas, configuración de atención, número de expertos ni tamaño de contexto oficial del modelo base, lo que impide dimensionar KV cache y requisitos de memoria a partir de la información disponible.
- Sesgos: no disponible. No se documentan evaluaciones de sesgo del modelo base ni del cuantizado.
- Riesgo de alucinación: no disponible. No hay evaluaciones de fidelidad o de tasas de alucinación en la información proporcionada.
- Idiomas: no disponible. Ni los metadatos del Hub ni la model card enumeran los idiomas soportados.
- Licencia: Apache-2.0, favorable a uso comercial, siempre que se mantengan las atribuciones a ISTA-DASLab (cuantizaciones GSQ-RCO) y a ikawrakow (`ik_llama.cpp`). La licencia del modelo base Qwen/Qwen4-35B-A3B no figura en la información disponible y debe verificarse antes de usar el derivado en producción.
- Advertencia de reproducibilidad: las cifras de rendimiento son de un único equipo (Xeon Platinum 8370C, DDR4-2400 de 8 canales) y de una única ejecución determinista; no incluyen varianza, intervalos de confianza ni pruebas en otros procesadores.
- Madurez del artefacto: 0 descargas y 0 likes en el momento de la consulta, publicación y actualización en un intervalo de menos de un día. Es un estudio de referencia, no una cuantización validada por la comunidad.
- Tabla de n-gramas: el ejemplo de servidor requiere un archivo adicional (`Qwen4-35B-A3B-ngram-F16.gguf`) que debe obtenerse por separado; no forma parte de los metadatos del repositorio.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/NetrunnerAT/Qwen4-35B-A3B-GSQ-RCO-ik-llama-F16-repacked
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GSQ-RCO originales: https://huggingface.co/ISTA-DASLab/Qwen4-35B-A3B-GSQ-RCO-GGUF
- Organización ISTA-DASLab: https://huggingface.co/ISTA-DASLab
- Motor de inferencia y reempaquetado: https://github.com/ikawrakow/ik_llama.cpp
- Papers, blogs y demos adicionales: no disponible
