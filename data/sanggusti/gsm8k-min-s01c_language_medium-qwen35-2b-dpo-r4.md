# sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4

## Resumen

`sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4` es un checkpoint experimental de ajuste fino por preferencias (DPO con funcion de perdida sigmoide) derivado de `Qwen/Qwen3.5-2B`. Lo publica el usuario sanggusti como parte de un estudio de ajuste nativo de preferencias (`s01c_language_medium`, semilla 44) orientado a mejorar el razonamiento aritmetico en minangkabau (`min`), una lengua de Indonesia con muy pocos recursos. La adaptacion se aplica mediante LoRA de rango 16 sobre todas las capas lineales del modelo base.

El objetivo del checkpoint es medir si el ajuste DPO sobre pares de preferencia sinteticos generados con recompensas (RFT) mejora la precision aritmetica del modelo base en ese idioma sin degradar el rendimiento en ingles. La evaluacion del autor registra una mejora de +2,35 puntos en la prueba `gsm8k-min` (de 0,2775 a 0,3010) y de +0,61 puntos en `gsm8k-en` (de 0,7908 a 0,7968), ambas sobre 1319 ejemplos.

Es relevante como artefacto de investigacion reproducible: la model card documenta hiperparametros completos, revisiones fijadas del dataset y del modelo base, y una evaluacion con intervalos de Wilson al 95 %. No obstante, es un checkpoint de estudio con 141 descargas, licencia MIT y etiqueta explicita de "research artifact", no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autoregresivo (`qwen3_5_text`), adaptado con LoRA sobre el modelo base Qwen/Qwen3.5-2B |
| Parametros totales | No disponible (el recuento del hub no esta verificado; no se debe inferir a partir del tamano de pesos) |
| Parametros activos | No disponible (no es un modelo Mixture of Experts) |
| Longitud de contexto | No disponible; la longitud maxima de entrenamiento documentada (`max_length`) es 3072 tokens |
| Tipos de cuantizacion | No disponible (solo se publican pesos safetensors; no hay GGUF ni cuantizaciones oficiales) |
| Idiomas soportados | `min` (minangkabau); el tag declara `indonesian-languages` y la evaluacion cubre tambien ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (`transformers`) |

## Arquitectura y entrenamiento

El checkpoint parte de `Qwen/Qwen3.5-2B`, un modelo de la familia Qwen3.5 con componente de texto identificado como `qwen3_5_text`. Sobre el se aplica un adaptador LoRA con `lora_r` 16 y `lora_alpha` 32 (escala efectiva 2), `lora_dropout` 0,05 y modulos entrenables `all-linear`: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, junto con las proyecciones de un posible bloque recurrentizado (`in_proj_qkv`, `in_proj_z`, `in_proj_b`, `in_proj_a` y `out_proj`). El metodo de optimizacion es DPO con perdida sigmoide (`loss_types: ['sigmoid']`, `beta` 0,1).

El entrenamiento usa el dataset `sanggusti/gsm8k-min-rft-pairs` en la revision `1294e188107fd28a43e02ba1e38356f1cab8009e`, con 329 filas y una cobertura declarada de 0,329. Los hiperparametros registrados son: batch efectivo 4 (`batch_size` 4, `per_device_batch_size` 1, `gradient_accumulation_steps` 4), aprendizaje 5e-6 con planificador coseno, `warmup_ratio` 0,03, `scheduler_num_cycles` 0,5, 3 epocas, `max_grad_norm` 1,0, `weight_decay` 0,0, `truncation_mode` `keep_end` y `train_on_inputs` activado. La evaluacion usa el scorer `numeric_match_locale` con temperatura 0,0 y 2048 tokens maximos de generacion.

## Capacidades

- Generacion de texto conversacional en minangkabau, dado que el adaptador se entrena sobre una tarea de respuesta aritmetica en ese idioma.
- Razonamiento aritmetico de tipo GSM8K: la evaluacion reporta 0,3010 de precision en `gsm8k-min` y 0,7968 en `gsm8k-en`.
- Capacidad multilingue limitada: soporta minangkabau e ingles segun los datos de evaluacion publicados.
- Hereda las capacidades del modelo base `Qwen/Qwen3.5-2B`, pero la model card no documenta tool calling, function calling, agentes ni modo de pensamiento para este checkpoint.
- No se documentan capacidades de vision, audio ni decodificacion especulativa.

## Casos de uso

- Evaluacion academica de ajuste DPO en lenguas de bajos recursos: el checkpoint sirve como punto de comparacion reproducible en estudios sobre minangkabau, gracias a la documentacion de hiperparametros, revisiones fijadas y metricas con intervalos de Wilson.
- Investigacion sobre regresion entre idiomas: permite medir el coste en ingles (delta de +0,61 puntos en `gsm8k-en`) al mejorar el rendimiento en el idioma objetivo (`gsm8k-min`).
- Prototipos de tutoria matematica elemental en minangkabau: el modelo puede resolver problemas aritmeticos cortos en ese idioma, aunque con una precision de tan solo el 30,1 %, insuficiente para uso real.
- Banco de pruebas de pipelines de ajuste por preferencias: sus hiperparametros LoRA y DPO sigmoide pueden reutilizarse como plantilla en otros experimentos de la serie `s01c_language_medium`.
- Base para un ajuste adicional: al ser un adaptador LoRA sobre Qwen3.5-2B con licencia MIT, otros grupos pueden continuar el entrenamiento o combinar adaptadores en entornos academicos.
- Generacion de pares de preferencia sinteticos: el estudio documenta el uso de RFT (`gsm8k-min-rft-pairs`) y este checkpoint se presta a compararlo con versiones obtenidas por otros metodos de alineamiento.

