# Piolodiusz/translator-en-pl-235m-v2-FP8

## Resumen

TranslatorUM EN->PL 235M v2.0 FP8 es una version cuantizada en FP8 del modelo de traduccion ingles-polaco `Piolodiusz/translator-en-pl-235m-v2`, desarrollado por el usuario Piolodiusz. Se trata de un transformer encoder-decoder compacto de 235,3 millones de parametros entrenado desde cero en PyTorch puro, especializado exclusivamente en la direccion de traduccion EN -> PL. El paquete FP8 reduce el peso de `model.safetensors` un 42% (de 448,45 MB en BF16 a 260,34 MB) manteniendo las capas sensibles en bfloat16.

El modelo resuelve un problema muy concreto: ofrecer traduccion de alta calidad en un unico par de idiomas con una huella de memoria y unos requisitos de computo muy reducidos, de forma que pueda desplegarse en hardware modesto o en entornos con restricciones de VRAM. Segun los datos publicados por el autor, el modelo base en BF16 alcanza resultados en FLORES+ comparables a `facebook/nllb-200-3.3B` (21,49 BLEU frente a 21,44) con una decimoquinta parte de los parametros.

La relevancia actual del release FP8 radica en la eficiencia: permite servir traduccion EN-PL con un fichero de pesos de 260 MB, verificando el autor que las 4 traducciones de referencia con `beam=4` son identicas a las del checkpoint original. La licencia es GPL-2.0, lo que condiciona su uso en productos propietarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (entrenado desde cero en PyTorch) |
| Parametros totales | 235.324.416 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (configurado via `max_seq_len` en `config.json`) |
| Tipos de cuantizacion | Weight-only per-channel (per-output-row) FP8 `float8_e4m3fn`, con escalas `float32` por fila; embeddings, `lm_head`, RMSNorm y tensores 1D en bfloat16 |
| Idiomas soportados | Ingles (en) y polaco (pl), solo direccion EN -> PL |
| Licencia | GPL-2.0 |
| Formato de pesos | safetensors (567 tensores, `model.safetensors` de 260,34 MB) |

## Arquitectura y entrenamiento

La arquitectura es un transformer encoder-decoder clasico implementado en PyTorch puro, con embeddings atados entre `embed.weight` y `lm_head.weight`, normalizacion RMSNorm y un tokenizador SentencePiece con vocabulario de 48k (`spm_en_pl_48k_v2.model`). El modelo se entrena desde cero, sin partir de un LLM preexistente, y esta disenado especificamente para traduccion automatica de un unico par de idiomas.

El autor menciona en las etiquetas el uso de CPO (probablemente *contrastive preference optimization* u otra optimizacion por preferencias) en el pipeline de entrenamiento, aunque la model card no detalla el volumen de tokens, la composicion del dataset ni las fases de alineacion. La innovacion principal de esta release es la cuantizacion FP8 por canal: las 216 matrices 2D `nn.Linear` se almacenan en `torch.float8_e4m3fn` con escalas por fila, y se desquantizan a bfloat16 en el momento de la carga, de modo que la inferencia se ejecuta en bfloat16 estandar sobre GPU o CPU.

## Capacidades

- Traduccion de texto ingles a polaco, unica tarea para la que fue entrenado.
- Decodificacion por beam search con `beam_size` y `length_penalty` configurables (la referencia usa `beam=4` y `length_penalty=0.6`).
- Manejo de frases de longitud moderada limitadas por `max_seq_len` del configuracion.
- Carga en GPU o CPU mediante un loader propio que desquantiza las capas lineales al vuelo.
- No soporta tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No es un modelo multilingue general: solo en y pl, y solo en la direccion EN -> PL.

## Casos de uso

- Traduccion de documentacion tecnica EN -> PL en pipelines por lotes: el modelo procesa frases con beam search y su reducido tamano permite ejecutarlo en CPU o en una GPU de gama baja para grandes volumenes de texto.
- Localizacion de interfaces y cadenas de producto: con 260 MB de pesos puede integrarse en un contenedor ligero dentro de un servicio de localizacion continua, traduciendo cadenas cortas con baja latencia.
- Traduccion de articulos y notas de prensa para medios polacos: la calidad medida en FLORES+ (21,49 BLEU, 48,30 chrF++) lo situa a la altura de NLLB-200-3.3B en este par, con un coste de inferencia mucho menor.
- Preprocesado de corpus para entrenamiento de modelos mayores: sirve para generar traducciones EN -> PL a gran escala alli donde no se requiere la calidad de un modelo de 7B.
- Traduccion en entornos con restricciones de privacidad o sin conectividad: al caber en una sola GPU consumer o incluso en CPU, puede desplegarse on-premise sin enviar texto a servicios externos.
- Traduccion de subtitulos y transcripciones: con frases cortas y beam search ajustado, el modelo produce segmentos coherentes para post-edicion humana.
- Prototipado e investigacion en traduccion automatica de bajo coste: su implementacion en PyTorch puro y su licencia GPL facilitan la inspeccion, modificacion y reproduccion de experimentos.

