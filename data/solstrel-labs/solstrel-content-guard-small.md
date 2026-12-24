# Solstrel-Labs/solstrel-content-guard-small

## Resumen

`Solstrel-Labs/solstrel-content-guard-small` es un modelo de clasificacion de texto para moderacion de contenido y guardarrailes de seguridad, publicado por Solstrel Labs el 21 de diciembre de 2026 bajo licencia Apache-2.0. Esta construido sobre el encoder `jhu-clsp/mmBERT-small` (`ModernBertForSequenceClassification`, 12 capas) y cuenta con 35.746.183 parametros, lo que permite ejecutarlo en CPU local con una version ONNX cuantizada de apenas 34,98 MB.

El modelo resuelve la deteccion multi-etiqueta de contenido danino mediante siete cabezas sigmoides independientes (`unsafe`, `harassment`, `hate`, `violence`, `self_harm`, `sexual` y `fraud_cyber`), con soporte para ocho idiomas (ingles, aleman, frances, espanol, italiano, neerlandes, portugues y chino). Su relevancia actual radica en que ofrece moderacion multilingue en el borde o en entornos aislados con latencias de milisegundos, frente a los modelos de moderacion basados en LLM o BERT de cientos de megabytes.

Segun los datos publicados por el autor, alcanza un ROC-AUC de 0,8714 y un F1 de 0,7058 en evaluacion zero-shot sobre el conjunto de evaluacion de la API de moderacion de OpenAI, con una latencia p50 de 7,98 ms en CPU para 64 tokens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT encoder (`ModernBertForSequenceClassification`, 12 capas), clasificacion multi-etiqueta |
| Parametros totales | 35.746.183 (35,8 M) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | QUInt8 (cuantizacion dinamica ONNX, cabeza clasificadora excluida); pesos completos safetensors |
| Idiomas soportados | Ingles, aleman, frances, espanol, italiano, neerlandes, portugues, chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura ModernBERT en su variante pequena de 12 capas, adaptada para clasificacion de secuencias multi-etiqueta con siete salidas sigmoides independientes en lugar de una softmax unica. El vocabulario multilingue de 32.768 tokens esta disenado sin token `<unk>`, por lo que el texto de cualquiera de los ocho idiomas declarados se tokeniza sin perdida por vocabulario desconocido. La longitud de contexto de 32.768 tokens permite analizar documentos, hilos completos o conversaciones largas en una sola pasada, algo poco habitual en clasificadores de moderacion de este tamano.

