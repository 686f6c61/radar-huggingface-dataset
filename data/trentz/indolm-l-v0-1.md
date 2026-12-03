# Trentz/IndoLM-L-v0.1

## Resumen

IndoLM-L-v0.1 es un modelo de lenguaje base en indonesio desarrollado por Trentz, entrenado desde cero sobre 8.000 millones de tokens de texto indonesio curado (IndoCorpus-v3.0). Con 148,67 millones de parametros, emplea una arquitectura `LlamaForCausalLM` estandar con Grouped-Query Attention (14 cabezas de consulta y 2 de clave-valor) y una ventana de contexto de 2.048 tokens. Es la version grande de la familia IndoLM, sucesora de IndoLM-M-v0.2 (69,98M), con la que comparte tokenizador para habilitar decodificacion especulativa.

El modelo se publica como base preentrenada, no como modelo de instrucciones ni de chat: completa texto en lugar de responder preguntas. Su interes actual reside en servir como objetivo de investigacion para experimentacion con SFT, para decodificacion especulativa con IndoLM-M y para comparaciones controladas de eficiencia por byte en indonesio, un idioma con relativamente pocos modelos abiertos de este tamano.

La relevancia practica es acotada: no hay benchmarks downstream publicados y el autor advierte explicitamente de alucinaciones frecuentes y ruido web residual. Es un artefacto de investigacion reproducible, no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `LlamaForCausalLM` con Grouped-Query Attention (14 cabezas Q / 2 KV, head_dim 64) |
| Parametros totales | 148.665.216 (148,67M, embeddings atados) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en fp32; no se documentan variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | indonesio (id) |
| Licencia | CC BY-SA 4.0 |
| Formato de pesos | safetensors (fp32, 594,7 MB) |

Otras especificaciones: hidden size 896, 16 capas, MLP SwiGLU con hidden 2.432, vocabulario de 16.384 tokens (BPE byte-level `IndoLM-tok-v0.1`, con separacion individual de digitos), cache KV de 8 KiB por token en bf16.

## Arquitectura y entrenamiento

Transformer causal decoder-only de estilo Llama con GQA, lo que reduce el coste de cache KV frente a atencion multi-cabeza tradicional (8 KiB/token en bf16 frente a 30 KiB/token de IndoLM-M). El entrenamiento se realizo desde cero sobre IndoCorpus-v3.0, compuesto por Wikipedia indonesia (`wikimedia/wikipedia` 20231101.id, ~9,4% de los tokens de entrenamiento) y FineWeb2 indonesio filtrado (`HuggingFaceFW/fineweb-2` ind_Latn, ~90,6%), deduplicado y decontaminado contra los conjuntos de evaluacion. Se procesaron 8.000 millones de tokens en 3,8 epocas, lo que equivale a 53,8 tokens por parametro.

El schedule de learning rate es WSD con decaimiento 1−sqrt, de 1,5e-3 a 1,5e-4. No se aplico RLHF, DPO ni SFT: los tokens especiales de chat (`<|user|>`, `<|assistant|>`, `<|end|>`) existen en el vocabulario pero no han sido entrenados. El autor verifica paridad de conversion entre su implementacion nativa en PyTorch y la version HF `LlamaForCausalLM` (diferencia de −3,67e-10 bpb, max |Δ logits| < 1e-4, 100% de acuerdo en argmax). `generation_config.json` enmascara los tokens especiales no usados (ids 1..15) y detiene la generacion en `<|endoftext|>` (id 0).

## Capacidades

- Generacion de texto por continuacion (text-completion) en indonesio.
- Modelado de lenguaje causal: util para calcular bits-per-byte y perplejidad sobre corpus indonesios.
- Capacidad de base para fine-tuning supervisado (SFT) y experimentacion posterior.
- Modelo objetivo para decodificacion especulativa junto a IndoLM-M-v0.2, al compartir tokenizador exacto.
- Separacion individual de digitos en el tokenizador, lo que facilita el modelado de cifras y numeros.
- No soporta tool calling ni function calling.
- No soporta razonamiento multi-paso orientado a agentes.
- No dispone de modo thinking, vision ni audio.
- Multilingue: no; solo indonesio.

## Casos de uso

- Investigacion en modelado de lenguaje indonesio: calcular bits-per-byte sobre corpus held-out (IndoEval-heldout-v1/v2) para comparar tecnicas de tokenizacion, tamano o datos con una linea base reproducible.
- Punto de partida para SFT: fine-tuning supervisado sobre instrucciones en indonesio para construir un modelo de chat o de tareas concretas, aprovechando que los tokens de rol ya existen en el vocabulario.
- Decodificacion especulativa: usar IndoLM-M-v0.2 como modelo borrador e IndoLM-L-v0.1 como modelo objetivo, con vocabulario compartido, para medir aceleraciones de inferencia en experimentos academicos.
- Generacion de texto asistida en entornos de bajo recurso: al ser un modelo de 148M, puede ejecutarse en CPU o GPU consumer para tareas de autocompletado o generacion de borradores en indonesio, siempre con revision humana.
- Estudio de sesgos y ruido web: analizar la proporcion de texto promocional o SEO residual (~20,7% segun la auditoria del autor) en las salidas del modelo para investigar calidad de datos.
- Educacion y demos: mostrar el comportamiento de un modelo base frente a uno instruido en charlas o cursos sobre LLM, dado su bajo coste de despliegue.