## Benchmarks y rendimiento

Los datos publicados por el autor corresponden al checkpoint base en BF16 sobre FLORES+ `devtest` (1.012 frases EN->PL, `beam=4`, `length_penalty=0.6`, metrica MetricX-24 hybrid XL v2p6; menor MetricX es mejor).

| Modelo | Parametros / tamano | BLEU | chrF++ | MetricX-Ref | MetricX-QE |
|---|---|---|---|---|---|
| `facebook/nllb-200-distilled-600M` | 600M (~2,5 GB) | 18,47 | 45,34 | 5,391 | 4,908 |
| `translator-en-pl-235m` v1.0 | 235M (0,45 GB) | 21,49 | 48,65 | 4,729 | 4,137 |
| `translator-en-pl-235m-v2` (base BF16) | 235M (0,45 GB) | 21,49 | 48,30 | 4,649 | 3,983 |
| `facebook/nllb-200-3.3B` | 3,3B (~6,6 GB bf16) | 21,44 | 48,38 | 4,024 | 3,863 |
| `tencent/Hy-MT3-7B-FP8` | ~7,5B (~7,5 GB FP8) | 23,38 | 50,85 | 3,345 | 3,056 |

No se han publicado metricas especificas para el checkpoint FP8 mas alla de la verificacion de que las 4 traducciones de referencia con `beam=4` son identicas a las del modelo original.

## Requisitos de hardware

- VRAM estimada para inferencia: al desquantizar a bfloat16 en carga, el modelo ocupa aproximadamente 0,45-0,5 GB en memoria; el fichero en disco es de 260 MB.
- GPU recomendadas: cualquier GPU con soporte de bfloat16, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100; tambien funciona en CPU.
- Cabe holgadamente en cualquier GPU consumer con al menos 2 GB de VRAM, e incluso en CPU para lotes pequenos.
- Opciones de despliegue: el autor proporciona un loader propio con `safetensors` y PyTorch; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI, dado que es un modelo de traduccion con arquitectura y tokenizador propios.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | BLEU (FLORES+ EN-PL) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TranslatorUM 235M v2 FP8 | 235M | no disponible | 21,49 (base BF16) | GPL-2.0 | Hugging Face, 29 descargas |
| `facebook/nllb-200-distilled-600M` | 600M | 512 tokens (NLLB) | 18,47 | CC-BY-NC-4.0 | Hugging Face |
| `facebook/nllb-200-3.3B` | 3,3B | 512 tokens (NLLB) | 21,44 | CC-BY-NC-4.0 | Hugging Face |
| `tencent/Hy-MT3-7B-FP8` | ~7,5B | no disponible | 23,38 | no disponible en la informacion | Hugging Face |

Frente a NLLB, el modelo de Piolodiusz iguala o supera la calidad EN->PL con muchas menos parametros, pero pierde la cobertura multilingue (NLLB soporta 200 idiomas) y la licencia GPL-2.0 es mas restrictiva para uso propietario que la CC-BY-NC de NLLB (que a su vez prohibe uso comercial). Hy-MT3-7B-FP8 obtiene mejores metricas pero exige aproximadamente 16 veces mas parametros y un orden de magnitud mas de memoria.

## Limitaciones y advertencias

- Modelo especializado exclusivamente en EN -> PL; no es un LLM de proposito general ni traduce en la direccion inversa.
- Terminologia enciclopedica rara o modismos deportivos muy especificos pueden traducirse de forma literal por la capacidad limitada de 235M parametros, segun reconoce el autor.
- Riesgo de alucinacion y de omision en frases largas o con estructuras sintacticas complejas; conviene validar con post-edicion en produccion.
- La licencia GPL-2.0 obliga a liberar el codigo derivado que distribuya el modelo, lo que puede ser incompatible con productos propietarios.
- La cuantizacion FP8 se desquantiza a bfloat16 en carga, por lo que no se obtiene una ganancia de velocidad en inferencia, solo de almacenamiento y transferencia.
- No se documentan sesgos especificos ni evaluaciones de robustez; el modelo se entreno desde cero y no se detalla la composicion del corpus.
- El tokenizador es un SentencePiece propio de 48k, lo que impide reutilizar pipelines estandar de Hugging Face `transformers` sin adaptacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Piolodiusz/translator-en-pl-235m-v2-FP8
- Modelo base BF16: https://huggingface.co/Piolodiusz/translator-en-pl-235m-v2
- NLLB-200 distilled 600M (referencia): https://huggingface.co/facebook/nllb-200-distilled-600M
- NLLB-200 3.3B (referencia): https://huggingface.co/facebook/nllb-200-3.3B
- Hy-MT3-7B-FP8 (referencia): https://huggingface.co/tencent/Hy-MT3-7B-FP8
- Metrica MetricX-24: https://huggingface.co/google/metricx-24-hybrid-xl-v2p6-bfloat16
