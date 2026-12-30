# Xylolabs/Agent-Venus-35BA3B-MLX-8bit

## Resumen

Agent-Venus-35BA3B-MLX-8bit es una cuantización en 8 bits del modelo inclusionAI/Agent-Venus-35BA3B, desarrollada por Xylolabs para su ejecución en mlx-lm sobre hardware de Apple. El modelo base es un agente multimodal de tipo mixture-of-experts (MoE) creado por Venus Team (Ant Group), orientado a tareas con herramientas, ficheros, navegadores y aplicaciones de escritorio, con énfasis en eficiencia y en respetar el alcance de la petición del usuario.

Arquitectónicamente es un MoE de 35 000 millones de parámetros totales con 3 000 millones activos por token, derivado de Qwen4-35B-A3B, lo que permite inferencia relativamente económica pese al tamaño nominal. Esta variante concreta ocupa 59,93 GB en safetensors en formato MLX (incluye un drafter MTP de 913 MB) y se distribuye bajo licencia Apache 2.0, con soporte de inglés y chino.

Su relevancia actual radica en que ofrece una cuantización de 8 bits con degradación medida y publicada frente al modelo en BF16 (KL medio de 0,0894 y 91,77 % de coincidencia top-1 sobre 218 textos), pensada para desplegar agentes de tool-use en equipos Apple Silicon sin renunciar a precisión. La cuantización está pensada para evaluadores que necesitan ejecutar localmente un agente MoE de esta escala en un Mac.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Mixture-of-experts (MoE) tipo Qwen4, según etiquetas `qwen4_moe` / `qwen4` |
| Parámetros totales | 35B (recuento no verificado por Hugging Face) |
| Parámetros activos | 3B |
| Longitud de contexto | no disponible |
| Tipos de cuantización | 8-bit (MLX); el repositorio publica además 6-bit, 4-bit y 3-bit |
| Idiomas soportados | inglés (en) y chino (zh); la etiqueta incluye `ar` (árbex) pero la model card declara solo en/zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 59,93 GB; incluye drafter MTP de 913 MB |

## Arquitectura y entrenamiento

El modelo base es un mixture-of-experts multimodal de 35B parámetros totales con 3B activos por token, construido sobre Qwen4-35B-A3B. Está diseñado específicamente como agente: opera con herramientas (tool calling), ficheros, navegadores y aplicaciones de escritorio, con énfasis declarado en eficiencia y en respetar el alcance de la petición. La familia Agent-Venus incluye también una variante mayor de 125B con 6B activos (Agent-Venus-125BA6B), basada en Qwen3.8-Flash-Next.

Esta checkpoint concreta no es un reentrenamiento, sino una cuantización de pesos en 8 bits en formato MLX, realizada por Xylolabs y verificada frente al modelo original en BF16 mediante divergencia KL y coincidencia top-1 sobre 218 textos de seis grupos. El repositorio incluye además un drafter MTP (multi-token prediction) de 913 MB, presumiblemente para decodificación especulativa o aceleración de generación. No se dispone en la información facilitada de número de tokens de entrenamiento, composición del dataset, ni métodos de alineación (RLHF/DPO) del modelo base.

## Capacidades

- Generación de texto conversacional con pipeline `text-generation`.
- Agentes con uso de herramientas (tool calling) y ejecución de tareas en varios pasos sobre ficheros, navegadores y aplicaciones de escritorio.
- Capacidades multimodales según la descripción de la familia Agent-Venus (aunque la model card no detalla las modalidades concretas soportadas).
- Soporte de agente de uso de ordenador (CUA), con skill publicada y demo de clic en macOS.
- Multilingüe limitado: inglés y chino.
- Ejecución local en Apple Silicon mediante mlx-lm (requiere la rama/PR 2140 de mlx-lm para soporte Qwen4).
- No se han documentado en la información facilitada capacidades específicas de modo pensamiento (etiquetas think), visión, audio o generación de código más allá del uso de agentes.

## Casos de uso

- Agente de automatización de escritorio en macOS: el modelo incluye una skill CUA y una demo de clic en macOS, por lo que puede usarse para controlar aplicaciones nativas en entornos Apple Silicon con mlx-lm.
- Navegación y extracción de datos en navegador: al estar entrenado para trabajar con navegadores, encaja en flujos que combinan navegación, lectura de páginas y escritura de resultados en ficheros.
- Orquestación de herramientas en pipelines internos: con 3B parámetros activos, el coste por token es bajo; puede gestionar tool calling en cadenas agenticas de varios pasos sin desplegar un modelo denso de 35B.
- Evaluación local de modelos agénticos MoE: la cuantización 8-bit con métricas publicadas (KL 0,0894, 91,77 % top-1) permite reproducir evaluaciones en hardware Apple sin acceder a GPU datacenter.
- Agentes de codificación asistida en un Mac: el repositorio documenta un quickstart pensado para dar instrucciones a un agente de programación ("Slowstart for humans"), usado para instalar y lanzar el modelo.
- Procesamiento de documentos y ficheros en local: la orientación a ficheros permite tareas de resumen, extracción y clasificación de documentos en inglés o chino sin salida a la nube.
- Prototipado de agentes conversacionales multilingües en inglés y chino: conversaciones multi-turno con gestión de herramientas en entornos de desarrollo locales.

## Benchmarks y rendimiento

La model card publica una comparativa de fidelidad de cuantización frente al BF16 del modelo original (218 textos, seis grupos con igual peso, menor KL mejor):