## Benchmarks y rendimiento

El autor solo publica bits-per-byte (bpb, menor es mejor) sobre conjuntos held-out indonesios decontaminados. No hay MMLU, HumanEval, GSM8K ni otros benchmarks downstream.

| Conjunto de evaluacion (ventana) | IndoLM-L-v0.1 | IndoLM-M-v0.2 | Diferencia (IC 95%) |
|---|---:|---:|---:|
| IndoEval-heldout-v2 (1.024) | 0,8723 | 0,9254 | −0,0531 (−0,0559 … −0,0507) |
| — Wikipedia ID, 891 docs (1.024) | 0,9554 | 0,9815 | −0,0261 (−0,0276 … −0,0245) |
| — FineWeb2 ind_Latn, 2.496 docs (1.024) | 0,8533 | 0,9126 | −0,0593 (−0,0624 … −0,0566) |
| IndoEval-heldout-v2 (2.048, nativo) | 0,8602 | — | −0,0121 frente a L @ 1.024 |
| — Wikipedia ID (2.048) | 0,9412 | — | −0,0142 frente a L @ 1.024 |
| — FineWeb2 ind_Latn (2.048) | 0,8417 | — | −0,0116 frente a L @ 1.024 |
| IndoEval-heldout-v1 (1.024) | 0,8995 | 0,9464 | −0,0469 (−0,0499 … −0,0441) |
| IndoEval-heldout-v1 (2.048, nativo) | 0,8870 | — | — |

Muestreo incondicional (200 muestras de 200 tokens): 0 terminos de apuestas o spam detectados (`slot`, `togel`, `gacor`, `maxwin`, `judi`, `casino`, `kasino`, `poker`, `advertisement`).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: ~0,6 GB de pesos mas cache de activaciones; en bf16, ~0,3 GB. Cabe holgadamente en cualquier GPU consumer.
- VRAM para contexto completo (2.048 tokens): cache KV de ~16 MiB en bf16 (8 KiB/token), despreciable frente a los pesos.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4090, A100 o H100 funcionan sin problema. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU modernas e incluso en hardware integrado.
- Opciones de despliegue: `transformers` (referencia oficial), `text-generation-inference` (el repo esta etiquetado como compatible con endpoints), y previsiblemente llama.cpp/Ollama si se convierte a GGUF, aunque no se documentan pesos GGUF en el repositorio.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---:|---:|---|---|---|
| IndoLM-L-v0.1 | 148,67M | 2.048 | CC BY-SA 4.0 | id | Base, GQA, entrenado desde cero con 8B tokens |
| IndoLM-M-v0.2 | 69,98M | 1.024 | no disponible | id | Base, MHA, 4B tokens; usado como borrador especulativo |
| Alternativas de tamano similar en indonesio | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparables en la informacion proporcionada |

La unica comparacion con datos verificables es frente a IndoLM-M-v0.2, del mismo autor y familia. No se han identificado en la informacion disponible otros modelos abiertos de ~150M entrenados especificamente en indonesio para establecer una comparativa externa fiable.

## Limitaciones y advertencias

- No es un modelo de instrucciones ni de chat: completa texto y no responde preguntas; los tokens de rol no han sido entrenados.
- Fiabilidad factual muy baja: con 148,7M de parametros fabrica con frecuencia fechas, nombres, cifras y eventos historicos. No debe usarse como fuente de hechos.
- Ruido web residual: el autor reporta ~20,7% de ruido promocional/SEO en una auditoria manual y asistida por IA del texto filtrado.
- Sin alineamiento de seguridad posterior al entrenamiento: no se aplico RLHF, DPO ni filtros de seguridad.
- Contexto limitado a 2.048 tokens, insuficiente para documentos largos o conversaciones extensas.
- Monolingue: solo indonesio; no se garantiza un comportamiento correcto en otros idiomas.
- Sin benchmarks downstream publicados: solo bits-per-byte y revision de muestras.
- Licencia CC BY-SA 4.0: permite uso comercial con atribucion y obliga a compartir obras derivadas bajo la misma licencia (copyleft). Conviene revisar implicaciones antes de integrarlo en productos propietarios.
- Sesgos: no se documentan analisis especificos de sesgo; al entrenarse sobre Wikipedia y web filtrada, hereda los sesgos de esas fuentes.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Trentz/IndoLM-L-v0.1
- Modelo predecesor IndoLM-M-v0.2: https://huggingface.co/Trentz/IndoLM-M-v0.2 (referenciado en la model card; no se dispone de URL verificada adicional)
- Corpus Wikipedia indonesio: https://huggingface.co/datasets/wikimedia/wikipedia
- Corpus FineWeb2: https://huggingface.co/datasets/HuggingFaceFW/fineweb-2
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
