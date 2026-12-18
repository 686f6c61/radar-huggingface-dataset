# SPK1337/Qwen4-35B-A3B-Heretic-V2-GSQ-RCO-NInfer-v3

## Resumen

Qwen4-35B-A3B-Heretic-V2-GSQ-RCO-NInfer-v3 es una conversión en formato nativo NInfer v3 del modelo MoE Qwen4-35B-A3B en su variante "Heretic V2" sin censura, publicada por el usuario SPK1337 a partir del GGUF de OS-Software. El artefacto empaqueta el modelo de texto cuantizado en IQ3_S con un proyector de visión en BF16 y un borrador especulativo DFlash2 en Q8_0, y se distribuye junto a un fichero separado con los pesos Engram en Q8_0 (descriptor externo, no embebido).

El modelo está pensado para inferencia local de alta velocidad sobre GPUs de consumo: el autor reporta 606 tok/s de decodificación media y 9.172 tok/s de prefill medio en una RTX 4090 con NInfer v0.1.20, con contexto configurable de hasta 204.800 tokens. No es un checkpoint de Transformers ni un GGUF: requiere el runtime NInfer v3 y un servidor compatible con la API de OpenAI incluido en el propio runtime.

Su relevancia radica en el formato de empaquetado (GSQ-RCO IQ3_S + DFlash2 + visión BF16 + Engram externo) y en las cifras de rendimiento publicadas por el autor, que lo sitúan como una alternativa compacta (17,52 GB el artefacto principal) para despliegues locales con contexto muy largo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (según nombre del modelo: 35B totales, A3B activos); detalles internos no disponibles |
| Parametros totales | 35B (según nomenclatura del modelo) |
| Parametros activos | 3B (según nomenclatura A3B) |
| Longitud de contexto | Hasta 204.800 tokens (valor configurado en el ejemplo de ejecución del autor; el límite incluye tokens generados) |
| Tipos de cuantizacion | IQ3_S (GSQ-RCO) para el modelo de texto; Q8_0 para DFlash2 y Engram; BF16 para visión; KV cache INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | NInfer v3 nativo (.ninfer); no es GGUF ni checkpoint de Transformers |

## Arquitectura y entrenamiento

El modelo es una mezcla de expertos (MoE) de la familia Qwen4, con 35B parámetros totales y 3B activos según la denominación del repositorio. Esta conversión concreta no ha realizado entrenamiento ni ediciones de alineación adicionales: parte del GGUF GSQ-RCO IQ3_S de OS-Software (Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF) y lo repaqueta en el formato NInfer v3. La model card indica explícitamente que no se hicieron más ajustes de alineación ni entrenamiento durante la conversión.

Componentes técnicos destacables del artefacto: un borrador especulativo DFlash2 en Q8_0 (decodificación especulativa con 6 draft tokens y umbral de probabilidad 0,6 en el ejemplo), un proyector de visión en BF16 con residencia "overlay", un descriptor Engram externo (lookup n-grama con 8 n-gramas y 7 draft tokens) cuyos pesos se descargan en un fichero aparte, y KV cache en INT8 con 32.768 tokens residentes. El runtime permite además modo de razonamiento configurable (`--default-reasoning-effort xhigh`) y salida estructurada. No se incluye MTP en este artefacto.

## Capacidades

- Generación de texto y razonamiento en modo "thinking" configurable (nivel de esfuerzo de razonamiento ajustable desde el runtime).
- Generación de código: el autor reporta 162/187 casos de test de programación superados en pruebas de 8K y 32K, y 27/29 tests del proyecto Qwen Code.
- Capacidades de visión: entrada de imagen y texto (pipeline `image-text-to-text`) mediante proyector BF16 y hasta 512 tokens fusionados por imagen según la configuración de ejemplo.
- Contexto largo de hasta 204.800 tokens, con decodificación especulativa (DFlash2) y lookup n-grama (Engram) para mantener throughput en contextos extensos.
- Salida estructurada (`--structured-output`) y endpoint compatible con la API de OpenAI (`/v1`).
- Multilingüe: no disponible (no se especifican idiomas en la model card).
- Tool calling y comportamiento de agente: no disponible explícitamente en la información proporcionada.

