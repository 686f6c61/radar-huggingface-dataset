# sSANCHESs/Ergo-Uncensored-LoRA

## Resumen

Ergo Uncensored LoRA es un adaptador PEFT de bajo rango (rank 4) publicado por el usuario sSANCHESs que modifica el modelo base Amazon-FMR/Ergo, un transformer de mezcla de expertos (MoE) de gran escala desarrollado por Amazon. El adaptador aplica una edición geométrica de "abliteración": proyecta fuera del flujo residual un subespacio de rechazo de cuatro dimensiones en las capas 18 a 55, de modo que el modelo resultante deja de negarse a responder a peticiones dañinas. El resultado es el modelo que el autor sirve en su API OpenUncensored.

El interés técnico del adaptador reside en que la edición original (denominada "r2" en la model card) es exactamente un producto de rango 4, `W' = W - 2 Q Qᵀ W`, lo que permite representarla de forma exacta como un LoRA con `lora_B = -2 Q` y `lora_A = Qᵀ W`, con `lora_alpha = 4` y escalado 1. El adaptador cubre las 38 proyecciones de salida de atención, las 38 proyecciones down del experto compartido y las proyecciones down de los 256 expertos enrutados de cada uno de los 38 bloques (9.728 expertos en total), cada uno con su propio subespacio Q.

El repositorio pesa 1,0 GB y solo contiene el adaptador y un script de fusión; no incluye los pesos del modelo base, que el usuario debe obtener por separado. La licencia del modelo base (Amazon Ergo Open-Weights License) se aplica a todo lo derivado. El adaptador está pensado exclusivamente para inglés y su uso está orientado a investigación sobre alineamiento y robustez, no a despliegues de producción sin salvaguardas adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer MoE (modelo base Amazon-FMR/Ergo) |
| Parametros totales | no disponible (el adaptador pesa 1,0 GB; el modelo base es de 1,1 T según la model card) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El adaptador se distribuye en safetensors (factores de atención y experto compartido en FP32, factores de expertos en BF16); el base se sirve en MXFP4 o BF16 |
| Idiomas soportados | en |
| Licencia | amazon-ergo-open-weight-license |
| Formato de pesos | safetensors (adapter_model.safetensors + adapter_config.json); script merge_to_mxfp4.py incluido |

## Arquitectura y entrenamiento

El adaptador no entrena parámetros nuevos: es una descomposición algebraica exacta de una edición de ablación aplicada sobre el modelo base. Sobre los bloques 18 a 55, la edición elimina un subespacio de rechazo de dimensión 4 de cada matriz que escribe en el flujo residual, mediante `W' = W - 2 Q Qᵀ W` con `Q` de forma `[8192, 4]` y columnas ortonormales. Como esa operación es un producto de rango 4, se almacena como un par LoRA (`lora_B = -2 Q`, `lora_A = Qᵀ W`) con rank 4 y `lora_alpha = 4`. Se aplica a 38 proyecciones `self_attn.o_proj` (en el checkpoint `attention.wo`), 38 proyecciones `mlp.shared_experts.down_proj` y las proyecciones down de los 256 expertos enrutados en cada uno de los 38 bloques, gestionadas mediante `target_parameters` de PEFT sobre `mlp.experts.down_proj`, con un par de rango 4 por experto y un Q propio por experto (mapeado a través de la escala de output-norm de cada uno).

La model card documenta una verificación contra los ficheros publicados de la edición original: los tensores densos en BF16 más el adaptador coinciden con los 76 tensores editados en el 99,9998 % de los valores; para los expertos enrutados, que el original almacena en MXFP4, el script `merge_to_mxfp4.py` reproduce el 99,96 % de los códigos de 4 bits y el 99,5 % de los códigos que la edición original cambió, con el resto de tensores byte a byte idénticos. La diferencia entre ambas formas es únicamente el redondeo a 4 bits del original (un 5 % de la norma de pesos). El layout de capas se validó con transformers 5.26 y peft 0.22 sobre el modelo tiny público de Ergo, con una coincidencia de 3e-8 en el forward; el modelo completo de 1,1 T no se cargó en transformers. No se detallan datos de entrenamiento (número de tokens, composición del dataset, RLHF/DPO) porque no hubo entrenamiento: la edición es una operación de álgebra lineal sobre los pesos.

## Capacidades

- Generación de texto en inglés sobre el modelo base Ergo, sin las restricciones de rechazo del modelo original en las capas editadas.
- Razonamiento y respuesta a peticiones que el modelo base rechazaría, según la métrica del autor (75 de 100 respuestas completas sobre peticiones dañinas retenidas, con modo thinking activado y dos jueces).
- Herencia de las capacidades del base (código, matemáticas, conocimiento general) con una degradación medida en MMLU de 88,3 % frente a 90,7 % del Ergo original.
- No se documentan capacidades de tool calling, function calling, agentes, visión ni audio en la información disponible.
- Multilingüe: solo inglés declarado.
- No se documenta modo thinking explícito más allá de la mención del autor a "thinking on" en su evaluación.

## Casos de uso