| Cuantización | Tamaño | KL medio | Coincidencia top-1 media |
|---|---:|---:|---:|
| Xylolabs MLX 8-bit | 59,93 GB | 0,0894 | 91,77 % |
| Xylolabs MLX 6-bit | 46,75 GB | 0,0984 | 91,04 % |
| Xylolabs MLX 4-bit | 35,73 GB | 0,1331 | 89,19 % |
| Xylolabs MLX 3-bit | 28,67 GB | 0,2249 | 85,50 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K, etc.) en la información disponible, aunque se citan 20 benchmarks de capacidad y 4 dominios en la figura del modelo base y el repositorio enlaza una página de resultados completos.

## Requisitos de hardware

- VRAM/unificada: los pesos 8-bit ocupan 59,93 GB; con overhead de mlx-lm y caché KV conviene prever al menos 64-72 GB de memoria unificada.
- GPU compatibles: no está pensado para CUDA; el formato MLX requiere Apple Silicon. Para máquinas NVIDIA habría que usar el modelo base en otro formato (no se proporciona GGUF en esta repo).
- Consumer GPU: no cabe en GPUs de escritorio con 24 GB. Encaja en Apple Silicon de gama alta (M2/M3 Ultra con 64-192 GB); en modelos de 32-48 GB convendría usar las variantes 4-bit (35,73 GB) o 3-bit (28,67 GB), todavía exigentes para 32 GB.
- Despliegue: mlx-lm (librería mlx) con soporte Qwen4 desde el PR 2140; no se documenta vLLM, TGI, llama.cpp ni Ollama para este formato.
- Latencia y throughput: no disponibles en la información facilitada (solo se menciona el drafter MTP de 913 MB para acelerar generación).

## Comparativa con modelos similares

| Modelo | Total / activos | Contexto | Licencia | Formato | Observaciones |
|---|---|---|---|---|---|
| Agent-Venus-35BA3B-MLX-8bit | 35B / 3B | no disponible | Apache 2.0 | MLX safetensors 8-bit, 59,93 GB | Cuantización de Xylolabs; 91,77 % top-1 frente a BF16 |
| Agent-Venus-35BA3B-MLX-6bit | 35B / 3B | no disponible | Apache 2.0 | MLX 6-bit, 46,75 GB | 91,04 % top-1; menor huella de memoria |
| Agent-Venus-35BA3B-MLX-4bit | 35B / 3B | no disponible | Apache 2.0 | MLX 4-bit, 35,73 GB | 89,19 % top-1; pensado para equipos más pequeños |
| Agent-Venus-125BA6B | 125B / 6B | no disponible | Apache 2.0 | safetensors (base) | Variante mayor de Ant Group, base Qwen3.8-Flash-Next |

## Limitaciones y advertencias

- Sesgos no documentados específicamente en la información facilitada; al ser un modelo entrenado para agentes, el comportamiento seguro respecto al alcance de la petición depende de la alineación del modelo base y no está garantizado tras la cuantización.
- Riesgo de alucinación inherente a modelos de 3B activos y a cuantizaciones de 8-bit; la métrica KL indica que prácticamente 8 de cada 100 predicciones de siguiente token difieren de las del modelo en BF16.
- Idiomas: solo inglés y chino en la model card, aunque la etiqueta incluye árabe; no se garantiza calidad en castellano.
- Longitud de contexto no publicada: no se puede planificar gestión de memoria de la caché KV ni casos de conversaciones muy largas sin más datos.
- Compatibilidad: requiere una versión concreta de mlx-lm con soporte Qwen4 (PR 2140); puede fallar con versiones estándar de mlx-lm o en plataformas sin MLX (Linux/Windows sin Apple Silicon).
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar los ficheros LICENSE y NOTICE del repositorio y las condiciones del modelo base.
- Recuento de parámetros "sin verificar" por parte de Hugging Face; no inferir tamaño de pesos ni VRAM a partir de dicho recuento.
- El título de la etiqueta incluye `region:us` y `arxiv:2612.39625`, pero la información disponible no detalla restricciones de exportación ni condiciones de uso del informe técnico.

## Enlaces

- Hugging Face (esta cuantización): https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-8bit
- Modelo base: https://huggingface.co/inclusionAI/Agent-Venus-35BA3B
- Variante mayor: https://huggingface.co/inclusionAI/Agent-Venus-125BA6B
- Cuantizaciones 6-bit, 4-bit y 3-bit: https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-6bit, https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-4bit, https://huggingface.co/Xylolabs/Agent-Venus-35BA3B-MLX-3bit
- Página del proyecto: https://www.inclusion-ai.org/Agent-Venus/
- GitHub de Agent-Venus: https://github.com/inclusionAI/Agent-Venus/
- Resultados de benchmarks: https://github.com/inclusionAI/Agent-Venus/blob/main/benchmarks/README.md
- Codebook: https://github.com/inclusionAI/Agent-Venus/blob/main/codebook/README.md
- Skill CUA: https://github.com/inclusionAI/Agent-Venus/blob/main/skills/agent-venus-cua/SKILL.md
- Informe técnico (arXiv 2612.39625): https://arxiv.org/pdf/2612.39625
- PR de mlx-lm con soporte Qwen4: https://github.com/ml-explore/mlx-lm/pull/2140
- Repositorio de tensix-bfp-gptq (Xylolabs): https://github.com/XylolabsInc/tensix-bfp-gptq
