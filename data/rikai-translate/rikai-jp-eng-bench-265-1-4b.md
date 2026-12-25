# rikai-translate/rikai-jp-eng-Bench-265-1.4B

## Resumen

Rikai 1.4B es un modelo de traduccion bidireccional japones-ingles desarrollado por rikai-translate, obtenido mediante fine-tuning de cyberagent/CAT-Translate-1.4b. Con 1.407.538.944 parametros (aproximadamente 1,4 mil millones), el modelo esta disenado para funcionar completamente offline y en dispositivos, con versiones cuantizadas de tan solo 763 MB en 4 bits MLX y 931 MB en GGUF Q4_K_M.

El modelo aborda la traduccion automatica ja↔en de alta calidad en entornos con recursos limitados, un nicho tradicionalmente dominado por modelos mucho mas grandes. Su relevancia radica en que iguala o supera en la mayoria de metricas automaticas a CAT-Translate-3.3B, con 2,4 veces su velocidad de decodificacion, manteniendo una licencia MIT permisiva para uso comercial.

La arquitectura es de tipo transformer con atencion causal y modo prefix-lm, compatible con llama.cpp, MLX y transformers. Dispone de una bateria de evaluacion de 26 dominios (1.550 items con referencias humanas) y una prueba ciega de 500 lineas evaluada por un juez LLM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo llama, prefix-lm, atencion causal |
| Parametros totales | 1.407.538.944 (~1,4B) |
| Parametros activos | No aplica (denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | fp16 (safetensors), MLX 8-bit affine (group size 64), MLX 4-bit affine (group size 64), GGUF Q8_0 y Q4_K_M |
| Idiomas soportados | Japones (ja), ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors, MLX, GGUF |

## Arquitectura y entrenamiento

El modelo es un fine-tuning de cyberagent/CAT-Translate-1.4b con arquitectura tipo llama y atencion causal en modo prefix-lm. Para la traduccion se emplea una mascara de prefijo (prefix mask) durante la decodificacion, lo que permite obtener mejores resultados que la generacion autoregresiva estandar. El repositorio ocupa 10,0 GB e incluye pesos en safetensors (fp16, ~2,8 GB), MLX 8-bit (1,5 GB), MLX 4-bit (763 MB) y GGUF Q8_0/Q4_K_M (1,5 GB / 931 MB).

Los datos de entrenamiento fueron filtrados mediante shingles de 12 caracteres contra los conjuntos de evaluacion, de modo que ninguno de los items del 26-domain gate ni de la prueba ciega de 500 lineas estuvo en el entrenamiento. El autor indica ademas que el modelo fue entrenado con un juez LLM (Claude Sonnet 5.5) para alinear la calidad de las traducciones. No se publican detalles sobre el numero total de tokens de entrenamiento, la composicion del dataset ni el uso de RLHF o DPO. Destaca la decodificacion con mascara de prefijo y la disponibilidad de variantes cuantizadas para ejecucion en dispositivo.

## Capacidades

- Traduccion bidireccional japones→ingles e ingles→japones.
- Generacion de texto con pipeline `translation` y `text-generation`.
- Modo conversacional (`conversational`) y compatibilidad con endpoints y text-generation-inference.
- Ejecucion offline en dispositivo mediante llama.cpp, MLX y transformers.
- Decodificacion con prefix-lm (prefix mask) optimizada para traduccion.
- Compatibilidad con `llama.cpp` y `MLX` para cuantizaciones 8-bit y 4-bit.
- No se mencionan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Traduccion offline en dispositivos: el modelo puede traducir ja↔en localmente en portatiles Apple silicon o equipos de escritorio sin conexion, gracias a las versiones MLX 4-bit (763 MB) y GGUF Q4_K_M (931 MB), con 147 tok/s en M4 Pro a 8-bit.
- Atencion al cliente bilingue japones-ingles: integrado en sistemas de chat, permite traducir mensajes en tiempo real sin enviar datos a servicios en la nube, reduciendo la exposicion de informacion sensible.
- Traduccion de documentacion tecnica: admite documentos completos (las pruebas incluyen parrafos FLORES-200 y WMT24++), util para localizar manuales y guias de producto con referencias humanas de calidad.
- Traduccion de subtitulos y contenido audiovisual: por su velocidad (hasta 147 tok/s en M4 Pro) y tamano reducido, es adecuado para procesar guiones y transcripciones en lotes en un portatil.
- Localizacion de comercio electronico: las pruebas cubren dominios de anuncios, e-commerce y resenas de usuarios (WMT23), por lo que el modelo puede traducir fichas de producto y opiniones con matices de dominio.
- Interpretacion en entornos medicos y legales: el 26-domain gate incluye interpretacion judicial y EJMMT medical; el modelo puede servir como asistente de traduccion preliminar, siempre con revision humana.
- Proyectos de investigacion con licencia permisiva: al ser MIT, puede integrarse en pipelines academicos y comerciales sin restricciones, включая distribucion en aplicaciones de escritorio.

## Benchmarks y rendimiento

Resultados del 26-domain gate (1.550 items con referencias humanas, decodificacion greedy a 8-bit MLX salvo donde se indique):

| Metrica | rikai 1.4B | CAT-1.4B | CAT-3.3B | CAT-7B |
|---|---|---|---|---|
| CometKiwi ↑ | 0,8425 | 0,8353 | 0,8430 | 0,8430 |
| MetricX-24-QE error ↓ | 2,75 | 3,04 | 2,76 | 2,78 |
| MetricX-24 error ↓ | 3,16 | 3,51 | 3,14 | 3,14 |
| COMET-22 ↑ | 0,8632 | 0,8513 | 0,8616 | 0,8645 |
| BLEU ↑ | 23,88 | 19,41 | 23,22 | 26,07 |
| chrF++ ↑ | 38,33 | 35,31 | 38,31 | 40,17 |

Resultados en la prueba ciega de 500 lineas y del juez LLM:

| Metrica | rikai 1.4B | rikai 0.8B | CAT-1.4B | CAT-3.3B | CAT-7B |
|---|---|---|---|---|---|
| Blind 500, CometKiwi ↑ | 0,8081 | 0,8020 | 0,7992 | 0,8046 | 0,8061 |
| Blind 500, MetricX-24-QE ↑ | 0,8684 | 0,8586 | 0,8493 | 0,8604 | 0,8663 |
| Blind 500 en→ja, MetricX-24-QE ↑ | 0,8475 | 0,8436 | 0,8279 | 0,8428 | 0,8503 |
| Juez LLM (0-100) ↑ | 66,9 | 60,3 | 60,6 | 71,6 | 73,4 |
| Traducciones con error critico ↓ | 3,8% | 6,2% | 7,8% | 2,0% | 1,4% |
| Velocidad, tok/s (M4 Pro, 8-bit MLX) ↑ | 147 | 217 | 146 | 61 | 28 |

Comparacion adicional del autor (juez LLM, 500 lineas ciegas): TranslateGemma-4B obtuvo 63,7 frente a los 66,9 de rikai 1.4B y los 60,6 de CAT-Translate-1.4B.

## Requisitos de hardware

- VRAM estimada para inferencia: ~2,8 GB en fp16, ~1,5 GB en MLX 8-bit o GGUF Q8_0, ~763-931 MB en 4-bit (MLX 4-bit / GGUF Q4_K_M).
- GPU recomendadas: no se publican recomendaciones especificas; por tamano cabe en cualquier GPU con al menos 4 GB de VRAM (RTX 3050, RTX 4060, RTX 4090, A100, H100). El benchmark del autor se ejecuto en Apple M4 Pro.
- Cabe en GPU de consumo: si, en tarjetas con 4 GB o mas; tambien en Apple silicon mediante MLX.
- Opciones de despliegue: llama.cpp (GGUF Q8_0/Q4_K_M), MLX 8-bit y 4-bit, transformers (safetensors), text-generation-inference y endpoints compatibles.
- Latencia y throughput: 147 tok/s en M4 Pro con MLX 8-bit y decodificacion greedy; no se publican latencias para GPU dedicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Licencia | Evaluacion juez LLM (0-100) | Velocidad (M4 Pro, 8-bit MLX) |
|---|---|---|---|---|
| rikai jp<->eng Bench 265 1.4B | 1,4B | MIT | 66,9 | 147 tok/s |
| rikai jp<->eng Bench 265 0.8B | ~0,8B | MIT | 60,3 | 217 tok/s |
| CAT-Translate-1.4B | ~1,4B | no disponible en la informacion | 60,6 | 146 tok/s |
| CAT-Translate-3.3B | ~3,3B | no disponible en la informacion | 71,6 | 61 tok/s |
| TranslateGemma-4B | ~4B | no disponible en la informacion | 63,7 | no disponible |

En metricas automaticas como BLEU, chrF++ y MetricX-24, rikai 1.4B supera a CAT-1.4B de forma consistente y se acerca a CAT-3.3B-β y CAT-3.3B, con un tamano 2,4 veces menor y una velocidad de decodificacion superior. En evaluacion con juez LLM, CAT-3.3B y CAT-7B obtienen puntuaciones mas altas (71,6 y 73,4), a costa de mayor tamano y menor velocidad.

## Limitaciones y advertencias

- Solo soporta japones e ingles; no esta entrenado para otros pares de idiomas.
- Riesgo de alucinacion en textos largos o especializados, aunque la tasa de traducciones con error critico reportada es del 3,8 % en la prueba ciega.
- La puntuacion del juez LLM (66,9) es inferior a la de modelos mas grandes como CAT-3.3B (71,6) o CAT-7B (73,4); para produccion de alta exigencia conviene revision humana.
- Los benchmarks estan realizados con decodificacion greedy a 8-bit MLX y el prompt recomendado por el autor; el rendimiento puede variar con otras cuantizaciones o prompts.
- No se han publicado datos de sesgos, cobertura de longitud de contexto ni comportamiento en entornos muy dominios-especificos fuera de los 26 dominios evaluados.
- Licencia MIT: permite uso comercial y modificacion sin restricciones significativas, aunque conviene atribuir al autor y al modelo base (cyberagent/CAT-Translate-1.4b).
- El modelo esta orientado a traduccion; usarlo como modelo generativo conversacional general puede dar resultados pobres.
- No se dispone de informacion sobre soporte de tool calling, agentes o razonamiento multi-paso.

## Enlaces

- Hugging Face: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-1.4B
- Modelo base: https://huggingface.co/cyberagent/CAT-Translate-1.4b
- Variante 0.8B: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-0.8B
- Variante 3.3B alpha: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-3.3B-alpha
- Resultados por dominio: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-1.4B/blob/main/per_domain_results.md
- Articulo arXiv citado en metadatos: arxiv:2606.21413
- Carpeta MLX 8-bit: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-1.4B/tree/main/mlx-8bit
- Carpeta MLX 4-bit: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-1.4B/tree/main/mlx-4bit
- Carpeta GGUF: https://huggingface.co/rikai-translate/rikai-jp-eng-Bench-265-1.4B/tree/main/gguf
