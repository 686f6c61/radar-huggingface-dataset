# ray0rf1re/hyperNix.4-nano-core

## Resumen

hyperNix.4-nano-core es un modelo de lenguaje base de 3,48 millones de parametros entrenado desde cero por el desarrollador independiente ray0rf1re. Utiliza una arquitectura experimental propia denominada HyperNix0xV3, que sustituye la atencion completa estandar por dos mecanismos complementarios: Tidepool attention y Keel state layers. El modelo se entrena en fp32 puro sobre una unica GPU GTX 1080 de 8 GB, lo que lo convierte en un ejercicio de viabilidad de entrenamiento de modelos desde cero en hardware de consumo.

El modelo se presenta como checkpoint base (no instruido) y se distribuye junto a una version chat separada (ray0rf1re/hyperNix.4-nano). Su relevancia es fundamentalmente experimental: documenta una arquitectura alternativa a transformers con atencion lineal por ventana mas resumen, y sirve como referencia para quienes investigan arquitecturas eficientes de contexto y entrenamiento de bajo coste.

Con 1.664 tokens de contexto, vocabulario de 8.192 tokens BPE byte-level y perdida final de 4,230 (perplejidad 68,7) en datos retenidos, el modelo es de escala muy reducida y sus capacidades generativas son limitadas, tal como muestran las muestras sin editar de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | HyperNix0xV3 (experimental): 4 bloques Tidepool -> Keel -> SwiGLU con residuales con puerta |
| Parametros totales | 3.481.172 (3,48M, embeddings atados) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 1.664 tokens |
| Tipos de cuantizacion | no disponible (pesos en fp32; no se documentan variantes GGUF/INT8) |
| Idiomas soportados | ingles (en) |
| Licencia | other (no se detalla el texto de la licencia) |
| Formato de pesos | safetensors (model.safetensors), tokenizer.json, config.json |
| Anchura / FFN | d_model 192, d_ff 512 |
| Cabezas | 4 query / 2 KV (head_dim 48), RoPE theta 10000 |
| Tidepool | ventana exacta 128, chunk de resumen 64 |
| Keel | 8 slots x 64 dimensiones, reescritos una vez por chunk |
| Vocabulario | 8.192 BPE byte-level; especiales `<\|endoftext\|>`, `<\|im_start\|>`, `<\|im_end\|>` |
| Precision | fp32 en pesos y entrenamiento (sin mixed precision) |

## Arquitectura y entrenamiento

HyperNix0xV3 divide el trabajo de la atencion completa en dos capas. Tidepool attention hace que cada query atienda, en un unico softmax, a los ultimos 128 tokens de forma exacta (claves con RoPE) y a un resumen con pooling de saliencia por cada chunk completado de 64 tokens hacia atras; el coste por query crece con ventana + T/chunk en lugar de con T. Keel state mantiene 8 slots latentes persistentes a lo largo de la secuencia: los tokens los leen por cross-attention y, al final de cada chunk, los slots se reescriben mediante una puerta aprendida. La recurrencia ocurre una vez por chunk, de modo que el entrenamiento es paralelo dentro de cada chunk. Cada bloque sigue el orden RMSNorm -> Tidepool -> RMSNorm -> Keel -> RMSNorm -> SwiGLU con residuales con puerta.

El entrenamiento usa 1,90B tokens en streaming con presupuesto duro por fuente: fineweb-edu sample-10BT (1,23B), AO3-2020 (35,0M, fan fiction con limpieza adicional de HTML/URL/espacios), Stack v3 Python (457,5M, solo shards parquet, con filtros de vendorizado, minificado y duplicados), Stack v3 Shell (152,5M, mismos filtros) y Nemotron-Pretraining-SFT-v1 (25,0M, carpetas General + Code + Math intercaladas). Se entrena en una GTX 1080 con secuencias de 1.664 tokens empaquetadas y separadas por `<|endoftext|>`, 212.992 tokens por paso de optimizador, 8.920 pasos, LR pico 0,0003 con warmup -> plateau -> cooldown coseno hasta 3e-05 (planificador PressureCookerV7), weight decay 0,1 en matrices (no en embeddings, normas ni puertas), grad-norm clip 0,65, perdida de entropia cruzada next-token sobre todos los tokens y semilla 1337. El optimizador es PressureCookerV7 (preset balanced, momento fp32). La implementacion de Tidepool usa una llamada fusionada a `scaled_dot_product_attention` verificada numericamente contra la implementacion de referencia (salidas identicas, mismos pesos).

## Capacidades