## Casos de uso

- Asistente de código en local sobre GPU de consumo: con 606 tok/s de decodificación media y 162/187 tests de programación superados, es adecuado para autocompletado, refactorización y generación de tests en un flujo de desarrollo individual con la API OpenAI-compatible en localhost.
- Procesamiento de repositorios completos: la ventana de 204.800 tokens permite cargar ficheros y contexto de proyecto extensos sin troceado agresivo; el autor reporta 617,9 tok/s de decodificación con 200.000 tokens de entrada.
- Análisis de documentos con imágenes: el soporte `image-text-to-text` con proyector BF16 permite extraer información de capturas, diagramas o páginas escaneadas combinadas con texto largo.
- Búsqueda y resumen sobre corpus largos: el lookup n-grama Engram y la decodificación especulativa mantienen el throughput en contextos de 100K-200K tokens, útil para resumen y QA sobre documentación técnica.
- Servidor de inferencia personal: el binario `ninfer-serve` expone un endpoint compatible con OpenAI en `127.0.0.1:8080`, integrable en clientes y scripts existentes sin adaptadores propios.
- Razonamiento con presupuesto controlado: el parámetro `--default-reasoning-effort xhigh` y el límite de 32K tokens de salida (incluyendo razonamiento) permiten ajustar el coste computacional por consulta en tareas de análisis complejo.
- Experimentación con cuantización IQ3_S y decodificación especulativa: el repositorio documenta comparativas medidas frente a UD-IQ4_XS, útil para evaluar el compromiso tamaño/velocidad en GPUs SM89.

## Benchmarks y rendimiento

Rendimiento medido por el autor en RTX 4090 (450 W, Ryzen 9 9950X3D, 64 GB DDR5-6000, Windows, NInfer v0.1.20, CUDA 13.4.92), frente a su artefacto de referencia UD-IQ4_XS:

| Tokens de entrada | Prefill IQ4_XS (tok/s) | Prefill GSQ-RCO (tok/s) | Decode IQ4_XS (tok/s) | Decode GSQ-RCO (tok/s) | Cambio decode |
|---:|---:|---:|---:|---:|---:|
| 10.000 | 8.717,2 | 8.355,9 | 401,4 | 501,0 | +24,8% |
| 50.000 | 9.259,5 | 9.757,1 | 315,5 | 632,4 | +100,4% |
| 100.000 | 8.400,1 | 9.448,9 | 638,0 | 676,4 | +6,0% |
| 150.000 | 8.916,5 | 9.096,6 | 574,0 | 602,2 | +4,9% |
| 200.000 | 8.384,8 | 9.200,7 | 463,9 | 617,9 | +33,2% |
| Media | 8.735,6 | 9.171,9 | 478,6 | 606,0 | +26,6% |

Otras métricas reportadas: perplejidad 5,2664 sobre 391.000 tokens evaluados; 162/187 casos de test de programación superados (retest 8K + 32K); 27/29 tests del proyecto Qwen Code.

Memoria y tamaño:

