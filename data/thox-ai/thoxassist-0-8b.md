# Thox-ai/ThoxAssist-0.8B

## Resumen

ThoxAssist-0.8B es un ajuste fino (SFT) del modelo Qwen/Qwen3.5-0.8B desarrollado por Thox-ai para su programa de dispositivos edge (ThoxAir, ThoxMini, ThoxClip y ThoxKey). El modelo se publica tanto en safetensors como en GGUF cuantizado Q4_K_M (529 MB), lo que permite ejecutarlo en hardware muy limitado, como placas Allwinner A733 con 4 GB de RAM o incluso hosts con 8 GB.

El objetivo declarado es funcionar como asistente conversacional local-first en dispositivos con recursos restringidos, con soporte de contexto de hasta 32.768 tokens en las configuraciones de 12 GB. El repositorio se presenta explícitamente como experimental: no hay log de entrenamiento, ni validación on-device, ni evaluación del modelo base publicada.

Su relevancia radica en ser una de las pocas alternativas de menos de 1.000 millones de parámetros orientadas específicamente a inferencia local en dispositivos de borde, con artefactos listos para Ollama y llama.cpp y una licencia permisiva Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen/Qwen3.5-0.8B (tag `qwen3_5_text`); detalles internos no disponibles |
| Parametros totales | 752.393.024 (metadatos del Hub); la model card indica 873M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens (ThoxAir, 4 GB) y 32.768 tokens (ThoxMini, ThoxClip, ThoxKey, 12 GB) |
| Tipos de cuantizacion | Q4_K_M (GGUF, 529 MB); pesos safetensors en precisión completa |
| Idiomas soportados | inglés (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (1,50 GB) y GGUF Q4_K_M (529 MB); Modelfile de Ollama |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-0.8B, una arquitectura transformer de la familia Qwen3.5, y se somete a un ajuste supervisado (SFT) sobre corpus propios de chat y de uso de herramientas/agentes de THOX. No se publica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. Tampoco hay log de entrenamiento ni hiperparámetros.

La model card advierte que las afirmaciones de la sección "About this model" proceden de una versión anterior de la ficha y no se han re-medido. Las únicas mediciones publicadas corresponden a una ejecución de la evaluación estándar de THOX del 3 de diciembre de 2026 sobre el modelo de Ollama, con 150 ítems por conjunto, sin modo de razonamiento y con semilla por ítem.

## Capacidades

- Generación de texto conversacional en inglés.
- Razonamiento aritmético y matemático básico (GSM8K 22,7 %, MATH niveles 1-4 26,0 %).
- Respuesta a preguntas de conocimiento general y científico (ARC-Challenge 64,0 %).
- Capacidad de razonamiento con etiquetas think (la evaluación se realizó sin modo de razonamiento).
- Soporte de tool calling: no soportado. El modelo de Ollama no declara la capacidad de herramientas y las pruebas de function calling no se realizaron.
- Capacidades de agente y razonamiento multi-paso: no disponibles.
- Capacidades multilingües: solo inglés.
- Visión, audio y otras modalidades: no disponibles.

## Casos de uso

- Asistente de voz o texto en dispositivos de borde: con 529 MB en Q4_K_M y un pico de RAM de 1.313 MB en ThoxAir, el modelo cabe en placas Allwinner A733 con 4 GB y puede gestionar conversaciones locales sin conexión.
- Atención al cliente en kioscos o terminales embebidos: el contexto de 32.768 tokens en configuraciones de 12 GB permite mantener historiales multi-turno largos en dispositivos de bajo coste.
- Automatización de tareas domésticas o de oficina en hardware dedicado (ThoxKey): el modelo puede actuar como asistente de escritorio local con inferencia en host, sin enviar datos a la nube.
- Prototipado rápido de aplicaciones conversacionales: al estar disponible en Ollama (`ollama run Thox-ai/thoxassist-0.8b`), sirve para validar flujos de chat en entornos de desarrollo con recursos limitados.
- Clasificación y respuesta a preguntas de conocimiento general: con un 64,0 % en ARC-Challenge, es adecuado para tareas de QA simple en aplicaciones educativas o de consulta embebida.
- Procesamiento de texto en entornos air-gapped: al ser local-first y Apache-2.0, puede desplegarse en instalaciones sin acceso a internet donde no se permite enviar datos a servicios externos.

## Benchmarks y rendimiento

| Test | Base | ThoxAssist-0.8B |
|---|---|---|
| GSM8K accuracy | no medido | 22,7 % |
| MATH L1-4 accuracy | no medido | 26,0 % |
| ARC-Challenge accuracy | no medido | 64,0 % |
| GSM8K median reply tokens | no medido | 808 |
| MATH median reply tokens | no medido | 1.169 |
| ARC median reply tokens | no medido | 423 |
| Tool calls (native / exact) | no disponible | no soportado |

Las mediciones se realizaron con 150 ítems por conjunto, Ollama 0.40.17, sin modo de razonamiento y con semilla por ítem. La model card indica que los conjuntos pequeños tienen un margen de ±4 puntos a 150 ítems y ±7 a 50 ítems, por lo que las cifras cercanas deben tratarse como empates.

## Requisitos de hardware

- VRAM/RAM para inferencia: 1.313 MB de pico en ThoxAir (4 GB, contexto 8.192) y 3.048 MB de pico en ThoxMini/ThoxClip/ThoxKey (12 GB, contexto 32.768), ambos con Q4_K_M.
- GPU recomendadas: no se especifican; el modelo está orientado a CPU y SoC de borde (Allwinner A733) y a hosts con 8 GB de RAM.
- Cabe en GPU de consumo: sí, en cualquier GPU con al menos 2 GB de VRAM para Q4_K_M; no se han publicado pruebas en RTX 4090, A100 o H100.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxassist-0.8b`), llama.cpp (`llama-cli`), y pesos safetensors para otros runtimes. Se requiere una build de llama.cpp/Ollama con soporte para la arquitectura `qwen3_5_text`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| ThoxAssist-0.8B | 752M (metadatos) / 873M (card) | 8.192-32.768 | Apache-2.0 | GGUF, safetensors, Ollama | Experimental, sin tool calling, solo inglés |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | no disponible | Apache-2.0 | safetensors | Modelo base; no evaluado en la card |
| Alternativas de <1B | no disponible | no disponible | no disponible | no disponible | No se han identificado comparables en la información proporcionada |

No se dispone de datos de benchmarks de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparación cuantitativa fiable.

## Limitaciones y advertencias

- Estado experimental: no hay log de entrenamiento, validación on-device ni evaluación del modelo base publicada.
- Tool calling no soportado: el modelo de Ollama no declara la capacidad de herramientas y las pruebas de function calling no se realizaron.
- Solo inglés: no hay soporte multilingüe declarado.
- Riesgo de alucinación: al ser un modelo de 0,8B con un 22,7 % en GSM8K y 26,0 % en MATH, la fiabilidad en tareas de razonamiento matemático es baja y las respuestas pueden ser incorrectas con frecuencia.
- Sesgos conocidos: no se documentan sesgos específicos, pero al derivar de Qwen3.5-0.8B y entrenarse con corpus propios de THOX, puede heredar sesgos del modelo base y del dataset de ajuste.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se debe conservar la licencia y el NOTICE del modelo base.
- Caveat de producción: la model card advierte que las afirmaciones de la sección "About this model" no se re-midieron; las cifras de la tabla de resultados son las únicas verificadas.
- Contexto limitado a 8.192 tokens en ThoxAir (4 GB); el contexto de 32.768 requiere 12 GB de RAM.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxAssist-0.8B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Repositorio de Ollama: `ollama run Thox-ai/thoxassist-0.8b`
- Descarga directa GGUF: https://huggingface.co/Thox-ai/ThoxAssist-0.8B/resolve/main/ThoxAssist-0.8B.Q4_K_M.gguf
- Documentación de llama.cpp: https://github.com/ggml-org/llama.cpp
- Documentación de Ollama: https://ollama.com
