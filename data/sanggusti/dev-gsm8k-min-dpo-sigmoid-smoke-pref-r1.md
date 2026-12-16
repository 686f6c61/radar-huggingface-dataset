# sanggusti/dev-gsm8k-min-dpo-sigmoid-smoke-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-sigmoid-smoke-pref-r1` es un checkpoint de ajuste fino experimental publicado por el usuario sanggusti, derivado del modelo base `Qwen/Qwen3.5-2B`. Se trata de un adaptador LoRA entrenado mediante tecnicas de preferencia (DPO con funcion sigmoide, segun el nombre del run) sobre el dataset `sanggusti/gsm8k-min-rft-pairs`, orientado a razonamiento matematico en minangkabau, un idioma de bajos recursos. Forma parte de un estudio de preference tuning nativo y se etiqueta explicitamente como run de desarrollo (smoke/pilot).

El checkpoint no ha sido evaluado y el autor lo declara como no registrado fuera de su serie de experimentos. Aunque el nombre sugiere un ajuste sobre GSM8K, el dataset de entrenamiento tiene solo 329 filas, por lo que el alcance real del ajuste es muy limitado. Su relevancia es metodologica (exploracion de tecnicas de preferencia en idiomas de bajos recursos) mas que practica: no es un modelo listo para produccion.

El repositorio ocupa 3,9 GB y se distribuye en formato safetensors bajo la libreria `transformers`. La licencia declarada en la model card es MIT, aunque el campo de licencia de la ficha de Hugging Face aparece como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.5-2B; tipo `qwen3_5_text`) |
| Parametros totales | no disponible (el recuento no esta verificado; no se debe inferir del tamano del repo) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | min (minangkabau) segun la model card; no disponibles en la ficha de Hugging Face |
| Licencia | MIT (segun la model card); campo de licencia de HF no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con `lora_r=16`, `lora_alpha=32` y `lora_dropout=0.05`. Los modulos objetivo incluyen proyecciones de atencion y MLP (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`) asi como proyecciones especificas de la arquitectura base (`in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z`, `out_proj`), lo que indica que el modelo base incorpora mecanismos de atencion lineal o hibrida con estado recurrente.

El entrenamiento usa tecnicas de preferencia (DPO con funcion sigmoide, segun el nombre del run) sobre el dataset `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`), con 329 filas y una cobertura de 0,329. No se documentan el numero total de tokens, la composicion completa del dataset ni si hubo fases adicionales de RLHF o DPO mas alla del ajuste de preferencia. El autor indica que los hiperparametros mas alla del nombre del run no estan registrados en el repositorio.

## Capacidades

- Generacion de texto en minangkabau (idioma objetivo del ajuste).
- Razonamiento matematico orientado a problemas tipo GSM8K, aunque con datos de entrenamiento muy reducidos.
- Ajuste de preferencias mediante DPO sigmoide, orientado a alinear respuestas con pares de preferencia.
- Capacidades heredadas del modelo base Qwen3.5-2B (no documentadas en esta ficha).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento explicito.
- No se documenta soporte multilingue mas alla del idioma `min` declarado.

## Casos de uso

- Investigacion sobre preference tuning en idiomas de bajos recursos: el checkpoint sirve como punto de partida para reproducir o comparar tecnicas de DPO sigmoide en minangkabau, dado que el autor documenta la linea de experimentos y las revisiones del dataset.
- Experimentos de ajuste LoRA sobre Qwen3.5-2B: los hiperparametros registrados (`lora_r=16`, `lora_alpha=32`, modulos objetivo) permiten reutilizar la configuracion como referencia en nuevos runs.
- Evaluacion de tecnicas de alineacion en dominios matematicos: el dataset de pares de preferencia orientado a GSM8K permite medir el efecto del ajuste de preferencia sobre el razonamiento aritmetico en un idioma concreto.
- Base para ablaciones controladas: al ser un smoke run con cobertura de datos conocida (329 filas, 0,329), es util como condicion base en comparativas de metodos de preferencia.
- Prototipado academico de modelos para minangkabau: puede emplearse en demos de generacion de texto en ese idioma, siempre que se valide cualitativamente antes de cualquier uso real.
- Estudio de linaje y trazabilidad de checkpoints: el repositorio documenta revisiones de dataset y estructura de logs de evaluacion, lo que lo hace util como ejemplo de gestion reproducible de experimentos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el checkpoint no ha sido evaluado ("No evals of this checkpoint found in `logs/` (unevaluated)").

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El recuento de parametros no esta verificado y no debe inferirse del tamano del repositorio (3,9 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: el repositorio usa la libreria `transformers` y formato safetensors; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de rendimiento ni de parametros verificados que permitan una comparativa rigurosa con alternativas de la misma categoria. Como referencia estructural, el modelo deriva de `Qwen/Qwen3.5-2B`, pero no se dispone de sus especificaciones en la informacion proporcionada.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): el autor lo declara explicitamente como no registrado y fuera de la serie principal.
- Sin evaluacion: no existen exportaciones de evaluacion que referencien este checkpoint, por lo que su rendimiento real es desconocido.
- Datos de entrenamiento muy limitados: 329 filas con cobertura de 0,329, lo que restringe la generalizacion del ajuste.
- Hiperparametros incompletos: mas alla del nombre del run, no se registran todos los hiperparametros en el repositorio.
- Licencia: la model card declara MIT, pero el campo de licencia de la ficha de Hugging Face aparece como no disponible; conviene verificar antes de uso comercial.
- Idiomas: solo se declara `min` (minangkabau); no hay evidencia de soporte multilingue.
- Riesgo de alucinacion: no evaluado; al tratarse de un modelo de 2B ajustado con datos escasos, el riesgo es previsiblemente alto en dominios fuera del conjunto de entrenamiento.
- No apto para produccion sin validacion previa: la ausencia de benchmarks y de documentacion de capacidades impide garantizar comportamiento fiable.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-sigmoid-smoke-pref-r1
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
