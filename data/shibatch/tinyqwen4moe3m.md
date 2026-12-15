# shibatch/tinyqwen4moe3m

## Resumen

Tiny Qwen4 moe with MTP es un modelo de generacion de texto de muy pequeno tamano entrenado desde inicializacion aleatoria por el usuario shibatch, no un checkpoint oficial de Qwen. Se trata de un experimento de continuacion de historias en ingles sobre el dataset TinyStories, con 2.966.264 parametros en el backbone y un drafter NextN de 797.696 parametros para decodificacion especulativa (MTP). El modelo se distribuye en formato transformers (safetensors) y GGUF, con licencia MIT.

La arquitectura combina Gated DeltaNet con puertas de salida sigmoideas, Qwen Sparse Attention y cuatro flujos residuales con puertas, junto con un esquema MoE de ocho expertos enrutados (top-2) mas un experto compartido. Se entreno sobre el split completo de entrenamiento de TinyStories (2.119.489 filas, 154.107 actualizaciones) durante una epoca, con una ventana de contexto de 512 tokens. Su relevancia es fundamentalmente experimental: sirve para validar tecnicas de arquitectura MoE, atencion dispersa y MTP en un modelo diminuto y reproducible, no para aplicaciones de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Gated DeltaNet, Qwen Sparse Attention, MoE (8 expertos enrutados top-2 + 1 experto compartido) y 4 flujos residuales con puertas |
| Parametros totales | 2.966.264 (backbone) + 797.696 (drafter NextN/MTP) |
| Parametros activos | no disponible |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | F16 (GGUF); no se documentan otras |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (transformers) y GGUF |

## Arquitectura y entrenamiento

El backbone emplea Gated DeltaNet con puertas de salida sigmoideas, Qwen Sparse Attention (QSA) y cuatro flujos residuales con puertas. La capa MoE dispone de ocho expertos enrutados con seleccion top-2 y un experto compartido. Esta variante compacta omite la tabla n-gram PLE del modelo de produccion. El presupuesto de tokens de QSA cubre la totalidad del contexto de 512 tokens en esta prueba de contexto corto, por lo que no se evalua la calidad de atencion dispersa en contextos largos.

Se entreno desde inicializacion aleatoria sobre el split completo de entrenamiento de TinyStories: 2.119.489 filas y 154.107 actualizaciones durante una epoca. No se documenta el uso de RLHF ni DPO. Incluye un drafter NextN (MTP) de 797.696 parametros para decodificacion especulativa; en cinco pruebas greedy con llama.cpp se aceptaron 177 de 403 tokens de borrador (43,9%) y las secuencias greedy fueron identicas con MTP activado y desactivado. La perdida AR en held-out fue de 1,412 (perplejidad 4,10).

## Capacidades

- Generacion de texto y continuacion de historias cortas en ingles.
- Razonamiento y matematicas: no disponible (no es un modelo instruction-tuned).
- Generacion de codigo: no disponible.
- Vision o audio: no soportado (modelo solo de texto).
- Tool calling / function calling: no soportado.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Decodificacion especulativa mediante MTP (drafter NextN) en el formato GGUF con llama-server.
- No dispone de modo de razonamiento ni etiquetas think.

## Casos de uso

- Validacion de arquitecturas MoE compactas: sirve como banco de pruebas reproducible para estudiar el comportamiento de ocho expertos top-2 mas experto compartido en un modelo de pocos millones de parametros.
- Investigacion de decodificacion especulativa MTP: el drafter NextN y los datos de aceptacion (43,9% de tokens de borrador aceptados en pruebas greedy) permiten medir el impacto de MTP en pipelines de llama.cpp.
- Pruebas de Qwen Sparse Attention en contexto corto: con 512 tokens de ventana, es adecuado para experimentos controlados de atencion dispersa antes de escalar a modelos mayores.
- Generacion de continuaciones de historias infantiles en ingles: el modelo esta entrenado especificamente sobre TinyStories, por lo que puede producir continuaciones coherentes de prompts narrativos simples mediante el endpoint `/completion`.
- Verificacion de paridad entre formatos: la model card incluye `parity.json` para comprobar la equivalencia entre los pesos de Hugging Face y GGUF, util en procesos de conversion y empaquetado.
- Educacion y demostraciones: su tamano minimo permite ejecutarlo en CPU o GPU de gama baja para ilustrar conceptos de MoE, Gated DeltaNet y decodificacion especulativa sin infraestructura significativa.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. Los unicos datos de rendimiento reportados son:

