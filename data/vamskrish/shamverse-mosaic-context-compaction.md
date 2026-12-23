# vamskrish/shamverse-mosaic-context-compaction

## Resumen

MOSAIC (Modality-Oriented, Safety-Anchored Incremental Context) es un prototipo de investigacion publicado por Vamshi Krishna Adam (ShamVerse) que propone una arquitectura para separar el estado autoritativo de un agente, la evidencia multimodal y el estado de cache nativo del modelo. El repositorio de Hugging Face no contiene pesos de un modelo entrenado, sino un informe tecnico en LaTeX, codigo de benchmark reproducible y resultados de un experimento ejecutado en una GPU gratuita (Tesla T4 en Kaggle).

El problema que aborda es la compactacion de contexto en agentes multimodales: como retener evidencia relevante (texto, imagen, OCR, video, voz, musica) sin perder informacion autoritativa como objetivos, permisos y consentimiento. El experimento mide retencion de identificadores de paquete sobre datos sinteticos generados proceduralmente, no calidad de respuesta ni compresion real de tokens o KV-cache.

Es relevante como referencia metodologica para quienes disenan sistemas de gestion de contexto en agentes, pero no es un modelo desplegable. El propio autor reporta un resultado negativo: la heuristica de cobertura no esta lista para promocion y recomienda una politica mas simple de relevancia mas estado protegido como linea base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo neuronal; es un selector de paquetes de contexto y una propuesta de arquitectura de agente multimodal |
| Parametros totales | no disponible (no contiene pesos) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible (el repo contiene LaTeX, JSON, notebooks y SVG/PDF; 0.0 GB) |

## Arquitectura y entrenamiento

MOSAIC no es un modelo entrenado. La propuesta conecta evidencia de texto, imagen, OCR, video, voz y musica mediante referencias tipadas, separando objetivos, permisos y consentimiento (autoritativos) de la evidencia evictable. La rehidratacion usa la fuente original exacta y debe revalidar la autorizacion. El diseno de adaptadores por modelo cubre Axiom/Axiom 124M, Lucent, Timbre, Counterpoint, Synchro, Continuum, Aether Canvas/Aether Canvas 112M, Resonance y Kinesis, pero el autor aclara que son contratos de integracion, no evaluaciones nativas implementadas.

El benchmark ejecutado usa 1.024 casos generados proceduralmente, 292 paquetes por caso, presupuestos de 24, 48 y 96 paquetes y cuatro selectores. Los datos son enteros sinteticos con seis etiquetas de modalidad que comparten la misma forma de payload; no son medios reales. La cache KV local del modelo, el estado de difusion y el estado acustico/visual en streaming quedan explicitamente fuera del alcance del selector medido. No hay datos de entrenamiento, RLHF ni DPO porque no hay entrenamiento.

## Capacidades

- Seleccion de paquetes de contexto bajo presupuesto fijo (24, 48 y 96 paquetes) con cuatro selectores comparados.
- Retencion de pines autoritativos: cuatro pines autoritativos permanecen intactos en cada caso sin desbordamiento.
- Recuperacion por consulta conocida: 100% de recall para relevancia sola y MOSAIC con presupuesto de 48 paquetes.
- Recuperacion por consulta diferida: MOSAIC retiene 5,75% de la evidencia objetivo, frente a 6,12% de relevancia sola y 12,91% de uniforme; ningun metodo retiene el paquete objetivo completo.
- Contratos de integracion multimodales por modalidad (texto, imagen, OCR, video, voz, musica) mediante referencias tipadas.
- No incluye generacion de texto, razonamiento, codigo, tool calling, agentes multi-paso ni capacidades multilingues propias: no es un modelo de lenguaje.

## Casos de uso

- Evaluacion de politicas de compactacion de contexto: usar el benchmark reproducible (`benchmark.py` y `benchmark.py --gpu`) para comparar selectores bajo presupuestos de 24, 48 y 96 paquetes antes de integrar una politica en un agente real.
- Linea base para sistemas de agentes multimodales: adoptar la politica de relevancia mas estado protegido como baseline medido frente a heuristicas de cobertura, segun la recomendacion del propio autor.
- Diseno de contratos de integracion: usar los adaptadores propuestos (Axiom, Lucent, Timbre, Counterpoint, etc.) como especificacion de interfaces entre evidencia multimodal y estado autoritativo.
- Auditoria de retencion de permisos y consentimiento: verificar que los pines autoritativos sobreviven a la compactacion en casos sin desbordamiento, requisito previo a cualquier despliegue con datos sensibles.
- Investigacion academica sobre gestion de contexto: citar el informe tecnico y el manuscrito LaTeX como referencia metodologica para experimentos de retencion de paquetes.
- Planificacion de evaluaciones end-to-end: usar la seccion de "next evaluation gates" para disenar pruebas con corpus naturales auditados en derechos, midiendo CER de OCR, WER de voz, precision de localizacion temporal y retrieval de consultas diferidas.

