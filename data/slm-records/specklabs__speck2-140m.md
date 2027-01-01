# SLM-Records/specklabs__Speck2-140M

## Resumen

Speck2-140M es un modelo de lenguaje base en ingles de 140.652.288 parametros desarrollado por SpeckLabs (publicado en el Hub bajo la organizacion SLM-Records). Su propuesta tecnica es una arquitectura hibrida que alterna atencion global con *grouped-query attention* y convolucion causal con compuertas, un diseno pensado para reducir el coste de atencion manteniendo capacidad de modelado de dependencias de largo alcance.

El modelo se ha preentrenado desde cero sobre 20.000 millones de tokens con un curriculo en tres fases que desplaza la mezcla de datos desde texto web general hacia matematicas, texto sintetico y texto estilisticamente diverso. Se distribuye como modelo base, sin ajuste de instrucciones, sin plantilla de chat y sin alineamiento de seguridad, lo que lo hace adecuado como punto de partida para experimentacion e investigacion en modelos pequenos.

Su relevancia ahora es doble: por un lado, ilustra una linea de investigacion activa (hibridos atencion + convolucion en la franja de 100-150M de parametros); por otro, su coste de ejecucion es minimo (281,3 MiB en BF16 para 2K de contexto) y su licencia MIT permite uso comercial sin restricciones, algo poco habitual en modelos comparables de este tamano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido causal: 18 bloques residuales (8 de atencion global GQA + 10 de convolucion causal con compuertas), cada uno seguido de FFN SwiGLU |
| Parametros totales | 140.652.288 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 configurados; entrenado con 2.048 y sin validar mas alla de 2.048 |
| Tipos de cuantizacion | no disponible (la model card solo documenta BF16) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (BF16), con codigo de modelo y tokenizador personalizados (`custom_code`) |

Otras especificaciones proporcionadas por el autor:

| Componente | Valor |
|---|---|
| Anchura oculta (residual) | 768 |
| Anchura de embedding | 640 |
| Intermedio SwiGLU | 2.304 |
| Cabezas de atencion (Q / KV) | 12 / 3 |
| Dimension de cabeza | 64 |
| Anchura interna de convolucion | 384 |
| Kernels de convolucion | 3 y 5 |
| RoPE theta | 10.000 |
| Epsilon de RMSNorm | 1e-5 |
| Vocabulario | 32.000 (SentencePiece de Mistral v0.1) |
| Embeddings de entrada/salida | atados, con proyecciones aprendidas hacia el flujo residual de 768 |
| Perdida de validacion / perplejidad | 2,2403 / 9,396 |
| Tamano del repo | 0,3 GB |

## Arquitectura y entrenamiento

Speck2-140M no es un transformer denso convencional. Encadena 18 bloques residuales: 8 aplican atencion global con *grouped-query attention* (12 cabezas de consulta y 3 de clave/valor, dimension de cabeza 64 con RoPE theta 10.000) y 10 aplican convolucion causal con compuertas con anchuras internas de 384 y kernels de 3 y 5 (la model card indica que los kernels empleados son 3 y 5). Todos los bloques van seguidos de una FFN SwiGLU de intermedio 2.304 sobre un flujo residual de 768, normalizado con RMSNorm (epsilon 1e-5). Los embeddings de entrada y salida, de anchura 640, estan atados y se conectan al flujo residual mediante proyecciones aprendidas. Esta combinacion busca que las capas convolucionales capturen patrones locales a coste lineal, reservando la atencion global para dependencias de mayor alcance.

