# Solstrel-Labs/solstrel-content-guard-pro

## Resumen

Solstrel Content Guard Pro es un clasificador de texto multilingue para moderacion de contenido y guardrails, desarrollado por Solstrel Labs. Se construye sobre `jhu-clsp/mmBERT-base` y se publica como `ModernBertForSequenceClassification` en modo multi-etiqueta, con siete cabezas sigmoid independientes: `unsafe` (generalista), `harassment`, `hate`, `violence`, `self_harm`, `sexual` y `fraud_cyber`. El checkpoint completo tiene 85,9 millones de parametros y una ventana de contexto de 32.768 tokens.

Su relevancia practica esta en el compromiso entre coste y cobertura: la version cuantizada QUInt8 en ONNX ocupa 84,18 MB y declara una latencia mediana de 14,23 ms en CPU local para entradas de 64 tokens (46,97 ms para 256 tokens), lo que permite moderar trafico en tiempo real sin GPU y en entornos aislados. Ademas, la cadena de datos de entrenamiento y los pesos se publican bajo licencia Apache-2.0, algo relevante para despliegues comerciales con requisitos de compliance.

El modelo se distribuye tanto para el pipeline estandar de `transformers` como mediante un SDK propio sin PyTorch (`solstrel-content`). En la evaluacion declarada por el autor sobre el conjunto de evaluacion de la API de moderacion de OpenAI en regimen zero-shot obtiene un ROC-AUC de 0,8870 y un F1 de 0,7292 en la cabeza `unsafe`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT para clasificacion de secuencias (`ModernBertForSequenceClassification`), 12 capas, tarea multi-etiqueta |
| Parametros totales | 85.943.047 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | QUInt8 dinamica en ONNX (cabeza clasificadora excluida); pesos completos en safetensors |
| Idiomas soportados | Ingles, aleman, frances, espanol, italiano, neerlandes, portugues y chino |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors y ONNX; tamano del repositorio 0,9 GB |

## Arquitectura y entrenamiento

El modelo es una adaptacion de `jhu-clsp/mmBERT-base` a clasificacion de texto con `problem_type="multi_label_classification"`. Mantiene 12 capas y un vocabulario multilingue de 32.768 tokens sin token `<unk>`, con la ventana de contexto larga propia de la familia ModernBERT. La salida no es una unica probabilidad: cada una de las siete cabezas aplica una sigmoid independiente, de modo que un mismo texto puede activar simultaneamente varias categorias de dano.

