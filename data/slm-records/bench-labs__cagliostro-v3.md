# SLM-Records/bench-labs__cagliostro-v3

## Resumen

cagliostro-v3 es un modelo de lenguaje causal (decoder-only) de 146,35 millones de parametros, entrenado desde cero por SLM-Records. Emplea una arquitectura transformer con atencion de consulta agrupada (GQA), SwiGLU, RMSNorm y RoPE, con 30 capas, tamano oculto de 640 y una ventana de contexto de 2.048 tokens. El modelo se distribuye como modelo base (sin ajuste por instrucciones) bajo licencia Apache 2.0.

Su relevancia radica en la eficiencia de entrenamiento: alcanza un indice de 26,55 en la metrica del Open SLM Leaderboard en el momento de su publicacion con solo 75.000 millones de tokens de entrenamiento, frente a los 2 billones de tokens de SmolLM2-135M (0,58 puntos por delante en aquel momento, una diferencia que se reduce a 0,05 en el indice actual de inteligencia, con 23,90 para cagliostro-v3). Es el tercer modelo de la linea cagliostro y el primero de la misma en superar un indice de 26.

El entrenamiento esta completo: 75,00B de tokens en 762.939 pasos, con una tasa de aprendizaje decaida hasta cero. El modelo destaca particularmente en aritmetica (ArithMark-3 de 43,70), donde supera a sus comparables directos en mas de 4 puntos, gracias a triplicar la proporcion de datos matematicos durante la fase de cooldown.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only con GQA y atenuacion de subespacio entre cabezas |
| Parametros totales | 146.352.000 (85,7% no-embedding) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | no disponible (los pesos publicados son float32) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (float32) y ONNX |

Detalles adicionales de la arquitectura: 30 capas, tamano oculto 640, tamano intermedio 1.536, 10 cabezas de atencion, 5 cabezas de clave/valor, activacion SwiGLU, normalizacion RMSNorm (eps 1e-6), codificacion posicional RoPE (theta 100.000), vocabulario BPE de 32.768 tokens, embeddings de entrada y salida atados y logit cap de 15,0.

## Arquitectura y entrenamiento

El modelo es un transformer causal estandar con mejoras de eficiencia propuestas en la linea de modelos pequenos: GQA que reduce el coste de las cabezas clave/valor, atencion con atenuacion de subespacio entre cabezas, SwiGLU como funcion de activacion y RMSNorm. La definicion de la arquitectura reside en el propio repositorio mediante codigo personalizado (`CagliostroForCausalLM`), por lo que es obligatorio `trust_remote_code=True` para su carga con transformers.

El entrenamiento se realizo desde cero sobre 75B de tokens con el optimizador AdamW (weight decay 0,01) y un schedule warmup-stable-decay: 2.000 pasos de warmup, fase estable hasta el paso 648.498 con tasa de aprendizaje maxima constante, y cooldown de 114.441 pasos con decaimiento coseno hasta cero. Se procesaron 98.304 tokens por paso en 762.939 pasos totales. La mezcla de datos es doble: una fase estable y otra de cooldown en la que la proporcion de matematicas sube del 10% al 28% (FineMath 3+ del 5% al 15%, OpenMathInstruct-2 del 3% al 13%, Cosmopedia v2 del 16% al 25%). Las fuentes incluyen FineWeb-Edu deduplicado (43,7% estable / 37,0% cooldown), DCLM-Baseline, Cosmopedia v2, FineMath 3+, OpenMathInstruct-2, InfiWebMath 3+ y SmolTalk. Ninguna fuente supera 0,4 epocas en todo el entrenamiento, lo que evita el memorizado. No se menciona RLHF ni DPO.

## Capacidades

- Generacion de texto autoregresiva y modelado de lenguaje en ingles (modelo base, no ajustado por instrucciones).
- Razonamiento aritmetico y matematico: ArithMark-3 de 43,70, el punto fuerte del modelo.
- Comprension de sentido comun y preguntas de eleccion multiple (HellaSwag, ARC, PIQA).
- Capacidad multilingue limitada al ingles (unico idioma declarado).
- No se documenta soporte de tool calling, function calling, agentes, modo de razonamiento explicito ni capacidades de vision o audio en la informacion disponible.
- Contexto corto de 2.048 tokens, adecuado para tareas de ventana reducida.

## Casos de uso

