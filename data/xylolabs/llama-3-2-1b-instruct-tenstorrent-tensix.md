# Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix

## Resumen

Llama-3.2-1B-Instruct-Tenstorrent-Tensix es una adaptación cuantizada de `meta-llama/Llama-3.2-1B-Instruct` publicada por Xylolabs, empaquetada en formato de mosaicos Tensix (packed Tensix tiles) para su ejecución en NPUs Tenstorrent TensiX, concretamente en las generaciones Blackhole y Wormhole de Tenstorrent. El objetivo es ofrecer el modelo base de 1.230 millones de parámetros con pesos ya cuantizados en block floating point (BFP) y listos para el runtime `tensix-runner` y la pila `tt-metal`/`ttnn`, evitando al usuario la conversión manual de pesos.

El repositorio, de 2,7 GB, distribuye dos variantes: `bfp4-packed/`, con atención en `bfloat8_b` y MLP en `bfloat4_b` (1,575 GB empaquetados), y `bfp8-packed/`, con atención y MLP en `bfloat8_b` (1,950 GB empaquetados). Ambas mantienen embeddings, normalizaciones y cabeza de salida en `bf16`. Los propios datos del autor indican una mejora de velocidad de decodificación del 13 al 21 % a cambio de degradar la divergencia KL de 0,00119 a 0,07910, medido sobre 8.188 posiciones de WikiText-2 y Wikipedia en coreano con plantilla de chat.

El interés actual es que permite cierta inferencia local sobre hardware de Tenstorrent sin GPU, con métricas de throughput, vatios y energía por token publicadas para configuraciones de 1, 2 y 4 chips. Es un proyecto comunitario independiente, no afiliado ni patrocinado por Tenstorrent Inc.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo de Llama 3.2, con GQA y embeddings compartidos; cuantizado en block floating point para Tensix |
| Parametros totales | 1.230 millones (1B en la nomenclatura del modelo base) |
| Parametros activos | No aplica: el modelo no es un MoE |
| Longitud de contexto | 8.000 tokens para la variante cuantizada de Llama 3.2 text-only segun la ficha oficial; 128k en el modelo de referencia sin cuantizar |
| Tipos de cuantizacion | Block floating point: `bfp4-packed` (atención `bfloat8_b`, MLP `bfloat4_b`) y `bfp8-packed` (atención y MLP `bfloat8_b`); embeddings, normas y cabeza en `bf16` |
| Idiomas soportados | No disponible en la ficha; el modelo base de Meta declara soporte oficial en inglés, alemán, francés, italiano, portugués, hindi, español y tailandés |
| Licencia | Llama 3.2 Community License, con Acceptable Use Policy; proyecto comunitario independiente |
| Formato de pesos | safetensors empaquetados en mosaicos Tensix (carpetas `bfp4-packed/` y `bfp8-packed/`), una precisión por carpeta |

## Arquitectura y entrenamiento

La arquitectura subyacente es el transformer autorregresivo de Llama 3.2 en su tamaño de 1.230 millones de parámetros, con attention de consultas agrupadas (GQA) y embeddings compartidos entre entrada y salida. La variante instruct se alineó mediante ajuste supervisado (SFT) y aprendizaje por refuerzo con retroalimentación humana (RLHF), y ha sido entrenada con hasta 9 billones de tokens procedentes de una mezcla de datos públicos en línea, con corte de conocimiento en diciembre de 2023.

Sobre ese base, Xylolabs aplica una cuantización de tipo block floating point orientada al datapath de Tensix: `bfloat8_b` y `bfloat4_b` según la carpeta, con capas sensibles (embeddings, normalizaciones y cabeza) preservadas en `bf16`. Los pesos se empaquetan en mosaicos Tensix, por lo que no son cargables con las herramientas habituales de Hugging Face como pesos estándar, sino con el runtime propio del autor. La precisión numérica de la conversión se documenta con un mínimo de correlación de coeficientes de Pearson por capa de 0,999986 y coincidencia greedy de 32/32 tokens frente a `transformers`.

## Capacidades

- Generación de texto y diálogo multilingüe en formato instruct, con plantilla de chat de Llama 3.2.
- Razonamiento básico, resumen y extracción de información en contextos cortos.
- Generación de código y texto técnico en los idiomas cubiertos por el base.
- Soporte de casos de uso agénticos y de recuperación, tal como declara Meta para la colección Llama 3.2 instruct.
- Inferencia sobre NPU Tenstorrent en las generaciones Blackhole y Wormhole, con ejecución en 1, 2 o 4 chips mediante `tensix-runner`.
- Despliegue mediante oTensix con el comando `otensix run llama3.2:1b`.
- Capacidades de visión, audio, tool calling explícito y razonamiento multi-paso prolongado no están documentadas en la información disponible.

