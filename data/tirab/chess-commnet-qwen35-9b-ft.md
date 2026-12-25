# tirab/chess-commnet-qwen35-9b-ft

## Resumen

ChessCommNet-Qwen3.5-9B-FT-v3 es un ajuste fino (fine-tune) de Qwen/Qwen3.5-9B, publicado por el usuario tirab en Hugging Face, orientado a la generación de comentarios de ajedrez fundamentados en análisis de Stockfish 19 y a la explicación de jugadas verificable contra el tablero. El modelo se integra en la aplicación de escritorio local ChessCommNet, desarrollada en Rust, que propone explicaciones de jugadas a usuarios de ajedrez con información de motor como contexto.

El ajuste se realizó mediante QLoRA de 4 bits (NF4) sobre las 32 capas del transformer del modelo base, con rango 16 y alpha 32, entrenado en una A100-SXM4-40GB durante 450 pasos con un conjunto de datos de 3.125 filas de entrenamiento y 376 de validación. La distribución incluye preguntas y respuestas de ajedrez con múltiples vistas de evaluación, coaching con posiciones contrafactuales y datos de repetición de UltraChat. El repositorio se publica en un formato práctico: una cuantización GGUF Q4_K_M lista para ejecutar con llama.cpp, además del adaptador PEFT LoRA completo y los resultados de las evaluaciones.

Es relevante en el momento actual porque combina un enfoque extremadamente especializado (comentario de ajedrez con grounding contra tablero y motor) con una licencia permisiva Apache 2.0 y una distribución lista para portátiles con memoria unificada, lo que permite desplegar comentarios de ajedrez verificables en cliente sin depender de una API externa.

## Especificaciones técncias

| Parámetro | Valor |
|---|---|
| Arquitectura | Basada en Qwen/Qwen3.5-9B (transformer); ajuste fino mediante LoRA de rango 16 sobre las 32 capas |
| Parámetros totales | 9B (según el nombre del modelo base; cifra no verificada en la información disponible) |
| Parámetros activos | No aplica (no se describe como MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | GGUF Q4_K_M (5,2 GB); adaptador LoRA en bfloat16 (PEFT) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`chess-commnet-qwen35-9b-ft-v3-q4_k_m.gguf`) y safetensors del adaptador PEFT (`adapter_model.safetensors`, `adapter_config.json`) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-9B y se ajusta con QLoRA de 4 bits (cuantización NF4, cómputo en bfloat16, optimizador paged_adamw_8bit) en NVIDIA A100-SXM4-40GB. El adaptador cubre las 32 capas del transformer, con módulos objetivo `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a`, `in_proj_b`, `out_proj`, `gate_proj`, `up_proj` y `down_proj`; rango 16, `lora_alpha = 32`, `dropout = 0.05`, 450 pasos y decaimiento coseno de 4e-5 a 0.

El conjunto de entrenamiento `sft_v3` contiene 3.125 filas de entrenamiento y 376 de validación. Combina ChessQA con vistas MC y Pointwise fundamentadas en Stockfish 19, datos de coaching con posiciones de Lichess y contrafactuales, y repetición de UltraChat. La evaluación se realiza con separación estricta de FEN: 0 solapamiento de FEN entre entrenamiento y todos los conjuntos de evaluación bloqueados. El repositorio incluye los JSON de evaluación (n = 120) y los informes de resumen.

## Capacidades

- Generación de comentarios de ajedrez en inglés fundamentados en líneas de Stockfish 19.
- Explicación de jugadas con verificación contra el tablero (grounding), con métricas reportadas de «zero-hallucination» al 100 % en la auditoría ACT-Eval.
- Evaluación de posiciones con preguntas de tipo múltiple choice y puntuación log-odds por punto.
- Recuperación de motivos tácticos (tactical motif recall del 100 % en la auditoría Lichess-30).
- Diálogo conversacional multiturno orientado al formato de la aplicación ChessCommNet.
- Capacidad de respuesta sin factsheet de motor (Raw LLM) para comparativas; no es la modalidad recomendada.
- Capacidad multilingüe limitada: los datos y la model card declaran únicamente inglés.
- Soporte de integración con llama.cpp (`llama-cpp-2 0.1.161+`) y Apple Silicon.

## Casos de uso

- Comentario de partidas en directo dentro de una aplicación de escritorio: el modelo consume líneas de Stockfish y genera explicaciones lingüísticas de jugadas, reduciendo la dependencia de servicios en la nube.
- Revisión de partidas propias tras jugar: Lichess-30 mostró un 90 % de auditoría 1st-pass verificada y un 100 % de recuperación de motivos tácticos, por lo que es útil como análisis póstumo de ataques dobles, clavadas, sacrificios y errores tácticos.
- Tutoría en posiciones críticas: la combinación de datos de coaching y contrafactuales permite explicar jugadas alternativas y errores con verificación contra el tablero.
- Asistente integrado en un cliente de ajedrez local: al ejecutarse en un GGUF Q4_K_M de 5,2 GB, cabe en Apple Silicon de 16 GB de memoria unificada y evita exponer posiciones a servicios externos.
- Generación de datos de entrenamiento o evaluación de ajedrez: el adaptador LoRA y los JSON de benchmarks permiten reproducir las comparativas y reentrenar sobre otras variantes.
- Explicación de jugadas para motores de análisis propio: el modelo puede recibir el resultado de Stockfish como contexto y emitir explicaciones consistentes con las métricas y motivos calculados.
- Filtros automatizados de calidad para comentaristas humanos o generados por LLM: la auditoría de alucinaciones permite usar el modelo como capa de verificación cuando la salida debe ceñirse a la línea del motor.

