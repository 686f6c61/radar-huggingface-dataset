# Publicus/legal-ir-smollm2-1.7b

## Resumen

`legal-ir-smollm2-1.7b` es un ajuste fino (SFT) de SmolLM2-1.7B-Instruct desarrollado por Publicus, orientado a la autoformalizacion legal bilateral en ingles. El modelo resuelve dos tareas concretas: `formalize`, que traduce texto estatutario a Lean 4, y `verbalize`, que realiza la operacion inversa (Lean 4 a texto), con un formato de prompt especifico basado en etiquetas de chat (`formalize:` / `answer:`).

El modelo parte de SmolLM2-1.7B-Instruct (revision `31b70e2e`) y se entrena sobre 220.104 ejemplos de entrenamiento y 12.030 de validacion extraidos del manifiesto de pares `uslm-119-102-files-v1`. El contexto de entrenamiento es de 2.048 tokens, con licencia Apache 2.0 sobre el modelo base y el ajuste.

Es relevante como ejemplo de pipeline reproducible (script de entrenamiento, `receipt.json` con el log completo de 13.757 pasos, hashes verificados) y porque demuestra un ajuste de un modelo de 1,7B en una sola RTX 3090 de 24 GB. Sin embargo, es un lanzamiento de investigacion con validacion limitada a 16 prompts de prueba y sin evaluacion de correccion legal externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (SmolLM2); 24 capas, hidden 2048, embeddings atados |
| Parametros totales | 1.812.039.680 (1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens (max_len de entrenamiento; no se especifica contexto extendido) |
| Tipos de cuantizacion | no disponible (pesos publicados en bf16; sin GGUF ni variantes cuantizadas) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `model.safetensors` (bf16); tambien `model.pt` referenciado en `receipt.json` |
| Vocabulario | 49.152 tokens (tokenizer v5 custom) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura densa de SmolLM2-1.7B-Instruct: transformer decoder-only con 24 capas, dimension oculta 2048, embeddings atados y vocabulario de 49.152 tokens. El ajuste se realizo por SFT sobre el manifiesto de pares bilaterales `releases/uslm-119-102-files-v1/unified/v3`: 220.104 ejemplos de entrenamiento y 12.030 de validacion, con 14 ejemplos truncados a `max_len` 2048. Se ejecuto un unico epoch de 13.757 pasos con batch efectivo 16 (micro-batch 2 x 8 pasos de acumulacion ponderada por tokens), AdamW con lr 2e-4, betas (0,9, 0,999), epsilon 1e-8, weight decay 0,01, clipping 1,0, bf16 con gradient checkpointing y semilla 1729. Todo el entrenamiento se llevo a cabo en una RTX 3090 de 24 GB; la ejecucion se interrumpio por un evento de corriente en el paso ~9.500 y se reanudo desde el checkpoint de paso 8.000 con estado del optimizador restaurado.

La perdida de entrenamiento paso de 0,040 (paso 50) al rango 0,000-0,006 en el tramo final, y la relacion de longitud (length ratio) se mantuvo en 1,000 desde el paso 6.000. La perdida de validacion sobre un subconjunto de 256 ejemplos alcanzo 0,0005 al final. Un punto notable es el protocolo: el prompt exacto esta en `train_bilateral_17b.py` (constante `PROMPT`) y los pesos safetensors se verificaron bit a bit contra `model.pt` (219 tensores). No se indica uso de RLHF/DPO ni de tecnicas de decodificacion especulativa.

## Capacidades

- Generacion de texto en ingles.
- Traduccion `formalize`: de texto estatutario a notacion Lean 4.
- Traduccion inversa `verbalize`: de Lean 4 a texto en lenguaje natural.
- Seguimiento estricto de un formato de chat especifico (`<|im_start|>formalize:` ... `<|im_start|>answer:`) heredado de SmolLM2.
- Continuacion determinista de patrones aprendidos (se recomienda `do_sample=False`).
- Capacidad de generacion de codigo limitada a la sintaxis de Lean 4 en el dominio legal entrenado.
- Sin soporte declarado de tool calling, function calling, agentes multi-paso, vision ni audio.
- Multilingue: no; solo ingles.

## Casos de uso

- Formalizacion asistida de estatutos: dado un parrafo legal en ingles, el modelo produce una transcripcion en Lean 4 lista para revision humana, acelerando la creacion de bibliotecas verificables de normativa.
- Verificacion de consistencia de pares texto-formula: el pipeline puede alternar `formalize` y `verbalize` para detectar perdida o distorsion de longitud (el propio autor metrico length ratio = 1,000), como control previo a la elaboracion en Lean.
- Prototipado de asistentes juridicos que devuelven explicaciones en lenguaje natural a partir de predicados formales: soporta el paso de Lean 4 a texto divulgativo en ingles.
- Generacion de datos sinteticos para entrenar modelos mas grandes de formalizacion legal: 220.104 pares de entrenamiento y 12.030 de validacion ya formateados, reutilizables como dataset de destilacion.
- Investigacion en razonamiento simbolico-legal: modelo de bajo coste (1,7B) ejecutable en una RTX 3090 para experimentos de ida y vuelta y deteccion de fallos de formalizacion.
- Herramienta de codificacion normativa en proyectos de tipos dependientes: generar lemas o definiciones Lean 4 preliminares en dominios legales, dejando la validacion al elaborador de Lean.
- Reproducibilidad de experimentos: el `receipt.json` con el log paso a paso permite auditar hashes, hiperparametros y metricas en entornos regulatorios o de investigacion.

## Benchmarks y rendimiento

Los resultados publicados son exclusivamente sobre validacion interna y sondas propias (16 prompts retenidos, 8 por direccion, con `seed+1`; coincidencia exacta a nivel de byte):

| Paso | val_loss | probe exact | formalize | verbalize |
|-----:|---------:|------------:|----------:|----------:|
| 2.000 | 0,0032 | 87,5% | 80% | 100% |
| 4.000 | 0,0015 | 93,8% | 90% | 100% |
| 6.000 | 0,0035 | 100% | 100% | 100% |
| 8.000 | 0,0013 | 100% | 100% | 100% |
| 10.000 | 0,0020 | 100% | 100% | 100% |
| 12.000 | 0,0008 | 100% | 100% | 100% |
| 13.757 (final) | 0,0005 | 100% | 100% | 100% |

No se han publicado resultados de benchmarks externos (MMLU, HumanEval, GSM8K ni evaluaciones legales independientes) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 3,6 GB de pesos (1,812B parametros a 2 bytes) mas overhead de activaciones; cabe comodamente en GPU de 8 GB con margen.
- GPU recomendadas: RTX 3090 (la usada para entrenar), RTX 4090, A100 o H100; en consumer GPU de 8-12 GB se puede ejecutar sin cuantizacion adicional.
- Cabe en consumer GPU: si, en gamas con 8 GB o mas en bf16; en GPUs menores es necesaria cuantizacion de terceros dado que no se publican pesos GGUF.
- Opciones de despliegue: `transformers` con `device_map="auto"` (el autor solo documenta este; vLLM y llama.cpp serian compatibles con la arquitectura, aunque no estan verificados por el autor).
- Latencia y throughput estimados: no disponible (no se publican medidas de inferencia).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Enfoque |
|---|---|---|---|---|---|
| legal-ir-smollm2-1.7b | 1,7B | 2.048 | Ingles | Apache 2.0 | Formalizacion legal a Lean 4 |
| Publicus/legal-ir-smollm2-360m | ~360M | no disponible | Ingles | no disponible en la ficha | Mismo pipeline en version pequena |
| HuggingFaceTB/SmolLM2-1.7B-Instruct | 1,7B | 8.192 (en la version base, segun ficha del modelo base) | Ingles | Apache 2.0 | Instruccion general |
| Modelos legales open source (p. ej. variantes de 7B) | 7B | variable | multi | variable | Razonamiento legal general |

La comparativa principal es con el modelo base: `legal-ir-smollm2-1.7b` sacrifica generalidad y contexto ampliado para especializarse en el dominio legal formal; su hermano de 360M comparte datos y receta en una escala menor. No hay comparacion cuantitativa con modelos de formalizacion legal similares en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; el entrenamiento en un unico corpus legal en ingles puede inclinar la distribucion hacia convenciones normativas estadounidenses o del corpus de origen.
- Riesgo de alucinacion: la perdida de entrenamiento casi nula (0,0005) indica sobreajuste a las convenciones del corpus, no correccion legal externa; el autor advierte explicitamente de que nada en la version resuelve interpretacion legal.
- Limitacion de contexto: 2.048 tokens; textos estatutarios largos requieren segmentacion previa.
- Limitacion de idioma: solo ingles; cualquier texto no ingles producira salidas no fiables.
- Restriccion de licencia: Apache 2.0 permite uso comercial con atribucion y sin obligacion de compartir mejoras; no hay clausulas adicionales mas alla de las del modelo base.
- Advertencias para produccion: la validacion cuantitativa es de 16 prompts, insuficiente para garantizar robustez; el Lean generado debe elaborarse y revisarse manualmente antes de cualquier uso; la version es un lanzamiento de investigacion, no un servicio validado.
- Formato estricto: solo funciona correctamente con el formato de prompt documentado; el modelo genera continuacion, por lo que se recomienda `do_sample=False`.
- No se publican pesos GGUF ni variantes cuantizadas, lo que limita el despliegue en CPUs o GPUs sin bf16.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Publicus/legal-ir-smollm2-1.7b
- Modelo hermano de 360M: https://huggingface.co/Publicus/legal-ir-smollm2-360m
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Archivos de receta y trazabilidad (en el repo): `receipt.json`, `lineage.json`, `train_bilateral_17b.py`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
