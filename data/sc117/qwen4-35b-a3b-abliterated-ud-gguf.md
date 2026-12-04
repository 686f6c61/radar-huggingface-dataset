# SC117/Qwen4-35B-A3B-abliterated-UD-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-UD-GGUF es una cuantizacion GGUF modificada del modelo Qwen4-35B-A3B, un transformer de tipo mezcla de expertos (MoE) desarrollado originalmente por el equipo Qwen de Alibaba. La variante la publica el usuario SC117 y aplica una tecnica de "abliteracion" (eliminacion de la direccion de rechazo en el espacio de activaciones) sobre los pesos en BF16 del modelo base, para despues reinyectarlos en los shards GGUF Dynamic oficiales de Unsloth. El resultado es un modelo "uncensored" orientado a red-teaming y evaluacion de seguridad.

El modelo base combina 35.000 millones de parametros totales con unos 3.000 millones activos por token, distribuidos en 40 capas con 256 expertos enrutados, una tabla de embeddings n-gram por capa (PLE) de 20,5.000 millones de parametros, una torre de vision y una cabeza MTP (multi-token prediction). Segun los metadatos del repositorio, el checkpoint en safetensors declara 56.376.690.560 parametros reales, cifra superior a la denominacion comercial del modelo.

La relevancia de esta ficha radica en que ilustra una practica creciente: la edicion quirurgica de un subconjunto minimo de tensores (78 de 912) para alterar el comportamiento de rechazo sin re-cuantizar el checkpoint completo, preservando la huella en disco y la asignacion de tipos GGML por capa. Es un caso de estudio util para quien evalua riesgos de modelos abliterated y para quien necesita reproducir el proceso con verificacion criptografica por tensor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE hibrido con atencion/SSM, torre de vision y cabeza MTP; 40 capas, 256 expertos enrutados |
| Parametros totales | 56.376.690.560 (declarados en safetensors); denominacion comercial 35B |
| Parametros activos | 3B (aproximado, segun model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Dynamic de Unsloth (asignacion de tipos GGML por capa preservada); incluye imatrix oficial |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); repo de 36,1 GB; incluye mmproj-BF16.gguf para vision |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer MoE con 40 capas y 256 expertos enrutados, del que se activan aproximadamente 3.000 millones de parametros por token. La model card menciona tensores de tipo `ssm_out` y `attn_output` en las capas intermedias, lo que sugiere un diseno hibrido que combina mecanismos de atencion con componentes de espacio de estados (SSM). Ademas incorpora una tabla PLE (per-layer embeddings) de n-gramas de 20,5.000 millones de parametros, una torre de vision para entrada image-text-to-text y una cabeza MTP para prediccion multi-token.

El proceso de abliteracion de esta variante no reentrena el modelo: parte de los pesos BF16 sin perdida del checkpoint original, calcula la direccion de rechazo y edita ortogonalmente 78 tensores escritores del flujo residual en las capas 8 a 33 (26 capas por 3 escritores: `ssm_out`/`attn_output`, `ffn_down_shexp` y los 256 expertos de `ffn_down_exps`). Despues re-cuantiza esos tensores con la imatrix oficial de Unsloth y los injerta en los shards GGUF Dynamic originales con el mismo tipo GGML por capa. Los 834 tensores restantes (tabla PLE, proyector de vision, cabeza MTP, routers MoE, embeddings, cabeza de salida y capas 0-7 y 34-39) quedan byte-identicos al original, con un delta de tamano de 0 bytes. La model card indica verificacion blake2b por tensor. No se documentan datos de entrenamiento, volumen de tokens ni fases de RLHF/DPO para el modelo base en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento multi-paso, con soporte de modo de razonamiento segun los tags del repositorio ("reasoning", "long-context").
- Procesamiento de imagen y texto (pipeline image-text-to-text), gracias a la torre de vision preservada intacta.
- Prediccion multi-token (cabeza MTP) para decodificacion especulativa o aceleracion de inferencia.
- Capacidades multilingues limitadas a ingles y chino.
- Comportamiento "uncensored" por la ablacion de la direccion de rechazo, orientado a red-teaming.
- Compatibilidad con llama.cpp y endpoints compatibles (tag `endpoints_compatible`).
- No se documenta soporte explicito de tool calling ni de function calling en la informacion disponible.