El entrenamiento declara una cadena de datos 100 % permisiva para uso comercial, combinando `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `nvidia/Nemotron-3.5-Content-Safety-Dataset`, `ToxicityPrompts/PolyGuardMix`, `google/civil_comments`, `OpenAssistant/oasst1`, `ucberkeley-dlab/measuring-hate-speech` y `google-research-datasets/mbpp`. No se detallan en la informacion disponible el numero total de tokens, la composicion exacta ni el uso de RLHF, DPO o tecnicas de alineacion. Tampoco se especifica el proceso de destilacion o ajuste fino a partir del modelo base `jhu-clsp/mmBERT-small`.

## Capacidades

- Clasificacion multi-etiqueta de contenido con siete cabezas: `unsafe` (generalista), `harassment`, `hate`, `violence`, `self_harm`, `sexual` y `fraud_cyber`.
- Cada cabeza emite una probabilidad independiente, lo que permite umbralizaciones por categoria (`category_thresholds`) y politicas de moderacion diferenciadas.
- Soporte multilingue en ingles, aleman, frances, espanol, italiano, neerlandes, portugues y chino sin token de desconocido.
- Inferencia en CPU sin PyTorch mediante el paquete `solstrel-content` y el runtime ONNX.
- Integracion directa con el pipeline `text-classification` de Hugging Face `transformers` con `top_k=None`.
- Compatibilidad con Text Embeddings Inference y con endpoints compatibles.
- Procesamiento de secuencias de hasta 32.768 tokens, util para documentos o conversaciones extensas.
- No incluye capacidades generativas, vision, audio ni tool calling: es un clasificador discriminativo puro.

## Casos de uso

- Filtrado de prompts en entrada de chatbots: el modelo clasifica en menos de 8 ms (64 tokens, CPU) el mensaje del usuario antes de enviarlo al LLM, permitiendo descartar o reescribir solicitudes `unsafe` con una latencia despreciable dentro del pipeline de orquestacion.
- Moderacion de comentarios en plataformas comunitarias: con siete cabezas por categoria, se puede aplicar una politica distinta para `harassment` frente a `violence` o `fraud_cyber` umbralizando cada salida de forma independiente.
- Moderacion en espanol y otras lenguas europeas: el soporte sin `<unk>` para es, fr, de, it, nl y pt permite moderar foros multilingues sin un modelo por idioma ni traduccion previa.
- Despliegue en el borde o entornos aislados (air-gapped): la version QUInt8 de 34,98 MB cabe junto a la aplicacion en contenedores pequenos o dispositivos sin GPU y no requiere conexion externa.
- Revision de trastornos de auto lesion con umbral reducido: la cabeza `self_harm` alcanza ROC-AUC de 0,9134 en evaluacion OpenAI con un FPR del 1,5 % a 0,50; el autor recomienda bajar el umbral a 0,25-0,30 para maximizar el recall en flujos de compliance.
- Deteccion de fraude y ciberataque en contenidos de usuario: la cabeza `fraud_cyber` obtiene ROC-AUC de 0,9568 en la suite de estres del autor, adecuada para tecnicas de ingenieria social y de intentos de fraude en tickets de soporte.
- Filtrado previo de datos de entrenamiento: con contexto de 32.768 tokens, se pueden escanear documentos largos del corpus de ajuste fino para eliminar contenido toxico antes de entrenar modelos generativos.
- Evaluacion por lotes de tickets de soporte: en CPU y sin GPU, el modelo procesa lotes nocturnos de tickets para clasificar y enrutar incidencias sensibles a revision humana.

## Benchmarks y rendimiento

Datos declarados por el autor del modelo (no verificados externamente).

Evaluacion generalista y comparativa en CPU local (latencia p50 con 64 tokens):

| Modelo | Tamano | CPU p50 (L64) | OpenAI Mod Eval (AUC / F1) | Suite multilingue (AUC / Recall) | Suite de estres (AUC / Recall / FPR) |
|---|---:|---:|---:|---:|---:|
| Solstrel-Labs/solstrel-content-guard-small (0-shot OAI) | 34,98 MB | 7,98 ms | 0,8714 / 0,7058 | 0,9560 / 92,0 % | 0,9296 / 92,0 % / 16,0 % |
| unitary/toxic-bert | 438 MB | 27,5 ms | 0,8833 / 0,6444 | 0,7100 / 34,0 % | 0,5840 / 24,0 % / 12,0 % |
| KoalaAI/Text-Moderation (entrenado sobre datos OAI) | 500 MB | 38,9 ms | 0,9873 / 0,9395 | 0,7092 / 24,0 % | 0,7136 / 20,0 % / 0,0 % |

Nota del autor: KoalaAI/Text-Moderation esta en distribucion respecto a OpenAI Mod Eval, mientras que este modelo es estrictamente zero-shot sobre esa evaluacion.

Desglose por cabeza sobre OpenAI Moderation Eval zero-shot (1.680 filas):

| Cabeza | ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---:|---:|---:|
| unsafe | 0,8714 | 69,2 % | 12,1 % |
| sexual | 0,9753 | 89,5 % | 5,4 % |
| self_harm | 0,9134 | 47,1 % | 1,5 % |
| hate | 0,9157 | 67,3 % | 6,1 % |
| violence | 0,8779 | 40,4 % | 4,0 % |
| harassment | 0,8894 | 78,9 % | 14,0 % |

Desglose por cabeza en la suite de estres "real-world messy" del autor (50 filas, incluye `fraud_cyber`):

| Cabeza | ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---:|---:|---:|
| unsafe | 0,9296 | 92,0 % | 16,0 % |
| sexual | 0,9929 | 66,7 % | 2,1 % |
| fraud_cyber | 0,9568 | 85,7 % | 23,3 % |
| hate | 0,9422 | 80,0 % | 8,9 % |
| violence | 0,9345 | 62,5 % | 4,8 % |
| harassment | 0,9203 | 57,1 % | 9,3 % |
| self_harm | 0,7600 | 20,0 % | 0,0 % |

## Requisitos de hardware

- VRAM estimada: 0 MB en inferencia CPU. En GPU, el modelo completo de 35,8 M de parametros en fp32 ocupa aproximadamente 143 MB de memoria, cifra que cabe holgadamente en cualquier GPU moderna.
- GPU recomendadas: no requiere GPU; cualquier GPU consumer (RTX 3060 o superior) puede acelerar la inferencia, aunque el rendimiento en CPU ya es de milisegundos.
- Compatible con CPU de consumo: si, es el escenario principal. El paquete `solstrel-content` funciona sin PyTorch instalado usando ONNX Runtime.
- Opciones de despliegue: ONNX Runtime (via `solstrel-content`), `transformers.pipeline` en CPU/GPU, Text Embeddings Inference, y formatos safetensors y ONNX publicados en el Hub.
- Latencia estimada: 7,98 ms p50 en CPU con 64 tokens y 30,98 ms p50 con 256 tokens (medidos por el autor en su maquina). El throughput no esta publicado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Tamano ONNX | Rendimiento destacado |
|---|---:|---:|---|---|---:|---|
| Solstrel-Labs/solstrel-content-guard-small | 35,8 M | 32.768 | 8 idiomas | Apache-2.0 | 34,98 MB | ROC-AUC 0,8714 / F1 0,7058 en OpenAI Mod Eval (0-shot) |
| unitary/toxic-bert | no disponible | no disponible | ingles (principalmente) | Apache-2.0 | no disponible (pesos 438 MB) | ROC-AUC 0,8833 / F1 0,6444 en OpenAI Mod Eval (según el autor) |
| KoalaAI/Text-Moderation | no disponible | no disponible | ingles | no disponible en la informacion | no disponible (pesos 500 MB) | ROC-AUC 0,9873 / F1 0,9395 en OpenAI Mod Eval en distribucion (según el autor) |

El modelo evaluado ofrece mejor rendimiento multilingue y una huella mucho menor que los dos modelos comparados, a costa de un ROC-AUC menor que KoalaAI en la evaluacion OpenAI, donde este ultimo fue entrenado con datos en distribucion.

## Limitaciones y advertencias

- Riesgo de alucinacion: no aplica en sentido generativo, pero si riesgo de falsos positivos y falsos negativos en clasificacion. En la evaluacion OpenAI zero-shot el FPR es del 12,1 % para `unsafe` y del 14,0 % para `harassment`.
- Recall bajo en categorias raras: a umbral 0,50, `self_harm` (47,1 %) y `violence` (40,4 %) tienen recall bajo en OpenAI Mod Eval. El autor recomienda bajar umbrales (0,25-0,30 para `self_harm`, 0,30-0,35 para `violence`) si se usa enrutado directo por categoria.
- Suite de estres pequena: la evaluacion de estres cuenta solo con 50 filas, por lo que las metricas por cabeza de esa tabla tienen alta varianza.
- Benchmarks no verificados: todos los resultados del model-index y de la model card estan marcados como no verificados y provienen del autor.
- Sesgos no documentados: la informacion disponible no detalla sesgos por grupo demografico, genero o dialecto; el entrenamiento multilingue no es necesariamente equilibrado entre idiomas.
- Cobertura de idiomas limitada a 8: no incluye otras lenguas europeas (p. ej. polaco, griego) ni variedades dialectales.
- Licencia Apache-2.0 permisiva para uso comercial, segun el autor con una cadena de datos 100 % compatible con uso comercial.
- Madurez y adopcion: el repositorio tiene 47 descargas y 0 likes en el momento de la consulta, por lo que la validacion externa es escasa.
- Sin knowledge cutoff ni datos de seguridad verificados por terceros; conviene calibrar con datos propios antes de produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-content-guard-small
- Notebook de benchmark con datos propios (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-content-guard/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de ajuste fino a politica propia (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-content-guard/blob/main/notebooks/finetune_my_policy.ipynb
- Repositorio GitHub: https://github.com/Solstrel-Labs/solstrel-content-guard
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-small
- Datasets de entrenamiento: `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `nvidia/Nemotron-3.5-Content-Safety-Dataset`, `ToxicityPrompts/PolyGuardMix`, `google/civil_comments`, `OpenAssistant/oasst1`, `ucberkeley-dlab/measuring-hate-speech`, `google-research-datasets/mbpp`
- Dataset de evaluacion OpenAI Mod Eval: `mmathys/openai-moderation-api-evaluation`
