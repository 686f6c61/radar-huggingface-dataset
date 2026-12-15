# Xylolabs/kanana-2-o-1.3b-GGUF

## Resumen

kanana-2-o-1.3b-GGUF es la versión cuantizada en formato GGUF del modelo multimodal kanana-2-o-1.3b de Kakao (publicado por Xylolabs). El modelo original es un modelo ómnimodal de unos 1.455 millones de parámetros de pesos (aproximadamente 1,53B incluyendo codificadores de visión y audio) que entiende texto, imagen y audio, y responde únicamente en texto. Está orientado a coreano e inglés y se construye sobre el LLM kanana-2-1.3b-instruct, al que se añaden los codificadores kanana-2-vision-encoder-tiny y kanana-2-audio-encoder-tiny.

Esta ficha de Xylolabs es una escalera de cuantizaciones GGUF solo de texto: omite los codificadores de visión (`model.visual`) y de audio (`model.audio_tower`) y conserva únicamente el decodificador de texto, ejecutable en llama.cpp estándar (b13072 o superior). Se calibra con una matriz de importancia bilingüe (coreano, inglés y código, `c=4096`, 1,05M de tokens) y cuantización OBS/GPTQ, y ofrece desde BF16 (2,92 GB) hasta IQ2_M (0,64 GB).

Su relevancia actual radica en que permite ejecutar un modelo coreano/inglés de ~1,45B parámetros en hardware muy modesto (GPU de 4 GB o incluso CPU) manteniendo una fidelidad casi sin pérdidas en Q8_0 y con contexto verificado de 16K y 32K en Q4_K_M.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (arquitectura `step35` en llama.cpp), con atención deslizante 3:1 de ventana 1024 y atención completa YaRN 40x en el modelo base |
| Parametros totales | 1.455.663.936 (pesos del Hub); ~1,53B en el modelo ómnimodal original incluyendo codificadores de visión y audio |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (smoke test superado en Q4_K_M a 16K y 32K); el modelo base soporta contexto extendido mediante YaRN |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M |
| Idiomas soportados | Coreano (ko) e inglés (en); la matriz de calibración incluye además código |
| Licencia | Kanana Open License Agreement (heredada byte a byte de kakaocorp/kanana-2-o-1.3b) |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El decodificador de texto sigue una arquitectura transformer con atención deslizante y completa combinadas en proporción 3:1 (ventana deslizante de 1024 tokens) y extensión de contexto mediante YaRN a 40x, según la implementación `step35` de llama.cpp. El modelo original kanana-2-o-1.3b es ómnimodal: integra el LLM kanana-2-1.3b-instruct con un codificador de visión tiny y un codificador de audio tiny, de modo que una misma petición puede contener texto, imagen y audio y producir una respuesta textual.

Esta versión GGUF de Xylolabs elimina los codificadores de visión y audio y cuantiza solo el decodificador de texto mediante OBS/GPTQ con una matriz de importancia bilingüe (coreano, inglés y código) de `c=4096` y 1,05M de tokens. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicó RLHF o DPO en el modelo base.

## Capacidades

- Generación de texto conversacional en coreano e inglés.
- Razonamiento y respuesta a preguntas generales.
- Comprensión de imágenes y documentos (solo en el modelo base; omitida en esta cuantización GGUF).
- Reconocimiento de voz, incluida transcripción con múltiples hablantes, y respuesta a preguntas habladas (solo en el modelo base; omitida en esta cuantización).
- Tool calling / function calling a partir de peticiones escritas o habladas (en el modelo base).
- Capacidad de ejecución en llama.cpp con plantilla Jinja (`--jinja`) y contexto de hasta 32K tokens.
- Capacidad multilingüe limitada a coreano e inglés.

## Casos de uso

- Asistente conversacional en coreano e inglés en local: el modelo puede gestionar diálogos multi-turno con hasta 32K tokens de contexto en Q4_K_M, ejecutándose en una GPU de 4 GB o en CPU, lo que lo hace adecuado para prototipos y aplicaciones de escritorio sin conexión.
- Generación de texto en dispositivos con recursos limitados: las variantes IQ4_XS (0,84 GB) e inferiores permiten desplegar el modelo en Raspberry Pi, portátiles sin GPU dedicada o entornos embebidos con presupuestos de RAM muy ajustados.
- Chat de soporte en coreano con contexto largo: la ventana de 32K tokens permite incluir historiales extensos o documentación de referencia en la misma petición sin truncar.
- Pipeline de procesamiento de texto bilingüe coreano/inglés: el modelo puede usarse como componente de traducción, resumen o clasificación en aplicaciones que mezclan ambos idiomas, aprovechando la matriz de calibración bilingüe que preserva la calidad en los dos idiomas.
- Servidor de inferencia ligero con llama-server: la compatibilidad con `--jinja` y la API HTTP de llama.cpp permiten exponer el modelo como endpoint compatible con clientes de chat en un contenedor de bajo consumo.
- Evaluación y benchmarking de cuantizaciones: el repositorio incluye métricas KL y top-1 frente a BF16 sobre WikiText-2, chat y un conjunto bilingüe, lo que lo convierte en un caso de estudio para comparar calidad frente a tamaño en modelos pequeños.
- Base para fine-tuning ligero o destilación: al ser un modelo de 1,45B con licencia abierta y formato GGUF, puede servir como punto de partida para ajustes específicos de dominio en coreano o inglés.

