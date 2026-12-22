# Open-Axiomatic-Integration-Framework/OAIF-Nano-19M-Tier0-Compact

## Resumen

OAIF-Nano-19M-Tier0-Compact es un transformer decoder-only de 19.003.904 parametros desarrollado por el Open Axiomatic Integration Framework (OAIF), atribuido a Yi-Wei "Charlotte" Lee. No es un modelo de lenguaje conversacional: se trata de un artefacto de investigacion entrenado estrictamente desde cero sobre un vocabulario sintetico de 48 tokens que codifica grafos aciclicos dirigidos (DAG) modulares, con etiquetas como `EDGES:`, `TRACE:` y `ANS:`. Su proposito es servir como linea base ("Tier 0 Compact", respuesta directa sin descomposicion) en experimentos de escalado de representacion bajo Interpretative Information Entropy (IIE), dentro de la suite OAIF v2.2.

El checkpoint forma pareja con OAIF-Nano-19M-Tier12-IIE-Decomp, inicializado desde el mismo tensor aleatorio (SHA-256 de inicializacion `8855BA11C909`) y entrenado con presupuesto de computo y tokens identicos. La arquitectura es un transformer Pre-Norm con RMSNorm, RoPE y SwiGLU, de 6 capas, `d_model=512`, 8 cabezas, `d_ff=1376`, `max_seq=256` y embeddings atados entre `tok_emb` y `lm_head`. Se entreno con 1.600 pasos de AdamW, batch 128 y secuencia 192, lo que suma 39.321.600 tokens sobre modulos primos M ∈ {7, 11, 13}.

Su relevancia es metodologica, no de producto: permite comparar dos estrategias de representacion con el mismo presupuesto y auditar si la descomposicion explicita mejora la exactitud aritmetica en grafos. Los resultados publicados muestran que este Tier 0 obtiene un 11,0% de exactitud aritmetica a 3 saltos en distribucion, frente al 100,0% del modelo Tier 1+2, y que ninguno de los dos generaliza a un modulo no visto (M=17).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only Pre-Norm, RMSNorm + RoPE + SwiGLU, 6 capas |
| Parametros totales | 19.003.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256 tokens (`max_seq`) |
| Tipos de cuantizacion | no disponible (pesos publicados en BF16) |
| Idiomas soportados | no disponible (vocabulario sintetico de 48 tokens, sin lenguaje natural) |
| Licencia | Apache 2.0 (etiqueta adicional `research-only` en la model card) |
| Formato de pesos | safetensors (BF16, 38.011.344 bytes) + modulo PyTorch `modeling_oaif_nano.py` |

Otros datos de configuracion: `d_model=512`, `n_heads=8`, `d_ff=1376`, `vocab_size=48`, embeddings atados (`tok_emb` / `lm_head`), biblioteca `pytorch`, pipeline `text-generation`.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only estandar con normalizacion previa (Pre-Norm RMSNorm), codificacion posicional rotatoria (RoPE) y capa feed-forward SwiGLU. Tiene 6 capas, dimension de modelo 512, 8 cabezas de atencion y dimension intermedia 1376. El vocabulario es de 48 tokens y cubre un alfabeto simbolico cerrado: identificadores `0..17`, nodos `A0..A4`, y las etiquetas `EDGES:`, `TRACE:`, `ANS:`, `YES`/`NO`. La longitud maxima de secuencia es 256 tokens. Los pesos de `tok_emb` y `lm_head` estan atados; como safetensors omite punteros compartidos, la funcion `load_oaif_nano()` verifica la paridad de claves y restaura `model.lm_head.weight = model.tok_emb.weight`.

El entrenamiento se realizo desde cero en una NVIDIA L4 con presupuesto estrictamente emparejado respecto a su checkpoint gemelo: 1.600 pasos de AdamW, batch 128, secuencia 192, total de 39.321.600 tokens sobre modulos primos M ∈ {7, 11, 13}. La model card declara 513.115 grafos DAG distintos vistos (de 513.316 muestras extraidas) y cero solapamiento de firmas con los conjuntos de evaluacion (200 grafos en distribucion y 100 fuera de distribucion). No se menciona RLHF, DPO ni ajuste por instrucciones: el entrenamiento es puramente de preentrenamiento sintetico supervisado sobre la tarea del grafo. La inicializacion es identica a la del checkpoint Tier 1+2 (SHA-256 `8855ba11c909017b08e4df80e73ec824ade1306c3ae60a2379a4637da5813300`), lo que convierte la pareja en un experimento controlado de una sola variable: la descomposicion explicita de la traza.

