# Xylolabs/kanana-2-o-1.3b-MLX-6bit

## Resumen

kanana-2-o-1.3b-MLX-6bit es una cuantizacion de 6 bits en formato MLX del modelo multimodal kanana-2-o-1.3b, desarrollado originalmente por Kakao Corp. y cuantizado por Xylolabs. El modelo base es un modelo omnimodal (comprension de texto, imagen y audio, con respuesta en texto) de aproximadamente 1,53 mil millones de parametros incluyendo los codificadores de vision y audio, orientado a los idiomas coreano e ingles. Esta version concreta, sin embargo, omite los codificadores de vision y audio, por lo que funciona como un modelo puramente de texto.

La relevancia de esta ficha radica en que se trata de una cuantizacion optimizada para Apple Silicon mediante la libreria mlx-lm, con un tamano de 1,27 GB que permite ejecutar el modelo en equipos con 8 GB o mas de memoria unificada manteniendo contextos de 32K tokens o superiores. La cuantizacion emplea OBS/GPTQ sobre un corpus de calibracion bilingue coreano-ingles y de codigo, con un compromiso de fidelidad medido frente a la referencia BF16.

El modelo se apoya en la arquitectura step3p5 con atencion deslizante (sliding-window) en proporcion 3:1 combinada con atencion completa YaRN, lo que permite manejar contextos largos de forma eficiente. Esta pensado para desarrolladores que necesitan un modelo compacto y bilingue para generacion de texto conversacional en entornos locales de Apple.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | step3p5 (transformer con atencion deslizante 3:1 y atencion completa YaRN) |
| Parametros totales | no disponible (el modelo base declara ~1,53B incluyendo codificadores de vision y audio; esta version los omite) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K+ tokens (segun la model card, cabe con 32K+ de contexto en 8 GB) |
| Tipos de cuantizacion | 6 bits g64 en proyecciones del decodificador de texto (escalas/sesgos en bfloat16); embed_tokens y lm_head a 8 bits g64; norms en bfloat16 |
| Idiomas soportados | coreano (ko), ingles (en) |
| Licencia | kanana-open-license (Kanana Open License Agreement) |
| Formato de pesos | safetensors (MLX) |

## Arquitectura y entrenamiento

El modelo base emplea la arquitectura step3p5, un transformer que combina atencion deslizante (sliding-window) y atencion completa con extension YaRN en una proporcion 3:1. Esta combinacion busca reducir el coste computacional en contextos largos manteniendo la capacidad de atencion global cuando es necesaria. El modelo base kanana-2-o integra un LLM central (kanana-2-1.3b-instruct) con codificadores tiny de vision (kanana-2-vision-encoder-tiny) y audio (kanana-2-audio-encoder-tiny); esta cuantizacion elimina ambos codificadores y conserva unicamente el decodificador de texto.

La cuantizacion se realizo con OBS/GPTQ sobre un corpus de calibracion bilingue coreano-ingles y de codigo de 192 secuencias de 1024 tokens. No se dispone de informacion detallada sobre el numero de tokens de entrenamiento del modelo base, la composicion exacta del dataset ni si se aplicaron tecnicas de RLHF o DPO. La model card del cuantizador documenta mediciones de divergencia KL y acuerdo top-1 frente a la referencia BF16 en mlx-lm 0.31.3 sobre WikiText-2, Chat y un conjunto bilingue reservado.

## Capacidades

- Generacion de texto conversacional en coreano e ingles.
- Razonamiento y respuesta a preguntas en formato chat multi-turno.
- Generacion y comprension de codigo (el corpus de calibracion incluye codigo, aunque no se detallan capacidades especificas de programacion en la informacion disponible).
- Capacidades omnimodales del modelo base (vision, audio, STT, traduccion) no disponibles en esta version al haberse omitido los codificadores correspondientes.
- Soporte de tool calling / function calling segun el modelo base (la model card upstream lo menciona; no se verifica en esta cuantizacion).
- Capacidades multilingues limitadas a coreano e ingles.
- No dispone de modo thinking explicito ni de etiquetas think documentadas en la informacion disponible.

## Casos de uso