| Métrica | UD-IQ4_XS | GSQ-RCO IQ3_S |
|---|---:|---:|
| Artefacto del modelo | 21,96 GB | 17,52 GB |
| VRAM pico muestreada | 24.025 MiB | 22.685 MiB |
| Memoria libre reportada al arranque | ~170 MiB | 1.429–1.567 MiB |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM: el artefacto principal ocupa 17,52 GB y el Engram separado 21,76 GB (total 39,28 GB en disco). El autor indica que el total no se carga en VRAM; con el perfil probado en RTX 4090 la VRAM pico muestreada fue de 22.685 MiB (22,1 GiB) y quedaban 1.429–1.567 MiB libres al arranque.
- GPU recomendadas: RTX 4090 (validado por el autor, SM89, con ajustes específicos de perfil SM89). Otras GPU no están validadas en la información disponible.
- Cabe en GPU de consumo: sí, en RTX 4090 según las mediciones del autor; no hay datos para GPUs con menos VRAM.
- Memoria de sistema: el autor usó un equipo con 64 GB de RAM; el Engram se mantiene en RAM (`--ngram-residency ram`) y Windows WDDM descuenta parte de la memoria fijada del presupuesto de GPU.
- Opciones de despliegue: exclusivamente NInfer v0.1.20 o superior (binario `ninfer-serve.exe`, Windows validado). No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, al no ser formato GGUF ni Transformers.
- Latencia y throughput: 606 tok/s de decodificación media y 9.172 tok/s de prefill medio en RTX 4090; 617,9 tok/s de decodificación con 200.000 tokens de entrada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento reportado | Licencia | Formato / disponibilidad |
|---|---|---|---|---|---|
| Qwen4-35B-A3B Heretic V2 GSQ-RCO (este) | 35B totales / 3B activos | 204.800 tokens | 606 tok/s decode, 9.172 tok/s prefill (RTX 4090); 162/187 tests de código | Apache 2.0 | NInfer v3 (.ninfer), 39,28 GB totales |
| Qwen4-35B-A3B Heretic V2 UD-IQ4_XS (referencia del autor) | 35B totales / 3B activos | no disponible | 478,6 tok/s decode, 8.735,6 tok/s prefill (RTX 4090) | Apache 2.0 | GGUF, 21,96 GB (con MTP) |
| OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF (base) | 35B totales / 3B activos | no disponible | no disponible | no disponible | GGUF |

No se dispone de datos de benchmarks ni de especificaciones detalladas de los modelos base en la información proporcionada.

## Limitaciones y advertencias

- El modelo es una variante "uncensored" (Heretic): el autor no aplicó controles de alineación adicionales, por lo que puede producir contenido que otros modelos rechazarían. No hay evaluación de seguridad publicada.
- Riesgo de alucinación: no hay datos de evaluación de factualidad en la información disponible; como todo modelo generativo, requiere verificación en producción.
- Dependencia exclusiva del runtime NInfer v3: no es compatible con llama.cpp, vLLM, Ollama ni Transformers. El ejemplo validado es Windows + CUDA 13.4 + RTX 4090; no hay validación en Linux ni en otras GPU.
- El rendimiento reportado se midió con una RTX 4090 "desbloqueada" por hardware a 450 W; el autor indica que el desbloqueo no es requisito del modelo, pero no midió el rendimiento con GPU de stock.
- El límite de contexto incluye los tokens generados: hay que dejar margen para la salida. El presupuesto de 32K tokens de salida incluye el razonamiento.
- Los pesos Engram no están embebidos: es obligatorio descargar ambos ficheros (39,28 GB totales) y pasar `--ngram-table` al runtime.
- MTP no está incluido en este artefacto, lo que afecta a la comparación de tamaño frente a la referencia UD-IQ4_XS.
- Idiomas soportados no disponibles: no hay información sobre cobertura multilingüe.
- La licencia Apache 2.0 aplica al artefacto publicado, pero no hay información sobre las condiciones del modelo base de OS-Software.
- El repositorio es de un autor individual (SPK1337) con 2 likes y 17.248 descargas: no hay garantía de mantenimiento ni soporte.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SPK1337/Qwen4-35B-A3B-Heretic-V2-GSQ-RCO-NInfer-v3
- Runtime y releases de NInfer: https://github.com/spk-c/ninfer-all-rtx4090
- Documentación de NInfer: https://spk-c.github.io/ninfer-all-rtx4090/
- GGUF upstream (OS-Software): https://huggingface.co/OS-Software/Qwen4-35B-A3B-Uncensored-Heretic-v2-GGUF
