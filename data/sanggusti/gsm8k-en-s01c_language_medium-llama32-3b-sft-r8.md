# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r8

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r8` es un checkpoint de ajuste fino mediante LoRA y SFT sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario `sanggusti` como parte de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 88). El ajuste se realizó sobre el conjunto de datos `sanggusti/gsm8k-en-rft` (914 filas), orientado a la resolución de problemas matemáticos de primaria del benchmark GSM8K en inglés.

El modelo no introduce una arquitectura nueva: es un adaptador LoRA (r=16, alpha=32, dropout=0.05) fusionado o distribuido sobre la arquitectura Llama 3.2 de 3.000 millones de parámetros, con una ventana de contexto heredada del modelo base. Su relevancia es acotada: se trata de un artefacto de investigación para estudiar el efecto del ajuste de preferencias y el anclaje lingüístico en modelos pequeños, no de un modelo de propósito general listo para producción.

La model card reporta métricas de precisión en GSM8K en inglés (0,7498) y en varios idiomas de Indonesia bajo condición de "anclaje en inglés" (indonesio 0,5997, javanés 0,2183, minangkabau 0,2707, sundanés 0,2623), lo que sugiere que el estudio analiza la transferencia cross-lingüística del razonamiento matemático tras un ajuste realizado solo en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste LoRA sobre `meta-llama/Llama-3.2-3B-Instruct` |
| Parametros totales | 3B (modelo base); LoRA r=16 sobre módulos all-linear |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (`language: [en]`); evaluado tambien en indonesio, javanes, minangkabau y sundanes como anclaje |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de 3.000 millones de parámetros con atención causal estándar. Sobre él se aplicó un ajuste fino supervisado (SFT) con adaptadores LoRA de rango 16, alpha 32 y dropout 0,05, aplicados a todos los módulos lineales (`up_proj`, `gate_proj`, `q_proj`, `k_proj`, `o_proj`, `v_proj`, `down_proj`). No se especifica si los adaptadores se fusionaron en los pesos base o se distribuyen por separado.

El entrenamiento usó 914 filas del dataset `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con batch size 4, learning rate 2e-4, scheduler coseno con 0,5 ciclos, warmup ratio 0,03, 3 épocas, `max_grad_norm` 1,0 y `train_on_inputs=True`. No se documenta el número total de tokens vistos ni si hubo etapas adicionales de RLHF o DPO más allá del pipeline RFT-SFT indicado en el nombre.

## Capacidades

- Generación de texto y razonamiento matemático de tipo GSM8K en inglés, con precisión reportada del 74,98 %.
- Resolución de problemas aritméticos de varios pasos (el scorer `numeric_match_locale` sugiere evaluación sobre la respuesta numérica final).
- Capacidad multilingüe limitada y evaluada experimentalmente: indonesio (59,97 %), minangkabau (27,07 %), sundanés (26,23 %) y javanés (21,83 %) bajo condición de anclaje en inglés.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.
- No se documenta explícitamente el soporte de etiquetas think; el modelo base Llama 3.2 Instruct no las utiliza de forma nativa.

## Casos de uso

- Investigación sobre transferencia cross-lingüística del razonamiento matemático: el checkpoint sirve como punto de comparación en estudios que miden cómo un ajuste solo en inglés degrada o preserva el rendimiento en idiomas de Indonesia.
- Reproducción de experimentos de preference tuning: los hiperparámetros y la revisión del dataset están fijados, lo que permite replicar el entrenamiento y comparar semillas.
- Evaluación de adaptadores LoRA sobre modelos pequeños: útil para analizar el efecto del rango (r=16) y de los módulos objetivo en tareas de aritmética.
- Línea base en benchmarks GSM8K en inglés: puede emplearse como referencia de un modelo de 3B ajustado con SFT frente a variantes con DPO o RFT completo.
- Estudio de anclaje lingüístico: permite medir la caída de precisión al evaluar el mismo modelo en javanés o sundanés sin ajuste específico en esos idiomas.
- Docencia y formación en ajuste fino eficiente: ejemplo reproducible de SFT con LoRA sobre Llama 3.2 3B con configuración documentada.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura de decodificación 0,0, máximo 2048 tokens. Intervalos de confianza Wilson al 95 %. No hay referencia del modelo base disponible en la matriz de evaluación.

| Eval | Condicion | Precision | n | Base | Delta |
|---|---|---|---|---|---|
| en | nativo, contraste base | 0,7498 [0,726; 0,772] | 1319 | ? | ? |
| id | anclaje en ingles, contraste base | 0,5997 [0,573; 0,626] | 1319 | ? | ? |
| jv | anclaje en ingles, contraste base | 0,2183 [0,197; 0,241] | 1319 | ? | ? |
| min | anclaje en ingles, contraste base | 0,2707 [0,247; 0,295] | 1319 | ? | ? |
| su | anclaje en ingles, contraste base | 0,2623 [0,239; 0,287] | 1319 | ? | ? |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. El tamaño del repositorio es de 6,5 GB, lo que sugiere pesos en precisión completa o mixta junto con artefactos de entrenamiento; no se debe inferir el tamaño exacto de los pesos a partir de este dato.
- GPU recomendadas: no disponible. Al tratarse de un modelo de 3B, cabría esperar ejecución en GPUs de consumo con cuantización, pero no se documenta.
- Cabe en consumer GPU: no confirmado en la información disponible.
- Opciones de despliegue: `transformers` (librería declarada), `text-generation-inference` y `endpoints_compatible` según las etiquetas del repositorio. No se documenta soporte de llama.cpp, Ollama ni vLLM.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (Llama-3.2-3B-Instruct + LoRA SFT) | 3B | no disponible | 0,7498 | MIT | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct (base) | 3B | 128K (según documentación de Meta) | no disponible en esta ficha | Llama 3.2 Community License | Hugging Face |
| Alternativas de 3B ajustadas a GSM8K | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos de otros modelos de la misma categoría en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card indica "Research artifact; see the study reports for scope"; no está pensado para uso en producción.
- Riesgo de alucinación: no evaluado ni documentado en la información disponible.
- Sesgos conocidos: no documentados; al estar ajustado solo en inglés sobre GSM8K, el rendimiento en otros idiomas cae drásticamente (javanés 21,83 %, sundanés 26,23 %).
- Limitaciones de contexto e idioma: el ajuste se realizó únicamente en inglés (`language: [en]`); no se especifica la longitud de contexto efectiva tras el ajuste.
- Restricciones de licencia: el repositorio declara MIT, pero el modelo base `meta-llama/Llama-3.2-3B-Instruct` está sujeto a la Llama 3.2 Community License, cuyos términos pueden imponer condiciones adicionales al uso comercial.
- Caveat para producción: no se documentan evaluaciones de robustez, seguridad, sesgo ni latencia; el único benchmark disponible es GSM8K con un scorer numérico.
- No se dispone de referencia del modelo base en la matriz de evaluación, por lo que no es posible cuantificar la mejora atribuible al ajuste.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r8
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Datasets de evaluación: `sanggusti/gsm8k-en`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-su` (referenciados en la model card)
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
