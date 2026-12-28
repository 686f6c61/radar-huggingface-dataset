# Xylolabs/kanana-2-o-1.3b-GGUF

## Resumen

kanana-2-o-1.3b-GGUF es una cuantización en formato GGUF del modelo kanana-2-o-1.3b, publicado por Xylolabs a partir una versión concreta del modelo original de Kakao (revisión de `kakaocorp/kanana-2-o-1.3b`). El modelo base es un modelo multimodal compacto de unos 1,53B parámetros totales (1,29B de LLM más encoders de visión y audio) que entiende texto, imagen y audio y responde en texto, entrenado para coreano e inglés. Esta publicación traslada únicamente los pesos de texto a llama.cpp, de modo que la inferencia en este repo cubre generación de texto y conversación, no la parte multimodal.

La relevancia de esta cuantización es práctica: rebaja un modelo de ~1,5B parámetros a ficheros de entre 0,64 GB (IQ2_M) y 1,55 GB (Q8_0), con métricas de divergencia frente al BF16 medidas por el cuantizador sobre WikiText-2, un corpus de chat y un conjunto bilingüe coreano/inglés/código. Con Q4_K_M (0,95 GB) la concordancia top-1 ronda el 90-92 %, y con Q8_0 supera el 97,9 %. Q8_0 cabe en una GPU de 8 GB con contexto de 32K, lo que sitúa el modelo en el segmento de despliegue local y de bajo coste para coreano e inglés.

El repo se actualizó el 28 de diciembre de 2026 y acumula 9.138 descargas. La licencia es la Kanana Open License, con restricciones adicionales ligadas a las directrices de IA responsable de Kakao.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (LLM kanana-2-1.3b-instruct); en el repo GGUF solo se incluyen los pesos de texto |
| Parametros totales | 1.455.663.936 en los pesos del repo (el modelo base completo declara ~1,53B incluyendo encoders de visión y audio) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (valor de ejemplo en la guía `-c 32768`; el modelo base no detalla una cifra distinta) |
| Tipos de cuantizacion | Q8_0, Q6_K, Q5_K_M, Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M |
| Idiomas soportados | Coreano (ko) e inglés (en) |
| Licencia | Kanana Open License (licencia "other", con directrices de IA responsable de Kakao) |
| Formato de pesos | GGUF (llama.cpp), cuantización con imatrix |

## Arquitectura y entrenamiento

El modelo base, kanana-2-o-1.3b, es un modelo ómnimodal de la familia Kanana-2 de Kakao que combina un LLM denso de 1,29B parámetros (kanana-2-1.3b-instruct) con un encoder de visión diminuto de 98,7M parámetros más un proyector MLP de fusión de parches 2×2 (6,8M), y un encoder de audio de 122M parámetros con un proyector C-Abstractor 1-D (11M), sumando aproximadamente 1,53B parámetros. Esta publicación GGUF es explícitamente "text-only": contiene los pesos del componente de lenguaje, por lo que las capacidades de visión y audio del modelo original no están disponibles a través de estos ficheros.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones de decodificación especulativa o atención lineal en la información proporcionada. Sí consta que las cuantizaciones se calibraron con imatrix y que se evaluaron frente al modelo en BF16 sobre tres conjuntos (WikiText-2, chat y held-out bilingüe coreano/inglés/código) midiendo divergencia KL y acuerdo top-1.

## Capacidades

- Generación de texto conversacional en coreano e inglés, con soporte de plantilla de chat vía `--jinja` en llama.cpp.
- Razonamiento general y respuesta a instrucciones en los dos idiomas soportados.
- Tool calling / function calling mediante la interfaz estándar `tools` de OpenAI, según describe el modelo base (en esta versión GGUF, tool calling sobre peticiones de texto).
- Capacidades omnimodales (comprensión de imagen y audio, STT con streaming, traducción y ASR multihablante de hasta 7 hablantes y 20 minutos) presentes en el modelo base kanana-2-o-1.3b, pero no disponibles en esta cuantización text-only.
- Contexto de hasta 32K tokens con la configuración de ejemplo.
- Cuantizaciones de muy bajo peso (IQ2_M, IQ3_XS) orientadas a escenarios con memoria muy limitada, a costa de una pérdida de calidad notable.

