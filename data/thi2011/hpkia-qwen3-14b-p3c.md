# Thi2011/HPKIA-Qwen3-14B-p3c

## Resumen

HPKIA-Qwen3-14B-p3c es un artefacto de cuantización publicado por el usuario Thi2011 (repositorio de ingeniería en GitHub bajo el alias thiag02011) que comprime los pesos del modelo Qwen3-14B de Alibaba Qwen en un contenedor binario propietario de formato `.hpkia v2.0`. No se trata de un modelo nuevo entrenado desde cero, sino de una conversión de pesos con pérdida orientada a reducir el espacio en disco y permitir inferencia en GPUs de gama consumer con poca VRAM. El resultado es un fichero de 5.839,42 MB (aproximadamente 5,7 GiB) que, según el autor, mantiene una calidad cercana al original sin destilación de conocimiento (zero KD).

El motor de compresión, denominado HPKIA v2.0 Open Reference Engine, combina una transformada rápida de Walsh-Hadamard de 128 puntos (FWHT128), cuantización vectorial residual asimétrica (RVQ) con distintos perfiles por tipo de capa y un runtime Triton con kernels específicos para prefill y decodificación. El perfil de compresión p3c aplica RVQ con G=4, L=3 en atención; G=8, L=4 en bloque 0 y salida; L=3 en `ffn_down`; L=2 en `gate`/`up`; y calibración RMS posterior.