## Casos de uso

- Asistentes de chat locales sobre hardware Tenstorrent: el modelo puede servir como asistente de texto en un nodo Blackhole o Wormhole sin GPU, con el presupuesto energético y de vatios documentado por el autor (65,6 W y 0,205 J/token en `bfp4-packed` con un chip).
- Prototipado y validación de kernels en `tt-metal`/`ttnn`: el repositorio sirve como banco de pruebas reproducible para medir pp512, tg128 y d4096 en configuraciones de 1, 2 y 4 chips.
- Evaluación de la relación precisión-velocidad en cuantización BFP: comparar `bfp4-packed` y `bfp8-packed` con las métricas de KL y Top-1 publicadas permite decidir el compromiso entre 0,4 GB de ahorro y 13-21 % de aceleración frente a la pérdida de fidelidad.
- Resumen y clasificación de documentos cortos: con ventana de 8.000 tokens en la variante cuantizada, encaja en tareas de resumen de correos, incidencias y notas técnicas en entornos con hardware de borde.
- Generación de fragmentos de código y autocompletado asistido en herramientas de desarrollo internas, con plantilla de chat y ejecución totalmente local.
- Distribución en red de varios chips mediante `FABRIC_1D_RING`: las configuraciones TP2 y TP4 documentadas (hasta 19.007 pp512 en `bfp4-packed` con 2 chips) permiten servir varias peticiones concurrentes en un mismo nodo TT-QuietBox 2.
- Formación y benchmarking de pipelines de inferencia en entornos docentes o de investigación con acceso a NPUs Tenstorrent, usando el comando de arranque rápido del repositorio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los datos publicados son de fidelidad frente a la conversión y de rendimiento en hardware Tenstorrent.

Fidelidad de la cuantización:

| Carpeta | Formatos | Tamano (GB, empaquetado) | KL media | Top-1 |
|---|---|---:|---:|---:|
| `bfp4-packed/` | Atencion `bfloat8_b`, MLP `bfloat4_b`; embeddings, normas y cabeza `bf16` | 1,575 | 0,07910 | 84,59 % |
| `bfp8-packed/` | Atencion y MLP `bfloat8_b`; embeddings, normas y cabeza `bf16` | 1,950 | 0,00119 | 97,86 % |

La divergencia KL se calcula sobre 8.188 posiciones de WikiText-2 test y Wikipedia en coreano con plantilla de chat. `bfp4-packed` ahorra 0,4 GB y decodifica entre un 13 y un 21 % más rápido en un chip.

Rendimiento en Blackhole (TT-QuietBox 2, p300c con límite de placa de 180 W, batch 1, decodificación trazada sin MTP, TT-NN 0.83.0):

| Carpeta | Chips | pp512 | tg128 | d4096 | Steady | W | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 10.724,73 | 279,54 | 239,09 | 320,48 | 65,6 | 0,205 |
| `bfp4-packed/` | 2 | 19.007,13 | 382,47 | 325,38 | 427,12 | 111,9 | 0,262 |
| `bfp4-packed/` | 4 | 13.003,27 | 346,24 | 289,36 | 381,37 | 181,6 | 0,476 |
| `bfp8-packed/` | 1 | 13.300,56 | 243,77 | 212,08 | 264,82 | 67,5 | 0,255 |
| `bfp8-packed/` | 2 | 19.729,80 | 353,80 | 300,50 | 382,60 | 125,1 | 0,327 |
| `bfp8-packed/` | 4 | 18.677,63 | 350,56 | 300,34 | 381,81 | 190,6 | 0,499 |

La coincidencia greedy de 32 tokens con `transformers` es 32/32 en todas las filas.

## Requisitos de hardware

