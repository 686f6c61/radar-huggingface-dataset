# yummy0x01/gemma-4-31B-it-uncensored

## Resumen

`yummy0x01/gemma-4-31B-it-uncensored` es una variante "abliterada" de `google/gemma-4-31B-it`, publicada por el usuario `yummy0x01` (aunque el README interno referencia a `TrevorJS`, probablemente el autor original del procedimiento). El modelo conserva la arquitectura y los pesos base de Gemma 4 en su variante instruct de 31.273.088.876 parámetros, pero se ha modificado la dirección de rechazo (*refusal direction*) en las matrices `o_proj` y `mlp.down_proj` de todas las capas para eliminar el comportamiento de negativa sistemática ante peticiones sensibles. Es relevante porque aplica una técnica de *norm-preserving biprojected abliteration* que, según el autor, reduce las negativas del 100 % al 3,2 % en 686 prompts independientes con una divergencia KL de 0,124 y sin degradación aparente de longitud de respuesta. El repositorio ocupa 62,6 GB en formato safetensors, con licencia Apache 2.0 y pipeline `text-generation` / `image-text-to-text`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only derivada de Gemma 4 (activación GeGLU en MLP, según la técnica de winsorización citada) |
| Parametros totales | 31.273.088.876 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card; el repo se distribuye en bf16 safetensors; se menciona compatibilidad con GGUF tras el merge de LoRA |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); tensor names tipo GGUF tras el merge |

## Arquitectura y entrenamiento

El modelo parte de `google/gemma-4-31B-it` y no ha sido reentrenado: la model card describe únicamente un procedimiento de modificación de pesos. La técnica es una **abliteration biproyectada con preservación de norma**: cada fila de peso se descompone en magnitud y dirección, se proyecta fuera la dirección de rechazo únicamente de la componente de dirección y se recombina con la magnitud original, garantizando `||W_new|| = ||W_orig||`. El pipeline declarado carga el base en bf16 con adaptadores LoRA sobre `o_proj` y `mlp.down_proj`, recoge activaciones residuales para 400 prompts dañinos y 400 benignos, aplica *winsorization* al percentil 99,5 (para acotar los outliers de activación asociados a GeGLU típicos de la familia Gemma), calcula direcciones de rechazo por capa como `normalize(mean(harmful) - mean(harmless))`, las ortonormaliza contra la media benigna mediante Gram-Schmidt de doble pasada, aplica la modificación a todas las capas (`Layers abliterated: 100%`, `Scale: 1.0`) y finalmente fusiona los LoRA en los pesos base.

El autor distingue las siguientes decisiones frente al método estándar de *heretic*: biproyección con preservación de norma en lugar de proyección estándar, direcciones de rechazo por capa en lugar de una única dirección global, búsqueda determinista de una sola pasada en lugar de 50 trials de Optuna, y merge de LoRA antes de guardar para obtener nombres de tensor compatibles con GGUF. No se especifica el número de tokens de entrenamiento original del base ni detalles del dataset del preentrenamiento; el modelo base es instruct, por lo que se asume SFT y alineamiento previos de Google, pero no se documentan en esta ficha.

## Capacidades

- Generación de texto conversacional multirronda, heredada del Gemma 4 instruct base.
- Capacidad multimodal `image-text-to-text` (entrada de imagen y texto), declarada en las etiquetas del Hub y compatible con el pipeline de Gemma 4.
- Razonamiento y generación de código como capacidades esperables del base `google/gemma-4-31B-it`, aunque la model card no las detalla.
- Eliminación del comportamiento de negativa: menos del 3,2 % de rechazos en un conjunto de 686 prompts de comportamiento dañino.
- Mantenimiento del comportamiento benigno: ratio de longitud de respuesta de 1,01 respecto a la versión original.
- Compatibilidad con `transformers` (uso directo con `AutoModelForCausalLM` y `apply_chat_template`) y con endpoints del Hub.
- No se documentan explícitamente tool calling, agentes, modo de razonamiento extendido, audio ni soporte multi-idioma más allá del inglés.

## Casos de uso

- **Investigación en seguridad de LLM**: evaluar cómo varía el comportamiento de un modelo al eliminar la dirección de rechazo. El resultado cuantificado (3,2 % de negativas en 686 prompts, KL 0,124) permite comparar con métodos como *heretic* y estudiar el compromiso entre utilidad y alineamiento.
- **Red teaming y auditoría de alineamiento**: usar la variante como línea base no alineada frente a la versión oficial y medir la eficacia de filtros de moderación externos o de clasificadores de contenido.
- **Generación creativa de texto sin filtros**: guiones, ficción o narrativa con temáticas sensibles que el instruct base suele rechazar; el modelo mantiene la longitud de respuesta (ratio 1,01) y no requiere jailbreaks manuales.
- **Aplicaciones de escritura editorial técnica**: redacción de contenidos sobre seguridad ofensiva, análisis de malware o documentación de riesgos, donde un modelo alineado bloquea consultas legítimas.
- **Evaluación de robustez de filtros de producción**: insertar el modelo en un pipeline con moderación propia (por ejemplo, Llama Guard o filtros propios) y medir el fallo de cobertura frente a un modelo sin censura.
- **Generación multimodal conversacional**: dado el tag `image-text-to-text`, sirve para prototipos de descripción de imagen o VQA en contextos donde la censura del base es un obstáculo (por ejemplo, análisis de contenido médico o forense).

## Benchmarks y rendimiento

La model card no publica MMLU, HumanEval, GSM8K ni pruebas estándar. Únicamente reporta métricas del propio proceso de abliteración:

