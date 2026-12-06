# skal65535/ncm-omp-xsum

## Resumen

NCM + Sparse-Dictionary OMP — XSum checkpoints es una coleccion de cinco pares de checkpoints (tokenizador de la etapa 1 y generador de la etapa 2) publicados por el autor skal65535 como material de respaldo del articulo "Improving Next-Concept Modeling with Sparse Dictionaries and Orthogonal Matching Pursuit" (Massimino, diciembre de 2026). El modelo aborda el problema de la modelizacion de conceptos siguientes (next-concept modeling) en el resumen abstractivo: en lugar de predecir tokens, un tokenizador VQ-VAE discretiza el texto en conceptos y un generador jerarquico predice la siguiente secuencia de conceptos.

La contribucion tecnica central es sustituir el codebook EMA aprendido por un diccionario disperso con acotacion de coherencia y descomposicion mediante Orthogonal Matching Pursuit (OMP) con factorizacion de Cholesky. Segun el autor, esto permite reducir la profundidad de la jerarquia mientras la calidad aumenta, no disminuye. Los checkpoints, de aproximadamente 46-56 millones de parametros totales, se entrenaron desde cero sobre el corpus XSum de la BBC.

El repositorio tiene un tamano de 1,1 GB y no registra descargas ni likes en el momento de la consulta. No es un modelo de tipo `transformers` autonomo: son state dicts de `torch.save` vinculados a las clases del repositorio de codigo del articulo, por lo que su uso requiere clonar dicho repositorio y cargarlos con el codigo de demostracion incluido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VQ-VAE jerarquico (tokenizador de conceptos) + generador de siguiente concepto; diccionario disperso Cholesky-OMP |
| Parametros totales | 46,3M - 56M segun checkpoint (baseline ~46-56M; headline 54,2M; shared-head 46,3M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (checkpoints en precision completa; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | no disponible (entrenado sobre XSum, corpus en ingles de la BBC) |
| Licencia | MIT |
| Formato de pesos | `torch.save` state dicts (`.pt`); no compatible con `transformers` de forma directa |

## Arquitectura y entrenamiento

La arquitectura es un esquema en dos etapas. La etapa 1 es un tokenizador VQ-VAE que discretiza el texto en conceptos mediante un codebook; la etapa 2 es un generador de siguiente concepto que opera sobre la jerarquia de conceptos. La innovacion consiste en reemplazar el codebook EMA aprendido por un diccionario disperso con acotacion de coherencia, resuelto mediante Orthogonal Matching Pursuit con factorizacion de Cholesky (Cholesky-OMP) y activacion multi-atomo (parametro s). La jerarquia se divide en niveles EMA y niveles OMP: por ejemplo, el checkpoint headline `s4_k5_coupled_s0` usa K=5 niveles (3 EMA + 2 OMP) frente a los 9 niveles EMA del baseline.

Los cinco pares de checkpoints se entrenaron desde cero sobre XSum a escala comparable (46-56M parametros totales). Se documentan variantes "Coupled" y "Shared-head", con distintos valores de s (2, 4, 8) y de K (4, 5, 6). El checkpoint `s8_k5_shared_s0` representa la frontera del techo de dispersion, con 0,0% de pasos de Cholesky con pesos negativos. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se aplico RLHF o DPO.

## Capacidades

- Generacion de texto orientada a resumen abstractivo sobre articulos de noticias (dominio XSum/BBC).
- Resumen abstractivo de un solo documento con decodificacion greedy y otras modalidades de decodificacion mencionadas en el articulo.
- Modelizacion de conceptos discretos mediante tokenizador VQ-VAE jerarquico.
- Prediccion de siguiente concepto con diccionario disperso y OMP.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingues: no disponibles; el entrenamiento se limita a XSum en ingles.
- No se documentan modos especiales (thinking mode, vision, audio).

## Casos de uso

- Resumen automatico de noticias: el modelo esta disenado y entrenado especificamente sobre XSum, por lo que puede generar resumenes de articulos de la BBC en una sola pasada con decodificacion greedy, tal como reportan los resultados ROUGE del repositorio.
- Investigacion en tokenizacion discreta: sirve como referencia reproducible para comparar codebooks EMA frente a diccionarios dispersos Cholesky-OMP en tareas de resumen, con los `*_results.json` incluidos para replicar la evaluacion.
- Experimentos de eficiencia en inferencia: las variantes shared-head alcanzan 5,8 ms/paso (2,09x mas rapidas que el baseline), utiles para estudiar el compromiso entre profundidad de jerarquia y latencia.
- Reproduccion de resultados academicos: los cinco pares de checkpoints permiten verificar la Tabla 5 del articulo con las medias de 3 semillas y los modos de decodificacion adicionales.
- Demostracion interactiva: el Space `skal65535/ncm-omp-xsum-demo` usa estos checkpoints con las 500 muestras de `test_samples_500.json` como selector de ejemplos, util para validacion cualitativa.
- Estudio de dispersion y coherencia: la variante `s8_k5_shared_s0` con 0,0% de pasos de Cholesky negativos sirve para analizar el techo de dispersion del diccionario en un entorno controlado.

## Benchmarks y rendimiento

Resultados greedy de una sola ejecucion, reportados directamente desde cada `*_results.json` del repositorio:

| Checkpoint | Parametros | Stage-1 acc | ROUGE-1 | ROUGE-2 | ROUGE-L | Repeticion | ms/paso |
|---|---|---|---|---|---|---|---|
| baseline (EMA, K=9) | ~46-56M | 90,8% | 11,52 | 1,60 | 9,71 | 36,8% | 12,2 |
| a2_k6_chol_s2_coupled | 51,5M | 94,5% | 15,90 | 1,48 | 12,77 | 12,7% | 8,4 (1,45x) |
| s4_k5_coupled_s0 (headline) | 54,2M | 95,3% | 16,83 | 1,82 | 13,57 | no disponible | 7,2 (1,69x) |
| s4_k4_shared_s0 | 46,3M | 95,3% | 16,85 | 1,37 | 13,60 | 11,4% | 5,8 (2,09x) |
| s8_k5_shared_s0 | 48,2M | 95,7% | 17,15 | 1,64 | 14,15 | no disponible | no disponible |

Las cifras corresponden a decodificacion greedy y una sola ejecucion; el articulo recoge en su Tabla 5 las medias de 3 semillas y modos de decodificacion adicionales.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 46-56M parametros totales en precision completa, el peso de los pesos es de aproximadamente 0,2 GB, por lo que la VRAM necesaria es muy reducida.
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) es suficiente, aunque no se documenta oficialmente.
- Cabe en GPU consumer: si, por el reducido numero de parametros; no se confirma en la informacion disponible.
- Opciones de despliegue: no es compatible con vLLM, llama.cpp, Ollama ni TGI de forma directa; requiere el codigo del repositorio `github.com/skal65535/ncm` y la clase `XSumRuntime` de `demo/runtimes.py`.
- Latencia y throughput: se reportan 5,8-12,2 ms/paso en entrenamiento/evaluacion segun checkpoint; no se documenta throughput de inferencia en produccion.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos comparables en la informacion proporcionada. La comparativa interna entre los propios checkpoints del repositorio (baseline EMA frente a variantes Cholesky-OMP) se recoge en la seccion de benchmarks. Para alternativas externas de resumen abstractivo (por ejemplo, modelos tipo BART o PEGASUS afinados sobre XSum), no se han publicado resultados comparativos en la informacion disponible.

## Limitaciones y advertencias

- No es un modelo de uso general: esta entrenado exclusivamente sobre XSum (noticias de la BBC en ingles) y su dominio y idioma estan acotados.
- No es un pipeline `transformers` estandar: requiere clonar el repositorio del articulo y cargar los state dicts con el codigo de demostracion; no funciona con herramientas de inferencia convencionales.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en resumen abstractivo existe riesgo de introducir contenido no presente en el articulo fuente.
- Sesgos conocidos: no documentados; el corpus XSum procede de la BBC, con los sesgos editoriales y de cobertura propios de esa fuente.
- Licencia MIT: permite uso comercial, pero el autor no ofrece garantias ni soporte; el codigo asociado tambien es MIT.
- Resultados de benchmarks en decodificacion greedy y una sola ejecucion: las cifras pueden no ser representativas de la media de 3 semillas del articulo.
- Longitud de contexto no documentada: puede limitar articulos largos.
- Sin descargas ni likes en el momento de la consulta: no hay validacion de la comunidad ni reportes independientes de uso.

## Enlaces

- Hugging Face: https://huggingface.co/skal65535/ncm-omp-xsum
- Repositorio de codigo: https://github.com/skal65535/ncm/tree/exp/itad-omp-tokenizer
- Demo interactiva (Space): `skal65535/ncm-omp-xsum-demo`
- Articulo de referencia: "Improving Next-Concept Modeling with Sparse Dictionaries and Orthogonal Matching Pursuit" (Massimino, diciembre de 2026); no se proporciona URL directa en la informacion disponible.