## Capacidades

- Generacion de texto sobre el alfabeto sintetico de 48 tokens: produce secuencias con estructura `EDGES:`, `TRACE:` y `ANS:`.
- Clasificacion de arista directa (`D0`/`D1`) en grafos DAG aleatorios: 100,0% de exactitud tanto en distribucion como con modulo no visto M=17.
- Razonamiento multi-paso limitado: resolucion aritmetica de caminos de 3 saltos sobre modulos primos, con 11,0% de exactitud en distribucion (66/600) y 5,33% fuera de distribucion (16/300 en la evaluacion original en GPU; 7,33% en la replica CPU BF16).
- Coincidencia exacta de grafo completo (5/5): 0,0% (0/200) en distribucion.
- No soporta tool calling ni function calling: no hay interfaz de herramientas ni formato de mensajes.
- No soporta agentes ni razonamiento multi-turno: no es un modelo conversacional.
- No tiene capacidades multilingues ni de lenguaje natural: el vocabulario no contiene palabras de ningun idioma.
- No dispone de modo de pensamiento explicito, vision, audio ni otras modalidades.
- No es compatible con cargadores genericos de chat GGUF ni con LM Studio.

## Casos de uso

- Linea base de control en experimentos de interpretabilidad: sirve para medir el efecto de la descomposicion explicita comparando sus metricas con las del checkpoint gemelo Tier 1+2 bajo presupuesto identico, tal como se hizo en la suite OAIF v2.2 U-5.
- Auditoria de geometria representacional: su `erank` de SVD en la ultima capa al final del prompt es 1,9052 (Top-1 = 84,85%), frente a 8,6259 del gemelo, lo que lo convierte en referencia para estudiar colapso de rango en representaciones.
- Validacion de pipelines de evaluacion sintetica: el repositorio incluye `tokenizer.json`, `config.json` y `modeling_oaif_nano.py` autocontenido, lo que permite reproducir la carga y la inferencia en CPU con NumPy BF16 sin dependencias de frameworks de chat.
- Estudio de generalizacion fuera de distribucion: con M=17 no visto, el modelo mantiene el 100% en clasificacion de arista directa pero cae al 5,33% en aritmetica de 3 saltos, lo que lo hace util como caso negativo documentado en investigacion sobre extrapolacion modular.
- Pruebas de carga de embeddings atados: sirve para verificar implementaciones que deben restaurar `lm_head.weight` desde `tok_emb.weight` tras cargar safetensors, un caso frecuente de error en pipelines propios.
- Referencia de coste minimo de entrenamiento: con 19M de parametros y 39,3M de tokens en una sola L4, es un banco de pruebas economico para validar recetas de preentrenamiento (RoPE, SwiGLU, RMSNorm) antes de escalar.
- Docencia y formacion en interpretabilidad: su tamano (38 MB en BF16) y su vocabulario cerrado permiten inspeccionar activaciones y pesos completos en un portatil.

## Benchmarks y rendimiento

