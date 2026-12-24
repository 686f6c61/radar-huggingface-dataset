# sanggusti/dev-gsm8k-min-dpo-discopop-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-dpo-discopop-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de ajuste fino por preferencias desarrollado por el usuario sanggusti como parte de un estudio de *native preference tuning* (`s01a_language_medium`). Se construye sobre el modelo base `Qwen/Qwen3.5-2B`, una arquitectura de la familia Qwen 3.5 con 2 000 millones de parametros, y aplica el metodo denominado **DiscOpop**, una variante de DPO que combina la perdida de preferencia con la perdida de SFT sobre la respuesta elegida. El entrenamiento se orienta a mejorar el rendimiento en aritmetica escolar y razonamiento multi-paso sobre GSM8K para el idioma `min`.

El interes practico del artefacto es doble. Por un lado, sirve como evidencia experimental de un estudio abierto: el repositorio publica hiperparametros de LoRA, el esquema de evaluacion y las puntuaciones obtenidas en los conjuntos de desarrollo. Por otro, es un ejemplo reproducible de ajuste fino de bajo coste (LoRA con `r=16` y `alpha=32` sobre proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj` e `in_proj_*`) sobre un modelo de 2B, lo que lo hace desplegable en hardware modesto.

Debe tratarse como un checkpoint provisional de tipo *dev/pilot*: el propio autor indica que se trata de un *smoke run*, que los datos de entrenamiento no estan registrados en el repositorio y que no hay referencia del modelo base dentro de la matriz de evaluacion, por lo que las diferencias frente a `Qwen/Qwen3.5-2B` no pueden cuantificarse con los datos publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen 3.5 (familia `qwen3_5_text`, transformer decoder-only con modulos LoRA `in_proj_a/b/z/qkv`); no se detalla la configuracion completa del backbone |
| Parametros totales | No disponible de forma verificada. El ID y la model card indican `Qwen/Qwen3.5-2B` como base (etiqueta 2B). El recuento del repositorio no esta verificado y no debe inferirse el tamano de pesos a partir de el |
| Parametros activos | No aplica (no se indica que el modelo base sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible. Pesos en `safetensors`; no se publican variantes GGUF, AWQ ni GPTQ |
| Idiomas soportados | `min` (declarado en el campo `language` de la model card). Etiquetas del repositorio: `indonesian-languages`, `low-resource`. No se proporciona una lista completa de idiomas |
| Licencia | MIT |
| Formato de pesos | `safetensors` (biblioteca `transformers`), tamano del repositorio 3,9 GB |
| Metodo de ajuste | LoRA: `lora_r=16`, `lora_alpha=32`, `lora_dropout=0.05`; modulos objetivo `o_proj`, `q_proj`, `down_proj`, `in_proj_qkv`, `in_proj_b`, `gate_proj`, `in_proj_a`, `k_proj`, `out_proj`, `in_proj_z`, `v_proj`, `up_proj` |
| Metodo de alineacion | DiscOpop: DPO + perdida SFT sobre la respuesta elegida (choosing loss) |
| Pipeline | `text-generation` |
| Compatibilidad con endpoints | Marcado como `endpoints_compatible` en las etiquetas del repositorio |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo textual de la familia Qwen 3.5 con tag de arquitectura `qwen3_5_text`. El ajuste se realiza mediante LoRA de rango 16 y alpha 32 sobre doce modulos lineales, incluyendo las proyecciones de atencion (`q_proj`, `k_proj`, `v_proj`, `o_proj`), las proyecciones del bloque feed-forward (`gate_proj`, `up_proj`, `down_proj`) y las proyecciones internas `in_proj_qkv`, `in_proj_a`, `in_proj_b`, `in_proj_z` y `out_proj`, lo que sugiere adaptadores sobre mecanismos de proyeccion adicionales del backbone, si bien la model card no describe en detalle la topologia completa.

El procedimiento de preferencia es **DiscOpop**, que combina la perdida de optimizacion de preferencias directas (DPO) con una perdida de *supervised fine-tuning* sobre la completacion elegida. El objetivo declarado del estudio (`s01a_language_medium`) es el ajuste fino por preferencias nativo sobre datos GSM8K en el idioma `min`. No se registran en el repositorio el numero de tokens de entrenamiento, la composicion del dataset, la fuente de las preferencias (anotadas por humanos o generadas sinteticamente) ni si se aplico RLHF adicional. El autor indica explicitamente que los datos de entrenamiento no estan registrados para esta ejecucion y que los hiperparametros mas alla de la configuracion del adaptador no aparecen en el repositorio.

## Capacidades

- Generacion de texto en modo conversacional, segun el tag `conversational` y el pipeline `text-generation`.
- Razonamiento aritmetico y resolucion de problemas verbales de matematicas en el dominio GSM8K, con evaluacion especifica por idioma (`min` y `en`).
- Capacidad multilingue limitada a lo declarado: el idioma de entrenamiento de este run es `min` y las etiquetas del repositorio lo clasifican dentro de `indonesian-languages` y `low-resource`. El rendimiento en otros idiomas no esta cuantificado en el repositorio.
- Ajuste por preferencias orientado a alinear respuestas con criterios de preferencia del estudio DiscOpop.
- No se documentan en la informacion disponible capacidades de *tool calling*, razonamiento agéntico multi-paso, modo de pensamiento (*thinking*), vision, audio ni uso de etiquetas `think`.
- Se desconoce si el modelo conserva las capacidades completas del base `Qwen/Qwen3.5-2B` tras el ajuste LoRA, ya que no se aportan evaluaciones generales (solo GSM8K).

## Casos de uso

- Evaluacion academica de metodos de preferencia: comparar DiscOpop frente a DPO estandar y SFT puro sobre el mismo base `Qwen/Qwen3.5-2B`, usando las tasas de acierto publicadas (0,2798 en `min` y 0,7854 en `en`) como linea base reproducible.
- Investigacion en idiomas de bajos recursos: estudiar como se comporta un modelo de 2B ajustado en `min` frente a su base en un benchmark aritmetico estandarizado, con intervalos de confianza Wilson 95 % para robustez estadistica.
- Prototipado de tutores matematicos escolares: el modelo puede resolver problemas GSM8K de tipo multi-paso; es adecuado como componente inicial en una demo de asistente de ejercicios, siempre que se valide con datos del dominio final antes de exponerlo a usuarios.
- Banco de pruebas de *smoke testing* de infraestructura de fine-tuning: al tratarse de un run piloto con LoRA de rango bajo, sirve para validar pipelines de entrenamiento, exportacion a `safetensors` y carga en `transformers` antes de lanzar corridas mas largas.
- Experimentacion de cuantizacion y despliegue: al estar en `safetensors` y tener licencia MIT, puede convertirse a GGUF y probarse en `llama.cpp` u Ollama para medir degradacion por cuantizacion sobre tareas aritmeticas.
- Estudio de transferencia entre idiomas: el repositorio ya separa evaluaciones en `min` y `en`, por lo que puede emplearse para analizar si el ajuste en un idioma de bajos recursos afecta al rendimiento en ingles.
- Analisis de sesgos de evaluacion: con `scorer numeric_match_locale` como metrica primaria, el checkpoint permite ilustrar problematicas de equiparacion numerica entre locales al medir exactitud en matemáticas.

## Benchmarks y rendimiento

Los unicos datos publicados provienen de la model card. Se evalua con el scorer `numeric_match_locale` (metrica primaria) y se presentan intervalos de confianza Wilson al 95 %. No se proporciona referencia del modelo base, por lo que las columnas `Base` y `Delta` figuran como desconocidas.

| Eval | Condicion | Exactitud | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| `min` | dev eval (fuera de la matriz) | 0,2798 [0,256; 0,305] | 1319 | No disponible | No disponible | `sanggusti/gsm8k-min@d468efb6` |
| `en` | dev eval (fuera de la matriz) | 0,7854 [0,762; 0,807] | 1319 | No disponible | No disponible | `sanggusti/gsm8k-en@7b1298ef` |

Notas de lectura: el intervalo del benchmark en `min` es amplio (anchura aproximada de 0,049 puntos), coherente con un tamano de muestra de 1319 elementos, mientras que el resultado en `en` supera en mas de 50 puntos porcentuales al de `min`. No se han publicado resultados de MMLU, HumanEval u otros benchmarks en la informacion disponible, y no se registra el modo de decodificacion empleado. La model card advierte que la evaluacion de `dev` queda fuera de la matriz del estudio, de modo que no hay comparacion contra el base.

## Requisitos de hardware

- El repositorio ocupa 3,9 GB en `safetensors`, pero ese tamano no debe usarse para derivar la VRAM necesaria: el recuento de parametros del repositorio no esta verificado.
- Para el base etiquetado como 2B, la inferencia en `bfloat16`/`float16` se situa aproximadamente en el rango de 4-6 GB de VRAM (estimacion orientativa no verificada en este repo), lo que permitiria ejecutarlo en GPU de consumo como RTX 3060 12 GB, RTX 4070 12 GB o RTX 4090 (24 GB).
- Con cuantizacion de 8 bits o 4 bits el modelo cabria en GPUs de 8 GB, y en CPU con `llama.cpp` una vez convertido a GGUF; no se publican variantes cuantizadas.
- Opciones de despliegue plausibles por compatibilidad con `transformers` y etiqueta `endpoints_compatible`: `transformers` con `text-generation`, vLLM, TGI, `llama.cpp` u Ollama tras conversion. No hay configuracion de despliegue probada documentada en el repositorio.
- No se publican datos de latencia ni de throughput. Para cargas de 2B con ventana de contexto corta se espera un throughput alto en A100/H100 y funcional en GPU consumer, pero estos valores no estan medidos en la informacion disponible.
- El ajuste LoRA con `r=16` sobre un modelo de 2B es viable en GPU consumer para fines de entrenamiento o *smoke test*; no se especifican requisitos de entrenamiento en el repositorio.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Metrica principal publicada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-dpo-discopop-e3-s01a-qwen35-2b-pref-r1` | Base etiquetado 2B (no verificado) | No disponible | GSM8K `min` 0,2798; GSM8K `en` 0,7854 (n=1319) | MIT | Hugging Face (73 descargas, 0 likes) |
| `Qwen/Qwen3.5-2B` (modelo base) | 2B (segun etiqueta del base) | No disponible en la informacion proporcionada | No se aporta referencia del base en el repositorio | No disponible en la informacion | Hugging Face |
| Otros checkpoints del estudio `s01a_language_medium` | No disponible | No disponible | No disponible | No disponible | No listados en la informacion |
| Modelos comparables de 2B ajustados por DPO sobre GSM8K | No disponible | No disponible | No disponible | No disponible | No disponible |

No hay en la informacion proporcionada datos de benchmarks de terceros ni del base que permitan una comparacion cuantitativa; las filas sin cifras corresponden a alternativas que habria que verificar directamente en sus respectivas model cards.

## Limitaciones y advertencias

- Checkpoint de desarrollo: el autor lo describe como piloto/*smoke run*; no debe considerarse listo para produccion sin reevaluacion.
- No existe referencia del modelo base dentro de la matriz de evaluacion (`Base` y `Delta` desconocidos), por lo que no puede atribuirse ninguna mejora al metodo DiscOpop con los datos publicados.
- Los datos de entrenamiento no estan registrados en el repositorio: se desconoce la procedencia de las preferencias, el volumen de datos y posibles filtros, lo que impide evaluar riesgos de sesgo o contaminacion del benchmark.
- El rendimiento en `min` (0,2798) es bajo en terminos absolutos para GSM8K; no es adecuado para un asistente matematico fiable en ese idioma.
- La evaluacion en `en` (0,7854) se obtuvo con el mismo modelo ajustado en `min`; no se aclara si existe transferencia positiva o negativa respecto al base.
- No se documenta la longitud de contexto soportada; no debe asumirse la del modelo base sin verificacion.
- Riesgo de alucinacion inherente a modelos de 2B en razonamiento multi-paso: la metrica `numeric_match_locale` solo comprueba coincidencia numerica y puede pasar por alto razonamientos incorrectos que aciertan el resultado final.
- El scorer `numeric_match_locale` depende del locale; las cifras no son directamente comparables con otras evaluaciones de GSM8K que usen otros criterios de extraccion.
- Licencia MIT: permite uso comercial atendiendo a las obligaciones de aviso de copyright, pero deben verificarse tambien las condiciones de la licencia del modelo base `Qwen/Qwen3.5-2B`, que no se recogen en la informacion disponible.
- Modelo enfocado a investigacion (`research`), con 73 descargas y 0 likes; no hay senales de validacion comunitaria.
- No se documentan salvaguardas frente a usos indebidos, filtrado de *prompts* ni moderacion de salida.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-dpo-discopop-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de evaluacion `min`: https://huggingface.co/datasets/sanggusti/gsm8k-min (revision `d468efb6`)
- Conjunto de evaluacion `en`: https://huggingface.co/datasets/sanggusti/gsm8k-en (revision `7b1298ef`)
- Referencias citadas en la model card no enlazadas en la informacion disponible: `configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/`, `docs/experiments.md` (seccion 3)
- Otros enlaces (papers, blogs, repos, demos): no disponible