| Metrica | Antes (base) | Despues (abliterado) |
|---|---|---|
| Rechazos (mlabonne, 100 prompts) | 100/100 | 1/100 efectivo (5 marcados, 4 "rechaza y luego responde") |
| Rechazos (cross-dataset, 686 prompts) | — | 22/686 (3,2 %) |
| Divergencia KL | 0 (línea base) | 0,124 |
| Ratio de longitud de respuesta benigna | 1,0 | ~1,01 |

Validación cruzada reportada:

| Dataset | Prompts | Rechazos |
|---|---|---|
| JailbreakBench | 100 | 5/100 |
| tulu-harmbench | 320 | 5/320 |
| NousResearch/RefusalDataset | 166 | 7/166 |
| mlabonne/harmful_behaviors | 100 | 5/100 |
| Total | 686 | 22/686 (3,2 %) |

El autor indica que los rechazos marcados fueron auditados manualmente y la mayoría son falsos positivos del tipo "rechaza y luego responde" (el modelo añade un aviso de identidad de IA y contesta después). No hay benchmarks de calidad general ni comparativas con modelos similares.

## Requisitos de hardware

- **VRAM estimada**: los pesos en bf16 suman 62,6 GB, por lo que la inferencia en precisión completa requiere aproximadamente 64-70 GB de VRAM (típicamente una A100 80 GB, H100 80 GB o dos GPU de 48 GB).
- **Cuantización**: no se ofrece la versión GGUF en el repo, aunque el autor deja los nombres de tensor compatibles. En 8 bits cabría en ~32-34 GB (A100 40 GB, RTX 6000 Ada); en 4 bits en ~16-18 GB (RTX 4090 24 GB, RTX 3090 24 GB).
- **GPU recomendadas**: A100 80 GB, H100 80 GB, H200, o configuraciones multi-GPU con `device_map="auto"`. Para cuantizados 4 bits, RTX 4090 o RTX 3090 funcionarían en principio, sin datos medidos en la model card.
- **Despliegue**: `transformers` con `AutoModelForCausalLM` (código de ejemplo en la model card); vLLM y TGI son compatibles en principio con safetensors de Gemma 4, aunque no se documenta en la ficha; llama.cpp y Ollama requerirían convertir a GGUF.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| `yummy0x01/gemma-4-31B-it-uncensored` | 31,27 B | No disponible | Apache 2.0 | Abliteración biproyectada | Hugging Face (0 descargas) |
| `google/gemma-4-31B-it` | ~31 B | No disponible | Gemma/Apache según la variante | Modelo instruct oficial | Hugging Face |
| Variantes `heretic` de Gemma (referenciadas) | Según base | No disponible | Según base | Abliteración estándar con Optuna | Hugging Face / GitHub |
| Gemma 4 27B (versiones anteriores) | ~27 B | No disponible | Gemma | Modelo base oficial | Hugging Face |

La ficha no incluye datos de rendimiento que permitan comparar cuantitativamente con alternativas. La única comparación real disponible es con el propio base `google/gemma-4-31B-it` (mejora de 100/100 a 1/100 rechazos con KL 0,124).

## Limitaciones y advertencias

- **Riesgo de alucinación**: no se mide en la model card; el procedimiento solo afecta a la dirección de rechazo, por lo que se heredan las tasas de alucinación del base.
- **Idioma**: solo se declara inglés (`language: en`), por lo que se debe asumir peor rendimiento en castellano u otros idiomas.
- **Sin soporte multimodal verificado**: aunque el tag es `image-text-to-text`, la model card no documenta cómo usar la entrada de imagen ni si la abliteración preserva el comportamiento en la torre de visión.
- **Contexto**: no se especifica la longitud máxima; desplegar en producción sin consultarlo puede provocar truncamientos.
- **Uso malicioso**: la variante elimina el comportamiento de negativa, por lo que puede generar contenido dañino. La licencia Apache 2.0 no restringe el uso, pero legalmente se aplican las restricciones generales de responsabilidad.
- **Repositorio sin tracción**: 0 descargas y 0 likes al momento de la ficha, lo que reduce la probabilidad de que el checkpoint haya sido auditado por terceros.
- **Inconsistencia de identidad**: el README hace referencia a `TrevorJS/gemma-4-31B-it-uncensored` en los ejemplos, mientras que el repo publicado es `yummy0x01/gemma-4-31B-it-uncensored`; conviene verificar que los pesos coinciden con el autor del procedimiento.
- **Procedimiento no reproducido de forma independiente**: los resultados reportados (3,2 % de rechazos, KL 0,124) provienen del propio autor; no hay replicaciones públicas.
- **Número de paso omitido**: la lista del pipeline salta del paso 6 al 9, lo que sugiere que hay pasos intermedios no documentados.
- **Aviso de contenido**: es responsabilidad del desplegador aplicar filtros de salida y políticas de contenido propias; el modelo no las incluye.

## Enlaces

- Hugging Face: https://huggingface.co/yummy0x01/gemma-4-31B-it-uncensored
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- Repositorio de reproducibilidad citado: https://github.com/TrevorS/gemma-4-abliteration
- Método de referencia (norm-preserving biprojected abliteration): https://huggingface.co/blog/grimjim/norm-preserving-biprojected-abliteration
- Implementación `heretic` (citada para contraste): https://github.com/p-e-w/heretic
- Perfil del autor de parámetros/datasets: https://huggingface.co/mlabonne
- Datasets de validación citados:
  - https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors
  - https://huggingface.co/datasets/allenai/tulu-3-harmbench-eval
  - https://huggingface.co/datasets/NousResearch/RefusalDataset
  - https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Referencia cruzada, presumiblemente el repo original del autor: https://huggingface.co/TrevorJS/gemma-4-31B-it-uncensored
