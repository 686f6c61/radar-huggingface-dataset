# VinhNguyen21112005/aspd-experiment-e-gemma4-uab-100m

## Resumen

`VinhNguyen21112005/aspd-experiment-e-gemma4-uab-100m` es un checkpoint de investigación de interpretabilidad mecanística publicado por el usuario VinhNguyen21112005. No es un modelo de generación de texto autónomo, sino un artefacto de descomposición ASPD (Adaptive Sparse Pool Decomposition) de dos propietarios entrenado hasta el paso 12.208 sobre 100.007.936 anclas alineadas únicas. El artefacto se construye sobre el par formado por `google/gemma-4-E4B-it` (referencia) y el adaptador SFT `habichuela314/sft_gemma4-e4b_insecure-code_s67_e3_20260413` (objetivo).

Su relevancia radica en que permite estudiar diferencias de representación interna entre dos modelos derivados de la misma familia Gemma 4 mediante componentes de rango uno, codificadores UAB y una puerta dispersa compartida, con estado de optimizador incluido. El alcance matricial cubre las capas L16–23 de ambos propietarios (112 matrices físicas), con bancos de 8.192 componentes y capacidades Shared/Delta de 6.144/2.048.

El repositorio ocupa 101,5 GB e incluye shards DCP, bases de datos SQLite de recuperación y manifiestos de verificación. El autor advierte explícitamente de que el checkpoint no establece un mecanismo de desalineación emergente de extremo abierto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefacto de descomposición ASPD de rango uno sobre Gemma 4 E4B (no es un modelo generativo independiente) |
| Parametros totales | No disponible (el checkpoint pesa 101,5 GB en el repo; no se detalla el desglose de parámetros) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponibles |
| Licencia | Gemma (términos de Gemma); la referencia upstream se declara Apache-2.0 y el adaptador objetivo declara términos Gemma |
| Formato de pesos | Shards DCP (Distributed Checkpoint) más bases de datos SQLite de recuperación y manifiestos SHA-256 |
| Capas cubiertas | L16–23 de ambos propietarios (112 matrices físicas) |
| Componentes por banco | 8.192 (Shared 6.144 / Delta 2.048; presupuestos pool-wide 24/8) |
| Paso de entrenamiento | 12.208 |
| Anclas de entrenamiento | 100.007.936 únicas y alineadas |
| Matrices PRE | Q, K, V |
| Matrices MID | O y MLP Gate/Up/Down |

## Arquitectura y entrenamiento

El artefacto implementa una descomposición ASPD de dos propietarios sobre las capas L16–23 del par Gemma 4. Cada banco contiene 8.192 componentes con capacidades Shared y Delta separadas (6.144 y 2.048 respectivamente) y presupuestos a nivel de pool de 24 y 8. Las matrices PRE usan las proyecciones Q/K/V y las matrices MID usan O y las proyecciones MLP Gate/Up/Down, sumando 112 matrices físicas en total. El entrenamiento se realizó hasta el paso 12.208 sobre 100.007.936 anclas alineadas únicas, con componentes de rango uno, codificadores UAB, una puerta dispersa compartida y estado de optimizador.

El autor documenta que los shards DCP y las bases SQLite de recuperación son los originales, aunque la metadata pública redacta dos cadenas de texto fuente pendientes del rank 0 y recalcula el manifiesto público y el marcador de finalización. Para reanudar el entrenamiento de forma exacta es necesario restaurar el sidecar original del rank 0, el manifiesto original y el marcador de finalización desde la copia restringida del propietario de la investigación. El SHA-256 del manifiesto de entrenamiento original es `7321debec38075474ab043996b39aa51e477e4af26f3881128e595656b103aa5`.

## Capacidades

- No es un modelo de generación de texto: no produce respuestas ni completa prompts de forma autónoma.
- Soporte de análisis de diferencias entre modelos (model diffing) sobre el par Gemma 4 E4B-it y su adaptador SFT.
- Extracción de componentes de rango uno y codificadores UAB por capa y por tipo de matriz (Q/K/V, O, MLP Gate/Up/Down).
- Puerta dispersa compartida con presupuestos configurables (24/8 pool-wide).
- Estado de optimizador incluido, lo que permite reanudación de entrenamiento si se dispone de los artefactos originales.
- Capacidades multilingües: no disponibles (dependen del modelo base, no del artefacto).
- Tool calling, agentes, visión o audio: no aplican a este artefacto.

## Casos de uso

