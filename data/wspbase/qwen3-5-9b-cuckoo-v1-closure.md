# wspbase/qwen3.5-9b-cuckoo-v1-closure

## Resumen

Qwen3.5-9B-Cuckoo-v1-Closure es un parche de pesos (delta) publicado por wspbase sobre el modelo base Qwen/Qwen3.5-9B de Alibaba Cloud. No se trata de un modelo entrenado de forma convencional, sino de una edicion de pesos en espacio de pesos (weight-space programming) aplicada sin gradientes (zero-gradient) sobre un subconjunto muy reducido de columnas del modelo base. El autor es Igor M. Zhuk, que distribuye el artefacto a traves de la organizacion wspbase y lo documenta con dos articulos teoricos alojados en Hexagon y un DOI en Zenodo.

El parche modifica 114 columnas seleccionadas del tensor `mlp.down_proj.weight` en las capas L28 a L31 de la red SwiGLU, lo que supone 457.410 pesos efectivos en BF16 sobre los cientos de millones de parametros del modelo. El resto de pesos (capas L00 a L27, embeddings, lm_head, atencion, GatedDeltaNet y normalizaciones) permanecen bit a bit identicos al modelo base. La edicion se describe como una rotacion de columnas en circulo maximo que preserva la norma euclidiana de cada columna, con el objetivo declarado de mejorar el razonamiento sin alterar las capacidades base.

El artefacto es un fichero `.safetensors` de 1,87 MB con formato `wspflow-delta-safetensors-v2`, que debe aplicarse sobre una copia de Qwen/Qwen3.5-9B mediante la herramienta `wspflow`. Es relevante como ejemplo de tecnica de edicion de modelos de bajo coste computacional, aunque su licencia es estrictamente no comercial y su validacion independiente es practicamente inexistente en el momento de la publicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con atencion y capas GatedDeltaNet (heredada del modelo base Qwen3.5-9B); el parche actua sobre SwiGLU `mlp.down_proj.weight` |
| Parametros totales | 9B (modelo base Qwen/Qwen3.5-9B); el parche modifica 457.410 pesos BF16 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion proporcionada) |
| Longitud de contexto | 32K (citado en la evaluacion del autor con 530 tareas a 32K) |
| Tipos de cuantizacion | BF16 (pesos del parche y del modelo base); el autor referencia tambien pesos comprimidos en `.sph` de 4,45 GB |
| Idiomas soportados | no disponible |
| Licencia | Cuckoo Non-Commercial Research License v1.0 (uso no comercial); modelo base Apache 2.0 |
| Formato de pesos | `safetensors` (formato `wspflow-delta-safetensors-v2`); requiere aplicacion sobre el modelo base para obtener BF16 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B es un transformer de 9B parametros con atencion y capas GatedDeltaNet, segun se deduce de la model card. El parche Cuckoo v1 no entrena el modelo: aplica una edicion determinista en espacio de pesos sobre 114 columnas del tensor `mlp.down_proj.weight` de las capas L28 a L31. La distribucion por capas es 23 columnas en L28, 32 en L29, 46 en L30 y 13 en L31. La operacion consiste en rotaciones de columnas en circulo maximo que preservan la norma euclidiana individual de cada columna, descritas como "norm-preserving great-circle column rotations".

No hay datos de entrenamiento en el sentido habitual (tokens, composicion del dataset, RLHF/DPO). La model card no documenta ningun proceso de ajuste fino supervisado ni de alineacion. La verificacion reportada indica que 466.943 de 466.944 pesos editados coinciden a 0 ULP con el script de referencia `apply_bf16_patch.py`, y un escalar cercano a cero difiere hasta 2 ULP (max_abs_diff = 2,91e-11) por redondeo de delta aditivo en FP32. El parche pesa 1.871.688 bytes y lleva un `base_sha256` estampado por cada tensor afectado.

## Capacidades

- Generacion de texto y razonamiento: hereda las capacidades del modelo base Qwen3.5-9B; el parche pretende mejorar el razonamiento sin degradar el resto.
- Codigo y matematicas: no se documentan capacidades especificas adicionales mas alla de las del modelo base.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada para el parche; depende del modelo base.
- Soporte de agentes y razonamiento multi-paso: no documentado de forma especifica.
- Capacidades multilingues: no disponibles.
- Capacidad especial: el autor reporta mejoras en una evaluacion combinada de 530 tareas a 32K (89,4% frente a 87,7% del modelo base 16-bit) y en LongBench v2 (65,0% frente a 55% del base 16-bit). Estas cifras provienen unicamente del autor y no han sido replicadas de forma independiente.

## Casos de uso

