# sanggusti/dev-gsm8k-en-kto-pref-r1

## Resumen

`sanggusti/dev-gsm8k-en-kto-pref-r1` es un checkpoint de ajuste fino (fine-tuning) derivado del modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario sanggusti como parte de un estudio de "native-preference-tuning" en fase de desarrollo. El ajuste se ha realizado mediante KTO (Kahneman-Tversky Optimization), una técnica de optimización de preferencias alternativa a DPO/RLHF que no requiere pares de preferencia emparejados, sobre el dataset `sanggusti/gsm8k-en-rft-pairs` (198 filas orientadas a razonamiento matemático en inglés, extraídas de GSM8K).

El modelo está etiquetado con la arquitectura `qwen3_5_text` y pesos en formato safetensors, con un tamaño de repositorio de 3,9 GB. Se trata de un checkpoint experimental de tipo "dev run" no registrado en el catálogo oficial del estudio, con hiperparámetros de LoRA documentados (r=16, alpha=32, dropout=0.05) pero sin registro completo de la configuración de entrenamiento. Su relevancia es limitada: se publica como material de investigación reproducible para estudiar el efecto de KTO con recursos escasos (low-resource) sobre tareas de razonamiento matemático, no como un modelo listo para producción.

La evaluación publicada reporta una precisión de 0,7491 (intervalo de Wilson al 95%: [0,725, 0,772]) sobre 1319 ejemplos del split de evaluación de `sanggusti/gsm8k-en`, sin comparación directa contra el modelo base (los campos "Base" y "Delta" aparecen como "?" en la model card).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `qwen3_5_text` (transformer, segun tag de Hugging Face) |
| Parametros totales | no disponible (el recuento de parametros del repo no esta verificado y no se debe inferir del tamano de pesos) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | ingles (`en`) segun la model card; el resto no disponible |
| Licencia | MIT (segun la model card; el campo de licencia de Hugging Face aparece como no disponible) |
| Formato de pesos | safetensors |
| Modelo base | `Qwen/Qwen3.5-2B` |
| Metodo de ajuste | KTO (Kahneman-Tversky Optimization) con LoRA |
| Tamano del repositorio | 3,9 GB |
| Libreria | transformers |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen 3.5 con arquitectura de transformer de texto (etiqueta `qwen3_5_text`). Sobre ese modelo base se aplica un ajuste fino con LoRA de rango 16 (`lora_r=16`), `lora_alpha=32` y `lora_dropout=0.05`, con modulos objetivo que incluyen proyecciones de atencion y MLP: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, asi como modulos especificos `in_proj_qkv`, `in_proj_a`, `in_proj_b` e `in_proj_z` (nombres compatibles con capas de atencion lineal o hibridas presentes en la arquitectura base, aunque la model card no detalla la arquitectura interna).

El entrenamiento utiliza KTO, una variante de optimizacion de preferencias que modela la utilidad de respuestas individuales en lugar de pares (a diferencia de DPO). El dataset empleado es `sanggusti/gsm8k-en-rft-pairs` en su revision `0348586eab08c51d062fc981097b3d59ee104335`, con 198 filas y una cobertura declarada de 0,198. No se documentan el numero total de tokens de entrenamiento, la composicion completa del dataset ni si hubo fases adicionales de RLHF o DPO. La model card indica explicitamente que se trata de un checkpoint de desarrollo (pilot/smoke run) y que los hiperparametros mas alla del nombre del run no estan registrados en el repositorio.

## Capacidades