## Benchmarks y rendimiento

| Métrica | Qwen3-8B-FT-v3 (4,7 GB) | Qwen3.5-9B-FT-v3 (5,2 GB) |
|---|---:|---:|
| Stratified ChessQA Semantic (n = 120, Balanced Blend) | 73,3 % (88/120) | 77,5 % (93/120) |
| Stratified Top-2 Recall (n = 120) | 91,7 % (110/120) | 95,0 % (114/120) |
| Grounded Multiple-Choice (MC_g, n = 120) | 60,0 % (72/120) | 67,5 % (81/120) |
| Raw LLM (No Factsheet, n = 120) | 40,0 % (48/120) | 47,5 % (57/120) |
| Pointwise Log-Odds (PW_lo, n = 120) | 68,3 % (82/120) | 69,2 % (83/120) |
| Lichess-30 1st-Pass Verified (ACT-Eval) | 90,0 % (27/30) | 90,0 % (27/30) |
| Lichess-30 Zero-Hallucination / Motif Recall | 100 % / 100 % | 100 % / 100 % |
| Latencia media en Apple Silicon M4 (16 GB) | 3.880 ms | 6.237 ms |

Las diferencias reportadas frente a`ChessCommNet-Qwen3-8B-FT-v3` son de +4,2 pp en semantic score y +7,5 pp en MC_g y en Raw LLM. El rendimiento del modelo base sin fine-tune (Raw LLM) se reporta en 47,5 % en la vista sin factsheet, dentro de las métricas del propio benchmark.

## Requisitos de hardware

- VRAM estimada: la cuantización GGUF Q4_K_M ocupa 5,2 GB en disco y requiere aproximadamente esa cantidad de memoria además de la sobrecarga del contexto KV y buffers de llama.cpp; el adaptador LoRA PEFT sobre el modelo base completo necesita bastante más memoria y no hay cifra oficial.
- GPU recomendadas: la información de entrenamiento indica NVIDIA A100-SXM4-40GB para el QLoRA; para inferencia con Q4_K_M se menciona expresamente Apple Silicon M4 con 16 GB de memoria unificada.
- GPU de consumo: no se han publicado requisitos oficiales para RTX 4090, RTX 3090 u otras; por el tamaño de la cuantización, es razonable esperar que funcione en GPU con 8 GB o más, pero esta cifra no está verificada en la información disponible.
- Opciones de despliegue: llama.cpp / `llama-cpp-2 0.1.161+` con el GGUF Q4_K_M; integración nativa con la aplicación ChessCommNet en Rust. No se documentan vLLM, Ollama ni TGI en la información disponible.
- Latencia: media de 6.237 ms en M4 de 16 GB dentro de la auditoría Lichess-30, frente a 3.880 ms del modelo Qwen3-8B-FT-v3. No se dispone de cifras de throughput.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento en ChessQA Semantic (n = 120) | Licencia | Disponibilidad |
|---|---:|---|---:|---|---|
| ChessCommNet-Qwen3.5-9B-FT-v3 | 9B (según modelo base) | No disponible | 77,5 % | Apache 2.0 | Adaptador PEFT + GGUF Q4_K_M |
| ChessCommNet-Qwen3-8B-FT-v3 | 8B (según nombre) | No disponible | 73,3 % | No disponible en la información | GGUF Q4_K_M (4,7 GB) |
| Modelo base Qwen/Qwen3.5-9B sin ajuste (Raw LLM, con factsheet) | 9B | No disponible | 47,5 % | Apache 2.0 (según el modelo base) | Safetensors del base |

No se dispone de comparativas con otros modelos de comentario de ajedrez (por ejemplo, ajustes de Llama o Mistral equiparables) en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado y evaluado únicamente para ajedrez y comentario con grounding; fuera de ese dominio su utilidad puede degradarse y el autor no reporta capacidades generales.
- Idioma: la model card declara solo inglés; no hay validación multilingüe.
- La auditoría ACT-Eval reporta 100 % de «zero-hallucination» en el conjunto Lichess-30, pero la métrica se define respecto a motivos tácticos y hechos verificables de esa muestra; no garantiza ausencia de alucinaciones en otras posiciones ni en dominios no cubiertos.
- La latencia media de 6,2 s en M4 puede resultar alta para comentario en tiempo real en aplicaciones interactivas; el modelo Qwen3-8B-FT-v3 obtiene latencias de 3,9 s a costa de menor precisión.
- La cuantización Q4_K_M introduce pérdida de precisión; no se proporcionan resultados del modelo cuantizado frente al adaptador safetensors en bfloat16.
- La model card no especifica la ventana de contexto, por lo que el uso en partidas largas o en contextos extensos de líneas de motor debe validarse empíricamente.
- Se ha publicado una única versión con muy pocas descargas y 1 like en el momento de la consulta; no existe historial de replicación por terceros.
- Aunque la licencia es Apache 2.0, el modelo base Qwen3.5-9B puede tener sus propios términos; debe revisarse antes de uso comercial.
- El repositorio incluye pesos derivados del base; si se despliega solo el adaptador LoRA hay que contar con la carga completa del Qwen3.5-9B.

## Enlaces

- repositorio en Hugging Face: https://huggingface.co/tirab/chess-commnet-qwen35-9b-ft
- modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- aplicación ChessCommNet y repositorio: no disponible en la información proporcionada
- paper o blog técnico: no disponible en la información proporcionada