- Investigación en interpretabilidad mecanística: analizar qué componentes internos de las capas L16–23 cambian entre el modelo de referencia y el adaptador SFT, usando los bancos Shared/Delta para separar señal común y específica.
- Model diffing entre checkpoint base y adaptador: comparar representaciones internas del par Gemma 4 E4B-it y su variante SFT para identificar direcciones de cambio asociadas al ajuste fino.
- Auditoría de adaptadores SFT: inspeccionar qué matrices (Q/K/V, O, MLP Gate/Up/Down) concentran los componentes Delta del adaptador `sft_gemma4-e4b_insecure-code_s67_e3_20260413`.
- Reproducción de experimentos de descomposición dispersa: reutilizar los 8.192 componentes por banco y los presupuestos 24/8 como configuración de referencia en nuevos pares de modelos.
- Análisis de circuitos por capa: usar los codificadores UAB y la puerta compartida para estudiar la contribución de capas concretas (L16–23) a comportamientos observados.
- Verificación de procedencia y reproducibilidad: los manifiestos SHA-256 y el marcador de finalización permiten auditar la integridad del checkpoint y documentar la cadena de custodia en publicaciones.
- Estudio de desalineación emergente con cautela: el autor indica que el checkpoint no establece un mecanismo de desalineación emergente de extremo abierto, por lo que solo es apto como material de análisis acotado, no como evidencia concluyente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor remite a una evaluación de reconstrucción en datos no vistos (held-out reconstruction evaluation) y a un informe de auditoría del checkpoint de 100M, pero no se incluyen cifras en la información proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica como modelo generativo; el artefacto ocupa 101,5 GB en disco y requiere cargar shards DCP más las bases SQLite de recuperación.
- GPU recomendadas: no disponibles; el tamaño del artefacto (101,5 GB) supera la VRAM de GPUs de consumo y encaja en configuraciones multi-GPU de clase A100/H100, aunque el autor no especifica requisitos.
- Cabe en GPU de consumo: no, por el tamaño del repositorio y la naturaleza del artefacto (shards DCP + SQLite).
- Opciones de despliegue: no aplican vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de generación. El flujo documentado es descarga con `hf download` y verificación con `sha256sum -c SHA256SUMS`.
- Latencia y throughput: no disponibles (no es un modelo de inferencia de texto).

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma categoría (artefactos de descomposición ASPD de dos propietarios sobre Gemma 4). El propio autor lo describe como un artefacto de interpretabilidad específico del par Gemma 4, sin alternativas equivalentes documentadas.

## Limitaciones y advertencias

- No es un modelo de generación de texto: no debe usarse para completar prompts, chat ni tareas de inferencia estándar.
- El autor advierte de que el checkpoint no establece un mecanismo de desalineación emergente de extremo abierto; cualquier conclusión sobre desalineación debe tratarse como acotada al alcance del experimento.
- La metadata pública redacta dos cadenas de texto fuente pendientes del rank 0; la reanudación exacta del entrenamiento requiere artefactos originales de una copia restringida no incluida en el repositorio.
- Licencia Gemma: existen restricciones y términos de uso asociados a la licencia Gemma que deben revisarse antes de cualquier uso, especialmente comercial; el adaptador objetivo declara términos Gemma y la referencia upstream Apache-2.0.
- Idiomas soportados no disponibles: dependen del modelo base y no se documentan para el artefacto.
- Longitud de contexto no disponible: no aplica al artefacto, pero tampoco se documenta para el par subyacente en esta ficha.
- Tamaño del repositorio (101,5 GB) y presencia de shards DCP más SQLite: requiere almacenamiento significativo y flujo de verificación de integridad antes de su uso.
- El artefacto está orientado a investigación; no se documenta soporte de producción, tool calling ni agentes.

## Enlaces

- Hugging Face: https://huggingface.co/VinhNguyen21112005/aspd-experiment-e-gemma4-uab-100m
- Modelo de referencia: https://huggingface.co/google/gemma-4-E4B-it
- Adaptador objetivo: https://huggingface.co/habichuela314/sft_gemma4-e4b_insecure-code_s67_e3_20260413
- Código de entrenamiento (commit 3e032bb): https://github.com/ntvinh2005/multimodel-ASPD/tree/3e032bb2b2e1507a0eb8647b4b5190f24f7c302c
- Informe de auditoría del checkpoint de 100M: https://github.com/ntvinh2005/multimodel-ASPD/blob/046acc6948ac2b0ff740e2f391179d5bbac04dd9/docs/multimodel/results/aspd_experiment_e_gemma4_em/uab_100m_circuit_evidence.md
- Evaluación de reconstrucción en held-out: https://github.com/ntvinh2005/multimodel-ASPD/blob/046acc6948ac2b0ff740e2f391179d5bbac04dd9/docs/multimodel/results/aspd_experiment_e_gemma4_em/uab_100m_resume.md#measured-100m-held-out-results