- Asistente conversacional local en Apple Silicon: el modelo puede gestionar conversaciones multi-turno en coreano e ingles con 32K+ tokens de contexto, ejecutandose en equipos con 8 GB o mas de memoria unificada, lo que lo hace adecuado para prototipos y aplicaciones de escritorio sin conexion.
- Generacion de texto bilingue coreano-ingles: util para redaccion, resumen y traduccion informal entre ambos idiomas en entornos donde no se dispone de GPU dedicada.
- Desarrollo y pruebas en macOS: al integrarse con mlx-lm, permite iterar rapidamente en pipelines de generacion de texto durante el desarrollo de aplicaciones nativas de Apple.
- Educacion y experimentacion: su tamano reducido (1,27 GB) y su licencia abierta permiten usarlo en entornos academicos para estudiar cuantizacion y comportamiento de modelos compactos.
- Prototipado de agentes conversacionales: si se confirma el soporte de tool calling heredado del modelo base, podria integrarse en flujos de automatizacion sencillos, aunque esta capacidad no esta verificada en la cuantizacion.
- Despliegue en dispositivos con memoria limitada: la version de 3 bits (0,84 GB) del mismo autor permite escenarios con restricciones severas de memoria, mientras que la de 6 bits ofrece un equilibrio entre calidad y tamano.

## Benchmarks y rendimiento

Los unicos datos disponibles son las metricas de fidelidad de la cuantizacion frente a la referencia MLX BF16, medidas en mlx-lm 0.31.3:

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit | 1,58 GB | 0,001099 | 97,51% | 0,000655 | 98,43% | 0,000917 | 97,64% | 6/7 |
| MLX 6-bit | 1,27 GB | 0,003622 | 96,49% | 0,003245 | 97,61% | 0,003524 | 96,69% | 6/7 |
| MLX 4-bit | 0,98 GB | 0,033129 | 90,06% | 0,038114 | 90,79% | 0,036385 | 90,10% | 6/7 |
| MLX 3-bit | 0,84 GB | 0,152931 | 79,49% | 0,192692 | 80,83% | 0,160870 | 79,85% | 6/7 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria estimada: 1,27 GB de pesos en 6 bits; la model card indica que cabe comodamente en 8 GB o mas de memoria unificada de Apple Silicon con 32K+ de contexto.
- GPU recomendadas: exclusivamente Apple Silicon (M1, M2, M3, M4 y posteriores) con memoria unificada; no es compatible con GPU NVIDIA o AMD mediante mlx-lm.
- Cabe en GPU de consumo: si, en cualquier Mac con 8 GB o mas de memoria unificada.
- Opciones de despliegue: mlx-lm >= 0.31.3 (comandos `mlx_lm.generate` y `mlx_lm.chat`). No es compatible con vLLM, llama.cpp, Ollama ni TGI al estar en formato MLX.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| kanana-2-o-1.3b-MLX-6bit (esta ficha) | ~1,53B base (texto en esta version) | 32K+ | MLX safetensors | kanana-open-license | Hugging Face |
| kanana-2-o-1.3b-MLX-8bit | ~1,53B base | 32K+ | MLX safetensors | kanana-open-license | Hugging Face |
| kanana-2-o-1.3b-MLX-4bit | ~1,53B base | 32K+ | MLX safetensors | kanana-open-license | Hugging Face |
| kakaocorp/kanana-2-o-1.3b (original) | ~1,53B | no disponible | safetensors | kanana-open-license | Hugging Face |

No se dispone de datos de rendimiento comparativo frente a modelos de otras familias en la informacion proporcionada.

## Limitaciones y advertencias

- Esta version omite los codificadores de vision y audio, por lo que pierde las capacidades omnimodales del modelo base (no procesa imagenes ni audio).
- Solo soporta coreano e ingles; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- Riesgo de alucinacion inherente a modelos de 1,3B parametros, especialmente en tareas de razonamiento complejo o conocimiento factual.
- La licencia kanana-open-license puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE y NOTICE antes de un despliegue en produccion.
- Requiere mlx-lm >= 0.31.3 y hardware Apple Silicon; no es portable a otros entornos de inferencia.
- El soporte de tool calling heredado del modelo base no esta verificado en esta cuantizacion.
- La cuantizacion a 6 bits introduce una divergencia medible frente a BF16 (KL de 0,003622 en WikiText-2), aceptable para la mayoria de usos pero no despreciable en tareas de alta precision.
- El recuento de parametros no esta verificado y no debe inferirse el tamano de pesos ni la VRAM a partir de el.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-6bit
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Version 8-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-8bit
- Version 4-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-4bit
- Version 3-bit: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-MLX-3bit
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de vision: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Repositorio del cuantizador: https://github.com/XylolabsInc/tensix-bfp-gptq
- Papers referenciados: arxiv:2605.27984, arxiv:2604.19782