| Metrica (prompts Tier-0 identicos sin resolver) | Model A (Tier 0 Compact) | Model B (Tier 1+2 IIE Decomp) | Notas de auditoria |
|---|---:|---:|---|
| Grafos distintos de entrenamiento (0 solapamiento con eval) | 513.115 | 289.469 | Muestras extraidas: 513.316 (A) / 289.543 (B) |
| ID (N=200, M ∈ {7,11,13}) exactitud aritmetica 3 saltos | 11,0% (66/600) | 100,0% (600/600) | Reproducido al 100% por replica CPU de Astra |
| ID (N=200) coincidencia exacta de grafo 5/5 | 0,0% (0/200) | 100,0% (200/200) | Sin pistas de ground truth en inferencia |
| ID (N=200) exactitud arista directa (D0/D1) | 100,0% | 100,0% | Cableado aleatorio balanceado 50/50 |
| IIE condicional de respuesta (bits) | 3,3191 | 0,0001 | NLL condicional teacher-forced sobre `0..M-1` |
| `erank` SVD de la ultima capa al final del prompt | 1,9052 (Top-1 = 84,85%) | 8,6259 (Top-1 = 37,00%) | Metrica descriptiva; replica CPU: 1,904 / 8,600 |
| OOD (N=100, M=17 no visto) exactitud arista directa | 100,0% | 100,0% | El cableado estructural generaliza |
| OOD (N=100, M=17) exactitud aritmetica 3 saltos (GPU original) | 5,33% (16/300) | 4,33% (13/300) | Resultado negativo: sin extrapolacion de modulo |
| OOD (N=100, M=17) exactitud aritmetica 3 saltos (replica CPU BF16) | 7,33% (22/300) | 4,33% (13/300) | Discrepancia GPU/CPU no aislada; misma conclusion cualitativa |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 0,1 GB en BF16 (pesos de 38.011.344 bytes); en FP32 serian unos 76 MB.
- GPU recomendadas: cualquier GPU con soporte BF16 o FP32, incluida la NVIDIA L4 usada en el entrenamiento; no requiere A100 ni H100.
- Cabe holgadamente en GPU de consumo (RTX 3060, RTX 4090, e incluso iGPU) y en CPU pura: la model card documenta una replica completa en CPU con NumPy BF16.
- Opciones de despliegue: carga directa con PyTorch mediante `modeling_oaif_nano.py` y `load_oaif_nano()`; no hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI, y la model card advierte explicitamente de incompatibilidad con cargadores GGUF/LM Studio de chat.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- Almacenamiento: el repositorio ocupa 0,0 GB segun los metadatos del Hub (pesos de ~38 MB).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento ID (aritmetica 3 saltos) | Rendimiento OOD (M=17) | Licencia | Disponibilidad |
|---|---:|---:|---:|---:|---|---|
| OAIF-Nano-19M-Tier0-Compact | 19.003.904 | 256 | 11,0% | 5,33% (GPU) / 7,33% (CPU) | Apache 2.0 + etiqueta research-only | Hugging Face, 48 descargas |
| OAIF-Nano-19M-Tier12-IIE-Decomp | 19.003.904 (misma init) | 256 | 100,0% | 4,33% | Apache 2.0 + etiqueta research-only | Hugging Face |
| Modelos de lenguaje generales de ~20M de parametros | no disponible | no disponible | no aplicable (no entrenados en la tarea DAG) | no aplicable | no disponible | no disponible |

La unica comparacion valida documentada es la del checkpoint gemelo, disenado como control experimental. No se han publicado comparaciones con modelos de terceros en la informacion disponible.

## Limitaciones y advertencias

- No es un LLM de lenguaje natural: el vocabulario de 48 tokens solo codifica grafos DAG sinteticos; cualquier prompt fuera de ese alfabeto carece de sentido.
- Incompatible con cargadores genericos de chat GGUF y con LM Studio, segun advierte la propia model card.
- Riesgo de alucinacion estructural: en la tarea aritmetica en distribucion solo acierta el 11,0% de los casos y nunca completa el grafo exacto (0/200), por lo que sus trazas generadas no son fiables como ground truth.
- Sin extrapolacion de modulo: con M=17 no visto la exactitud aritmetica cae al 5,33% (GPU) o 7,33% (CPU), y la model card califica el resultado de extrapolacion general como no demostrado y falsificado.
- Discrepancia de evaluacion no resuelta: la exactitud OOD difiere entre la evaluacion original en GPU (5,33%) y la replica CPU BF16 (7,33%); la causa numerica no se ha aislado.
- La etiqueta `research-only` convive con la licencia Apache 2.0 en los metadatos; para uso comercial conviene revisar la intencion del autor, ya que la model card enmarca el artefacto como investigacion y no reclama ninguna capacidad de clase inteligencia (OAIF v3.0).
- Ambito limitado a OAIF v2.1 Tool-Class: no se implementa ni se reclama autoaprendizaje ni capacidades de agente.
- El checkpoint gemelo observo menos grafos distintos (289.469 frente a 513.115) bajo el mismo presupuesto de tokens, por lo que la comparacion no aisla por completo el efecto de la descomposicion frente al numero de problemas vistos.
- Los pesos de `lm_head` no se almacenan por separado en safetensors; una carga manual sin restaurar el atado de embeddings produce resultados incorrectos.
- La model card no documenta sesgos, idiomas ni comportamiento fuera de la tarea; cualquier uso en produccion fuera de la investigacion sintetica no esta respaldado por datos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Open-Axiomatic-Integration-Framework/OAIF-Nano-19M-Tier0-Compact
- Checkpoint gemelo: https://huggingface.co/Open-Axiomatic-Integration-Framework/OAIF-Nano-19M-Tier12-IIE-Decomp
- Dataset de benchmarks: https://huggingface.co/datasets/Open-Axiomatic-Integration-Framework/OAIF-Empirical-Bench-v2
- Archivo permanente en Zenodo: https://doi.org/10.5281/zenodo.25204050
- Organizacion OAIF: https://huggingface.co/Open-Axiomatic-Integration-Framework
- ORCID del autor: https://orcid.org/0009-0008-0492-0935