## Benchmarks y rendimiento

| Metrica | MOSAIC | Relevancia sola | Uniforme |
|---|---|---|---|
| Recall con consulta conocida (48 paquetes) | 100% | 100% | no disponible |
| Retencion de evidencia con consulta diferida | 5,75% | 6,12% | 12,91% |
| Latencia selector batch 1 (p50, T4) | 4,521 ms | 0,324 ms | no disponible |
| Latencia selector batch 256 (T4) | 4,540 ms | 0,322 ms | no disponible |
| Unidades retenidas (de 292) | 48 (83,56% de reduccion) | no disponible | no disponible |

Notas del experimento: 1.024 casos, 292 paquetes por caso, 48 celdas agregadas de seleccion coincidentes con NumPy/CUDA, cuatro pines autoritativos intactos por caso sin desbordamiento. Los tiempos CUDA excluyen codificacion, transferencia host-a-dispositivo, retrieval, inferencia del modelo y renderizado. La reduccion del 83,56% es de unidades, no de tokens, bytes, medios ni KV-cache. Ejecutado en Kaggle notebook 386749238, 31,3 segundos, Tesla T4 (CUDA device 0, asignacion T4 x2), PyTorch 2.11.0+cu130; SHA-256 del resultado `ca74d91986aeaa133a4425bd0d90f548dfe13c1f359efbe9fa8a55c46d5b677c`.

## Requisitos de hardware

- VRAM: no aplica para inferencia de modelo; el benchmark GPU requiere PyTorch con CUDA y se ejecuto en Tesla T4.
- GPU recomendadas: cualquier GPU CUDA disponible; el experimento de referencia uso Tesla T4 en Kaggle (asignacion T4 x2).
- GPU de consumo: el benchmark es ligero (selector de paquetes en milisegundos) y cabe en cualquier GPU consumer con CUDA; no se han publicado mediciones en otras GPU.
- Despliegue: no hay opciones de despliegue de modelo (vLLM, llama.cpp, Ollama, TGI) porque no existen pesos; la reproduccion se hace con `python benchmark.py` (fixture NumPy) y `python benchmark.py --gpu` (selector CUDA con comprobacion de paridad).
- Latencia y throughput: p50 de 4,521 ms (batch 1) y 4,540 ms (batch 256) para MOSAIC; 0,324 ms y 0,322 ms para relevancia sola en T4. El autor advierte de no generalizar este microbenchmark a throughput de produccion.

## Comparativa con modelos similares

No disponible. No se han identificado modelos comparables en la informacion proporcionada; el repositorio no contiene pesos ni evaluaciones frente a otros sistemas de compactacion de contexto.

## Limitaciones y advertencias

- No contiene pesos de modelo ni integracion de produccion; es un informe tecnico y un benchmark.
- Los datos del benchmark son sinteticos (enteros con forma identica para seis etiquetas de modalidad), no medios reales; miden retencion de IDs de paquete, no calidad de respuesta.
- Resultado negativo declarado por el autor: la heuristica de cobertura no esta lista para promocion; la linea base recomendada es relevancia mas estado protegido.
- La reduccion del 83,56% es de unidades retenidas, no de tokens, bytes, medios ni KV-cache; no debe citarse como ratio de compresion.
- Los contratos de adaptadores por modelo (Axiom, Lucent, Timbre, etc.) no son evaluaciones nativas implementadas.
- La cache KV local, el estado de difusion y el estado acustico/visual en streaming quedan fuera del alcance del selector medido.
- Los tiempos CUDA excluyen codificacion, transferencia, retrieval, inferencia y renderizado; no representan latencia end-to-end.
- No hay informacion sobre licencia, idiomas ni sesgos; la ausencia de licencia explicita impide asumir permisos de uso comercial.
- El PDF independiente no es una compilacion LaTeX declarada (formato local no disponible) y el manuscrito no es un envio oficial a conferencia ni implica afiliacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/vamskrish/shamverse-mosaic-context-compaction
- Investigacion de ShamVerse: https://www.shamverse.ai/research
- Perfil del autor en Hugging Face: https://huggingface.co/vamskrish