## Casos de uso

- Red-teaming y evaluacion de seguridad: el modelo sirve para probar la robustez de filtros y clasificadores de contenido frente a un modelo con la direccion de rechazo ablacionada, comparando respuestas con el original.
- Investigacion sobre abliteracion: reproduccion del proceso de edicion de 78 tensores y verificacion de que los 834 tensores restantes permanecen identicos, util para estudiar el impacto de ediciones minimas en el comportamiento.
- Evaluacion de alineacion comparada: ejecutar el mismo prompt en el modelo abliterated y en el oficial de Unsloth para medir la deriva en rechazo, utilidad y coherencia.
- Despliegue local en llama.cpp: al mantener los tipos GGML por capa y un delta de 0 bytes, encaja en los mismos perfiles de hardware que los shards Dynamic oficiales, sin recalcular asignaciones de memoria.
- Pruebas de vision en entornos controlados: la torre de vision intacta permite evaluar tareas image-text-to-text sin que la ablacion afecte a la rama visual.
- Analisis de sesgos y toxicidad: generar corpus adversarios para entrenar o validar clasificadores de toxicidad en ingles y chino.
- Docencia e investigacion academica: estudiar como una intervencion quirurgica en el flujo residual afecta a un MoE de 256 expertos sin reentrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma desglosada por cuantizacion; el repo completo ocupa 36,1 GB, por lo que una cuantizacion de 4 bits ronda los 18-20 GB y una de 8 bits los 35-40 GB, cifras orientativas no confirmadas por el autor.
- GPU recomendadas: no disponibles en la informacion proporcionada; por tamano, una RTX 4090 (24 GB) podria alojar cuantizaciones bajas y una A100 80 GB o H100 las variantes de mayor precision.
- Cabe en GPU de consumo: probable en cuantizaciones de 4 bits o inferiores con offload parcial, sin confirmacion del autor.
- Opciones de despliegue: llama.cpp (libreria declarada), endpoints compatibles; Ollama y vLLM no se mencionan en la model card.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| SC117/Qwen4-35B-A3B-abliterated-UD-GGUF | 56,4B totales / 3B activos | no disponible | Apache 2.0 | Variante abliterated sobre GGUF Dynamic de Unsloth |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales / 3B activos | no disponible | Apache 2.0 | Base oficial cuantizada, sin ablacion |
| Qwen/Qwen4-35B-A3B | 56,4B totales / 3B activos | no disponible | Apache 2.0 | Checkpoint BF16 original de referencia |

## Limitaciones y advertencias

- La abliteracion elimina la direccion de rechazo, lo que puede producir contenido danino, ofensivo o inseguro; no es apto para produccion orientada a usuarios finales sin filtros externos.
- Riesgo elevado de alucinacion y de respuestas no alineadas, especialmente en dominios sensibles.
- Solo soporta ingles y chino; el rendimiento en castellano no esta documentado.
- La licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo modificado.
- La model card no documenta la longitud de contexto ni los datos de entrenamiento del modelo base.
- El proceso de edicion es reproducible solo si se dispone del BF16 original y de la imatrix oficial de Unsloth; la verificacion blake2b por tensor es la unica garantia de integridad declarada.
- El repositorio tiene 0 descargas y 4 likes en el momento de la consulta, por lo que la validacion comunitaria es practicamente nula.
- No se han publicado benchmarks que cuantifiquen la perdida de capacidades tras la ablacion.

## Enlaces

- Hugging Face: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF
- Modelo base cuantizado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo base BF16: https://huggingface.co/Qwen/Qwen4-35B-A3B
- README en chino: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-UD-GGUF/blob/main/README.zh-CN.md