## Benchmarks y rendimiento

Evaluacion por `numeric_match_locale`, temperatura 0,0, maximo 2048 tokens de generacion; intervalos de Wilson al 95 %; delta medido frente al modelo base fijado en la misma particion.

| Evaluacion | Condicion | Precision | n | Base | Delta | Dataset |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,7968 [0,774; 0,818] | 1319 | 0,7908 | +0,61 | `sanggusti/gsm8k-en@675872dd` |
| min | DPO-sigmoid nativo | 0,3010 [0,277; 0,326] | 1319 | 0,2775 | +2,35 | `sanggusti/gsm8k-min@d468efb6` |

No hay resultados publicados de MMLU, HumanEval, GSM8K estandar u otros benchmarks en la informacion disponible. Los dos deltas tambien son compatibles con el ruido estadistico: el intervalo de confianza del resultado en `en` solapa ampliamente con el del modelo base, y el desplazamiento en `min` es de apenas 2,35 puntos sobre una precision baja.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la model card. El tamano del repositorio es de 3,9 GB, pero el alcance del recuento de parametros no esta verificado y no se debe inferir el tamano de los pesos ni la VRAM a partir de el.
- GPU recomendadas: no documentadas por el autor.
- Encaje en GPU de consumo: no disponible como dato verificado; conviene comprobar el tamano real de los tensores antes de asumir ejecucion en tarjetas de 8, 16 o 24 GB.
- Opciones de despliegue: la libreria declarada es `transformers` con pesos safetensors, y el repositorio lleva la etiqueta `endpoints_compatible`. No hay versiones GGUF, ni soporte documentado para llama.cpp, Ollama o TGI, aunque vLLM puede cargar el modelo base en safetensors si la arquitectura `qwen3_5_text` esta soportada por la version instalada.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Este checkpoint (`sanggusti/...-dpo-r4`) | No disponible (base de 2B segun el nombre del ID) | No disponible; `max_length` de entrenamiento 3072 | MIT | Adaptador/checkpoint DPO sobre Qwen3.5-2B, 141 descargas, 0 likes |
| `Qwen/Qwen3.5-2B` (modelo base) | No disponible en la informacion proporcionada | No disponible | No disponible en la informacion proporcionada | Referencia de comparacion del autor; obtiene 0,7908 en `gsm8k-en` y 0,2775 en `gsm8k-min` |
| Otros checkpoints de la serie `s01c_language_medium` | No disponible | No disponible | No disponible | Configuracion comun en `configs/series/s01c_language_medium.yaml`; no se detallan resultados aqui |

No se dispone de datos de modelos comparables externos en la informacion proporcionada.

## Limitaciones y advertencias

- Es un artefacto de investigacion: la propia model card lo etiqueta como "Research artifact" y remite a los informes del estudio para delimitar su alcance.
- Rendimiento bajo en el idioma objetivo: la precision en `gsm8k-min` es de 0,3010, por lo que no es util para aplicaciones donde se espere una alta tasa de acierto.
- Delata de mejora pequena y con incertidumbre: +2,35 puntos en `min` y +0,61 en `en`, con intervalos de confianza al 95 % que deberian tenerse en cuenta antes de defender mejoras reales.
- Datos de entrenamiento escasos: solo 329 filas con cobertura 0,329, lo que limita la generalizacion del ajuste.
- Riesgo de alucinacion en generaciones aritmeticas y conversacionales, como en cualquier modelo de su tamano ajustado sobre un conjunto reducido.
- La model card no documenta sesgos conocidos; conviene asumir los del modelo base y los del corpus de minangkabau empleado.
- Licencia MIT, sin restricciones comerciales declaradas, pero al heredar del modelo base debe revisarse la licencia de `Qwen/Qwen3.5-2B` antes de un uso comercial.
- El contexto maximo operativo no esta declarado; el unico dato relacionado es la longitud de entrenamiento de 3072 tokens.
- Los hiperparametros DPO se entrenaron con `train_on_inputs` activado y truncado `keep_end`, detalles que pueden afectar a la reproducibilidad fuera del pipeline original.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/gsm8k-min-s01c_language_medium-qwen35-2b-dpo-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-min-rft-pairs
- Dataset de evaluacion en minangkabau: https://huggingface.co/datasets/sanggusti/gsm8k-min
- Dataset de evaluacion en ingles: https://huggingface.co/datasets/sanggusti/gsm8k-en
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
