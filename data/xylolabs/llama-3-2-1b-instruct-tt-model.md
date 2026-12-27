# Xylolabs/Llama-3.2-1B-Instruct-tt-model

## Resumen

Llama-3.2-1B-Instruct-tt-model es un paquete de despliegue publicado por Xylolabs que permite ejecutar el modelo meta-llama/Llama-3.2-1B-Instruct sobre aceleradores Tenstorrent Blackhole (chips P150 y p300c) mediante el stack tensix-runner y tensix-kernels, sobre ttnn 0.83.0, exponiendo un servidor HTTP compatible con la API de OpenAI. No es un modelo nuevo: es el Llama 3.2 1B Instruct de Meta, cuantizado en bfp8-packed (formato propio de Tenstorrent) y empaquetado con scripts de instalación, servidor y catálogo de pesos.

El interés radica en que demuestra inferencia de un transformer de 1.000 millones de parámetros sobre hardware no-GPU, con métricas de rendimiento medidas en QuietBox 2 (4 chips Blackhole p300c): 38,5 ms de TTFT, 13.300,6 tokens/s de prefill y 243,77 tokens/s de decodificación en un solo chip P150, con 67,5 W de consumo y 0,255 J/token. Para desarrolladores interesados en alternativas a CUDA en inferencia de LLM, es un punto de entrada reproducible en hardware Tenstorrent.