- Evaluacion comparativa de modelos pequenos: el modelo sirve como linea base reproducible para medir mejoras de eficiencia de entrenamiento en el rango sub-150M, dado que todos los hiperparametros y la mezcla de datos estan documentados.
- Clasificacion y puntuacion de texto corto: con 2.048 tokens de contexto y 146M de parametros, puede ejecutarse localmente para tareas de completado y scoring sobre fragmentos breves en entornos con recursos limitados.
- Generacion de contenido matematico basico: su enfasis en datos de matematicas (28% en cooldown) lo hace adecuado para plantillas de problemas aritmeticos y tutorizacion elemental, siempre con verificacion posterior.
- Experimentos de investigacion sobre schedules de entrenamiento: la diferencia documentada entre el indice durante la fase estable (22,0) y tras el cooldown (26,6) lo convierte en un caso de estudio sobre warmup-stable-decay.
- Prototipado embebido y edge: con 146M de parametros y pesos float32 de 2,5 GB, es viable para experimentos de despliegue en dispositivos sin GPU dedicada usando cuantizacion posterior.
- Docencia e investigacion academica: licencia Apache 2.0 y codigo de arquitectura incluido permiten su uso en cursos y articulos sobre entrenamiento de modelos de lenguaje pequenos.

## Benchmarks y rendimiento

Resultados zero-shot medidos con lm-evaluation-harness y el script ArithMark-3 del leaderboard, sobre los pesos float32 del repositorio:

| Benchmark | Metrica | Puntuacion |
|---|---|---:|
| HellaSwag | acc_norm | 42,51 |
| ARC-Easy | acc_norm | 54,88 |
| ARC-Challenge | acc_norm | 28,75 |
| PIQA | acc_norm | 67,46 |
| ArithMark-3 | acc_norm | 43,70 |
| Open SLM Index en publicacion | - | 26,55 |
| ArithMark-4 (equipo del leaderboard) | acc_norm | 33,93 |
| Intelligence Index (tabla actual) | - | 23,90 |

## Requisitos de hardware

- VRAM para inferencia en float32: aproximadamente 2,5 GB para los pesos, mas overhead de activaciones; en cuantizacion a 8 bits cabria en torno a 1,3 GB y en 4 bits entorno a 0,7 GB (estimaciones teoricas, no confirmadas por el autor).
- Cabe en cualquier GPU consumer actual (RTX 3060, RTX 4090, etc.) e incluso en CPU para inferencia de baja latencia con llama.cpp si se convierte a GGUF.
- GPU recomendadas para produccion: ninguna especifica publicada; para pruebas, cualquier GPU con al menos 4 GB de VRAM es suficiente.
- Opciones de despliegue: transformers con `trust_remote_code=True` (obligatorio por la arquitectura personalizada), ONNX Runtime (pesos ONNX disponibles). No se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

Datos del Open SLM Leaderboard segun la model card:

| Modelo | Parametros | Tokens de entrenamiento | Index en publicacion | Intelligence Index actual |
|---|---:|---:|---:|---:|
| SmolLM2-135M | 135M | 2T | 27,13 | 23,95 |
| **cagliostro-v3** | **146M** | **75B** | **26,55** | **23,90** |
| SmolLM-135M | 135M | 600B | 25,74 | 23,18 |
| GPT-X2.5-135M | 135M | 75B | 25,17 | 22,37 |
| Haidass1.5-143M | 143M | 400B | 25,07 | 22,05 |
| BananaMind-2-Pro | 139M | 100B | 24,96 | 22,70 |

En ArithMark-3, cagliostro-v3 (43,70) queda por detras de MobileLLM-R1-140M-base (65,70) y palmer-006 (52,70) dentro del tablero. En PIQA (67,46) pierde frente a GPT-X2.5-135M (69,42), tarea que pesa 0,548 por punto en el indice.

## Limitaciones y advertencias

- Modelo base sin ajuste por instrucciones: no responde de forma fiable a peticiones conversacionales ni sigue instrucciones sin un ajuste adicional.
- Solo ingles: no se garantiza un rendimiento aceptable en castellano ni en otros idiomas.
- Ventana de contexto muy limitada (2.048 tokens): inadecuado para documentos largos o conversaciones extensas.
- Riesgo de alucinacion propio de un modelo de 146M de parametros; en particular en tareas factuales y de sentido comun, donde sus puntuaciones (HellaSwag 42,51) son bajas.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo del repositorio; conviene auditar el codigo antes de usarlo en produccion.
- Los pesos publicados en float32 requieren mas memoria que alternativas cuantizadas; no se ofrecen pesos pre-cuantizados en la informacion disponible.
- Los resultados de benchmarks corresponden a configuracion zero-shot; el rendimiento puede degradarse notablemente con plantillas o prompts inadecuados.
- No hay informacion sobre sesgos demograficos ni evaluaciones de seguridad en la documentacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/bench-labs__cagliostro-v3
- Open SLM Leaderboard: https://huggingface.co/spaces/AxiomicLabs/Open_SLM_Leaderboard
- Video del modelo: https://huggingface.co/bench-labs/cagliostro-v3/resolve/main/cagliostro-v3.mp4
- Datasets citados: HuggingFaceTB/smollm-corpus, mlfoundations/dclm-baseline-1.0, HuggingFaceTB/finemath, nvidia/OpenMathInstruct-2, HuggingFaceTB/smoltalk
