# sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r3

## Resumen

`sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r3` es un checkpoint de ajuste fino mediante DPO con funcion de perdida sigmoide, publicado por el usuario sanggusti y derivado del modelo base Qwen/Qwen3.5-2B. Forma parte de un estudio de ajuste por preferencias nativas orientado a lenguas con pocos recursos, en este caso el javanes (`jv`), aplicado sobre el conjunto de datos `sanggusti/gsm8k-jv-rft-pairs`, con 325 filas y una cobertura declarada del 0,325.

El modelo resuelve un problema muy concreto: mejorar la precision aritmetica en javanes sin degradar el comportamiento en ingles. Segun la evaluacion del autor, el checkpoint sube 2,96 puntos porcentuales en javanes (0,2646 frente a 0,2350 del base) y 2,12 puntos en ingles (0,8120 frente a 0,7908). Es relevante como artefacto de investigacion reproducible: publica semilla (33), hiperparametros completos, revisiones fijadas del dataset y exportaciones de evaluacion con intervalos de Wilson al 95 %.

Se trata de un adaptador LoRA entrenado sobre un transformer decoder-only de 2B parametros con contexto de entrenamiento de 3072 tokens, licencia MIT, y con un tamano de repositorio de 3,9 GB. El checkpoint se distribuye en formato safetensors y es compatible con `transformers`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (`qwen3_5_text`), ajuste fino con LoRA (r=16, alpha=32) |
| Parametros totales | No disponible (el modelo base se identifica como Qwen/Qwen3.5-2B; el recuento exacto de parametros del checkpoint no esta verificado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 3072 tokens en entrenamiento (`max_length`); contexto nativo del base no disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Javanes (`jv`) como idioma objetivo; evaluado tambien en ingles |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint parte de Qwen/Qwen3.5-2B, un transformer decoder-only de la familia Qwen3.5. El ajuste se realiza con preferencias (DPO) usando la variante de perdida sigmoide (`dpo_sigmoid`), con beta=0,1, 3 epocas, tasa de aprendizaje 5e-06, scheduler coseno con `warmup_ratio` de 0,03, `weight_decay` de 0,0 y `max_grad_norm` de 1,0. El lote efectivo es 4 (batch 4 con `gradient_accumulation_steps` 4 y batch por dispositivo 1).

El adaptador LoRA emplea rango 16, alpha 32 y dropout 0,05 sobre todos los modulos lineales (`all-linear`), incluyendo proyecciones de atencion, MLP y proyecciones internas del bloque lineal (`in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`), lo que indica una arquitectura hibrida con componentes lineales dentro del bloque. El entrenamiento usa `train_on_inputs=True` y truncado `keep_end`. Los datos provienen de `sanggusti/gsm8k-jv-rft-pairs` en la revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`, con 325 filas y cobertura 0,325. No se documenta RLHF adicional, numero total de tokens de entrenamiento ni composicion completa del dataset.

## Capacidades

- Generacion de texto conversacional en javanes y en ingles.
- Razonamiento aritmetico y resolucion de problemas de tipo GSM8K.
- Evaluacion con emparejamiento numerico por locale (`numeric_match_locale`), lo que indica soporte de formatos numericos localizados.
- Ajuste por preferencias para alinear respuestas con pares de preferencia del dominio GSM8K-jv.
- Capacidad multilingue limitada: el idioma objetivo es `jv`, con regresion medida en `en`.
- No se documenta soporte explicito de tool calling, function calling, agentes ni modo de razonamiento extendido.
- No se documentan capacidades de vision, audio ni multimodalidad.

## Casos de uso

- Investigacion en ajuste por preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de control reproducible (semilla 33, hiperparametros completos) para comparar metodos DPO (sigmoide frente a otras variantes) sobre javanes.
- Evaluacion de regresion multilingue: util para medir si el ajuste en javanes degrada o mejora el rendimiento en ingles, con datos de referencia ya publicados (0,8120 en `en` y 0,2646 en `jv`).
- Generacion de respuestas aritmeticas en javanes para tutoria educativa: el modelo esta ajustado sobre problemas GSM8K traducidos al javanes, por lo que puede usarse como base para prototipos de asistente de matematicas escolares en ese idioma.
- Estudio de robustez de DPO en dominios estrechos: con solo 325 filas de entrenamiento, el modelo permite analizar sobreajuste, deriva de idioma y estabilidad de la perdida sigmoide en regimen de baja cobertura (0,325).
- Punto de partida para ajustes adicionales: al ser un adaptador LoRA sobre Qwen/Qwen3.5-2B, puede combinarse o continuarse con otros adaptadores orientados a tareas especificas en javanes.
- Validacion de pipelines de evaluacion con emparejamiento numerico por locale: el modelo y sus exportaciones de evaluacion permiten probar metricas `numeric_match_locale` con intervalos de Wilson al 95 %.
- Prototipos de bajo coste en entornos de investigacion: el tamano de 2B y el despliegue via `transformers` facilitan la experimentacion en una unica GPU.

## Benchmarks y rendimiento

Datos publicados en la model card (scorer `numeric_match_locale`, temperatura de decodificacion 0,0, `max_tokens` 2048, intervalos de Wilson al 95 %):

| Evaluacion | Condicion | Precision | n | Base | Delta (pp) | Datos de evaluacion |
|---|---|---|---|---|---|---|
| en | Regresion en ingles, checkpoint DPO | 0,8120 [0,790; 0,832] | 1319 | 0,7908 | +2,12 | `sanggusti/gsm8k-en@675872dd` |
| jv | Checkpoint DPO sigmoide nativo | 0,2646 [0,241; 0,289] | 1319 | 0,2350 | +2,96 | `sanggusti/gsm8k-jv@2b92d78b` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la informacion disponible. No se publican comparaciones frente a modelos alternativos.

## Requisitos de hardware

- El autor no publica estimaciones de VRAM. Como referencia del modelo base (Qwen/Qwen3.5-2B, transformer de 2B parametros), la inferencia en bf16 suele situarse en torno a 4-6 GB de VRAM, pero este dato no esta verificado en la ficha del modelo.
- El tamano del repositorio es de 3,9 GB, lo que incluye pesos safetensors y artefactos del adaptador.
- GPU recomendadas: no disponibles en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no confirmada por el autor; el tamano de 2B sugiere que puede caber en GPU consumer, pero no se aporta medicion.
- Opciones de despliegue: libreria `transformers` (etiqueta `endpoints_compatible` y pipeline `text-generation`). No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, ni formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| gsm8k-jv-DPO (este) | Base 2B, LoRA r=16 | 3072 (entrenamiento) | MIT | Hugging Face (109 descargas) |
| Alternativas comparables | No disponible | No disponible | No disponible | No disponible |

No se dispone en la informacion proporcionada de resultados de otros modelos de la misma categoria para comparar parametros, contexto, rendimiento y licencia.

## Limitaciones y advertencias

- El propio autor lo etiqueta como `research artifact` y remite a los informes del estudio para acotar su alcance; no esta pensado como modelo de produccion.
- Precision absoluta baja en javanes (0,2646): el modelo falla aproximadamente 3 de cada 4 problemas GSM8K en ese idioma, por lo que no es fiable para uso educativo o de atencion al cliente sin supervision.
- Datos de entrenamiento muy reducidos (325 filas, cobertura 0,325) y 3 epocas: riesgo alto de sobreajuste y de generalizacion limitada fuera de la distribucion de GSM8K-jv.
- Riesgo de alucinacion en razonamiento aritmetico, especialmente con max_tokens altos y problemas largos.
- Sesgos conocidos: no documentados por el autor.
- Idiomas: solo se documenta javanes (objetivo) e ingles (regresion); el comportamiento en otras lenguas no esta evaluado.
- Licencia MIT: permite uso comercial sin restricciones documentadas, aunque el autor no certifica aptitud para produccion.
- El recuento de parametros y el uso de VRAM no estan verificados; no deben inferirse del tamano del repo ni de la etiqueta del base.
- No se documentan politicas de seguridad, filtrado de contenido ni evaluaciones de toxicidad.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-jv-s01c_language_medium-qwen35-2b-dpo-r3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-jv-rft-pairs (revision `0aacaf1a43006cd14d221a3e0f8f2b38279ae5d0`)
- Dataset de evaluacion en ingles: `sanggusti/gsm8k-en@675872dd`
- Dataset de evaluacion en javanes: `sanggusti/gsm8k-jv@2b92d78b`
- No se han encontrado papers, blogs, repositorios de codigo ni demos adicionales en la informacion disponible.