- Hardware objetivo: NPUs Tenstorrent Blackhole y Wormhole; el repositorio no distribuye pesos para GPU ni CPU convencionales.
- Memoria de dispositivo: el paquete ocupa 1,575 GB (`bfp4-packed`) o 1,950 GB (`bfp8-packed`) empaquetados, más el margen de activaciones y búferes de la pila `ttnn`; no se detalla el consumo exacto de SRAM por chip.
- Configuraciones medidas: Blackhole p300c en TT-QuietBox 2 con 1, 2 y 4 chips, con límite de placa de 180 W.
- Potencia: entre 65,6 W (1 chip, `bfp4-packed`) y 190,6 W (4 chips, `bfp8-packed`); eficiencia entre 0,205 y 0,499 J/token.
- GPU consumer: no aplica; el artefacto está empaquetado para Tensix y no se indica compatibilidad con CUDA.
- Opciones de despliegue: `tensix-runner` (rama v0.4.0 de `tensix-kernels`), kernels `tt-metal`/`ttnn` 0.83.0, oTensix (`otensix run llama3.2:1b`), y descarga con `hf download`. vLLM, llama.cpp, Ollama y TGI no están soportados por este empaquetado.
- Primer arranque: compila los kernels antes de la primera generación.
- Requisito de versión: las métricas corresponden a compilaciones de `tensix-runner` en el rango 2026-12-14 a 2026-12-18; versiones anteriores no están verificadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / formato | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Xylolabs Llama-3.2-1B-Instruct Tenstorrent Tensix | 1,23 B | 8k (variante cuantizada) | KL 0,00119 (bfp8) / 0,07910 (bfp4); 279-427 tg128 en Blackhole | Llama 3.2 Community | Hugging Face, 2,7 GB, runtime `tensix-runner` |
| `meta-llama/Llama-3.2-1B-Instruct` | 1,23 B | 128k | Pesos `bf16` originales en safetensors | Llama 3.2 Community | Hugging Face, ejecutable en GPU/CPU con `transformers` |
| `meta-llama/Llama-3.2-3B-Instruct` | 3,21 B | 128k | Mayor capacidad, mayor coste de memoria | Llama 3.2 Community | Hugging Face |
| Llama 3.2 1B cuantizado en GGUF (p. ej. Q4_K_M) | 1,23 B | 8k-128k según derivado | No disponible en esta ficha | Llama 3.2 Community | Hugging Face / llama.cpp |

No hay en la información disponible datos de benchmarks de calidad comparables entre estas variantes, por lo que no es posible afirmar qué opción rinde mejor en MMLU o HumanEval.

## Limitaciones y advertencias

- Los pesos no son estándar: sin `tensix-runner` y los kernels `tensix-kernels` v0.4.0 no se pueden cargar. No usar con `transformers`, llama.cpp, vLLM ni Ollama de forma directa.
- La variante `bfp4-packed` degrada notablemente la fidelidad: KL de 0,07910 y Top-1 de 84,59 %, frente a 0,00119 y 97,86 % en `bfp8-packed`. Para tareas sensibles a errores, `bfp8-packed` es la opción recomendada.
- La variante cuantizada de Llama 3.2 text-only declara 8.000 tokens de contexto, muy inferior a los 128k del modelo sin cuantizar; planificar los prompts en consecuencia.
- El modelo base es pequeño (1,23 B): mayor riesgo de alucinación y menor calidad en razonamiento complejo que modelos de mayor tamaño; requiere verificación en producción.
- Sesgos del base Llama 3.2 no documentados en esta ficha; conviene evaluarlos antes de desplegar en dominios sensibles.
- Restricciones de licencia: Llama 3.2 Community License y Acceptable Use Policy; el uso comercial está sujeto a las condiciones de Meta, incluidos requisitos de atribución ("Built with Llama") y límites por número de usuarios activos mensuales.
- El proyecto es comunitario e independiente; no hay respaldo ni soporte de Tenstorrent Inc.
- La primera ejecución requiere compilar kernels, con latencia de arranque no cuantificada en la información disponible.
- Las cifras de rendimiento dependen de versiones concretas de `tensix-runner`, TT-NN y de la topología de chips (`FABRIC_1D_RING` en TP2/TP4); no son extrapolables a otras configuraciones.
- La escalada a 4 chips no siempre mejora: en `bfp4-packed`, pp512 cae a 13.003,27 y tg128 a 346,24 respecto a los 2 chips (19.007,13 y 382,47).
- No se documentan capacidades de tool calling, agentes nativos ni visión para esta variante empaquetada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Guía de ejecución del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.2-1b-instruct-tenstorrent-tensix/
- Runtime `tensix-runner`: https://github.com/XylolabsInc/tensix-runner
- Kernels `tensix-kernels` (v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Repositorio de cuantización BFP GPTQ: https://github.com/XylolabsInc/tensix-bfp-gptq
- Paper referenciado (arXiv:2204.05149): https://arxiv.org/abs/2204.05149
- Paper referenciado (arXiv:2405.16406): https://arxiv.org/abs/2405.16406