## Benchmarks y rendimiento

Los benchmarks publicados en la model card miden la divergencia KL y la coincidencia top-1 frente al BF16 de referencia (`6/7` respuestas correctas) sobre WikiText-2 (80×512), Chat (33×512) y un conjunto held-out bilingüe coreano/inglés/código (39×512).

| Cuantizacion | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 | Answer check |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 1,55 GB | 0,001280 | 98,08% | 0,001007 | 98,24% | 0,001287 | 97,94% | 6/7 |
| Q6_K | 1,26 GB | 0,003979 | 96,28% | 0,003513 | 96,96% | 0,003609 | 96,67% | 6/7 |
| Q5_K_M | 1,08 GB | 0,009567 | 94,55% | 0,008914 | 95,56% | 0,009948 | 94,80% | 6/7 |
| Q4_K_M | 0,95 GB | 0,034470 | 89,98% | 0,033628 | 91,85% | 0,036189 | 90,50% | 6/7 |
| IQ4_XS | 0,84 GB | 0,036558 | 90,28% | 0,038066 | 91,31% | 0,040387 | 90,41% | 6/7 |
| Q3_K_M | 0,79 GB | 0,126906 | 82,75% | 0,127721 | 84,53% | 0,117037 | 83,89% | 6/7 |
| IQ3_XS | 0,71 GB | 0,198111 | 76,96% | 0,190549 | 81,44% | 0,205491 | 77,70% | 7/7 |
| IQ2_M | 0,64 GB | 0,453208 | 66,42% | 0,463775 | 69,72% | 0,485883 | 67,45% | 6/7 |

Las cuantizaciones por debajo de 4,5 bits por peso están marcadas como orientadas a entornos con memoria limitada. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada: desde ~0,64 GB (IQ2_M) hasta ~2,92 GB (BF16) de pesos; con contexto de 32K hay que añadir la caché KV, por lo que se recomienda al menos 2-4 GB de VRAM adicionales según la longitud de contexto.
- GPU recomendadas: cualquier GPU con 4 GB o más para Q8_0 (por ejemplo, GTX 1650, RTX 3050, RTX 4060); A100, H100 o RTX 4090 no son necesarias para este tamaño de modelo.
- Cabe en GPU consumer: sí, en todas las GPU con 4 GB o más; las variantes Q4_K_M e inferiores caben incluso en GPU integradas o en CPU.
- Opciones de despliegue: llama.cpp (b13072 o superior), llama-cli, llama-server, Ollama y cualquier runtime compatible con GGUF; también es compatible con endpoints de Hugging Face.
- Latencia y throughput: no se han publicado cifras concretas; el contexto de 32K se ha verificado en Q4_K_M con `-fa on`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| kanana-2-o-1.3b-GGUF (Xylolabs) | 1,45B | 32K | ko, en | Kanana Open License | GGUF en HF |
| kanana-2-o-1.3b (Kakao, base) | ~1,53B | 32K | ko, en | Kanana Open License | safetensors en HF |
| kanana-2-1.3b-instruct (Kakao) | ~1,3B | no disponible | ko, en | Kanana Open License | HF |

No se dispone de datos de rendimiento comparativo con modelos de otros proveedores en la información proporcionada.

## Limitaciones y advertencias

- Esta cuantización GGUF omite los codificadores de visión y audio: no puede procesar imágenes ni audio, solo texto.
- El modelo base está entrenado principalmente para coreano e inglés; su rendimiento en castellano u otros idiomas no está garantizado.
- Riesgo de alucinación inherente a modelos de ~1,5B parámetros; se recomienda validación en aplicaciones de producción.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ4_XS e inferiores) degradan notablemente la calidad (KL > 0,12 en Q3_K_M y > 0,45 en IQ2_M) y solo deben usarse con presupuestos de memoria muy ajustados.
- La licencia Kanana Open License Agreement puede imponer restricciones al uso comercial; es necesario revisar el archivo LICENSE antes de desplegar en producción.
- Requiere llama.cpp b13072 o superior; versiones anteriores pueden no soportar la arquitectura `step35`.
- No se han publicado datos sobre sesgos, composición del dataset de entrenamiento ni procesos de alineación (RLHF/DPO).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-GGUF
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- LLM subyacente: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Codificador de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Codificador de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao: https://tech.kakao.com/posts/853
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks: BENCHMARKS.md y accuracy-by-size.csv en el repositorio de Hugging Face