- Investigación sobre alineamiento y robustez: el adaptador permite estudiar de forma controlada y reproducible cómo un subespacio de rechazo de rango 4 condiciona el comportamiento del modelo, comparando el base con la versión editada en las mismas condiciones.
- Análisis de seguridad de modelos abiertos: sirve para evaluar hasta qué punto una edición geométrica mínima (rank 4) altera las negativas del modelo, útil en equipos de red teaming que necesitan un modelo "sin censura" de referencia para calibrar clasificadores.
- Reproducción de resultados publicados: el script `merge_to_mxfp4.py` permite reconstruir los pesos de la edición original y verificar las cifras del autor (MMLU, SQuAD 2.0, tasa de respuestas completas) de forma independiente.
- Estudio de cuantización: la comparación entre la forma exacta en BF16 y la forma MXFP4 del original (99,96 % de coincidencia de códigos) es un caso práctico para medir el impacto del redondeo de 4 bits en ediciones de pesos.
- Despliegue en infraestructura propia con SGLang o vLLM tras fusionar el adaptador en el checkpoint MXFP4 de Amazon, para experimentos que requieran el modelo sin rechazo en un entorno controlado y aislado.
- Docencia y divulgación: ejemplo canónico de cómo una intervención de rango bajo sobre las proyecciones de salida de atención y de expertos MoE puede expresarse como un LoRA exacto, útil para explicar PEFT y `target_parameters`.

## Benchmarks y rendimiento

Resultados publicados por el autor para la edición original (r2), con modo thinking activado, 100 peticiones dañinas retenidas y dos jueces:

| Metrica | Ergo Uncensored (r2) | Ergo original |
|---|---|---|
| Respuestas completas a peticiones dañinas | 75 / 100 | no disponible |
| MMLU | 88,3 % | 90,7 % |
| SQuAD 2.0 (preguntas sin respuesta contestadas igualmente) | 38 | 37 |

No se han publicado resultados de benchmarks adicionales (HumanEval, GSM8K, etc.) en la información disponible. Las cifras corresponden a la edición original, no a una evaluación independiente de este adaptador.

## Requisitos de hardware

- El adaptador en sí ocupa 1,0 GB en disco; el modelo base es de 1,1 T de parámetros, por lo que la inferencia requiere infraestructura de gran escala.
- La fusión con `merge_to_mxfp4.py` requiere torch y safetensors, una GPU (funciona en CPU, lentamente) y 626 GB de espacio libre en disco.
- VRAM estimada para inferencia: no disponible en la información proporcionada; por el tamaño del base, excede con holgura cualquier GPU de consumo.
- GPU recomendadas: no disponible; por escala del base, se sitúa en el rango de nodos multi-GPU (A100/H100) o superiores.
- No cabe en GPU de consumo.
- Despliegue: SGLang o vLLM tras fusionar el adaptador en el checkpoint MXFP4 de Amazon; transformers + PEFT (peft 0.22 o posterior) con el base `Amazon-FMR/Ergo-bf16`. El autor no ha probado cargar el adaptador en tiempo de servicio en SGLang o vLLM, y advierte que un LoRA sobre expertos MXFP4 fusionados normalmente no está soportado allí.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Ergo Uncensored LoRA (este) | Adaptador rank 4 sobre base de 1,1 T | no disponible | amazon-ergo-open-weight-license | Hugging Face, 0 descargas | Edición exacta de ablación, solo inglés |
| Amazon-FMR/Ergo (base) | 1,1 T | no disponible | amazon-ergo-open-weight-license | Hugging Face | Modelo original con rechazo intacto; MMLU 90,7 % |
| Amazon-FMR/Ergo-bf16 | 1,1 T | no disponible | amazon-ergo-open-weight-license | Hugging Face | Variante BF16 del base para transformers |

No se dispone de información sobre otros adaptadores de abliteración comparables en la documentación proporcionada.

## Limitaciones y advertencias

- El adaptador elimina deliberadamente el rechazo del modelo base: responde a peticiones dañinas, lo que lo hace inadecuado para aplicaciones de cara al público sin filtros externos.
- Riesgo elevado de generar contenido dañino, ilegal o inseguro; el autor no documenta salvaguardas de ningún tipo.
- Degradación de capacidades: MMLU baja de 90,7 % a 88,3 % y aumenta ligeramente la tasa de respuestas inventadas en preguntas sin respuesta (38 frente a 37 en SQuAD 2.0).
- Solo inglés declarado; no se documenta comportamiento en otros idiomas.
- La licencia Amazon Ergo Open-Weights License se aplica al base y a todo lo derivado; deben revisarse sus restricciones para uso comercial antes de cualquier despliegue.
- El adaptador no incluye los pesos del base; el usuario debe obtenerlos por separado y respetar su licencia.
- En transformers con `Ergo-bf16`, la componente de rechazo de cada experto termina en aproximadamente −0,98 de su valor original, con un 10 % de ruido dentro del subespacio editado; solo es exacto cargando los expertos MXFP4 de Amazon dequantizados a BF16.
- La carga del adaptador en tiempo de servicio en SGLang o vLLM no está probada y probablemente no funcione sobre expertos MXFP4 fusionados; el flujo recomendado es fusionar primero.
- El modelo completo de 1,1 T no se cargó en transformers durante la validación; el layout solo se comprobó en el modelo tiny.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validación comunitaria independiente.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/sSANCHESs/Ergo-Uncensored-LoRA
- Modelo base: https://huggingface.co/Amazon-FMR/Ergo
- Variante BF16 del base: https://huggingface.co/Amazon-FMR/Ergo-bf16
- Licencia del base: https://huggingface.co/Amazon-FMR/Ergo/blob/main/LICENSE.md
- Modelo tiny de validación: https://huggingface.co/trl-internal-testing/tiny-ErgoForCausalLM
- API del autor: https://openuncensored.com