- Generacion de texto en ingles orientada a razonamiento matematico y aritmetico (el dataset de ajuste es GSM8K en ingles).
- Resolucion de problemas de matematicas de nivel escolar (GSM8K), con evaluacion mediante el scorer `numeric_match_locale`.
- Ajuste de preferencias mediante KTO, lo que en principio favorece respuestas mas alineadas con el criterio de preferencia del dataset.
- Capacidades heredadas del modelo base `Qwen/Qwen3.5-2B` (no documentadas de forma especifica en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: solo se declara ingles (`en`); no se documentan otros idiomas.
- Modo thinking, vision o audio: no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion reproducible sobre KTO con recursos escasos: el checkpoint sirve como punto de partida para replicar el estudio de preference tuning con LoRA sobre un modelo de 2B, comparando configuraciones de rango, alpha y datos.
- Evaluacion de tecnicas de alineacion en matematicas: permite medir el efecto de KTO frente a DPO o SFT puro sobre el mismo split de GSM8K en ingles, usando el scorer `numeric_match_locale` con temperatura 0,0 y max tokens 2048.
- Generacion de soluciones paso a paso para problemas aritmeticos escolares: el ajuste sobre pares de GSM8K orienta al modelo a producir cadenas de razonamiento con resultado numerico final.
- Prototipado de pipelines de evaluacion de razonamiento numerico: el checkpoint y su split de evaluacion (`sanggusti/gsm8k-en@7b1298ef`) permiten montar un banco de pruebas para comparar decodificacion determinista frente a muestreo.
- Base para experimentos de destilacion o ajuste adicional: al ser un LoRA sobre `Qwen/Qwen3.5-2B`, se puede fusionar con el modelo base o continuar el ajuste con otros datasets de matematicas.
- Analisis de sesgos y alucinacion en modelos pequenos ajustados con preferencias: util como caso de estudio para medir como un ajuste de 198 filas afecta a la precision y a la tendencia a inventar pasos intermedios.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | dev eval (fuera de la matriz) | 0,7491 [0,725, 0,772] (Wilson 95%) | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

El scorer utilizado es `numeric_match_locale` como metrica primaria, con temperatura de decodificacion 0,0 y max tokens 2048. La model card no reporta los valores del modelo base ni el delta de mejora, por lo que no es posible cuantificar el efecto del ajuste KTO frente al modelo base. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parametros del repositorio no esta verificado y la model card advierte de no inferir el tamano de pesos ni la VRAM a partir de el. El repositorio ocupa 3,9 GB, lo que da una cota superior del espacio en disco de los pesos, pero no una estimacion fiable de VRAM.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; no se puede confirmar sin conocer el numero real de parametros y la cuantizacion.
- Opciones de despliegue: el modelo se distribuye en safetensors con la libreria `transformers`, por lo que el despliegue natural es via `transformers` (y potencialmente vLLM o TGI si la arquitectura `qwen3_5_text` esta soportada). No se documentan conversiones a GGUF ni integracion con llama.cpp u Ollama.
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-en-kto-pref-r1` | no disponible (base 2B) | no disponible | GSM8K en dev: 0,7491 (n=1319) | MIT (segun model card) | Hugging Face, 57 descargas |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (segun nombre) | no disponible | no disponible en esta ficha | no disponible | Hugging Face |
| Alternativas de ~2B para matematicas (p. ej. modelos ajustados en GSM8K) | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes en la informacion proporcionada para construir una comparativa cuantitativa con alternativas concretas. La unica referencia directa es el modelo base `Qwen/Qwen3.5-2B`, del que no se reportan metricas en la model card.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): la propia model card lo declara como dev run no registrado, con hiperparametros incompletos y sin garantia de estabilidad.
- Dataset de entrenamiento muy pequeno: 198 filas con cobertura 0,198; el riesgo de sobreajuste y de generalizacion pobre a otros dominios es alto.
- Evaluacion incompleta: no se reportan valores del modelo base ni delta, por lo que no se puede atribuir la precision de 0,7491 al ajuste KTO.
- Idioma: solo se declara ingles; el rendimiento en castellano u otros idiomas no esta documentado.
- Riesgo de alucinacion: al estar ajustado sobre problemas aritmeticos, puede producir cadenas de razonamiento plausibles pero incorrectas; la evaluacion con `numeric_match_locale` solo mide la coincidencia del resultado numerico, no la validez del razonamiento.
- Licencia: la model card declara MIT, pero el campo de licencia de Hugging Face aparece como no disponible; conviene verificar la licencia real antes de uso comercial.
- Parametros y contexto no verificados: el recuento de parametros del repositorio no esta verificado y la longitud de contexto no se documenta, lo que impide planificar despliegues en produccion.
- Sin soporte documentado de tool calling, agentes, vision ni audio: no se debe asumir ninguna de estas capacidades.
- Uso en produccion: no recomendado sin una evaluacion propia adicional, dado el caracter experimental del checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-en-kto-pref-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft-pairs
- Dataset de evaluacion: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