- Investigacion en edicion de modelos: el artefacto sirve como caso de estudio reproducible de edicion de pesos sin gradientes sobre un subconjunto minimo de columnas, con verificacion ULP documentada.
- Evaluacion de tecnicas de weight-space programming: util para comparar la metodologia Cuckoo v1 frente a otras tecnicas de edicion (task arithmetic, model merging, LoRA) en entornos academicos.
- Experimentos de razonamiento de largo contexto: el autor reporta mejoras en tareas a 32K tokens, por lo que puede emplearse en pruebas controladas de razonamiento sobre documentos largos, siempre en ambito no comercial.
- Reproduccion de resultados: con `wspflow verify` y `wspflow apply` se puede reconstruir el modelo BF16 y contrastar las cifras del autor, lo que encaja en flujos de validacion cientifica.
- Analisis de preservacion de capacidades: dado que el 99,99% de los pesos quedan intactos, es adecuado para estudiar como ediciones locales en capas altas afectan al comportamiento global.
- Docencia y formacion: ejemplo practico de parcheo de modelos y de verificacion de integridad de artefactos (SHA-256, ULP) en cursos de IA open source.
- No se recomienda su uso en produccion comercial: la licencia lo prohibe expresamente y no hay garantias de robustez ni validacion externa.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen de la model card del autor y no han sido verificados de forma independiente.

| Benchmark | Cuckoo v1 (parche) | Qwen3.5-9B base 16-bit |
|---|---|---|
| Cuckoo v1 combinado (530 tareas, 32K) | 89,4% | 87,7% |
| LongBench v2 | 65,0% | 55% |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estandar en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: al aplicarse sobre Qwen3.5-9B en BF16, se requiere el mismo espacio que el modelo base, aproximadamente 18 GB de VRAM en BF16; en cuantizacion de 8 bits, en torno a 9-10 GB; en 4 bits, alrededor de 5-6 GB (estimaciones orientativas, no confirmadas en la informacion).
- GPU recomendadas: A100 40/80 GB, H100, L40S para BF16; RTX 4090 (24 GB) suficiente para BF16 del modelo de 9B.
- Cabe en GPU de consumo: si, en RTX 4090 y en GPUs con 16 GB o mas si se cuantiza; en 8 GB solo con cuantizacion agresiva.
- Opciones de despliegue: el flujo documentado es `wspflow` para verificar y aplicar el parche; una vez reconstruido el modelo BF16, puede servirse con vLLM, TGI, llama.cpp u Ollama si se convierte a los formatos correspondientes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-9B-Cuckoo-v1-Closure | 9B (parche de 457.410 pesos) | 32K | Edicion de pesos zero-gradient | Cuckoo Non-Commercial v1.0 | Hugging Face (wspbase) |
| Qwen/Qwen3.5-9B | 9B | 32K | Modelo base preentrenado | Apache 2.0 | Hugging Face (Qwen) |
| Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo | 9B | 32K | Pesos comprimidos `.sph` (4,45 GB) | no disponible | Hugging Face (Nondual-Observer) |

No se dispone de datos de benchmarks comparables con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia estrictamente no comercial: Cuckoo Non-Commercial Research License v1.0, solo para investigacion y evaluacion personal; no se concede licencia de patente para uso comercial.
- Validacion independiente inexistente: las mejoras reportadas (89,4% frente a 87,7% en 530 tareas; 65,0% frente a 55% en LongBench v2) provienen unicamente del autor y no han sido replicadas.
- Artefacto dependiente del modelo base: no es un modelo autonomo; requiere aplicar el parche sobre Qwen/Qwen3.5-9B con la herramienta `wspflow` y verificar el `base_sha256`.
- Cobertura limitada: solo se editan 114 columnas en L28-L31; cualquier mejora observada es local y puede no generalizar a otras tareas.
- Riesgo de alucinacion: no evaluado en la informacion disponible; se hereda el comportamiento del modelo base.
- Idiomas: no documentados; se desconoce el soporte multilingue real del parche.
- Sesgos: no documentados; se heredan los del modelo base.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin adopcion ni validacion por parte de la comunidad.
- Fecha de creacion (2026-12-11) y referencias a articulos con identificadores Hexagon (2612.00140, 2612.00141): conviene verificar la vigencia y el estado de revision de dichos articulos antes de citarlos.

## Enlaces

- Hugging Face del parche: https://huggingface.co/wspbase/qwen3.5-9b-cuckoo-v1-closure
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Repositorio GitHub: https://github.com/Nondual-Observer/cuckoo-v1
- Pesos comprimidos `.sph`: https://huggingface.co/Nondual-Observer/Qwen3.5-9B-DOT-Cuckoo
- Paper 1 (DOI Zenodo): https://doi.org/10.5281/zenodo.24706353
- Teoria DOT Parte I: https://hexagonmath.org/abs/2612.00140v1
- Teoria DOT Parte II: https://hexagonmath.org/abs/2612.00141v1
- DOI adicional: https://doi.org/10.5281/zenodo.23481643
- ORCID del autor: https://orcid.org/0009-0003-1670-8388