- Generacion de texto en ingles: continuacion de texto libre, con coherencia limitada a nivel de frase y parrafo corto.
- Continuacion de codigo: el modelo ha visto Python y Shell, y puede continuar fragmentos, aunque las muestras publicadas muestran salida degenerada (comentarios repetidos, lineas vacias).
- Razonamiento y matematicas: no disponible como capacidad fiable; no se documentan evaluaciones.
- Tool calling / function calling: no soportado de forma nativa.
- Agentes y razonamiento multi-paso: no soportado.
- Capacidades multilingues: solo ingles; el vocabulario y los datos estan centrados en ingles.
- Capacidades especiales: no dispone de modo thinking, vision ni audio. Es un modelo base, no instruido; no sigue instrucciones.
- Manejo de contexto: ventana de 1.664 tokens con mecanismo de resumen por chunks, lo que permite cierta persistencia de informacion mas alla de la ventana exacta de 128 tokens.

## Casos de uso

- Investigacion de arquitecturas eficientes: el modelo sirve como banco de pruebas reproducible de Tidepool attention y Keel state en una sola GPU de consumo, permitiendo medir coste por query y calidad frente a atencion completa a pequena escala.
- Experimentos de entrenamiento desde cero: su receta completa (datos, hiperparametros, semilla) permite replicar el entrenamiento en hardware similar y estudiar el efecto de cada componente.
- Generacion de texto de relleno y prototipos: util para probar pipelines de inferencia con la libreria hypernix antes de escalar a modelos mayores.
- Continuacion de codigo en entornos controlados: puede usarse para validar flujos de autocompletado en Python/Shell, siempre con revision humana y sin expectativas de correccion.
- Educacion y divulgacion: ejemplo didactico de como se entrena un modelo de lenguaje desde cero con presupuesto de tokens y una GPU antigua.
- Pruebas de tooling de serializacion: el formato safetensors + tokenizer.json + config.json permite validar cargadores y utilidades de conversion propias.
- Baseline para comparativas academicas: referencia de perplejidad (68,7) para modelos de menos de 5M parametros en mezclas de texto educativo y codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento es la perdida final en datos retenidos: 4,230 (perplejidad 68,7) sobre bloques reservados de la mezcla de entrenamiento.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 (3,48M parametros, ~14 MB de pesos); el repositorio ocupa 0,0 GB.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM; el entrenamiento se hizo en una GTX 1080 de 8 GB.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna (GTX 1050, RTX 2060, RTX 4090) e incluso en CPU.
- Opciones de despliegue: la libreria `hypernix` (no es compatible con transformers); carga mediante `snapshot_download`, `HyperNix0xV3Config` y `HyperNix0xV3Model` con `safetensors.torch.load_model`. No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| hyperNix.4-nano-core | 3,48M | 1.664 | HyperNix0xV3 (Tidepool + Keel) | other | Hugging Face, libreria hypernix |
| hyperNix.4-nano | no disponible | no disponible | HyperNix0xV3 | other | Hugging Face (version chat del mismo autor) |
| Modelos tipo GPT-2 small | ~124M | 1.024 | Transformer denso | MIT | transformers, ampliamente disponible |
| Modelos tipo TinyLlama | ~1,1B | 2.048 | Transformer denso (Llama) | Apache 2.0 | transformers, GGUF, vLLM |

La comparativa con alternativas de la misma categoria (menos de 10M de parametros) no esta disponible en la informacion proporcionada; los modelos citados son referencias de escala superior y no equivalentes directos.

## Limitaciones y advertencias

- Modelo base no instruido: no sigue instrucciones ni mantiene dialogos; para conversacion existe la variante chat del mismo autor.
- Calidad generativa muy limitada: las muestras sin editar muestran incoherencia, repeticion y salida degenerada, especialmente en codigo.
- Riesgo alto de alucinacion: con 3,48M de parametros y 1,90B tokens, la fidelidad factual es practicamente nula.
- Sesgos conocidos: no documentados, pero la mezcla incluye fan fiction de AO3 y texto web educativo, con los sesgos inherentes a esas fuentes.
- Limitacion de idioma: solo ingles; no se garantiza comportamiento en castellano ni en otros idiomas.
- Restricciones de licencia: la licencia es "other" y no se detalla el texto; debe consultarse antes de cualquier uso comercial.
- Contexto corto: 1.664 tokens, con ventana exacta de solo 128 tokens y resumenes por chunk, lo que degrada la recuperacion de informacion lejana.
- Arquitectura experimental: la documentacion upstream no afirma que HyperNix0xV3 supere al diseno V2, y este modelo no prueba esa afirmacion.
- Dependencia de la libreria hypernix: no es compatible con transformers, lo que limita el ecosistema de herramientas disponible.
- Sin cuantizaciones publicadas: no hay GGUF ni variantes INT8/INT4 documentadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ray0rf1re/hyperNix.4-nano-core
- Version chat del mismo autor: https://huggingface.co/ray0rf1re/hyperNix.4-nano
- Dataset fineweb-edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Dataset AO3-2020: https://huggingface.co/datasets/ray0rf1re/AO3-2020
- Dataset Stack v3: https://huggingface.co/datasets/HuggingFaceCode/stack-v3-train
- Dataset Nemotron-Pretraining-SFT-v1: https://huggingface.co/datasets/nvidia/Nemotron-Pretraining-SFT-v1
