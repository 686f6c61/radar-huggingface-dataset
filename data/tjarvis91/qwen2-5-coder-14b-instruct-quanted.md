# tjarvis91/Qwen2.5-Coder-14B-Instruct-quanted

## Resumen

Qwen2.5-Coder-14B-Instruct-quanted es una cuantización extrema del modelo Qwen2.5-Coder-14B-Instruct de Alibaba Qwen, publicada por el usuario tjarvis91 (JE Horizon). El objetivo es reducir el peso del checkpoint original de 27,511 GiB a 4,097 GiB, un factor de compresión de 6,72×, con un coste de 2,383 bits efectivos por peso, para que el modelo pueda ejecutarse en GPUs de consumo de 4, 6, 8 y 16 GB sin errores de memoria.

La compresión no usa cuantización escalar convencional, sino una combinación de transformadas de Hadamard aleatorizadas (Sylvester ⊗ Paley RHT) para repartir los valores atípicos, un trellis de fila con 4.096 estados y búsqueda de Viterbi (denominado rtr2/rtr3) y una asignación de roles por sensibilidad KL que conserva más bits en las capas críticas. El formato resultante es propietario (LookAtMyQuant, lamq-1), empaquetado en flujos de bits uint32 con metadatos en lamq.json.

Es relevante porque demuestra que un modelo de código de 14B parámetros puede caber en hardware muy modesto, aunque a costa de una pérdida de fidelidad medible (RMSE relativo medio de 0,20506) y de una dependencia total de una librería no estándar. La model card no documenta evaluaciones de calidad posteriores a la cuantización.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), cuantizado con Hadamard + trellis de fila |
| Parámetros totales | 14.769.192.960 pesos cuantizados (338 matrices); tamaño nominal del modelo base 14B |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la información proporcionada (heredada del modelo base Qwen2.5-Coder-14B-Instruct, sin confirmar en esta ficha) |
| Tipos de cuantización | 2,383 bits efectivos por peso; mezcla de 2 bits (tr2), 3-4 bits (tr3) y 4 bits para tablas de tokens (lm4) |
| Idiomas soportados | en (inglés, según la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors empaquetados en formato LookAtMyQuant (lamq.json + bitstreams uint32) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de la familia Qwen2, especializado en código. Sobre él, esta publicación aplica un pipeline de cuantización post-entrenamiento en tres etapas: primero, transformadas de Hadamard ortogonales con vectores de signo Rademacher deterministas (s_in) que convierten las activaciones y pesos en gaussianas unitarias casi i.i.d., reduciendo el impacto de los valores atípicos; segundo, codificación de cada fila mediante un trellis de registro de desplazamiento de 2^12 estados ajustado con EMA de decaimiento coseno y búsqueda de Viterbi, seguido de un reajuste de escala por mínimos cuadrados; y tercero, una asignación de bits por rol de sensibilidad KL, que mantiene 3-4 bits en proyecciones sensibles (v_proj, compuertas router/shared, primera y última capa del decoder y tablas de tokens) y baja a 2 bits las proyecciones MLP interiores.

No se documenta ningún entrenamiento adicional, ajuste fino ni destilación: es una compresión pura del checkpoint original. La verificación reportada incluye integridad de shards y checksums (PASS) y un informe de error por matriz (RMSE relativo medio 0,20506, máximo 0,26306). No hay información sobre el dataset de calibración ni sobre el número de tokens empleados en el proceso.

## Capacidades

- Generación de texto y código, heredadas del modelo base Qwen2.5-Coder-14B-Instruct.
- Razonamiento sobre código, completado y explicación de fragmentos (capacidad nominal del base, no verificada tras la cuantización).
- Soporte de conversación multi-turno (pipeline text-generation, etiqueta conversational).
- Soporte de tool calling y function calling: no confirmado en la información disponible para esta cuantización.
- Capacidades de agente y razonamiento multi-paso: no confirmado.
- Capacidades multilingües: la model card declara únicamente inglés (en); el base soporta más idiomas, pero no se garantiza aquí.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Asistente de código en portátiles con GPU de 4-8 GB: el checkpoint de 4,097 GiB permite cargar el modelo completo en VRAM reducida y usarlo para autocompletado y explicación de fragmentos, allí donde el modelo original de 27,5 GiB no cabría.
- Prototipado rápido en Windows 11 con CUDA o Apple Silicon con MLX: la model card menciona ambos entornos y herramientas propias (PyRe GPU, Pool Forge) para repartir capas entre GPUs de consumo dispares sin NVLink.
- Repaso y generación de tests unitarios en local: para equipos que no pueden enviar código a APIs externas, el modelo corre íntegramente en la máquina del desarrollador.
- Educación y experimentación: útil para estudiar el efecto de la cuantización extrema (2,383 bpw) sobre la calidad de generación de código comparando contra el base.
- Documentación técnica automatizada: generación de docstrings y comentarios en inglés sobre bases de código existentes, aprovechando la especialización del modelo base.
- Evaluación de pipelines de cuantización: sirve como caso de estudio reproducible del formato LookAtMyQuant y de la técnica Hadamard + trellis para investigadores que trabajen en compresión de modelos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de compresión y error de reconstrucción de pesos:

| Métrica | Valor medido |
|---|---|
| Huella original | 27,511 GiB |
| Tamaño empaquetado | 4,097 GiB (6,72× menor) |
| Bits efectivos por peso | 2,383 bpw |
| Matrices cuantizadas | 338 (14.769.192.960 pesos) |
| RMSE relativo medio (matriz rotada) | 0,20506 |
| RMSE relativo máximo | 0,26306 |
| Integridad de shards y checksums | PASS |

No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones de calidad de código para esta cuantización.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 4,1 GiB solo para pesos; hay que sumar caché KV y overhead del runtime, por lo que en la práctica se recomienda al menos 6-8 GB para contextos moderados.
- GPUs objetivo declaradas: 4 GB, 6 GB, 8 GB y 16 GB de consumo, además de portátiles.
- Cabe en GPU de consumo: sí, según el autor, incluidas tarjetas de 4 GB; también en Apple Silicon vía MLX.
- Opciones de despliegue: la librería LookAtMyQuant (lamq-1) desde el repositorio de GitHub del autor; no se indica compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tamaño en disco | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-14B-Instruct-quanted | 14B (2,383 bpw) | no disponible | 4,097 GiB | no disponible | Hugging Face (0 descargas) |
| Qwen2.5-Coder-14B-Instruct (base) | 14B | no disponible en esta ficha | 27,511 GiB | no disponible en esta ficha | Hugging Face (oficial) |
| Cuantizaciones GGUF habituales del mismo base (p. ej. Q4_K_M) | 14B | las del base | aproximadamente 8-9 GiB | las del base | amplia, vía llama.cpp/Ollama |

La comparación con GGUF es la más directa: esta cuantización ocupa aproximadamente la mitad que un Q4_K_M típico, pero requiere un runtime propietario y no ofrece garantías de calidad publicadas.

## Limitaciones y advertencias

- Pérdida de fidelidad medible: RMSE relativo medio de 0,20506 y máximo de 0,26306 indican un error de reconstrucción de pesos considerable; no hay evaluación de la degradación en tareas reales de código.
- Formato propietario: depende de la librería LookAtMyQuant y de su repositorio de GitHub; no es compatible con ecosistemas estándar como llama.cpp, Ollama o vLLM.
- Licencia no disponible: no se puede confirmar si permite uso comercial; hay que consultar la licencia del modelo base Qwen2.5-Coder-14B-Instruct antes de cualquier despliegue en producción.
- Idiomas: la model card declara solo inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación: inherente al modelo base y potencialmente agravado por la cuantización a 2 bits en las capas MLP interiores.
- Adopción nula: 0 descargas y 0 likes en el momento de la consulta; sin validación independiente por parte de la comunidad.
- Fecha de creación futura en los metadatos (2026-12-11), lo que conviene verificar antes de confiar en la publicación.
- Sin datos de contexto máximo confirmados para esta versión cuantizada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/Qwen2.5-Coder-14B-Instruct-quanted
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-14B-Instruct
- Librería LookAtMyQuant: https://github.com/ShinMegamiBoson/lookatmyquant
- JE Horizon: https://jehorizon.com/
- Pool Forge: https://jehorizon.com/poolforge/
- PyRe GPU: https://jehorizon.com/pyre/
- PyRe GPU en Microsoft Store: https://apps.microsoft.com/detail/9MZPG0LSZS31
- YouTube del autor: https://www.youtube.com/@J.E.HERIZONLLC
- Discord del autor: https://discord.gg/PtuHZDv5ju
