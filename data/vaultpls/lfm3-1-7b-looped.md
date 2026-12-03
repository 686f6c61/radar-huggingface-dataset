# vaultpls/LFM3-1.7B-Looped

## Resumen

LFM3-1.7B-Looped es una variante del modelo base LiquidAI/LFM3-1.7B-Base en la que el autor (vaultpls) ha duplicado el bloque de capas 8 a 11 para ejecutarlo dos veces, cada pasada aportando medio paso residual. La modificacion es completamente training-free: no hay gradientes, ni parametros nuevos, ni datos de calibracion. El resultado es un transformer hibrido de 28 capas que mantiene la arquitectura original de Liquid AI (shortconv/attention con atencion de ventana deslizante cada cuarta capa) y que genera con una KV cache estandar, por lo que funciona en llama.cpp sin cambios en el runtime.

El modelo resuelve un problema de interes practico: mejorar el razonamiento de un modelo pequeno de 1.7B sin reentrenar, anadiendo profundidad efectiva mediante un bucle amortiguado del tipo `h <- h + 0.5 * (G(h) - h)` sobre un bloque de cuatro capas. Los parametros pasan de 1.73B a 1.97B y el fichero Q8_0 de 1.84 GB a 2.10 GB, a cambio de ganancias medibles en benchmarks de conocimiento comun y comprension.

