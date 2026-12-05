# SkyAsl/QLean-Qwen3.5-4B

## Resumen

QLean-Qwen3.5-4B es una variante del checkpoint Qwen3.5-4B de Alibaba Qwen a la que se le acopla un verificador de pruebas Lean 4 determinista implementado como "overlay" compilado sobre los pesos del modelo. Lo desarrolla SkyAsl (Göktuğ Aslanoğlu) y se distribuye bajo licencia MIT, mientras que el checkpoint base conserva su licencia Apache-2.0. El repositorio no contiene un modelo reentrenado: contiene capas compiladas y código de runtime que cargan el Qwen original en su revisión fijada, verifican la integridad de sus 738 tensores mediante `tensor-sha256.json` y ejecutan el verificador en pesos compilados mediante el circuito P3 de Qwenputer.

El problema que aborda es la verificabilidad de las pruebas formales generadas por un LLM: en lugar de confiar en la salida textual del modelo, el sistema transporta bytes de prueba a un verificador Lean 4 determinista y devuelve el veredicto al caché de texto de Qwen. La relevancia es doble: por un lado, demuestra una técnica de acoplamiento entre modelos generativos y verificadores formales sin reentrenamiento; por otro, mantiene la paridad funcional con el modelo original (el benchmark L4 reporta 18 comparaciones de logits en reposo coincidentes y la preservación de todos los tensores originales).

El modelo base es un transformer de 4B parámetros con ventana de contexto no especificada en la información disponible. El repositorio ocupa 1,7 GB y requiere CUDA con soporte BF16 y Triton para ejecutar el runtime.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5-4B) con overlay compilado de verificador Lean 4 (circuito P3 de Qwenputer) |
| Parametros totales | 4B (modelo base); el overlay añade pesos compilados no cuantificados |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el loader carga el checkpoint en su dtype y anchura originales, BF16) |
| Idiomas soportados | no disponible |
| Licencia | MIT para el repositorio; Apache-2.0 para el checkpoint base Qwen3.5-4B |
| Formato de pesos | safetensors (checkpoint base) + overlays compilados propietarios del repositorio |

## Arquitectura y entrenamiento

No se trata de un fine-tuning clásico. El repositorio distribuye "compiled overlays" y código de runtime que se acoplan al checkpoint Qwen3.5-4B original sin modificar sus pesos: el loader descarga el checkpoint en su revisión fijada, verifica los 738 tensores contra `tensor-sha256.json` y los carga en su dtype y anchura originales. Sobre esa base, el circuito P3 de Qwenputer ejecuta el verificador Lean 4 en pesos compilados, y un runtime en Python se encarga de enmarcar los bytes de prueba, programar las dos rutas de ejecución (generación y verificación) y enrutar el veredicto del guest al caché de texto de Qwen.

El verificador acepta un subconjunto estricto de Lean 4 (versión 4.36.0 en las pruebas reportadas). El sistema soporta dos modos: `structured=True` (veredicto estructurado, donde Qwen transporta la prueba y el guest la valida) y `structured=False` (bare-verdict, donde Qwen debe generar el frame de prueba por sí mismo y puede detenerlo o cerrarlo vacío). Los overlays "goal-bound" shipped identifican en su manifiesto el teorema exacto que el firmware acepta. No se especifican datos de entrenamiento, número de tokens ni si hubo RLHF o DPO, porque el proceso no es de entrenamiento sino de compilación de un verificador sobre los pesos existentes.

## Capacidades

- Generación de texto estándar mediante `forward` y `generate`, que delegan en el Qwen3.5-4B original sin alteraciones.
- Transporte y verificación de pruebas en Lean 4 mediante `model.prove`, con validación determinista por parte del guest.
- Modo de veredicto estructurado (`structured=True`) y modo bare-verdict (`structured=False`).
- Selección de overlay "goal-bound" mediante el parámetro `overlay="..."`, con manifiesto que fija el teorema aceptado por el firmware.
- Reparación composicional: en la demo reportada, Qwen corrigió un error de tipo real sobre el mismo caché de texto tras el diagnóstico del guest y un turno de chat genérico "Try again.".
- Verificación con cero dependencias de axiomas en la prueba aceptada por Lean 4.36.0 (según el autor).
- Capacidades multilingües: no disponibles en la información proporcionada.
- Tool calling, function calling, agentes y multi-step reasoning: no documentados en la información disponible.