El preentrenamiento consume 20.000 millones de tokens con 305.176 pasos de optimizacion, 65.536 tokens por paso, secuencias de 2.048, LR pico de 1,5e-3 con decaimiento coseno y 2.048 pasos de calentamiento, weight decay 0,1 y recorte de gradiente 1,0. Se empleo Muon para los parametros de matriz 2D y AdamW (beta 0,9/0,95, epsilon 1e-8) para embeddings, normas y kernels de convolucion. El entrenamiento completo duro 41,40 horas en una unica RTX 5090 alquilada en Vast.ai, con un computo estimado de 19,89 EFLOP. Los documentos se deduplicaron globalmente tras normalizar con NFKC, minusculas y espacios en blanco. La mezcla siguio tres fases: 0-14B tokens con web de alta calidad, texto educativo, sintetico, matematicas y enciclopedias; 14-18B con mayor peso de FineMath, Cosmopedia y Ultra-FineWeb-L3; y 18-20B con la mayor concentracion de texto sintetico y multiestilo, manteniendo enfasis en matematicas. Los conjuntos de datos citados son openbmb/Ultra-FineWeb, openbmb/Ultra-FineWeb-L3, mlfoundations/dclm-baseline-1.0-parquet, HuggingFaceTB/smollm-corpus, HuggingFaceTB/finemath y wikimedia/wikipedia. No se documenta RLHF, DPO ni ninguna fase de alineamiento posterior.

## Capacidades

- Generacion de texto en ingles en modo continuacion, propio de un modelo base sin plantilla de chat.
- Modelado de dependencias locales y globales gracias a la alternancia de convolucion causal con compuertas y atencion GQA.
- Generacion autoregresiva con cache; el autor indica que la ruta de generacion incluida esta validada para decodificacion voraz de un unico prompt.
- Paso directo (`forward`) con lotes con relleno a la derecha cuando `use_cache=False`.
- Preentrenamiento orientado a matematicas y texto sintetico, lo que da cierta familiaridad con aritmetica y problemas de tipo escolar, sin datos de benchmark que lo cuantifiquen.
- No dispone de soporte documentado de *tool calling*, function calling ni uso como agente.
- No dispone de capacidades multimodales (vision, audio) ni de modo razonamiento con etiquetas think.
- No es multilingue: solo se declara ingles.
- No es un modelo instructivo: no hay seguimiento de instrucciones ni plantilla de conversacion.

## Casos de uso

- Investigacion sobre arquitecturas hibridas: el modelo se carga con `trust_remote_code=True` y permite estudiar el efecto de intercalar 8 capas de atencion y 10 de convolucion causal frente a un transformer denso de igual presupuesto, con un coste de entrenamiento reproducido de 41,4 horas en una sola GPU.
- Clasificacion y puntuacion de texto en ingles como modelo de perplejidad: usar `forward` con lotes rellenos a la derecha y `use_cache=False` para calcular log-probabilidades que sirvan de filtro de calidad en un corpus.
- Generacion de texto corto en entornos sin GPU: con 281,3 MiB en BF16 y 55,1 tok/s en decode CPU (batch 1, segun el autor), sirve para demos locales, pruebas de tokenizacion o generacion de relleno en herramientas de escritorio.
- Fine-tuning ligero como base para tareas de dominio: al ser un modelo base de 140M con licencia MIT, se puede ajustar por SFT o LoRA para clasificacion de resenas, generacion de titulos o resumenes de frases, tareas donde un modelo pequeno especializado es suficiente.
- Experimentos de destilacion y modelado de lenguaje a pequena escala: entrenado ya con 20B tokens, resulta util como profesor/estudiante en estudios de escalado de datos y curriculos entre 100M y 150M de parametros.
- Generacion de completado para autocompletado de texto tecnico fuera de linea: sin dependencias de red ni cuotas de API, con una ventana practica de 2.048 tokens.
- Evaluacion comparativa de eficiencia: permite reproducir las metricas de velocidad reportadas (74.323 tok/s de prefill en RTX 3090) en pipelines de medida propios antes de adoptar arquitecturas hibridas.

## Benchmarks y rendimiento

Datos reportados por el autor. Las columnas de calidad combinan la Open SLM Leaderboard (revision `2eafcfc647b667e67f3b0288e9b67da497a78052`) y BananaMind Base Bench 1.1 (revision `d4aade51312889e8580963e1ce960c6eaef1a450`); las cuatro evaluaciones de Speck se hicieron sin plantilla de chat ni generacion.