Es relevante ahora porque la integración con tt-model-manager y el formato de catálogo tt-model permite un flujo de despliegue de dos comandos (`tt-model pull` y `tt-model serve`) y porque la arquitectura es un Llama 3.2 estándar, con licencia Llama 3.2 Community, lo que elimina incertidumbre sobre el modelo subyacente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 de Meta), sin cambios estructurales |
| Parametros totales | 1,24 mil millones (Llama 3.2 1B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 128.000 tokens en el modelo base; limitada a `max_model_len = 4224` en el servidor incluido |
| Tipos de cuantizacion | bfp8-packed (formato Tenstorrent); pesos en `bfp8-packed/` de 2,09 GB |
| Idiomas soportados | No disponible en la model card del paquete; el modelo base Llama 3.2 soporta 8 idiomas oficiales (ingles, aleman, frances, italiano, portugues, hindi, espanol, tailandes) |
| Licencia | Llama 3.2 Community License (pesos); Apache-2.0 (scripts y servidor) |
| Formato de pesos | bfp8-packed (formato propietario Tenstorrent); no se ofrece GGUF ni safetensors en este paquete |

## Arquitectura y entrenamiento

El modelo subyacente es Llama-3.2-1B-Instruct de Meta: un transformer decoder-only de 1,24 mil millones de parámetros, entrenado con destilación de conocimiento desde modelos mayores (Llama 3.1 8B y 70B) y afinado con preferencias humanas (RLHF/DPO). No hay detalles de entrenamiento propios de Xylolabs: el paquete reempaqueta los pesos de meta-llama/Llama-3.2-1B-Instruct sin nuevos datos de entrenamiento.

La contribución técnica de Xylolabs es de despliegue: los pesos se almacenan en bfp8-packed (2,09 GB), un formato de punto flotante de 8 bits con exponente compartido (block floating point) nativo de los Tensix Cores de Tenstorrent. El runtime se apoya en ttnn 0.83.0, tensix-runner y tensix-kernels (con commits fijados en `install.sh`). La primera ejecución compila kernels TT-NN por longitud de prompt en un directorio `.tt-cache`, lo que introduce una latencia inicial de compilación. El servidor HTTP es compatible con OpenAI y soporta tool calling (`tt-model check --tools`), con resultados de herramientas reformateados al formato propio del modelo y etiquetas think preservadas en las respuestas.

## Capacidades

- Generacion de texto en ingles y otros idiomas del modelo base Llama 3.2 (8 idiomas oficiales).
- Razonamiento basico y respuesta a instrucciones en contexto corto (hasta 4.224 tokens en el servidor incluido).
- Generacion de codigo y matematicas basicas, limitadas por el tamano de 1B de parametros.
- Tool calling y function calling, con soporte verificado mediante `tt-model check --tools` y resultados de herramientas en el formato del modelo.
- Etiquetas think preservadas en las respuestas (modo de razonamiento estilo Llama 3.2).
- Servidor HTTP compatible con la API de OpenAI, invocable desde clientes estandar.
- No se indica soporte de vision ni audio.

## Casos de uso

- Prototipado en hardware Tenstorrent: validar pipelines de inferencia sobre Blackhole P150 o p300c antes de migrar a produccion, mediante `tt-model pull` y `tt-model serve`.
- Edge computing con bajo consumo: 67,5 W por chip y 0,255 J/token permiten desplegar un chatbot local en entornos con restricciones termicas y energeticas.
- Chat local de proposito general: generar respuestas cortas en contexto de 4.224 tokens para asistentes personales o de escritorio.
- Tool calling en agentes simples: el servidor admite herramientas y puede actuar como backend de agentes que ejecutan funciones definidas por el usuario.
- Evaluacion comparativa de eficiencia: los perfiles p150, p300 y p300x2 del README permiten medir TTFT, throughput y consumo por token en 1, 2 y 4 chips.
- Educacion e investigacion: estudiar la cuantizacion block floating point (bfp8) y su impacto en calidad frente a pesos FP16, usando la referencia de divergencia KL del modelo hermano.
- Generacion de texto en entornos aislados con hardware no-GPU: candidato para zonas donde no hay CUDA disponible pero si aceleradores Tenstorrent.

## Benchmarks y rendimiento

El README reporta metricas de rendimiento medidas en QuietBox 2 (4x Blackhole p300c, 180 W TDP, ttnn 0.83.0), no benchmarks de calidad tipo MMLU o HumanEval. Para calidad se remite al modelo hermano Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix, sin cifras en esta ficha.

| Profile | ISL | OSL | Users | TTFT (ms) | pp (tok/s) | tg (tok/s) | W | J/tok | Notas |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| p150 | 512 | 128 | 1 | 38.5 | 13,300.6 | 243.77 | 67.5 | 0.255 | 1 chip bfp8-packed (d4096: 212.08) |
| p300 | 512 | 128 | 1 | 26.0 | 19,729.8 | 353.80 | 125.1 | 0.327 | 2 chips bfp8-packed (d4096: 300.50) |
| p300x2 | 512 | 128 | 1 | 27.4 | 18,677.6 | 350.56 | 190.6 | 0.499 | 4 chips bfp8-packed (d4096: 300.34) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Hardware obligatorio: Blackhole P150 (1 chip) o p300c (2 o 4 chips en QuietBox 2); no hay soporte para GPU NVIDIA ni AMD en este paquete.
- VRAM: no aplica en el sentido clasico; los pesos bfp8-packed ocupan 2,09 GB de memoria del chip/sistema del acelerador.
- Consumo medido: 67,5 W (P150, 1 chip), 125,1 W (p300, 2 chips), 190,6 W (p300x2, 4 chips).
- Latencia: TTFT de 26-38,5 ms y throughput de decodificacion de 243-354 tok/s segun perfil.
- Software requerido: Linux x86_64, TT-KMD >= 2.11, tt-model-manager (`tt-model`), ttnn 0.83.0, SFPI 7.96.0 (esta ultima se aprovisiona automaticamente por `install.sh`).
- Despliegue: servidor HTTP compatible con OpenAI en el puerto configurado (ejemplo: 20000) via `tt-model serve`; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI para este bundle, aunque la etiqueta `vllm` aparece en el listado de tags sin documentacion adicional.
- No cabe en GPU de consumo (RTX 4090, etc.): requiere acelerador Tenstorrent.
- Compilacion de kernels por longitud de prompt en el primer arranque (`.tt-cache`); prever latencia inicial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Hardware | Consumo | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Xylolabs Llama-3.2-1B-Instruct-tt-model (este) | 1,24B | 4.224 en servidor incluido | Blackhole P150 / p300c | 67,5-190,6 W | Llama 3.2 Community | Hugging Face, pull por tt-model |
| Xylolabs Llama-3.2-1B-Instruct-Tenstorrent-Tensix | 1,24B | No disponible | Blackhole | No disponible | Llama 3.2 Community | Hugging Face (mismo autor, referencia de calidad) |
| meta-llama/Llama-3.2-1B-Instruct | 1,24B | 128.000 | GPU NVIDIA/AMD u CPU | Variable (GPU) | Llama 3.2 Community | Hugging Face oficial |
| Llama 3.2 1B cuantizado en GGUF (llama.cpp) | 1,24B | 128.000 | CPU/GPU heterogeneo | Variable | Llama 3.2 Community | Amplia disponibilidad |

La comparativa cualitativa: el paquete de Xylolabs es especifico para hardware Tenstorrent; frente al modelo base reduce el contexto efectivo del servidor (4.224 vs 128.000) y limita la concurrencia a `max_num_seqs = 1`, pero ofrece un consumo por token medido (0,255 J/tok) y un flujo de despliegue reproducible. No se dispone de cifras de calidad comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Servidor de concurrencia limitada: `max_num_seqs = 1`, por lo que solo procesa una solicitud a la vez; no es adecuado para cargas multiusuario concurrentes sin cambios.
- Longitud de contexto efectiva reducida: `max_model_len = 4224` frente a los 128.000 tokens del modelo base; prompts largos se rechazan.
- Primera ejecucion lenta por compilacion TT-NN por longitud de prompt en `.tt-cache`; las latencias mejoran tras warm-up.
- Riesgo de alucinacion y errores de razonamiento propios de un modelo de 1,24B; no recomendado para tareas de alta precision sin supervision.
- Sesgos heredados del modelo base Llama 3.2; la cuantizacion bfp8 introduce una divergencia adicional frente a pesos FP16/FP32 (medida en el modelo hermano, sin cifras aqui).
- Restricciones de licencia: los pesos estan bajo Llama 3.2 Community License y su Acceptable Use Policy; el uso comercial es posible con las condiciones de dicha licencia (atribucion y politica de uso aceptable). Los scripts y el servidor van bajo Apache-2.0.
- Hardware especifico: solo funciona en Blackhole P150 y p300c; no se puede ejecutar en GPU convencional ni en CPU.
- Proyecto comunitario independiente: no esta afiliado ni respaldado por Tenstorrent Inc.
- Idiomas soportados no declarados en la model card del paquete; la cobertura real depende del modelo base.
- Modelo de reciente creacion (20 de diciembre de 2026) con 0 descargas y 0 likes en el momento de redactar esta ficha; el ecosistema y la documentacion pueden cambiar.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-tt-model
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Pesos de referencia (bfp8-packed): https://huggingface.co/Xylolabs/Llama-3.2-1B-Instruct-Tenstorrent-Tensix
- tensix-runner: https://github.com/XylolabsInc/tensix-runner
- tensix-kernels: https://github.com/XylolabsInc/tensix-kernels
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Repositorio tensix-bfp-gptq (assets y referencias): https://github.com/XylolabsInc/tensix-bfp-gptq