## Casos de uso

- Atención al cliente en coreano e inglés: el modelo gestiona conversaciones multi-turno con hasta 32K tokens de contexto, lo que permite mantener el historial de una sesión larga sin truncar.
- Asistente local en portátil o equipo sin GPU dedicada: las variantes Q4_K_M (0,95 GB) e IQ4_XS (0,84 GB) se ejecutan en CPU con llama.cpp con un consumo de memoria muy reducido.
- Generación de texto en pipelines de backend: integración con llama-server (compatible con la API de estilo OpenAI) para tareas de resumen, reescritura o respuesta a instrucciones en producción a bajo coste.
- Tool calling sobre peticiones de texto: el modelo base soporta la interfaz `tools` de OpenAI, lo que permite encadenar funciones desde una petición escrita.
- Evaluación e investigación comparativa de cuantizaciones: las métricas KL y top-1 por tamaño publicadas por Xylolabs permiten elegir la cuantización según el presupuesto de memoria y la calidad exigida.
- Prototipado de aplicaciones bilingües coreano/inglés: el modelo está entrenado para ambos idiomas, lo que evita desplegar dos modelos separados en prototipos.
- Despliegue en contenedores o entornos edge con límite de 1 GB de memoria para pesos: IQ3_XS (0,71 GB) e IQ2_M (0,64 GB) cubren ese escenario, con la advertencia de pérdida de calidad (top-1 de 77,7 % y 67,5 % en held-out, respectivamente).

## Benchmarks y rendimiento

Métricas de fidelidad frente al BF16 publicadas por el autor de la cuantización (Xylolabs):

| Cuantización | Tamaño | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Q8_0 | 1,55 GB | 0,001280 | 98,08 % | 0,001007 | 98,24 % | 0,001287 | 97,94 % |
| Q6_K | 1,26 GB | 0,003979 | 96,28 % | 0,003513 | 96,96 % | 0,003609 | 96,67 % |
| Q5_K_M | 1,08 GB | 0,009567 | 94,55 % | 0,008914 | 95,56 % | 0,009948 | 94,80 % |
| Q4_K_M | 0,95 GB | 0,034470 | 89,98 % | 0,033628 | 91,85 % | 0,036189 | 90,50 % |
| IQ4_XS | 0,84 GB | 0,036558 | 90,28 % | 0,038066 | 91,31 % | 0,040387 | 90,41 % |
| Q3_K_M | 0,79 GB | 0,126906 | 82,75 % | 0,127721 | 84,53 % | 0,117037 | 83,89 % |
| IQ3_XS | 0,71 GB | 0,198111 | 76,96 % | 0,190549 | 81,44 % | 0,205491 | 77,70 % |
| IQ2_M | 0,64 GB | 0,453208 | 66,42 % | 0,463775 | 69,72 % | 0,485883 | 67,45 % |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Las métricas anteriores miden únicamente la fidelidad de la cuantización respecto al BF16, no la calidad absoluta del modelo.

## Requisitos de hardware

- VRAM estimada: 1,55 GB de pesos para Q8_0 y 0,95 GB para Q4_K_M; Q8_0 cabe en una GPU de 8 GB con contexto de 32K según el autor.
- GPUs recomendadas: no se especifica una lista; el requisito declarado es una GPU de 8 GB para Q8_0 a 32K. Para cuantizaciones menores es viable ejecutar en CPU con llama.cpp.
- GPU de consumo: el modelo cabe con holgura en tarjetas de 8 GB o más (por ejemplo, gamas RTX 3060/4060 de 8 GB y superiores), y las variantes de ≤1 GB pueden ejecutarse en memoria unificada o incluso en CPU.
- Opciones de despliegue: llama.cpp (versión b13072 o superior), `llama-cli`, `llama-server` con plantilla `--jinja`; formato GGUF compatible con herramientas del ecosistema llama.cpp.
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de ejecución sugeridos en la guía: `-ngl 99 -fa on -c 32768 --jinja`.

