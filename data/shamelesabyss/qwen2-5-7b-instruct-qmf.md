# ShamelesAbyss/Qwen2.5-7B-Instruct-QMF

## Resumen

Qwen2.5-7B-Instruct-QMF es un paquete de investigación publicado por el usuario ShamelesAbyss que contiene representaciones transformadas y cuantizadas del modelo Qwen/Qwen2.5-7B-Instruct, generadas en el marco del proyecto experimental Quantum Morph Laboratory (QML), concretamente en la fase denominada PROJECT EVENT HORIZON Wave III (exp-006). No se trata de un checkpoint estándar utilizable con Transformers, GGUF, vLLM o llama.cpp, sino de un formato propietario denominado QMF-v1 que requiere la herramienta `qml` / `qml-desktop` del propio autor para su ejecución. El repositorio no redistribuye los pesos BF16 originales, sino tres contenedores cuantizados con distinto régimen de bits por parámetro.

El objetivo declarado es documentar empíricamente el límite de compresión sub-2 bits por parámetro (bpp) para un modelo de 7B, midiendo el impacto en perplejidad, acuerdo top-1 y retención de capacidad respecto al modelo base. El artefacto `qmr-175.qmf` se archiva explícitamente como evidencia histórica de un colapso de perplejidad (ratio 204,53, retención del 4,2%), mientras que `int3_hadamard.qmf` (3,251 bpp) y `qmr-200.qmf` (2,000 bpp) se presentan como puntos operativos con degradación controlada.

La relevancia es acotada: es un artefacto de investigación reproducible, no un modelo listo para producción. Su interés radica en la metodología de cuantización extrema y en los datos de calibración publicados, más que en capacidades nuevas respecto al Qwen2.5-7B-Instruct subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), 28 capas, hidden_size 3584, intermediate_size 18944, 28 cabezas de consulta y 4 cabezas KV (GQA) |
| Parametros totales | 7.615.616.512 (7,6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base Qwen2.5-7B-Instruct, no confirmada en el repo) |
| Tipos de cuantizacion | QMF-v1 en tres variantes: int3_hadamard (3,251 bpp), QMR-200 (2,000 bpp), QMR-175 (1,750 bpp) |
| Idiomas soportados | en (declarado en la model card) |
| Licencia | apache-2.0 |
| Formato de pesos | Contenedores QMF-v1 propietarios (.qmf); no incluye safetensors BF16 ni GGUF |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen2.5-7B-Instruct, un transformer decoder-only denso de 7,6B parámetros con 28 capas, 28 cabezas de atención de consulta y 4 cabezas KV (atención con grupos de consulta), embeddings no atados de 152.064 × 3.584 y un tamaño intermedio de 18.944. El repositorio no reentrena ni ajusta el modelo: parte de la revisión fijada `a09a35458c702b33eeacc393d103063234e8bc28` del checkpoint original y aplica transformaciones de cuantización QMF-v1 sobre los pesos BF16.

La innovación técnica está en el pipeline de cuantización, no en la arquitectura. Se documentan tres métodos: `int3_hadamard` (cuantización convencional de 3 bits con transformada de Hadamard), QMR-200 (calibración calibrada sub-2 bpp) y QMR-175 (punto de datos histórico de la frontera CLIFF). La calibración se realizó con streaming BF16 de 196 tokens sobre una GPU RTX 4070 Laptop de 8 GB, con backend WGPU GpuFull, caché KV INT8 y 197 operadores en GPU sin fallback a CPU. No se especifican volúmenes de datos de entrenamiento ni procesos de RLHF/DPO adicionales, ya que el ajuste por instrucciones proviene del modelo base.

## Capacidades

- Generación de texto y razonamiento conversacional heredados de Qwen2.5-7B-Instruct, sujetos a la degradación introducida por la cuantización.
- Ajuste por instrucciones y formato de chat (flag `--chat` en el CLI de QML).
- Inferencia local en GPU de consumo mediante el runtime QML.
- Caché KV cuantizada a INT8 para reducir huella de VRAM.
- Validación de integridad por CRC-32 por blob y por fichero completo.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo thinking en la información disponible.
- Capacidades multilingües: la model card declara únicamente inglés (`en`); no se confirma el multilingüismo del modelo base en este paquete.

## Casos de uso

