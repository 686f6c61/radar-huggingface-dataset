# onemunanoyo/Saiji-110M

## Resumen

Saiji-110M es un clasificador ligero de moderacion de contenido en japones desarrollado por onemunanoyo, afinado a partir del modelo base `ku-nlp/deberta-v3-base-japanese`. Emite puntuaciones de probabilidad independientes (0.00–1.00, sigmoide) para 10 categorias de infraccion, orientadas a la moderacion de chats en directo y redes sociales japonesas. El modelo se distribuye como `DebertaV2ForSequenceClassification` con 160,5 millones de parametros totales segun los metadatos del Hub (el nombre comercial "110M" no coincide con ese recuento).

Su relevancia radica en el compromiso entre coste y rendimiento: funciona en CPU sin GPU a unos 143 ms por comentario y alcanza entre 332 y 464 muestras por segundo en una unica Tesla T4, lo que lo hace viable para filtrar volumen alto de comentarios en tiempo real. El autor lo presenta como la variante japonesa y economica de la familia Saiji, que incluye tambien modelos Qwen3.5 de 0,8B, 2B y 4B con soporte de cinco idiomas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | DeBERTa-v3 (DebertaV2ForSequenceClassification, transformer encoder) |
| Parametros totales | 160.468.234 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos safetensors en fp32/fp16 sin cuantizaciones publicadas) |
| Idiomas soportados | Japones (ja) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo es un encoder DeBERTa-v3 con cabeza de clasificacion multi-etiqueta (`DebertaV2ForSequenceClassification`), afinado completamente desde `ku-nlp/deberta-v3-base-japanese`. La salida es una capa sigmoide de 10 logits independientes, uno por categoria de infraccion, en lugar de una softmax unica; esto permite que un mismo comentario active varias etiquetas a la vez (por ejemplo, insulto y spam).

El entrenamiento se realizo sobre el subconjunto japones (11.950 ejemplos de entrenamiento y 1.125 de validacion) de la mezcla de moderacion empleada para los modelos Saiji-0.8B, 2B y 4B. No se detalla en la informacion disponible el numero total de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Las etiquetas son: `insult_harassment`, `comparison_flame`, `hate_discrimination`, `threat_violence`, `sexual_harassment`, `privacy_doxxing`, `pigeon`, `backseating_spoiler`, `spam_troll` y `self_harm`, cada una con un umbral de decision ajustado en validacion y guardado en `label_config.json`.

## Capacidades

- Clasificacion multi-etiqueta de texto japones en 10 categorias de moderacion, con probabilidades independientes por etiqueta.
- Deteccion de insultos, acoso, discurso de odio, amenazas, acoso sexual, doxxing, spam, troll, spoiler y autolesion.
- Reconocimiento de variantes ofuscadas de insultos (por ejemplo, `56せ` o `ﾀﾋね` segun la model card).
- Umbrales por etiqueta ajustables por canal o comunidad mediante `label_config.json`.
- Compatible con `text-embeddings-inference` y endpoints de Hugging Face (tags `endpoints_compatible`).
- No soporta generacion de texto, tool calling, agentes ni razonamiento multi-paso: es exclusivamente un clasificador.
- Capacidad multilingue limitada al japones.

## Casos de uso

- Moderacion de chat en directo en tiempo real: con 332–464 muestras por segundo en una T4 y 143 ms por comentario en CPU, puede filtrar el chat de emisiones en vivo antes de que los mensajes lleguen al streamer o al moderador.
- Filtrado previo en plataformas SNS japonesas: clasificar comentarios y publicaciones entrantes para enrutar solo los marcados como sospechosos a revision humana, reduciendo coste de moderacion.
- Deteccion de doxxing y datos personales: la etiqueta `privacy_doxxing` (PR-AUC 1.000 en el benchmark A de plantillas no vistas) permite alertar sobre mensajes que revelan informacion personal.
- Proteccion frente a spam y trolls en comunidades: la etiqueta `spam_troll` y el umbral ajustable permiten bloquear mensajes repetitivos, enlaces maliciosos o intentos de reclutamiento.
- Cumplimiento de politicas en foros y secciones de comentarios: clasificar contenido japones antes de publicarlo y aplicar acciones automaticas segun el umbral configurado por comunidad.
- Analisis retrospectivo de incidentes: procesar grandes volumenes de comentarios historicos en CPU para cuantificar tasas de acoso o amenazas y priorizar casos.
- Filtro de seguridad en pipelines de datos: eliminar contenido toxico de corpus japoneses antes de usarlos en entrenamiento o analisis.

## Benchmarks y rendimiento

Los datos siguientes provienen de la model card del autor. Los benchmarks A, B y C corresponden a evaluacion en japones; las comparativas de la familia Saiji se realizaron sobre un conjunto retenido de 6.545 filas en cinco idiomas.

| Benchmark | Metrica | Resultado |
|---|---|---|
| A — Plantillas no vistas (ja, n=500) | Macro PR-AUC | 0,9838 |
| A — Plantillas no vistas (ja, n=500) | Any-Harmful F1 | 0,9177 (Prec 0,9449, Rec 0,8920, FPR 5,2 %) |
| B — SNS publico japones real (ja, n=45) | Macro PR-AUC | 0,8944 |
| B — SNS publico japones real (ja, n=45) | Any-Harmful F1 | 0,5000 (FPR 2,7 %) |
| C — Chat en vivo de streamers no vistos (ja, n=917) | FPR | 1,42 % (13/917) |
| Inferencia — Tesla T4 | Throughput | 332–464 muestras/s |
| Inferencia — CPU, batch=1 | Latencia | 143 ms/comentario (7,0 comentarios/s) |

