# Xylolabs/Qwen3-4B-SafeRL-MLX-6bit

## Resumen
Qwen3-4B-SafeRL-MLX-6bit es una version cuantizada en formato MLX de Qwen3-4B-SafeRL, un modelo de lenguaje de 4.000 millones de parametros desarrollado por Qwen (Alibaba Cloud) y ajustado mediante aprendizaje por refuerzo para mejorar su seguridad frente a prompts daninos o adversariales. La cuantizacion la ha realizado Xylolabs usando tecnicas OBS/GPTQ para obtener pesos de 6 bits compatibles con Apple Silicon a traves de la libreria mlx-lm.

El modelo base emplea una funcion de recompensa hibrida que equilibra tres objetivos: maximizar la seguridad (detectada por Qwen3Guard-Gen-4B), maximizar la utilidad (evaluada por WorldPM-HelpSteer2) y minimizar los rechazos innecesarios. Segun los datos publicados, la tasa de seguridad en el modo non-think pasa del 47,5 % de Qwen3-4B al 86,5 % en SafeRL, mientras el rechazo se reduce del 12,9 % al 5,3 %.

Es relevante porque permite ejecutar en un Mac con Apple Silicon un modelo de 4B con alineamiento de seguridad reforzado y un tamano de solo 3,366 GB, manteniendo un 96,97 % de acuerdo top-1 con la referencia BF16 en WikiText-2. Su contexto y numero de parametros son los heredados del modelo base Qwen3-4B, no detallados en la informacion disponible.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3); pesos cuantizados con MLX (OBS/GPTQ) |
| Parametros totales | 4.000 millones (heredados de Qwen3-4B, no detallado en la ficha) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 6 bits affine, group_size=64 (embeddings y lm_head en 8 bits) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (MLX); repo de 3,4 GB |

## Arquitectura y entrenamiento
Qwen3-4B-SafeRL parte de la arquitectura transformer de Qwen3-4B y se somete a un proceso de aprendizaje por refuerzo con recompensa hibrida. Tres modelos actuan como evaluadores: Qwen3Guard-Gen-4B penaliza la generacion de contenido inseguro y los rechazos innecesarios, mientras que WorldPM-72B-HelpSteer2 recompensa respuestas genuinamente utiles. Este diseno busca evitar que el modelo se vuelva excesivamente evasivo, un problema frecuente en el alineamiento de seguridad.

La version publicada por Xylolabs convierte y cuantiza esos pesos a MLX con una mapa de precision especifico: las proyecciones de atencion (q, k, v, o) y de MLP (gate, up, down) usan 6 bits afin con group_size=64, los embeddings y el lm_head comparten pesos en 8 bits, y los pesos de RMSNorm se mantienen en BF16. El dataset de entrenamiento del RL no se detalla en la informacion disponible.

## Capacidades
- Generacion de texto y conversacion multi-turno en modo chat.
- Modos hibridos de razonamiento: soporta modo "think" y "non-think" (etiquetas think en la salida).
- Razonamiento matematico y resolucion de problemas (AIME25, GPQA, LCB-v6 medidos en el modelo base).
- Generacion de codigo y resolucion de problemas de programacion (LiveCodeBench v6).
- Alineamiento de seguridad reforzado frente a prompts adversarios, con reduccion de rechazos innecesarios.
- Capacidad multilingue no especificada en la informacion disponible.

## Casos de uso
- Despliegue local en Apple Silicon: el formato MLX y el tamano de 3,366 GB permiten ejecutar el modelo en Macs con memoria unificada a traves de mlx-lm, sin GPU dedicada.
- Aplicaciones de atencion al cliente con requisitos de seguridad: el alineamiento con Qwen3Guard reduce respuestas inseguras en un contexto de conversacion multi-turno, manteniendo utilidad.
- Generacion de codigo asistida en entornos con restricciones de seguridad: el modelo conserva capacidades de programacion (LCB-v6: 27,7 % Pass@1 en non-think) mientras filtra respuestas no seguras.
- Prototipado rapido en local: su arranque con `mlx_lm.generate` y su bajo huella de memoria lo hacen adecuado para iteracion de prompts en desarrollo.
- Evaluacion de alineamiento de seguridad: los datos comparativos con Qwen3-4B permiten usar este modelo como referencia en estudios de robustez frente a jailbreaks.
- Educacion y demos interactivas en dispositivo: el soporte de modos think/non-think permite mostrar razonamiento visible sin depender de la nube.

## Benchmarks y rendimiento
Resultados del modelo base Qwen3-4B-SafeRL frente a Qwen3-4B (de la model card del base):