| Modelo | Parametros | Tokens de entrenamiento | Open SLM Int Index | BananaMind Base Bench 1.1 Elo | CPU prefill | CPU decode | RTX 3090 prefill | RTX 3090 decode | Memoria BF16 @2K | Estado BF16 @2K |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| BananaMind-2-Pro | 139M | 100B | 24,96 | 1131 | 2.190 tok/s | 43,0 tok/s | 64.060 tok/s | 140,3 tok/s | 325,1 MiB | 60,0 MiB |
| SmolLM2-135M | 135M | ~2T | 27,13 | 1119 | 2.201 tok/s | 47,4 tok/s | 64.814 tok/s | 157,7 tok/s | 301,6 MiB | 45,0 MiB |
| GPT-X2.5-135M | 135M | 75B | 25,17 | 1106 | 2.042 tok/s | 47,2 tok/s | 55.346 tok/s | 125,0 tok/s | 302,6 MiB | 45,0 MiB |
| Supra2-100M-Base | 101M | 30B | 19,41 | 1030 | 3.362 tok/s | 56,0 tok/s | 113.326 tok/s | 298,1 tok/s | 216,0 MiB | 24,0 MiB |
| Speck1-140M | 141M | 5B | 18,15 | 965 | 2.252 tok/s | 55,1 tok/s | 74.323 tok/s | 247,3 tok/s | 281,3 MiB | 12,0 MiB |
| Speck1-140M-Instruct | 141M | 5B + 317M SFT | 17,75 | 1001 | 2.285 tok/s | 55,3 tok/s | 73.398 tok/s | 246,7 tok/s | 280,3 MiB | 12,0 MiB |
| Speck1.1-140M-Instruct | 141M | 5B + 559M SFT | 17,90 | 1002 | 2.315 tok/s | 56,9 tok/s | 74.941 tok/s | 243,6 tok/s | 280,3 MiB | 12,0 MiB |
| Speck2-140M | 141M | 20B | 20,01 | 953 | 2.252 tok/s | 55,1 tok/s | 74.323 tok/s | 247,3 tok/s | 281,3 MiB | 12,0 MiB |

Metricas propias del autor para Speck2-140M: perdida de validacion 2,2403 y perplejidad 9,396. No se reportan resultados de benchmarks academicos estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Notese que en la tabla el Elo de BananaMind de Speck2-140M (953) es inferior al de las variantes Speck1 y Speck1.1, mientras que su indice de inteligencia de la Open SLM Leaderboard (20,01) supera al de estas, y ambos quedan por debajo de SmolLM2-135M, BananaMind-2-Pro y GPT-X2.5-135M.

## Requisitos de hardware

- VRAM en BF16 para 2K de contexto: 281,3 MiB de pesos y 12,0 MiB de estado de cache segun el autor. En la practica, cualquier GPU con 2 GB o mas es suficiente; incluso memoria unificada de un portatil.
- GPU de consumo: cabe en RTX 3090 (247,3 tok/s en decode, batch 1) y, por tamano de memoria, en cualquier tarjeta consumer contemporanea (RTX 4090, RTX 3050, GTX 1660, etc.), aunque el autor solo publica cifras para RTX 3090.
- GPU de datacenter: A100, H100 y similares son sobredimensionadas para este modelo; no se aportan metricas para ellas.
- CPU: 55,1 tok/s en decode, batch 1, y 2.252 tok/s en prefill (mediciones del autor).
- Opciones de despliegue: la model card solo valida la ruta de Transformers (`transformers==5.1.0`, `torch`, `sentencepiece`, `safetensors`) con `trust_remote_code=True`. No se documenta integracion con vLLM, llama.cpp, Ollama, TGI ni conversiones a GGUF.
- Restriccion de ejecucion: la generacion incluida esta validada para un unico prompt con decodificacion voraz; el uso con lotes solo se soporta en pasada directa con `use_cache=False`, lo que penaliza el throughput en escenarios de batch.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Calidad reportada | Velocidad RTX 3090 (decode) |
|---|---:|---:|---:|---|---|---|
| Speck2-140M | 140,7M | 4.096 config. (2.048 validados) | 20B | MIT | Open SLM Int Index 20,01; BananaMind Elo 953 | 247,3 tok/s |
| SmolLM2-135M | 135M | no disponible en la informacion | ~2T | no disponible en la informacion | Open SLM Int Index 27,13; Elo 1119 | 157,7 tok/s |
| BananaMind-2-Pro | 139M | no disponible en la informacion | 100B | no disponible en la informacion | Open SLM Int Index 24,96; Elo 1131 | 140,3 tok/s |
| Supra2-100M-Base | 101M | no disponible en la informacion | 30B | no disponible en la informacion | Open SLM Int Index 19,41; Elo 1030 | 298,1 tok/s |
| Speck1-140M | 141M | no disponible en la informacion | 5B | MIT (misma familia) | Open SLM Int Index 18,15; Elo 965 | 247,3 tok/s |