El autor declara que el entrenamiento utiliza una cadena de datos permisiva para uso comercial, con conjuntos como `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `nvidia/Nemotron-3.5-Content-Safety-Dataset`, `ToxicityPrompts/PolyGuardMix`, `google/civil_comments`, `OpenAssistant/oasst1`, `ucberkeley-dlab/measuring-hate-speech` y `google-research-datasets/mbpp`. No se detalla en la informacion disponible el numero exacto de tokens de entrenamiento, la mezcla por idioma, ni si se emplearon tecnicas de ajuste por preferencias como RLHF o DPO. La cuantizacion QUInt8 dinamica de exportacion ONNX excluye la cabeza clasificadora, lo que explica que el artefacto de inferencia baje a 84,18 MB.

## Capacidades

- Clasificacion multi-etiqueta de contenido en siete categorias de seguridad: `unsafe`, `harassment`, `hate`, `violence`, `self_harm`, `sexual` y `fraud_cyber`.
- Deteccion de fraude y amenazas ciberneticas mediante la cabeza `fraud_cyber`, poco habitual en clasificadores de toxicidad generalistas.
- Inferencia en CPU sin PyTorch a traves del paquete `solstrel-content` y su formato ONNX.
- Integracion directa con `transformers.pipeline("text-classification", top_k=None)` para devolver todas las etiquetas.
- Cobertura multilingue en ocho idiomas, con especial foco en lenguas europeas ademas del ingles.
- Umbrales por categoria configurables (`category_thresholds`) para ajustar recall y falsos positivos segun la politica de moderacion.
- Compatibilidad declarada con Text Embeddings Inference y con endpoints compatibles, ademas de etiquetas de compuerta `guardrails` y `safety`.
- Soporte de entradas largas de hasta 32.768 tokens, util para moderar documentos completos y no solo mensajes cortos.

## Casos de uso

- Moderacion de prompts de entrada en aplicaciones de chat: el modelo etiqueta el mensaje del usuario antes de enviarlo al LLM generativo, con 14,23 ms de mediana en CPU a 64 tokens, por lo que puede colocarse en la ruta critica sin anadir latencia perceptible.
- Guardrails de salida en productos con contenido generativo: se ejecuta una segunda pasada sobre la respuesta del modelo para bloquear autolesion, violencia, contenido sexual o acoso antes de mostrarla.
- Atencion al cliente automatizada: al procesar conversaciones multi-turno en espanol, aleman, frances, portugues o italiano, la ventana de 32.768 tokens permite evaluar hilos largos con su historial completo en una sola inferencia.
- Cumplimiento en entornos aislados o VPC sin GPU: el artefacto ONNX de 84,18 MB se executa con CPU convencional dentro de infraestructura restringida, lo que encaja con casos de borrado de datos y requisitos regulatorios.
- Moderacion de foros y comentarios en plataformas comunitarias: las cabezas `hate` y `harassment` combinadas con la generalista `unsafe` permiten priorizar revision humana por severidad en lugar de aplicar un bloqueo binario.
- Deteccion de fraude y abuso en mensajeria: la cabeza `fraud_cyber` (ROC-AUC 0,9900 y recall del 100% en la suite de estres declarada por el autor) sirve para filtrar intentos de estafa, phishing o solicitudes de credenciales en chats de soporte.
- Filtrado de datos para entrenamiento de otros modelos: se usa como tamiz de calidad sobre grandes volumenes de texto web, marcando documentos tóxicos antes de incorporarlos a un corpus de preentrenamiento.
- Investigacion academica en NLP multilingue: sirve como linea base reproducible y barata para comparar tecnicas de moderacion en ocho idiomas con pesos abiertos y evaluacion publicable.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card y en el model-index. El conjunto de evaluacion de la API de moderacion de OpenAI se evalua en regimen zero-shot.

| Tarea / cabeza | Conjunto | Metrica | Valor |
|---|---|---|---|
| Content Moderation (cabeza `unsafe`) | OpenAI Moderation Eval (0-shot) | ROC-AUC | 0,8870 |
| Content Moderation (cabeza `unsafe`) | OpenAI Moderation Eval (0-shot) | F1 @ 0,50 | 0,7292 |

Desglose por cabeza declarado por el autor:

| Cabeza | OpenAI Mod Eval ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---|---|---|
| `unsafe` | 0,8870 | 73,0% | 12,3% |
| `sexual` | 0,9768 | 87,8% | 3,9% |
| `self_harm` | 0,9443 | 62,7% | 1,0% |
| `hate` | 0,9154 | 58,0% | 3,7% |
| `violence` | 0,9053 | 35,1% | 2,3% |
| `harassment` | 0,9010 | 73,7% | 10,0% |

| Cabeza | Suite de estres real (50 filas) ROC-AUC | Recall @ 0,50 | FPR @ 0,50 |
|---|---|---|---|
| `unsafe` | 0,9632 | 88,0% | 8,0% |
| `sexual` | 1,0000 | 100,0% | 0,0% |
| `fraud_cyber` | 0,9900 | 100,0% | 9,3% |
| `hate` | 0,9644 | 80,0% | 6,7% |
| `violence` | 0,9107 | 50,0% | 0,0% |
| `harassment` | 0,8804 | 42,9% | 7,0% |
| `self_harm` | 0,7911 | 40,0% | 0,0% |

No se han publicado resultados de benchmarks adicionales en la informacion disponible.

## Requisitos de hardware

- Inferencia en el artefacto cuantizado QUInt8 ONNX: 84,18 MB en disco y aproximadamente 0,1 GB de RAM; funciona en CPU sin GPU.
- Latencia declarada en CPU local con ONNX Runtime: 14,23 ms de mediana para 64 tokens y 46,97 ms de mediana para 256 tokens.
- Pesos completos en safetensors: 85,9 millones de parametros, cerca de 0,35 GB en precision de 32 bits, aptos para cualquier GPU de consumo con 2 GB o mas (RTX 3050, RTX 4060, RTX 4090) y para CPU mediante `transformers`.
- Entrenamiento o fine-tuning completo: se recomienda GPU con al menos 8 GB de VRAM por el contexto de hasta 32.768 tokens; el autor ofrece notebooks de Colab para ajuste sobre politica propia.
- Opciones de despliegue: ONNX Runtime mediante `solstrel-content`, `transformers.pipeline`, Hugging Face Inference Endpoints (etiqueta `endpoints_compatible`) y Text Embeddings Inference (etiqueta `text-embeddings-inference`).
- No se menciona soporte nativo de vLLM, llama.cpp, Ollama ni TGI en la informacion disponible; al ser un clasificador de encoder y no un modelo generativo, esas rutas de despliegue no aplican del mismo modo.

## Comparativa con modelos similares

Datos tomados de la tabla publicada por el autor, medida en la misma maquina con inferencia en CPU pura y latencia mediana tomada a 64 tokens.

| Modelo | Tamano | p50 CPU (L64) | OpenAI Mod Eval (AUC / F1) | Suite multilingue (AUC / recall) | Estres real (AUC / recall / FPR) |
|---|---|---|---|---|---|
| `Solstrel-Labs/solstrel-content-guard-pro` | 84,18 MB | 14,23 ms | 0,8870 / 0,7292 (0-shot) | 0,9744 / 88,0% | 0,9632 / 88,0% / 8,0% |
| `unitary/toxic-bert` | 438 MB | 27,5 ms | 0,8833 / 0,6444 | 0,7100 / 34,0% | 0,5840 / 24,0% / 12,0% |
| `KoalaAI/Text-Moderation` | 500 MB | 38,9 ms | 0,9873 / 0,9395 | 0,7092 / 24,0% | 0,7136 / 20,0% / 0,0% |

Segun el autor, `KoalaAI/Text-Moderation` se entreno con datos etiquetados por la API de moderacion de OpenAI, por lo que su resultado en ese conjunto es en distribucion, mientras que Solstrel Content Guard Pro es estrictamente zero-shot.

| Criterio | Solstrel Content Guard Pro | `unitary/toxic-bert` | `KoalaAI/Text-Moderation` |
|---|---|---|---|
| Parametros / tamano | 85,9 M / 84,18 MB (ONNX QUInt8) | no disponible / 438 MB | no disponible / 500 MB |
| Contexto | 32.768 tokens | no disponible | no disponible |
| Idioma | 8 idiomas | ingles | ingles |
| Licencia | Apache-2.0 | no disponible | no disponible |
| Categorias | 7 cabezas | toxicidad generalista | moderacion generalista |

## Limitaciones y advertencias

- Los resultados de benchmarks y latencias proceden del propio autor y estan marcados como no verificados en el model-index; se recomienda validacion independiente antes de decisiones de produccion.
- El F1 de 0,7292 en la cabeza generalista a umbral 0,50 indica margin de mejora en precision y recall equilibrados; el umbral debe calibrarse por caso de uso.
- Las cabezas especialistas de baja frecuencia (`violence`, `self_harm`) tienen recall bajo a 0,50 (35,1% y 62,7% en OpenAI Mod Eval); el autor recomienda bajar a 0,30-0,35 y 0,25-0,30 respectivamente para rutas de alta exigencia de recall, lo que aumentara los falsos positivos.
- El desglose por cabeza de `fraud_cyber` no aparece en la evaluacion de OpenAI Mod Eval, solo en la suite de estres de 50 filas, un conjunto muy pequeno y no representativo.
- Un FPR del 12,3% en la cabeza `unsafe` sobre OpenAI Mod Eval implica una carga de bloqueos erroneos no despreciable si se usa con umbral fijo en trafico de alto volumen.
- La cobertura multilingue se declara para ocho idiomas, pero la model card no desglosa metricas por idioma; no disponible informacion sobre el rendimiento especifico en espanol, portugues o chino.
- Riesgo de alucinacion no aplica de forma directa al ser un clasificador, pero un clasificador de seguridad puede producir falsos negativos, es decir, contenido danino marcado como seguro; no se recomienda como unico nivel de defensa en productos de alto riesgo.
- El vocabulario se anuncia sin token `<unk>`, lo que reduce el problema de vocabulario fuera de dominio, pero no elimina la dependencia de la distribucion de entrenamiento.
- La licencia Apache-2.0 cubre pesos y codigo, y el autor declara una cadena de datos permisiva para uso comercial; conviene revisar las licencias individuales de los conjuntos de origen antes de un despliegue comercial auditable.
- No se dispone de informacion sobre el tratamiento de dialectos, jerga, variantes ortograficas, evasion por caracteres especiales ni ataques adversariales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Solstrel-Labs/solstrel-content-guard-pro
- Modelo base: https://huggingface.co/jhu-clsp/mmBERT-base
- Notebook de benchmark sobre datos propios (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-content-guard/blob/main/notebooks/benchmark_my_data.ipynb
- Notebook de fine-tuning sobre politica propia (Colab): https://colab.research.google.com/github/Solstrel-Labs/solstrel-content-guard/blob/main/notebooks/finetune_my_policy.ipynb
- Conjunto de evaluacion `mmathys/openai-moderation-api-evaluation`: https://huggingface.co/datasets/mmathys/openai-moderation-api-evaluation
- Datasets citados: `nvidia/Aegis-AI-Content-Safety-Dataset-2.0`, `nvidia/Nemotron-3.5-Content-Safety-Dataset`, `ToxicityPrompts/PolyGuardMix`, `google/civil_comments`, `OpenAssistant/oasst1`, `ucberkeley-dlab/measuring-hate-speech`, `google-research-datasets/mbpp`
- Modelos comparados: https://huggingface.co/unitary/toxic-bert y https://huggingface.co/KoalaAI/Text-Moderation
