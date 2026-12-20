# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r6

## Resumen

`gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r6` es un checkpoint de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) sobre el modelo base `Qwen/Qwen3.5-2B`, publicado por el usuario `sanggusti`. Forma parte de un estudio de ajuste fino por preferencias en lengua minoritaria (`min`, minangkabau, una lengua regional de Indonesia) orientado a mejorar el razonamiento aritmetico en ese idioma a partir de datos derivados de GSM8K.

El modelo se entrena con LoRA (r=16, alpha=32, todos los modulos lineales) sobre 329 pares de preferencia del dataset `sanggusti/gsm8k-min-rft-pairs`, con 3 epocas y `max_length` de 3072 tokens. El resultado es un artefacto de investigacion que busca mejorar el rendimiento en minangkabau sin degradar el rendimiento en ingles: segun la evaluacion del autor, la precision en `min` sube de 0,2775 a 0,3199 (+4,25 puntos) mientras que en ingles pasa de 0,7908 a 0,8074 (+1,67 puntos).

Su relevancia es metodologica: demuestra que es posible aplicar DPO sobre un modelo de 2B parametros para lenguas de bajos recursos con datos escasos (329 pares), manteniendo la capacidad general del modelo base. No es un modelo listo para produccion, sino una pieza de investigacion reproducible con hiperparametros y revisiones de dataset fijadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); adaptacion LoRA sobre el modelo base |
| Parametros totales | No disponible (el recuento de parametros no esta verificado; el modelo base es Qwen/Qwen3.5-2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card; `max_length` de entrenamiento: 3072 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizacion no documentada) |
| Idiomas soportados | Minangkabau (`min`) como idioma objetivo; evaluacion de regresion en ingles (`en`) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint se obtiene mediante DPO (Direct Preference Optimization) con funcion de perdida sigmoide (`beta` = 0,1) aplicado como adaptador LoRA sobre `Qwen/Qwen3.5-2B`. Los modulos objetivo del adaptador son `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b` y `out_proj`, lo que indica que el adaptador cubre tanto las proyecciones de atencion como las de las capas recurrentes/lineales del bloque Qwen3.5. La configuracion LoRA usa r=16, alpha=32 y dropout de 0,05.

El entrenamiento emplea 329 filas del dataset `sanggusti/gsm8k-min-rft-pairs` (revision `1294e188107fd28a43e02ba1e38356f1cab8009e`, cobertura 0,329), con `batch_size` efectivo de 16 (batch 4 x acumulacion de gradientes 4), learning rate de 5e-6, scheduler coseno con `warmup_ratio` de 0,03 y 3 epocas. Se entrena sobre las entradas (`train_on_inputs: True`) con truncado `keep_end` y `max_length` de 3072. La semilla es 66 y la serie del estudio es `s01c_language_medium`. No se documenta el numero total de tokens de entrenamiento ni la composicion completa del dataset mas alla de su origen GSM8K.

## Capacidades

- Generacion de texto conversacional en minangkabau y en ingles, heredada del modelo base Qwen3.5-2B.
- Razonamiento aritmetico de tipo GSM8K (problemas verbales de matematicas de varios pasos), que es el objetivo declarado del ajuste.
- Ajuste por preferencias para alinear respuestas con pares elegidos/rechazados en el dominio de matematicas.
- Capacidad multilingue limitada al par `min`/`en` documentado; no se declaran otros idiomas.
- Soporte de tool calling, agentes, vision o audio: no disponible en la informacion proporcionada.
- Modo de razonamiento extendido (thinking): no disponible en la informacion proporcionada.

## Casos de uso