- Reproducibilidad de experimentos de cuantización extrema: cargar los tres artefactos con `qml` y replicar las métricas de perplejidad, KL medio y acuerdo top-1 del experimento exp-006 para validar la metodología QMR.
- Estudio del límite sub-2 bpp en modelos de 7B: usar `qmr-175.qmf` como caso negativo documentado (colapso de perplejidad) en publicaciones sobre compresión de modelos.
- Inferencia local en GPU de 8 GB: ejecutar `qmr-200.qmf` con caché KV INT8 en una RTX 4070 Laptop para tareas de generación de texto de baja exigencia, aceptando la degradación medida (52,6% de acuerdo top-1).
- Comparación de métodos de cuantización: contrastar `int3_hadamard` (3,251 bpp, 86,3% de acuerdo top-1) frente a QMR-200 en la misma máquina y configuración para evaluar el compromiso tamaño/calidad.
- Docencia e investigación sobre formatos de serialización: analizar la estructura de los contenedores QMF-v1 (cabeceras, escalas, sesgos, manifiestos y checksums) como ejemplo de empaquetado con integridad verificable.
- Validación de pipelines de integridad de artefactos: usar `qml inspect-qmf` para verificar CRC-32 por blob y por fichero en flujos de distribución de modelos cuantizados.

## Benchmarks y rendimiento

Resultados registrados en el experimento exp-006 (v0.6.0, RTX 4070 Laptop GPU de 8 GB, WGPU GpuFull, caché KV INT8, calibración BF16 de 196 tokens):

| Artefacto | BPP completo | VRAM (MiB) | Decodificación (tok/s) | Ratio PPL | KL medio | Acuerdo top-1 | Retención | Estado |
|---|---:|---:|---:|---:|---:|---:|---:|---|
| int3_hadamard.qmf | 3,251 | 2.741,5 | 6,8 | 1,07 | 0,164 | 86,3% | 89,7% | OK |
| qmr-200.qmf | 2,000 | 1.670,4 | 9,1 | 2,13 | 1,633 | 52,6% | 49,8% | OK |
| qmr-175.qmf | 1,750 | 1.477,6 | 6,9 | 204,53 | 6,403 | 8,0% | 4,2% | CLIFF |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: 2.741,5 MiB para `int3_hadamard`, 1.670,4 MiB para `qmr-200` y 1.477,6 MiB para `qmr-175`, medidas con caché KV INT8 en RTX 4070 Laptop.
- GPU recomendadas: RTX 4070 Laptop (8 GB) es la plataforma documentada; no se especifican otras GPU (A100, H100, RTX 4090) en la información disponible.
- Cabe en GPU de consumo: sí, al menos en la RTX 4070 Laptop de 8 GB empleada en el experimento, con backend WGPU GpuFull.
- Opciones de despliegue: exclusivamente el runtime Quantum Morph Laboratory (`qml` / `qml-desktop`) con backend `gpu-full`; no compatible con vLLM, llama.cpp, Ollama ni TGI.
- Throughput estimado: 6,8 tok/s (`int3_hadamard`), 9,1 tok/s (`qmr-200`) y 6,9 tok/s (`qmr-175`) en decodificación sobre la configuración citada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct-QMF (este) | 7,6B | no disponible | QMF-v1 propietario | Apache-2.0 | Requiere runtime QML |
| Qwen/Qwen2.5-7B-Instruct (base) | 7,6B | no disponible | safetensors BF16 | Apache-2.0 | Transformers, vLLM, llama.cpp, GGUF |
| Cuantizaciones GGUF/AWQ de Qwen2.5-7B | 7,6B | no disponible | GGUF, GPTQ, AWQ | Apache-2.0 | Ecosistema estándar (llama.cpp, Ollama, vLLM) |

La comparación directa de rendimiento con alternativas no está disponible: no se han publicado métricas de benchmarks estándar para este paquete ni comparaciones con otras cuantizaciones en la información proporcionada.

## Limitaciones y advertencias

- El paquete no es un checkpoint estándar: no funciona con Transformers, GGUF, vLLM ni llama.cpp; requiere el runtime propietario QML.
- `qmr-175.qmf` presenta degradación catastrófica documentada (ratio de perplejidad 204,53, retención del 4,2%, salida degenerativa); solo debe usarse como evidencia histórica.
- `qmr-200.qmf` pierde aproximadamente la mitad de la capacidad del modelo base (acuerdo top-1 del 52,6%, retención del 49,8%).
- Riesgo elevado de alucinación y salidas incoherentes en las variantes sub-2 bpp; el autor recomienda revisar las salidas antes de cualquier uso.
- Idioma declarado únicamente inglés (`en`); no se confirma soporte multilingüe en este paquete.
- No se redistribuyen los pesos BF16 originales; la trazabilidad depende de la revisión fijada del modelo base.
- Uso previsto estrictamente experimental y de reproducibilidad local; no apto para producción.
- Licencia Apache-2.0 permite uso comercial del artefacto, pero la calidad degradada y la dependencia de un runtime no estándar limitan su viabilidad práctica.
- El repositorio tiene 0 descargas y 0 likes, sin validación externa de la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ShamelesAbyss/Qwen2.5-7B-Instruct-QMF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Runtime Quantum Morph Laboratory: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory
- Registro del experimento exp-006: https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/blob/main/experiments/exp-006-event-horizon-wave3-7b-sub2bit.toml
