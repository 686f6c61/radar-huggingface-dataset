# sanggusti/dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1` es un checkpoint de investigacion publicado por el usuario `sanggusti`, derivado del modelo base `Qwen/Qwen3.5-2B` mediante ajuste fino con LoRA y preferencias KTO (Kahneman-Tversky Optimisation). Forma parte de un estudio de ajuste fino de preferencias nativo denominado `s01a_language_medium`, orientado a mejorar el rendimiento en razonamiento aritmetico de tipo GSM8K en minangkabau (`min`), una lengua de Indonesia con recursos limitados.

El modelo se distribuye como adaptador LoRA sobre el modelo base, en formato Transformers y safetensors, con una licencia MIT y un tamano de repositorio de 3,9 GB. No se trata de un modelo de produccion: la propia model card lo etiqueta como checkpoint de desarrollo (ejecucion piloto/smoke) y advierte de que no se registraron los datos de entrenamiento ni hiperparametros mas alla de la configuracion del adaptador.

Su relevancia radica en dos aspectos: documenta un intento de aplicar optimizacion de preferencias KTO a un modelo de 2 B parametros para una lengua de muy bajos recursos, y publica una evaluacion con intervalos de confianza de Wilson (95 %) sobre 1.319 ejemplos en minangkabau y en ingles, lo que permite apreciar la brecha de rendimiento entre idiomas (0,2798 frente a 0,7945 de exactitud).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (tipo `qwen3_5_text`, Transformer); el autor no detalla variantes como MoE o atencion hibrida |
| Parametros totales | Modelo base Qwen3.5-2B (el repositorio contiene un adaptador LoRA de rango 16; el recuento de parametros no esta verificado) |
| Parametros activos | No aplica segun la informacion disponible (no disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el repositorio solo publica pesos safetensors del adaptador |
| Idiomas soportados | `min` (minangkabau), segun metadatos; evaluado tambien en ingles (`en`). El campo `language` del modelo aparece como no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (compatible con Transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B` y se ajusta mediante LoRA con `r=16`, `lora_alpha=32` y `lora_dropout=0.05`. Los modulos objetivo incluyen las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj` y los modulos internos `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b`. El metodo de alineacion es KTO, una alternativa a DPO que trabaja con senales de utilidad/desutilidad por ejemplo en lugar de pares de preferencia.

La informacion de entrenamiento es escasa: la model card indica explicitamente que los datos de entrenamiento no se registraron en el repositorio y que no hay datos de un proceso RLHF adicional. La configuracion del estudio pertenece a la serie `s01a_language_medium`, con pines de datos en `data/dataset_revisions.json` y registros de evaluacion en `logs/<series>/<benchmark>/<lang>/<condition>/`, pero dichos artefactos no se exponen en la informacion disponible.

## Capacidades

- Generacion de texto conversacional en espanol/ingles y, presumiblemente, en minangkabau tras el ajuste, aunque sin validacion cualitativa publicada.
- Razonamiento aritmetico de problemas de enunciado (GSM8K), con exactitud medida de 0,2798 en minangkabau y 0,7945 en ingles.
- Resolucion de problemas matematicos basicos de varios pasos (la evaluacion usa el scorer `numeric_match_locale`).
- Soporte de tool calling / function calling: no disponible como capacidad verificada (depende del modelo base Qwen3.5-2B, no se documenta en este repositorio).
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion disponible.
- Capacidades multilingues: limitadas a `min` (minangkabau) segun metadatos, con evaluacion adicional en ingles; no se documentan otros idiomas.
- Capacidades especiales (modo thinking, vision, audio): no disponibles; el pipeline declarado es `text-generation` sobre un modelo de texto (`qwen3_5_text`).

## Casos de uso

- Investigacion sobre alineacion de preferencias en lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para estudios que comparan KTO frente a DPO u otros metodos en lenguas como el minangkabau, gracias a la configuracion LoRA documentada y a los pines de datos y evaluacion.
- Evaluacion comparada de razonamiento aritmetico multilingue: su exactitud de 0,2798 (min) y 0,7945 (en) sobre 1.319 ejemplos permite cuantificar la brecha de rendimiento entre una lengua de bajos recursos y el ingles en tareas GSM8K, usando intervalos de confianza de Wilson del 95 %.
- Prototipado de tutores de matematicas en minangkabau: aunque el rendimiento es bajo (en torno al 28 % de exactitud), puede emplearse en entornos de desarrollo para construir y depurar la infraestructura de evaluacion (scorer `numeric_match_locale`) antes de escalar a modelos mayores.
- Base para experimentos de ajuste adicional: al ser un adaptador LoRA sobre Qwen3.5-2B, se puede combinar con otros adaptadores o continuar el ajuste con nuevos datos de preferencia sin tocar los pesos del modelo base.
- Banco de pruebas de despliegue ligero: el modelo base de 2 B cabe en una GPU de consumo y permite validar pipelines de Transformers/safetensors en entornos de investigacion con recursos limitados.
- Generacion de datos sinteticos en minangkabau: puede usarse para producir borradores de problemas matematicos y respuestas que luego se filtran con un scorer numerico; util para aumentar un corpus escaso en esta lengua.
- Docencia y replicacion academica: las configuraciones de LoRA (`r=16`, `alpha=32`, `dropout=0.05`) y la metodologia KTO documentadas facilitan la reproduccion del experimento en cursos de ajuste fino.

## Benchmarks y rendimiento

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,2798 [0,256; 0,305] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0,7945 [0,772; 0,815] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

Los intervalos son de Wilson al 95 %. No se dispone de referencia del modelo base en la matriz de evaluacion, por lo que no se puede cuantificar la mejora atribuible al ajuste KTO. El scorer principal es `numeric_match_locale`; la configuracion de decodificacion no esta registrada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio ocupa 3,9 GB (presumiblemente pesos del adaptador mas ficheros asociados); la model card advierte de que no se debe inferir el tamano de pesos ni la VRAM a partir del recuento de parametros no verificado.
- GPU recomendadas: no disponibles en la informacion proporcionada; al partir de Qwen3.5-2B, en teoria cabria en GPUs de consumo, pero esto no esta verificado.
- Cabe en GPU de consumo: no confirmado por el autor.
- Opciones de despliegue: Transformers (libreria declarada) con pesos safetensors; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (sanggusti/dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1) | Base Qwen3.5-2B; LoRA r=16 | no disponible | 0,2798 (min) / 0,7945 (en) en GSM8K | MIT | Hugging Face, 87 descargas |
| Qwen/Qwen3.5-2B (modelo base) | 2B (segun nombre) | no disponible | No reportado como referencia en la matriz de evaluacion | No disponible en la informacion | Hugging Face |
| Otros checkpoints de la serie s01a_language_medium | No disponibles | No disponible | No disponibles | MIT (presumible, no confirmado) | No disponibles |

No se dispone de datos suficientes para comparar con alternativas de la misma categoria (tareas GSM8K en minangkabau o modelos de 2 B ajustados con KTO); el autor indica que no hay referencia base en la matriz de evaluacion.

## Limitaciones y advertencias

- Checkpoint de desarrollo: la model card lo define como ejecucion piloto/smoke; no esta pensado para produccion.
- Datos de entrenamiento no registrados: no se puede auditar la composicion del dataset ni detectar sesgos derivados del mismo.
- Hiperparametros incompletos: solo se documenta la configuracion LoRA; no hay datos de tasa de aprendizaje, epoch, tamano de lote ni secuencia.
- Brecha de idioma marcada: 0,2798 en minangkabau frente a 0,7945 en ingles, lo que indica un rendimiento bajo en la lengua objetivo incluso tras el ajuste.
- Riesgo de alucinacion: como modelo de 2 B en tareas de razonamiento aritmetico, puede producir respuestas plausibles pero incorrectas; el scorer `numeric_match_locale` solo mide coincidencia numerica.
- Sin referencia base publicada: no se puede afirmar que el ajuste KTO mejore al modelo base.
- Contexto y cuantizacion no disponibles: la ausencia de datos sobre longitud de contexto y opciones de cuantizacion limita la planificacion de despliegue.
- Licencia MIT: permite uso comercial segun el texto de la licencia, pero el modelo base Qwen3.5-2B puede tener sus propios terminos que deben verificarse antes de redistribuir o comercializar.
- Idiomas no documentados oficialmente: el campo `language` figura como no disponible; el unico codigo declarado es `min`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-s01a-qwen35-2b-pref-r1
- Modelo base Qwen/Qwen3.5-2B: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluacion GSM8K en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion GSM8K en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