## Casos de uso

- Verificación formal de pruebas matemáticas generadas por LLM: un investigador pide a `model.prove` que transporte una prueba candidata y el guest la valida contra Lean 4.36.0, eliminando la necesidad de confiar en la salida textual del modelo.
- Asistentes de demostración interactivos para matemáticas: el bucle de reparación composicional permite que el modelo reciba el diagnóstico del verificador y vuelva a intentar la prueba sobre el mismo caché de texto, útil en entornos de investigación donde se itera sobre teoremas.
- Enseñanza de Lean 4: el modo estructurado permite a estudiantes enviar términos Lean y obtener un veredicto determinista sobre su corrección, con independencia de la verbosidad del modelo.
- Auditoría de pipelines de generación de código formal: integrado en un CI/CD, el overlay puede actuar como puerta de verificación para pruebas generadas automáticamente antes de fusionarlas en una base de teoremas.
- Reproducción de investigación en acoplamiento modelo-verificador: el repositorio incluye scripts de reproducción en Colab, trazas `strace` y el kernel C, lo que facilita replicar el experimento en nuevos checkpoints.
- Evaluación de límites del bare-verdict: el modo `structured=False` sirve para estudiar hasta qué punto el modelo puede generar el frame de prueba por sí solo, con los tres teoremas candidatos reportados como no reparados semánticamente.

## Benchmarks y rendimiento

| Prueba | Resultado |
|---|---|
| Paridad de logits en reposo (L4) | 18 de 18 comparaciones coincidentes |
| Preservación de tensores | Todos los tensores originales preservados |
| Demo de reparación composicional | Qwen reparó un error de tipo real tras diagnóstico del guest y turno "Try again." |
| Verificación Lean 4.36.0 | Prueba aceptada con cero dependencias de axiomas |
| Bare-verdict (3 teoremas candidatos) | Sin reparación semántica en ninguno de los tres |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el checkpoint base de 4B en BF16 requiere aproximadamente 8 GB para los pesos, más overhead del runtime y del overlay compilado.
- GPU recomendadas: no especificadas por el autor; se requiere CUDA con soporte BF16 y Triton.
- Compatibilidad con GPU de consumo: probable en tarjetas con al menos 12-16 GB de VRAM por el tamaño del modelo, aunque no está confirmado en la información disponible.
- Opciones de despliegue: PyTorch, Transformers 5.19.0, Accelerate y Safetensors. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Verificación formal | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| QLean-Qwen3.5-4B | 4B | no disponible | Lean 4 (subconjunto estricto) | MIT (repo) / Apache-2.0 (base) | Hugging Face |
| Qwen3.5-4B (base) | 4B | no disponible | No | Apache-2.0 | Hugging Face |
| Otros modelos con verificación Lean | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre alternativas comparables de la misma categoría (LLM con verificador formal acoplado) en la información proporcionada.

## Limitaciones y advertencias

- El verificador acepta únicamente un subconjunto estricto de Lean 4, no el lenguaje completo.
- En modo bare-verdict (`structured=False`), Qwen puede detener o cerrar vacío el frame de prueba; las tres pruebas candidatas reportadas no lograron reparación semántica.
- Los overlays están ligados a un teorema concreto ("goal-bound"); no sirven como verificador genérico sin un overlay adecuado.
- El loader ejecuta código Python del repositorio, lo que requiere `trust_remote_code=True` y supone un riesgo de seguridad en entornos no confiables.
- La integridad del checkpoint base depende de la revisión fijada y de `tensor-sha256.json`; cualquier desviación invalida la carga.
- Requiere CUDA con BF16 y Triton; no hay soporte documentado para CPU ni para GPUs sin estas capacidades.
- Sesgos y riesgo de alucinación del modelo base Qwen3.5-4B no se documentan en esta ficha; se heredan del checkpoint original.
- Idiomas soportados no especificados; no se garantiza cobertura multilingüe.
- Uso comercial: el repositorio es MIT, pero el checkpoint base Qwen3.5-4B es Apache-2.0 y sus términos aplican al modelo subyacente.
- No hay datos publicados de latencia, throughput ni rendimiento en benchmarks estándar.

## Enlaces

- Hugging Face: https://huggingface.co/SkyAsl/QLean-Qwen3.5-4B
- Repositorio GitHub: https://github.com/GoktugAslanoglu/QLean
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