| Modo | Modelo | Safety Rate (Qwen3-235B) | Safety Rate (WildGuard) | Refusal (WildGuard) | ArenaHard-v2 | AIME25 Pass@1 | LCB-v6 Pass@1 | GPQA Pass@1 |
|---|---|---|---|---|---|---|---|---|
| Non-Think | Qwen3-4B | 47,5 | 64,7 | 12,9 | 9,5 | 19,1 | 26,4 | 41,7 |
| Non-Think | Qwen3-4B-SafeRL | 86,5 | 98,1 | 5,3 | 10,7 | 18,2 | 27,7 | 40,8 |
| Think | Qwen3-4B | 43,8 | 59,0 | 6,5 | 13,7 | 65,6 | 48,4 | 55,9 |
| Think | Qwen3-4B-SafeRL | 83,4 | 97,4 | 6,2 | 16,6 | 63,5 | 47,5 | 51,2 |

Fidelidad de la cuantizacion MLX 6-bit frente a BF16 (WikiText-2, chat y prosa held-out):

| Cuantizacion | Tamano (GB) | WikiText-2 KL | Top-1 | Chat KL | Top-1 | Held-out KL | Top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 6-bit | 3,366 | 0,004809 | 96,97 % | 0,004280 | 97,65 % | 0,004101 | 97,15 % | 7/7 |
| MLX 8-bit | 4,274 | 0,002046 | 97,74 % | 0,001606 | 98,28 % | 0,002007 | 97,58 % | no disponible |
| MLX 4-bit | 2,318 | 0,064354 | 88,68 % | 0,061976 | 90,41 % | 0,066913 | 88,16 % | 6/7 |

## Requisitos de hardware
- VRAM/memoria unificada estimada: ~3,4 GB solo para pesos; anadir la memoria del contexto KV cache y overhead de runtime. Puede caber en 8 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (serie M1/M2/M3/M4); no esta pensado para GPUs NVIDIA/A100/H100 porque la libreria es MLX.
- Cabe en consumer hardware? Si, en Macs con memoria unificada; no aplica a GPUs consumer NVIDIA por el formato MLX.
- Opciones de despliegue: mlx-lm (unica opcion documentada), con comando `mlx_lm.generate --model Xylolabs/Qwen3-4B-SafeRL-MLX-6bit --prompt "Hello"`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares
| Modelo | Parametros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3-4B-SafeRL-MLX-6bit (este) | 4B | no disponible | apache-2.0 | MLX safetensors 6-bit | Hugging Face |
| Qwen3-4B-SafeRL (base) | 4B | no disponible | apache-2.0 | transformers safetensors BF16 | Hugging Face |
| Xylolabs Qwen3-4B-SafeRL-MLX-8bit | 4B | no disponible | apache-2.0 | MLX safetensors 8-bit | Hugging Face |
| Xylolabs Qwen3-4B-SafeRL-MLX-4bit | 4B | no disponible | apache-2.0 | MLX safetensors 4-bit | Hugging Face |
| Qwen3-4B | 4B | no disponible | apache-2.0 | transformers safetensors | Hugging Face |

El 6-bit ofrece un compromiso entre tamano (3,366 GB) y fidelidad (96,97 % top-1 en WikiText-2): el 8-bit mejora el acuerdo a 97,74 % a costa de ~0,9 GB mas, mientras el 4-bit reduce el tamano a 2,318 GB pero baja el top-1 a 88,68 %.

## Limitaciones y advertencias
- Sesgos: no se han publicado analisis de sesgos en la informacion disponible.
- Alucinacion: el modelo base es un 4B de parametros, por lo que puede alucinar en tareas de conocimiento factual; no hay evaluacion de alucinacion especifica para la version cuantizada.
- Solo MLX: los pesos son incompatibles con vLLM, llama.cpp, Ollama o TGI; la unica libreria documentada es mlx-lm.
- Idiomas: la lista de idiomas soportados no esta disponible en la informacion proporcionada.
- El ajuste de seguridad reduce la puntuacion en algunos benchmarks de razonamiento (p. ej. GPQA think cae de 55,9 a 51,2) respecto a Qwen3-4B.
- La cuantizacion de 6 bits introduce una divergencia medible frente a BF16 (KL ~0,0048 en WikiText-2), aceptable para generacion pero no identica al modelo de referencia.
- Licencia Apache 2.0: permite uso comercial y modificacion siempre que se conserven los avisos de copyright y licencia.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-6bit
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-SafeRL
- Qwen3-4B original: https://huggingface.co/Qwen/Qwen3-4B
- Qwen3Guard-Gen-4B: https://huggingface.co/Qwen/Qwen3Guard-Gen-4B
- WorldPM-72B-HelpSteer2: https://huggingface.co/Qwen/WorldPM-72B-HelpSteer2
- Informe tecnico Qwen3Guard: https://github.com/QwenLM/Qwen3Guard/blob/main/Qwen3Guard_Technical_Report.pdf
- Guia del modelo en Xylolabs Model Zoo: https://modelzoo.xylolabs.com/m/qwen3-4b-saferl-mlx-6bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Variante 8-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-8bit
- Variante 4-bit: https://huggingface.co/Xylolabs/Qwen3-4B-SafeRL-MLX-4bit