| Metrica | Valor |
|---|---|
| Perdida AR en held-out | 1,412 |
| Perplejidad en held-out | 4,10 |
| Tokens de borrador aceptados (MTP, 5 pruebas greedy) | 177/403 (43,9%) |
| Consistencia greedy con MTP on/off | Identica en las pruebas realizadas |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; por el tamano del repo (0,0 GB) y los parametros (~3,8 M en total), el modelo cabe holgadamente en cualquier GPU consumer e incluso en CPU.
- GPU recomendadas: cualquier GPU consumer (RTX 4090, RTX 3060, etc.) o incluso ejecucion en CPU; no requiere aceleradores de datacenter como A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier modelo.
- Opciones de despliegue: transformers (generacion estandar con `example_generate.py`), llama.cpp/llama-server con GGUF y MTP (`--spec-type draft-mtp --spec-draft-n-max 3 -c 512`), y teoricamente Ollama o vLLM aunque no se documentan.
- Latencia y throughput estimados: no disponible; la model card advierte que la prueba de MTP verifica el uso del drafter, no garantiza una mejora de velocidad.

## Comparativa con modelos similares

No se dispone de datos comparativos con otros modelos en la informacion proporcionada. Como referencia cualitativa, se trata de un modelo de ~3,8 M de parametros (backbone + drafter) entrenado sobre TinyStories, una categoria donde existen otros experimentos similares de escala diminuta, pero no se aportan cifras de parametros, contexto, rendimiento ni licencia de esos modelos en la informacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Tiny Qwen4 moe with MTP | 2.966.264 (backbone) + 797.696 (drafter) | 512 | MIT | Hugging Face (safetensors, GGUF) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No es un checkpoint oficial de Qwen ni un modelo instruction-tuned; no debe usarse como sustituto de Qwen en produccion.
- Entrenado exclusivamente en ingles y sobre TinyStories, por lo que su dominio es muy limitado (historias infantiles cortas) y no generaliza a otras tareas.
- Ventana de contexto de solo 512 tokens; no se evalua la calidad de atencion dispersa en contextos largos.
- Riesgo elevado de alucinacion y de respuestas incoherentes fuera del dominio de entrenamiento.
- No soporta tool calling, agentes, vision ni audio.
- La licencia MIT permite uso comercial, pero el modelo no esta disenado ni validado para aplicaciones comerciales reales.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica ausencia de validacion por parte de la comunidad.
- La comprobacion de MTP verifica el uso del drafter, no garantiza una mejora de velocidad; la revision de llama.cpp probada es `b74d39007538b9785dba36efee303149a0acb4f6`.
- Los parametros se reportan como no verificados en el recuento de Hugging Face; no se deben inferir tamanos de pesos ni VRAM a partir de ese dato.

## Enlaces

- Hugging Face: https://huggingface.co/shibatch/tinyqwen4moe3m
- Dataset TinyStories: https://huggingface.co/datasets/roneneldan/TinyStories
- Archivos de referencia en el repo: `samples.json`, `training.json`, `parity.json`, `validation.json`, `example_generate.py`, `requirements.txt`
- Revision de llama.cpp probada: commit `b74d39007538b9785dba36efee303149a0acb4f6` (no se proporciona URL en la informacion disponible)