## Comparativa con modelos similares

No se dispone de datos de rendimiento de tareas de kanana-2-o-1.3b ni de modelos comparables en la información proporcionada, por lo que no es posible elaborar una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| kanana-2-o-1.3b (base) | ~1,53B (1,29B LLM) | no disponible (ejemplo a 32K) | ko, en | Kanana Open License | Hugging Face (kakaocorp) |
| kanana-2-o-1.3b-GGUF (este repo) | 1,455B en pesos de texto | 32K en la configuración de ejemplo | ko, en | Kanana Open License | Hugging Face (Xylolabs), 8 cuantizaciones |
| Alternativas de ~1-2B en GGUF | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Esta cuantización es text-only: no incluye los encoders de visión ni de audio del modelo base, por lo que no puede procesar imágenes ni audio a pesar de que el modelo original sea ómnimodal.
- Idiomas limitados a coreano e inglés; el rendimiento en castellano u otros idiomas no está documentado y previsiblemente será deficiente.
- Riesgo de alucinación inherente a un modelo de ~1,5B parámetros; no hay benchmarks de tareas publicados que permitan acotarlo.
- Las cuantizaciones por debajo de 4,5 bits por peso (IQ4_XS, Q3_K_M, IQ3_XS, IQ2_M) están marcadas por el autor para uso con memoria limitada; IQ2_M pierde aproximadamente un 32 % de acuerdo top-1 frente al BF16.
- La licencia Kanana Open License no es una licencia permisiva estándar: el uso debe cumplir la legislación aplicable y las directrices de IA responsable de Kakao, y esas obligaciones se extienden a terceros que reciban los ficheros. Revisar LICENSE y NOTICE antes de cualquier uso comercial.
- Requiere llama.cpp b13072 o superior; versiones anteriores pueden no cargar correctamente el modelo o la plantilla de chat.
- El contexto de 32K es el valor usado en los ejemplos, no una especificación formal del modelo base; conviene validar la degradación con contextos largos.
- No se han publicado datos de latencia ni throughput, por lo que las estimaciones de rendimiento en producción deben medirse en el hardware objetivo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-GGUF
- Modelo base: https://huggingface.co/kakaocorp/kanana-2-o-1.3b
- Revisión del modelo base usada: https://huggingface.co/kakaocorp/kanana-2-o-1.3b/tree/5112669c1f031c13c2e648c23fdaaa6e33ad88e3
- LLM base: https://huggingface.co/kakaocorp/kanana-2-1.3b-instruct
- Encoder de visión: https://huggingface.co/kakaocorp/kanana-2-vision-encoder-tiny
- Encoder de audio: https://huggingface.co/kakaocorp/kanana-2-audio-encoder-tiny
- Blog de Kakao sobre kanana-2-o: https://tech.kakao.com/posts/853
- Guía de ejecución de Xylolabs: https://modelzoo.xylolabs.com/m/kanana-2-o-1.3b-gguf/
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Directrices de IA responsable de Kakao: https://www.kakaocorp.com/page/responsible/detail/guidelinesForResponsibleAI
- Licencia: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-GGUF/blob/main/LICENSE
- Aviso legal: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-GGUF/blob/main/NOTICE
- Benchmarks de cuantización: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-GGUF/blob/main/BENCHMARKS.md
- CSV de precisión por tamaño: https://huggingface.co/Xylolabs/kanana-2-o-1.3b-GGUF/blob/main/accuracy-by-size.csv
- Papers citados en los tags (arXiv:2605.27984 y arXiv:2604.19782): https://arxiv.org/abs/2605.27984 y https://arxiv.org/abs/2604.19782