- Investigacion en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudiar como DPO con datos escasos (329 pares) afecta a la precision aritmetica en minangkabau frente al modelo base.
- Evaluacion comparativa de tecnicas de alineacion: permite comparar DPO sigmoide con otras variantes (IPO, KTO, ORPO) sobre el mismo modelo base y el mismo split de evaluacion (`sanggusti/gsm8k-min@d468efb6`).
- Tutoria matematica en minangkabau para niveles escolares: el modelo puede resolver problemas verbales de aritmetica en ese idioma, aunque con una precision del 32 % que lo hace adecuado solo para prototipos o asistencia con supervision humana.
- Generacion de datos sinteticos de entrenamiento: sus respuestas pueden usarse como candidatos para construir nuevos pares de preferencia en minangkabau, filtrando por verificacion numerica.
- Estudio de regresion multilingue: el checkpoint mantiene e incluso mejora ligeramente el rendimiento en ingles (+1,67 puntos), por lo que sirve para analizar el equilibrio entre lengua objetivo y lengua mayoritaria tras el ajuste.
- Reproduccion de experimentos: la model card fija revisiones de dataset, hiperparametros y semilla, lo que facilita replicar el entrenamiento en entornos de investigacion con una sola GPU de consumo.

## Benchmarks y rendimiento

Evaluacion con el scorer `numeric_match_locale`, decodificacion con temperatura 0,0 y 2048 tokens maximos. Intervalos de Wilson al 95 %. La referencia base es el modelo base fijado, evaluado en el mismo split.

| Eval | Condicion | Precision | n | Base | Delta | Dataset de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8074 [0,785, 0,828] | 1319 | 0,7908 | +1,67 | `sanggusti/gsm8k-en@7b1298ef` |
| min | Checkpoint DPO-sigmoide nativo | 0,3199 [0,295, 0,346] | 1319 | 0,2775 | +4,25 | `sanggusti/gsm8k-min@d468efb6` |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el modelo base es de 2B parametros y el repositorio ocupa 3,9 GB en safetensors, por lo que en precision completa (fp16/bf16) se situa en torno a 4-5 GB de VRAM mas overhead de contexto.
- GPU recomendadas: no documentadas por el autor. Por tamano, cabe en GPUs de consumo como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPUs de datacenter (A100, H100) sin problema.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 8 GB o mas en cuantizacion de 8 bits y con 6 GB o mas en 4 bits, aunque estos valores son estimaciones basadas en el tamano del repo y no datos publicados.
- Opciones de despliegue: transformers (libreria declarada); no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI, aunque al ser un modelo de la familia Qwen3.5 y estar en safetensors es compatible con el ecosistema habitual.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r6 | Base 2B (recuento no verificado) | No disponible (entrenamiento 3072) | 0,3199 en `min`, 0,8074 en `en` | MIT | Hugging Face, 94 descargas |
| Qwen/Qwen3.5-2B (modelo base) | 2B | No disponible | 0,2775 en `min`, 0,7908 en `en` | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | Base 2B | No disponible | No disponible | MIT | No disponibles en la informacion |

No se dispone de datos de modelos comparables de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Artefacto de investigacion: la propia model card lo declara como tal y remite a los informes del estudio para conocer su alcance; no esta pensado para uso en produccion.
- Precision baja en el idioma objetivo: 0,3199 en minangkabau, lo que implica que aproximadamente dos de cada tres problemas se resuelven incorrectamente.
- Riesgo de alucinacion en razonamiento aritmetico: al ser un ajuste DPO sobre un modelo de 2B con datos escasos, puede generar cadenas de razonamiento plausibles pero incorrectas.
- Cobertura de datos muy limitada: solo 329 filas de entrenamiento con cobertura 0,329, lo que restringe la generalizacion fuera del dominio GSM8K.
- Sesgos conocidos: no documentados por el autor; se heredan los del modelo base Qwen3.5-2B.
- Restricciones de licencia: MIT permite uso comercial, pero el caracter de investigacion y la ausencia de evaluaciones de seguridad desaconsejan su despliegue sin validacion adicional.
- Idiomas: solo se documenta `min` y la regresion en `en`; el comportamiento en otros idiomas no esta evaluado.
- Sin datos de cuantizacion ni de despliegue en servidores de inferencia de alto rendimiento.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r6
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