La relevancia actual del artefacto es doble: por un lado demuestra que un modelo denso de 14B parámetros puede ejecutarse en una GPU de 8 GB (RTX 5060) a velocidades de decodificación de 17-24 tok/s; por otro, introduce un formato de serialización binario alternativo a GGUF/safetensors que elimina pickle y permite mapeo en memoria. La contrapartida es que depende de un runtime propio no estándar y de un ecosistema de herramientas muy incipiente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso Qwen3 (QK-Norm, sin bias en atención); contenedor HPKIA v2.0 con FWHT128 + RVQ asimétrica |
| Parametros totales | 14B (heredados de Qwen/Qwen3-14B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la información proporcionada (el modelo base Qwen3-14B soporta contexto largo, pero la ficha no lo confirma para este artefacto) |
| Tipos de cuantizacion | RVQ asimétrica con perfiles por capa (p3c): G=4 L=3 en atención, G=8 L=4 en bloque 0 y salida, L=3 en ffn_down, L=2 en gate/up; calibración RMS; KV cache en FP8 |
| Idiomas soportados | No disponibles en la información proporcionada |
| Licencia | Apache-2.0 (motor y pesos base) |
| Formato de pesos | `.hpkia` v2.0 (binario puro, zero pickle, mmap-ready); fichero `qwen3_14b_p3c.hpkia` de 5.839,42 MB |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-14B, un transformer denso con QK-Norm y sin bias en las proyecciones de atención. Sobre esa arquitectura, HPKIA no reentrena ni hace fine-tuning: aplica un pipeline de compresión post-entrenamiento. El proceso consiste en una transformada FWHT de 128 puntos (rotación ortogonal que reduce la curtosis de los pesos y facilita la cuantización), seguida de cuantización vectorial residual asimétrica con parámetros distintos según el tipo de tensor. Las capas de atención usan G=4 libros de código con L=3 niveles residuales; el bloque 0 y la capa de salida reciben un tratamiento más agresivo (G=8, L=4); las proyecciones `ffn_down` usan L=3 y las `gate`/`up` L=2. Finalmente se aplica una calibración RMS para compensar el sesgo introducido por la cuantización.

El autor indica explícitamente que no se ha usado destilación de conocimiento (zero KD) durante la compresión. El runtime de inferencia está escrito en Triton e incluye kernels específicos: `gqa_sdpa_decode_kernel` para decodificación con KV cache FP8, y rutas de prefill con chunking de 512 tokens. La innovación técnica principal es el formato de serialización `.hpkia v2.0`: un contenedor binario sin pickle que puede mapearse directamente en memoria, evitando la deserialización completa en el arranque.

## Capacidades

- Generación de texto y razonamiento general, heredados del modelo base Qwen3-14B.
- Generación de código: el autor reporta 87,50% en HumanEval-40 sobre el artefacto comprimido.
- Razonamiento matemático: 76,67% en GSM8K-30 reportado por el autor.
- Recuperación exacta de información en contexto largo ("exact needle retrieval" con 14 mm y "Lote 412" según la model card, sin más detalle).
- Modo thinking: no confirmado explícitamente en la información proporcionada, aunque Qwen3-14B lo soporta en su versión original; el artefacto no documenta si preserva esa capacidad.
- Tool calling / function calling: no confirmado en la información disponible para el artefacto comprimido.
- Capacidades de agente y razonamiento multi-paso: no confirmadas para el artefacto.
- Capacidades multilingües: no disponibles.
- Inferencia con KV cache en FP8 y decodificación optimizada mediante kernel GQA SDPA.

## Casos de uso

- Inferencia local en GPU consumer de 8 GB: el artefacto cabe en una RTX 5060 8 GB y decodifica a 17-24 tok/s, lo que permite desplegar un modelo de 14B en estaciones de trabajo sin GPU profesional.
- Prototipado de asistentes conversacionales en local: con KV cache FP8 y contexto de 1K-2K tokens, es viable para chatbots de un solo usuario con latencia aceptable (~40-60 ms por token).
- Evaluación comparativa de técnicas de cuantización: investigadores que quieran medir el impacto de FWHT+RVQ frente a GGUF/AWQ/GPTQ pueden usar este artefacto como referencia reproducible con el motor HPKIA.
- Generación de código en entornos con restricciones de VRAM: con 87,5% en HumanEval-40, es adecuado para autocompletado y generación de funciones en IDE local sin depender de la nube.
- Recuperación de información en documentos largos: la needle retrieval reportada sugiere utilidad en tareas RAG con pasajes extensos, aunque el contexto máximo no está documentado.
- Investigación en formatos de serialización binaria: el contenedor `.hpkia` sin pickle ni mmap-ready sirve como banco de pruebas para pipelines de despliegue con arranque rápido.
- Despliegue en Windows con WDDM: el autor reporta métricas específicas en Windows WDDM, lo que lo hace relevante para entornos de escritorio donde otras soluciones (vLLM, TGI) no funcionan bien.

## Benchmarks y rendimiento

Datos reportados por el autor en la model card (no verificados de forma independiente):

| Benchmark / metrica | Resultado | Condiciones |
|---|---|---|
| HumanEval-40 | 87,50% | Zero KD, artefacto comprimido |
| GSM8K-30 | 76,67% | Zero KD, artefacto comprimido |
| Needle retrieval | Exacto (14 mm, Lote 412) | Sin detalle adicional |
| Prefill (512 tokens, Full) | 0,82-1,18 s (433-623 tok/s) | RTX 5060 8 GB, Windows WDDM |
| Chunk512 CosSim | 0,99989 | Prefill con chunking |
| Decode (2K KV FP8) | 16,68-17,28 tok/s | RTX 5060 8 GB |
| Decode (1K KV FP8 + gqa_sdpa_decode_kernel) | 22,9-24,1 tok/s | RTX 5060 8 GB |

No se incluyen comparaciones con el modelo base sin comprimir ni con otras cuantizaciones (GGUF Q4, AWQ, etc.), por lo que no es posible evaluar la pérdida real de calidad frente a alternativas estándar.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 8 GB con KV cache FP8 (el autor lo ejecuta en una RTX 5060 de 8 GB); el fichero de pesos ocupa 5,7 GiB.
- GPU recomendadas: RTX 5060 8 GB (medido por el autor); previsiblemente cualquier GPU con ≥8 GB (RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090, A100, H100) con mayor margen.
- Cabe en GPU consumer: sí, confirmado en RTX 5060 8 GB bajo Windows WDDM.
- Opciones de despliegue: exclusivamente el runtime HPKIA v2.0 (`python -m engine.v2_triton chat|bench`). No hay soporte documentado para vLLM, llama.cpp, Ollama, TGI ni transformers estándar.
- Latencia y throughput: prefill 433-623 tok/s (512 tokens); decode 16,7-17,3 tok/s con 2K KV FP8 y 22,9-24,1 tok/s con 1K KV FP8 y kernel GQA SDPA.
- Requiere clonar el repositorio `github.com/thiag02011/HPKIA`, instalar con `pip install -e .` y disponer de Triton compatible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Runtime | Disponibilidad |
|---|---|---|---|---|---|---|
| HPKIA-Qwen3-14B-p3c | 14B | No disponible | `.hpkia` | Apache-2.0 | HPKIA v2.0 (propio) | Hugging Face (0 descargas) |
| Qwen/Qwen3-14B | 14B | Contexto largo (ver model card original) | safetensors | Apache-2.0 | transformers, vLLM, llama.cpp | Hugging Face, ampliamente usado |
| Qwen3-14B en GGUF (Q4_K_M) | 14B | Igual que base | GGUF | Apache-2.0 | llama.cpp, Ollama, LM Studio | Amplia comunidad |
| Qwen3-14B AWQ / GPTQ | 14B | Igual que base | safetensors cuantizado | Apache-2.0 | vLLM, TGI, AutoAWQ | Amplia comunidad |

La comparativa con GGUF/AWQ no puede cerrarse con datos de calidad porque el autor no publica una comparación directa frente a esas cuantizaciones. La principal diferencia frente a ellas es el ecosistema: HPKIA exige su propio runtime, mientras que GGUF y AWQ funcionan en múltiples herramientas estándar.

## Limitaciones y advertencias

- Dependencia total del runtime HPKIA: no hay soporte para vLLM, llama.cpp, Ollama, TGI ni transformers. Si el repositorio del motor deja de mantenerse, el artefacto queda inutilizable.
- Proyecto con 0 descargas y 0 likes en el momento de la consulta; sin validación independiente de los benchmarks reportados.
- El autor no publica comparación de calidad frente al modelo base sin comprimir ni frente a GGUF/AWQ, por lo que la pérdida real por cuantización RVQ no es cuantificable.
- La model card no documenta sesgos, idiomas soportados, contexto máximo efectivo, ni comportamiento en tool calling o modo thinking.
- Riesgo de alucinación: inherente al modelo base Qwen3-14B; la compresión con pérdida puede amplificarlo y no se han publicado evaluaciones de fidelidad factual más allá del needle retrieval.
- El fichero `.hpkia` es un formato propietario sin especificación pública independiente del repositorio del autor; la interoperabilidad con otras herramientas es nula.
- Aunque la licencia declarada es Apache-2.0 (motor y pesos base), conviene verificar los términos del repositorio HPKIA antes de uso comercial, ya que la model card solo cita la licencia del motor y del modelo base.
- Las métricas de rendimiento están medidas en una única configuración (RTX 5060 8 GB, Windows WDDM); el throughput en otras GPUs o en Linux no está documentado.
- Fecha de creación del repositorio: 2026-12-01; proyecto muy reciente y sin historial de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thi2011/HPKIA-Qwen3-14B-p3c
- Modelo base Qwen3-14B: https://huggingface.co/Qwen/Qwen3-14B
- Repositorio del motor HPKIA: https://github.com/thiag02011/HPKIA
- Paper, blog o demo adicionales: no disponibles en la información proporcionada.
