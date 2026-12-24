# sanggusti/dev-gsm8k-min-dpo-discopop-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-discopop-s01a-qwen35-2b-pref-r1` es un checkpoint experimental de ajuste fino por preferencias publicado por el usuario sanggusti sobre el modelo base Qwen/Qwen3.5-2B. El modelo aplica una metodologia propia denominada DiscOpop, que combina DPO (Direct Preference Optimization) con una perdida de SFT adicional sobre la respuesta elegida, y esta orientado a la resolucion de problemas aritmeticos del conjunto GSM8K en idioma minangkabau (`min`). Se trata de un adaptador LoRA entrenado sobre el backbone de 2.000 millones de parametros de Qwen.

El modelo se enmarca en un estudio mas amplio de ajuste fino por preferencias para lenguas de bajos recursos, identificado en la model card como `s01a_language_medium`. La arquitectura subyacente es la del transformer Qwen3.5-2B, con el vocabulario y el tokenizador originales, y las capas de atencion y MLP modificadas mediante LoRA en 12 modulos (proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` e `in_proj_*`, lo que sugiere componentes de atencion lineal o hibrida en el modelo base). El checkpoint esta marcado explicitamente como dev (piloto o prueba de humo) por el autor.

Su relevancia es principalmente metodologica: sirve como evidencia de que el esquema DiscOpop puede aplicarse a modelos de 2B en idiomas de bajos recursos, aunque el propio autor advierte de que se trata de un checkpoint de desarrollo con datos de entrenamiento no registrados en el repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, tipo `qwen3_5_text`) con adaptador LoRA sobre capas de atencion y MLP |
| Parametros totales | No disponible (el recuento del repo esta sin verificar; tamano del repo: 3,9 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors en el repo) |
| Idiomas soportados | `min` (minangkabau) declarado en la model card; no hay lista oficial de idiomas |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria `transformers`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer de 2.000 millones de parametros. Sobre el se aplica un adaptador LoRA con `r=16`, `alpha=32` y `dropout=0.05` en 12 modulos objetivo: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_b`, `in_proj_z`, `in_proj_a`, `in_proj_qkv`, `in_proj_qkv` se repiten y `in_proj_*` sugiere que el backbone incorpora bloques de atencion lineal o hibrida ademas de la atencion estandar.

El metodo de ajuste es DiscOpop, que combina una perdida DPO estandar sobre pares de preferencias con una perdida SFT adicional aplicada a la respuesta elegida. El autor no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si existio una fase posterior de RLHF. Los datos de entrenamiento no estan registrados en el repositorio para esta ejecucion, y la model card remite a un fichero local (`docs/experiments.md`, seccion 3) para el registro del estudio. El checkpoint es de desarrollo (piloto o prueba de humo) y los hiperparametros mas alla de la configuracion del adaptador no estan documentados.

## Capacidades

- Generacion de texto y resolucion de problemas aritmeticos de nivel escolar (GSM8K) en idioma minangkabau, con evaluacion secundaria en ingles.
- Ajuste fino por preferencias orientado a mejorar la consistencia de la respuesta final frente a pares de respuestas alternativas.
- Conversacion de un solo turno o multi-turno limitada por la longitud de contexto no especificada del backbone.
- Capacidad multilingue heredada del modelo base Qwen3.5-2B, aunque el autor solo declara `min` como idioma objetivo.
- Soporte de tool calling, agentes, vision o audio: no documentado en la informacion disponible.

## Casos de uso

- **Evaluacion de investigacion sobre DPO en lenguas de bajos recursos**: el modelo sirve como punto de comparacion frente al backbone Qwen3.5-2B sin ajustar en tareas de aritmetica en minangkabau, permitiendo medir el efecto de DiscOpop sobre accuracy de `numeric_match_locale`.
- **Generacion de respuestas aritmeticas en minangkabau para entornos educativos de prueba**: puede emplearse para prototipar asistentes de resolucion de problemas de nivel escolar en minangkabau, siempre que se valide la exactitud numerica antes de produccion.
- **Pipeline de estudio reproducible de ajuste fino**: el repositorio documenta pines de datos (`data/dataset_revisions.json`) y rutas de evaluacion, lo que permite reproducir el experimento como caso de estudio metodologico sobre datos de preferencias.
- **Punto de partida para adaptadores posteriores**: al ser un adaptador LoRA ligero (r=16), puede fusionarse o sustituirse para experimentar con otras lenguas o dominios sin reentrenar el backbone completo.
- **Analisis de transferencia cross-linguistica**: la evaluacion reporta accuracy tanto en `min` (0,2820) como en `en` (0,7908), lo que permite estudiar la degradacion del rendimiento al cambiar de idioma tras el ajuste.
- **Benchmark de referencia en entornos de investigacion con recursos limitados**: al ser un modelo de 2B en formato safetensors, puede ejecutarse en una unica GPU de gama consumer para validar rapidamente variantes de la metodologia DiscOpop.

## Benchmarks y rendimiento

Unica metrica publicada: exactitud (`numeric_match_locale`, intervalo de confianza Wilson al 95 %).

| Benchmark | Idioma | Accuracy | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| GSM8K (dev) | min | 0,2820 [0,258, 0,307] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-min@d468efb6` |
| GSM8K (dev) | en | 0,7908 [0,768, 0,812] | 1319 | no disponible | no disponible | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no disponible de forma exacta. El repo ocupa 3,9 GB en safetensors y el backbone declarado es de 2B parametros; una cuantizacion en float16 rondaria los 4-5 GB de VRAM, y en int4 los 1,5-2 GB, pero el autor no ha publicado cifras medidas.
- **GPU recomendadas**: no documentadas. Por tamano del backbone (2B), seria razonable su despliegue en una unica GPU de 8-16 GB, pero no existe confirmacion oficial.
- **Cabe en GPU de consumo**: probablemente si (backbone de 2B), aunque no hay mediciones publicadas en el repo.
- **Opciones de despliegue**: `transformers` (libreria declarada), compatible con endpoints (`endpoints_compatible`). No hay pesos GGUF ni recetas para vLLM, llama.cpp u Ollama en la informacion disponible.
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-min-dpo-discopop-s01a-qwen35-2b-pref-r1 | No disponible (repo 3,9 GB, backbone 2B) | No disponible | 0,2820 en `min`; 0,7908 en `en` | MIT | Hugging Face (87 descargas, 0 likes) |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible en la informacion | No disponible | No disponible | Hugging Face (modelo publico) |
| Otros adaptadores LoRA de `sanggusti` sobre Qwen3.5-2B (p. ej. series `s01a_language_medium`) | No disponible | No disponible | No disponible en la informacion | MIT (segun tags) | Hugging Face (mismo autor) |

No hay modelos comparables adicionales identificados en la informacion proporcionada.

## Limitaciones y advertencias

- **Checkpoint de desarrollo**: el propio autor lo etiqueta como "dev checkpoint (pilot/smoke run)"; no esta destinado a uso en produccion.
- **Datos de entrenamiento no registrados**: el dataset, el numero de pares de preferencias y la composicion del corpus no estan documentados en el repositorio, lo que impide auditar el ajuste.
- **Rendimiento bajo en el idioma objetivo**: 0,2820 de accuracy en `min` frente a 0,7908 en `en`, lo que indica una transferencia deficiente de la tarea aritmetica al minangkabau.
- **Sin referencia al modelo base**: la model card indica explicitamente "No base reference available", por lo que no se puede medir el delta atribuible al ajuste.
- **Sesgos**: no se documentan sesgos conocidos, aunque al tratarse de un modelo base chino con ajuste en una lengua minoritaria, pueden heredarse sesgos linguisticos y culturales del preentrenamiento.
- **Riesgo de alucinacion**: no cuantificado; la evaluacion solo mide coincidencia numerica en respuestas de GSM8K.
- **Contexto e idiomas**: longitud de contexto no documentada y lista oficial de idiomas limitada a `min` pese a que la evaluacion en `en` muestra buen rendimiento.
- **Licencia MIT**: permite uso comercial, pero las condiciones de la licencia del modelo base Qwen3.5-2B no se detallan en la informacion disponible y deben verificarse antes de su uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-discopop-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Referencias internas del estudio (no enlazadas publicamente): `configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json`, `docs/experiments.md` seccion 3, `logs/<series>/<benchmark>/<lang>/<condition>/`