Es relevante ahora porque demuestra que se puede aumentar la capacidad de razonamiento de un modelo abierto con una intervencion quirurgica sobre los pesos, sin coste de entrenamiento, y porque el autor publica tambien un drafter de decodificacion especulativa (DSpark) adaptado a la nueva numeracion de capas, con incrementos de throughput de hasta el 112% en JSON estructurado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido shortconv/attention (LFM3), 28 capas tras el bucle, 2048 hidden, 7680 FFN, atencion de ventana deslizante cada 4 capas |
| Parametros totales | 1.972.198.656 (1.97B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 131.072 tokens (configurado en llama-server con `-c 131072`) |
| Tipos de cuantizacion | GGUF Q8_0 publicado; pesos safetensors en bfloat16; otras cuantizaciones no disponibles |
| Idiomas soportados | en, ar, zh, fr, de, it, ja, ko, pt, es, vi, th, id, hi, ru, pl |
| Licencia | LFM Open License v1.0 (lfm1.0), uso comercial limitado por el umbral de ingresos de la Seccion 5 |
| Formato de pesos | safetensors (transformers, con `trust_remote_code`), GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base LFM3-1.7B-Base es un transformer hibrido de 24 capas con 2048 dimensiones ocultas, 7680 en la FFN y atencion de ventana deslizante cada cuarta capa, combinando capas de convolucion corta (shortconv) con capas de atencion. La modificacion de vaultpls duplica las capas 8 a 11 como nuevas capas 12 a 15, multiplica por 0.5 los pesos `post_attention_norm.weight` y `post_ffw_norm.weight` tanto en las originales como en las copias, y renumera todas las capas posteriores, dejando `block_count` en 28. El amortiguamiento se aplica en las post-norms porque estas operan sobre la salida de la rama antes de la suma residual; escalar `o_proj` o `w2` en su lugar seria dividido por la RMSNorm siguiente.

No hay entrenamiento, fine-tuning, merging ni datos de calibracion. El autor verifico la equivalencia exacta contra un wrapper de referencia en runtime: diferencia maxima de logits de 0.0 y factor 0.5 en cada tensor escalado del GGUF. La tecnica esta inspirada en el articulo arXiv 2605.23872 sobre looping training-free con sub-pasos amortiguados. El modelo es un checkpoint base, no instruction-tuned, aunque con la plantilla de chat emite una traza de pensamiento en `reasoning_content`.

## Capacidades

- Generacion de texto autoregresiva en 17 idiomas, incluido el castellano.
- Razonamiento de conocimiento comun y comprension lectora mejorados respecto al base (ARC-Easy, ARC-Challenge, HellaSwag, WinoGrande).
- Reduccion de perplejidad en modelado de lenguaje (wikitext PPL de 24.73 a 23.62 en HF, de 18.29 a 17.87 en llama.cpp Q8).
- Generacion de JSON estructurado con buen rendimiento bajo decodificacion especulativa DSpark.
- Aritmetica basica y tareas de sentido comun (PIQA, BoolQ) a niveles similares al base.
- Capacidad de "thinking mode" via plantilla de chat (`reasoning_content`), desactivable con `chat_template_kwargs: {"enable_thinking": false}`.
- Compatibilidad con decodificacion especulativa mediante el drafter DSpark separado (bloque de 8, ~316M parametros).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponible.

## Casos de uso

- Evaluacion de tecnicas de profundidad sin entrenamiento: el modelo sirve como banco de pruebas reproducible para investigar bucles amortiguados en transformers pequenos, ya que el autor documenta resultados negativos y controles pareados.
- Generacion de texto en produccion con llama.cpp: al ser un modelo de 28 capas estandar, se despliega con `llama-server -ngl 99 -fa on -c 131072 --jinja` y KV cache convencional, sin parches en el runtime.
- Servicio multilingue de completado de texto: cubre 17 idiomas con contexto de 131k tokens, adecuado para resumen y continuacion de documentos largos.
- Generacion de JSON estructurado en pipelines: con el drafter DSpark se midio +112% de throughput en JSON (+172% con n-max 6), lo que lo hace util para extraccion de datos y APIs.
- Tareas de razonamiento de conocimiento comun en entornos con poca VRAM: las mejoras en ARC-Easy (+8.4 pp a 5-shot) y ARC-Challenge (+4.1 pp) lo hacen viable para QA educativo o trivia sobre GPU de consumo.
- Investigacion de decodificacion especulativa: el par modelo+drafter permite medir aceptacion de borradores (~34% en prosa, ~66% en JSON) y coste agregado en despliegues paralelos.
- Base para fine-tuning posterior: al ser un checkpoint base con licencia LFM v1.0, puede servir de punto de partida para ajuste supervisado en dominios concretos.

## Benchmarks y rendimiento

| Benchmark | Base | LFM3-1.7B-Looped | Delta |
|---|---|---|---|
| ARC-Easy 5-shot (n=1000) | 60.8 | 69.2 | +8.4 pp (p=2.4e-9) |
| ARC-Challenge 5-shot (n=1000) | 30.0 | 34.1 | +4.1 pp |
| HellaSwag 0-shot (n=10042) | 53.6 | 54.3 | +0.7 pp (p=0.006) |
| WinoGrande 0-shot (n=1267) | 54.7 | 57.4 | +2.7 pp (p=0.014) |
| ARC-Easy 0-shot (n=2376) | 38.5 | 41.0 | +2.5 pp (p=0.0001) |
| ARC-Challenge 0-shot (n=1172) | 26.1 | 27.7 | +1.6 pp (p=0.073) |
| PIQA 0-shot (n=1838) | 60.3 | 60.6 | +0.3 pp (no significativo) |
| BoolQ 0-shot (n=3270) | 75.4 | 74.8 | -0.6 pp (no significativo) |
| wikitext PPL (HF) | 24.73 | 23.62 | -4.5% |
| wikitext PPL (llama.cpp Q8) | 18.29 | 17.87 | -2.3% |

Throughput en RTX 4070 con Q8_0, `-ngl 99`, llama-bench aislado: pp512 de 18184 a 16699 t/s y tg128 de 160.31 a 142.55 t/s. Con decodificacion especulativa DSpark, single stream, greedy, contexto de 16k y generaciones de 160 tokens (base ~183 t/s): +45% en prosa, +112% en JSON estructurado (+172% con n-max 6) y +95% en aritmetica.

## Requisitos de hardware

- VRAM estimada: el fichero Q8_0 ocupa 2.10 GB; con KV cache para 131k tokens el consumo crece de forma proporcional al contexto, por lo que se recomienda al menos 8-12 GB para contextos largos.
- GPU recomendadas: RTX 4070 (medido por el autor), RTX 4090, A100, H100. Cabe holgadamente en cualquier GPU de consumo con 8 GB o mas para contextos moderados.
- Cabe en GPU de consumo: si, incluidas RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070 y superiores.
- Opciones de despliegue: llama.cpp (master >= `1014775c8`, con soporte de arquitectura LFM3), `llama-server` con `--jinja`, transformers con `trust_remote_code` y los ficheros `modeling_lfm3.py`, `configuration_lfm3.py` y `lfm3_conv.py` de la carpeta `hf/`.
- Latencia y throughput: tg128 de 142.55 t/s en RTX 4070 Q8_0; pp512 de 16699 t/s. Con DSpark single stream se alcanzan incrementos de hasta +112% en JSON. En `--parallel 8` con KV cache unificada el drafter cuesta ~26% de throughput agregado, por lo que se recomienda solo single-stream.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| LFM3-1.7B-Looped | 1.97B | 131.072 | LFM v1.0 (comercial con umbral) | 28 capas, bucle training-free, GGUF y safetensors |
| LiquidAI/LFM3-1.7B-Base | 1.73B | no disponible en la informacion | LFM v1.0 | Modelo base de 24 capas, sin bucle |
| Otros modelos de ~2B comparables | no disponible | no disponible | no disponible | No se proporcionan datos de benchmarks de terceros en la informacion |

## Limitaciones y advertencias

- Es un checkpoint base, no instruction-tuned: con la plantilla de chat emite traza de pensamiento y devuelve `content` vacio si `max_tokens` es demasiado bajo. Usar `/v1/completions` para texto plano o desactivar `enable_thinking`.
- Las ganancias dependen de la configuracion: +8.4 pp en ARC-Easy a 5-shot frente a +2.5 pp a 0-shot. No se ejecutaron los ajustes canonicos de 25-shot en ARC ni 10-shot en HellaSwag.
- Los bucles en capas tardias degradan el modelo; no mover la ventana al ultimo cuarto sin volver a medir.
- Coste: ~11% mas lento en decodificacion y ~14% mas grande el fichero respecto al base.
- No se aplico ajuste de seguridad mas alla del que trae el modelo base.
- Licencia LFM Open License v1.0 con uso comercial limitado por el umbral de ingresos de la Seccion 5; revisar `LICENSE` y `NOTICE` antes de uso en produccion.
- No esta afiliado ni respaldado por Liquid AI; "LFM" se usa solo para describir el origen de los pesos.
- Riesgo de alucinacion y sesgos: no disponible en la informacion proporcionada.
- El drafter DSpark no es bit-identico en modo greedy respecto a la ejecucion sin drafter, por lo que no debe usarse para benchmarks reproducibles.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/vaultpls/LFM3-1.7B-Looped
- Modelo base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base
- Licencia del base: https://huggingface.co/LiquidAI/LFM3-1.7B-Base/blob/main/LICENSE
- Drafter DSpark: https://huggingface.co/vaultpls/LFM3-1.7B-DSpark-loop-taps
- Articulo de referencia sobre looping training-free: arXiv 2605.23872