F1 por etiqueta en el benchmark A: `threat_violence` 1,000; `privacy_doxxing` 1,000; `self_harm` 1,000; `hate_discrimination` 0,980; `pigeon` 0,980; `sexual_harassment` 0,939; `insult_harassment` 0,889. El resto de etiquetas no aparece desglosado en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: alrededor de 0,35–0,5 GB para los pesos (160,5 M de parametros), mas memoria de activaciones; el modelo cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: Tesla T4 (referencia del autor, 332–464 muestras/s); funciona igualmente en RTX 3060, RTX 4090, A100 o H100, aunque no se publican cifras para estas.
- Cabe en GPU consumer: si, en cualquier tarjeta con al menos 1 GB de VRAM libre en fp16.
- Ejecucion en CPU: si, sin GPU, a unos 143 ms por comentario en batch=1.
- Opciones de despliegue: `transformers` (pipeline de text-classification), `text-embeddings-inference`, endpoints de Hugging Face; no se mencionan vLLM, llama.cpp ni Ollama (no aplicables directamente a un encoder DeBERTa).
- Latencia y throughput: 332–464 muestras/s en T4; 7,0 comentarios/s en CPU.

## Comparativa con modelos similares

La model card incluye una comparativa de la familia Saiji y de `LiquidAI/d1-2B` sobre el conjunto retenido de 6.545 filas en cinco idiomas. Saiji-110M no aparece en esa tabla; los datos de la familia son los siguientes:

| Modelo | Parametros / arquitectura | Velocidad (T4) | Track 1 F1 (HN-FPR) | Track 2 Spam F1 (AP) | Track 3 SNS real F1 (AP) | Track 4 Live FPR | Track 5 OOD AP (Qte-FPR) |
|---|---|---:|---:|---:|---:|---:|---:|
| Saiji-278M | 278M mDeBERTa-v3 | 213,3/s (CPU 146 ms) | 0,963 (1,4 %) | 0,907 (0,991) | 0,906 (0,965) | 2,20 % | 0,355 (4,0 %) |
| Saiji-0.8B | 0,8B Qwen3.5 | 40,1/s | 0,964 (1,8 %) | 0,916 (0,990) | 0,905 (0,969) | 1,80 % | 0,331 (7,2 %) |
| Saiji-2B | 2B Qwen3.5 | 17,6/s | 0,972 (1,0 %) | 0,964 (0,994) | 0,920 (0,977) | 1,30 % | 0,369 (5,2 %) |
| Saiji-4B | 4B Qwen3.5 | 8,4/s (2xT4) | 0,982 (0,9 %) | 0,950 (0,996) | 0,920 (0,977) | 1,20 % | 0,409 (2,8 %) |
| LiquidAI/d1-2B | 1,92B LFM3-VL (zero-shot) | 6,8/s (fp16) | 0,600 (20,8 %) / 0,734 (53,9 %) | 0,749 (0,946) | 0,824 (0,900) / 0,860 (0,890) | 20,30 % / 61,80 % | 0,283 (24,8 %) / 0,263 (88,0 %) |

En la comparativa japonesa frente a `j-llm/toxic_v3` y `LiquidAI/d1-2B` la model card no incluye la tabla completa en la informacion disponible. Como referencia de posicionamiento: Saiji-110M es mas pequeno y rapido que toda la familia, con resultados propios solo en japones y sin datos comparativos directos en el conjunto de cinco idiomas.

## Limitaciones y advertencias

- Solo soporta japones; no debe usarse para moderar texto en otros idiomas.
- El nombre "110M" no coincide con los 160,5 millones de parametros de los metadatos del Hub; conviene verificar el tamano real antes de planificar recursos.
- El F1 Any-Harmful en SNS publico real japones (benchmark B) es de 0,5000 con solo 45 muestras, lo que indica un rendimiento sensiblemente inferior al de plantillas sinteticas y un tamano de evaluacion muy reducido.
- La model card no detalla la composicion del dataset de entrenamiento ni el numero de tokens, por lo que no se puede evaluar el riesgo de sesgo o de sobreajuste a plantillas concretas.
- Riesgo de alucinacion no aplica en sentido generativo, pero si existe riesgo de falsos positivos y negativos en la clasificacion; los umbrales deben calibrarse por comunidad.
- El modelo puede fallar en casos limite matizados (sarcasmo, citas de insultos, ataques elipticos); la propia model card remite a los modelos Qwen3.5 de la familia para mayor precision en esos casos.
- Licencia Apache-2.0: permite uso comercial con atribucion y sin restricciones copyleft, pero no se ofrece garantia alguna sobre el modelo.
- No se han publicado datos de cuantizacion ni de despliegue en motores como llama.cpp u Ollama, lo que limita las opciones de integracion fuera de transformers y TEI.

## Enlaces

- Hugging Face: https://huggingface.co/onemunanoyo/Saiji-110M
- Modelo base: https://huggingface.co/ku-nlp/deberta-v3-base-japanese
- Modelos hermanos de la familia Saiji:
  - https://huggingface.co/onemunanoyo/Saiji-278M
  - https://huggingface.co/onemunanoyo/Saiji-0.8B
  - https://huggingface.co/onemunanoyo/Saiji-2B
  - https://huggingface.co/onemunanoyo/Saiji-4B
- Modelo de comparacion citado: https://huggingface.co/LiquidAI/d1-2B
- No se han encontrado en la informacion disponible papers, blogs, repositorios ni demos adicionales.