Speck2-140M gana en velocidad a SmolLM2-135M y BananaMind-2-Pro, pero queda por debajo en las dos metricas de calidad publicadas. Frente a Supra2-100M-Base pierde en velocidad y gana en el indice de la Open SLM Leaderboard. Solo se confirma licencia MIT para la familia Speck; la de los comparadores no figura en la informacion disponible.

## Limitaciones y advertencias

- Es un modelo base: no sigue instrucciones, no tiene plantilla de chat y no ha recibido RLHF, DPO ni alineamiento de seguridad. No debe exponerse directamente a usuarios finales.
- Solo ingles. Cualquier uso en castellano o en otro idioma dara resultados degenerados.
- Contexto efectivo de 2.048 tokens: los 4.096 configurados no estan validados y la calidad mas alla de 2K es desconocida.
- Riesgo de alucinacion propio de un modelo de 140M preentrenado con 20B tokens, muy inferior a los modelos de referencia de mayor escala.
- Sesgos no medidos: el autor no publica evaluaciones de sesgo, toxicidad ni seguridad; los datos web de Ultra-FineWeb y dclm-baseline incorporan sesgos propios de internet.
- Licencia MIT: permite uso comercial, modificacion y redistribucion sin restricciones, incluida la obligacion habitual de mantener el aviso de copyright.
- Requiere `trust_remote_code=True` con codigo personalizado, lo que implica revisar el codigo del repositorio antes de ejecutarlo en entornos sensibles.
- Solo esta validada la generacion con un unico prompt y decodificacion voraz; el rendimiento con muestreo, lotes o cache reutilizada no esta acreditado.
- No hay soporte documentado de cuantizacion: no existen pesos GGUF ni AWQ/GPTQ publicados por el autor, por lo que cualquier cuantizacion seria responsabilidad del usuario.
- El autor indica 140,7M y la tabla de benchmarks 141M o 141 parametros de pesos: son diferencias de redondeo, no contradicciones, pero conviene usar 140.652.288 como cifra canonica.
- La comparativa muestra que el modelo entrenado con 20B tokens puntua peor en BananaMind Elo que sus variantes de 5B tokens, por lo que el escalado de datos no se traduce homogeneamente en mejora en todas las metricas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SLM-Records/specklabs__Speck2-140M
- Model card original referida por el autor: https://huggingface.co/specklabs/Speck2-140M (ruta citada en la model card)
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- BananaMind Base Bench 1.1: https://huggingface.co/datasets/BananaMind/BananaMind-Base-Bench-1.1
- Datasets de entrenamiento citados: https://huggingface.co/datasets/openbmb/Ultra-FineWeb, https://huggingface.co/datasets/openbmb/Ultra-FineWeb-L3, https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0-parquet, https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus, https://huggingface.co/datasets/HuggingFaceTB/finemath, https://huggingface.co/datasets/wikimedia/wikipedia
- No se han encontrado paper, blog tecnico, repositorio de GitHub ni demo adicionales en la informacion disponible.
