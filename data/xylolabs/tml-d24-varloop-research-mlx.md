# Xylolabs/TML-d24-varloop-research-MLX

## Resumen

TML-d24-varloop-research-MLX es la exportación cuantizada en formato MLX del modelo thinkingmachines/TML-d24-varloop-research, publicada por Xylolabs. Se trata de un modelo multimodal de tipo image-text-to-text con arquitectura MoE y una variante de atención denominada `inkling2_loop` (Inkling-2 loop), pensada para ejecutarse en Apple Silicon mediante la librería ml-explore/mlx-lm. El repositorio ocupa 18,1 GB y conserva la torre de visión del modelo original.

La cuantización emplea NVFP4/MXFP8 para las capas de expertos y pesos de 8 bits para el resto de capas lineales, lo que reduce el peso del checkpoint manteniendo una divergencia baja frente al modelo en BF16 (KL de 0,003331 en WikiText-2 y 97,436 % de acuerdo top-1 según la model card). El modelo declara soporte para contextos de hasta 1M tokens en hardware con 96 GB o más de memoria unificada, con escalados intermedios de aproximadamente 200K en 36 GB y 469K en 48 GB.

Su relevancia radica en que permite ejecutar localmente en Mac un modelo MoE multimodal de gran contexto con fidelidad numérica verificada frente al BF16 original, algo poco habitual en el ecosistema MLX. Está licenciado bajo Apache-2.0, aunque sujeto a la política de uso aceptable de Thinking Machines.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE con atención `inkling2_loop` (Inkling-2 loop) y torre de visión; transformer multimodal image-text-to-text |
| Parametros totales | no disponible (la model card no verifica el recuento de parámetros) |
| Parametros activos | no disponible |
| Longitud de contexto | Hasta 1M tokens en 96 GB+ de memoria unificada; ~469K en 48 GB; ~200K en 36 GB |
| Tipos de cuantizacion | NVFP4/MXFP8 para expertos + 8 bits para el resto de capas lineales (checkpoint de 4 bits en tags) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0, sujeta a la Model Acceptable Use Policy de Thinking Machines |
| Formato de pesos | safetensors en formato MLX (tamaño del repo: 18,1 GB) |

## Arquitectura y entrenamiento

El modelo base es thinkingmachines/TML-d24-varloop-research, del que esta publicación es una cuantización con `base_model_relation: quantized`. La arquitectura combina capas MoE (mixture of experts) con una variante de atención identificada como `inkling2_loop`, que da nombre al tag `inkling2_loop` y requirió un soporte específico en mlx-lm (PR 2086 del repositorio ml-explore/mlx-lm). El pipeline declarado es image-text-to-text, por lo que el modelo conserva torre de visión y procesa entradas conjuntas de imagen y texto.

La cuantización aplica NVFP4/MXFP8 a las capas de expertos y 8 bits a las capas lineales restantes. La model card reporta la divergencia de esta cuantización frente al modelo BF16 en tres conjuntos: WikiText-2 (KL 0,003331, top-1 97,436 %), chat (KL 0,019627, top-1 96,696 %) y texto retenido (KL 0,002881, top-1 97,520 %). No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si el modelo base usó RLHF o DPO.

## Capacidades

- Generación de texto conversacional multi-turno, con soporte de hasta 1M tokens de contexto según la memoria disponible.
- Procesamiento multimodal de imagen y texto (pipeline image-text-to-text) gracias a la torre de visión conservada.
- Arquitectura MoE con activación dispersa de expertos, orientada a eficiencia de inferencia.
- Ejecución nativa en Apple Silicon mediante mlx-lm y su soporte de Inkling-2 loop.
- Cuantización NVFP4/MXFP8 y 8 bits con fidelidad verificada frente a BF16 (KL y acuerdo top-1 publicados).
- No se documentan en la información disponible capacidades de tool calling, agentes, thinking mode, audio ni razonamiento multi-paso explícito.

## Casos de uso

- Inferencia local en Mac con contexto muy largo: gracias a los 1M tokens de ventana en equipos con 96 GB o más de memoria unificada, el modelo puede procesar documentos extensos, bases de código completas o historiales largos de conversación sin segmentación manual.
- Asistente de análisis de documentos con imágenes: al conservar la torre de visión, puede responder preguntas sobre capturas, diagramas o páginas escaneadas junto con texto, un caso típico de image-text-to-text.
- Chat conversacional en estación de trabajo Apple: con 36 GB de memoria unificada ofrece ~200K tokens de contexto, suficiente para asistentes de escritorio con historial persistente ejecutándose en local sin dependencia de la nube.
- Evaluación de cuantización y reproducibilidad: los datos de KL y acuerdo top-1 frente a BF16 permiten usar este checkpoint como referencia para medir el impacto de cuantizaciones NVFP4/MXFP8 en un MoE multimodal.
- Prototipado de aplicaciones MLX: al integrarse con mlx-lm, sirve para desarrollar y probar pipelines que luego se porten a otros backends o se desplieguen en dispositivos Apple.
- Investigación sobre atención `inkling2_loop`: el requisito de una versión específica de mlx-lm (PR 2086) lo convierte en un caso de estudio para evaluar esta variante de atención en un MoE multimodal.
- Generación de texto en inglés de uso general: con licencia Apache-2.0 y pesos abiertos, puede integrarse en proyectos que necesiten un modelo multimodal autohospedado en inglés.

## Benchmarks y rendimiento

La model card solo publica métricas de fidelidad de la cuantización frente al modelo en BF16, no benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.):

| Conjunto | KL | Acuerdo top-1 |
|---|---:|---:|
| WikiText-2 | 0,003331 | 97,436 % |
| Chat | 0,019627 | 96,696 % |
| Texto retenido | 0,002881 | 97,520 % |

No se han publicado resultados de benchmarks de tareas en la información disponible.

## Requisitos de hardware

- Memoria unificada: 36 GB o más en Apple Silicon; ~200K tokens de contexto en 36 GB, ~469K en 48 GB y 1M completo en 96 GB o más.
- Tamaño del checkpoint: 18,1 GB (repo de 18,09 GB), por lo que el peso en memoria requiere al menos esa cantidad más el espacio de trabajo del contexto.
- GPU recomendadas: Apple Silicon con memoria unificada de 36 GB o superior; no se documenta soporte para GPUs NVIDIA o AMD en esta publicación.
- No cabe en GPUs consumer convencionales (RTX 4090 de 24 GB) ni en Mac de 16 GB o menos según los requisitos declarados.
- Despliegue: mlx-lm (rama/commit con soporte de Inkling-2 loop, PR 2086 de ml-explore/mlx-lm); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TML-d24-varloop-research-MLX (este) | no disponible (MoE) | Hasta 1M (según memoria) | MLX, NVFP4/MXFP8 + 8 bits | Apache-2.0 + política de uso de Thinking Machines | Hugging Face, 586 descargas |
| thinkingmachines/TML-d24-varloop-research (base) | no disponible | no disponible en esta ficha | BF16 (formato no detallado) | Apache-2.0 + política de uso | Hugging Face |
| Otras cuantizaciones MLX de modelos MoE multimodales | no disponible | no disponible | MLX | variable | no disponible |

No se dispone de datos de rendimiento de tareas para comparar con alternativas concretas; la comparativa se limita al modelo base y a la ausencia de resultados publicados.

## Limitaciones y advertencias

- Idioma: la model card solo declara inglés (`en`); el rendimiento en castellano u otros idiomas no está documentado.
- Parámetros: el recuento de parámetros no está verificado en la model card; no deben inferirse tamaños de pesos o VRAM a partir de él.
- Benchmarks: no hay resultados de MMLU, HumanEval, GSM8K ni similares, por lo que no puede evaluarse su calidad en tareas concretas solo con esta información.
- Dependencia de versión: requiere una versión concreta de mlx-lm con soporte de Inkling-2 loop (PR 2086), lo que limita la portabilidad y la compatibilidad con versiones estables.
- Plataforma: orientado a MLX/Apple Silicon; no se documentan backends para NVIDIA, AMD o despliegue en servidor.
- Licencia: Apache-2.0 está sujeta a la Model Acceptable Use Policy de Thinking Machines, que puede restringir usos comerciales concretos; debe revisarse antes de producción.
- Cuantización: aunque la fidelidad frente a BF16 es alta, existe una divergencia no nula (KL de hasta 0,019627 en chat) que puede afectar a tareas sensibles.
- Alucinación y sesgos: no se documentan evaluaciones de sesgo ni tasas de alucinación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/TML-d24-varloop-research-MLX
- Modelo base: https://huggingface.co/thinkingmachines/TML-d24-varloop-research
- Guía de ejecución en Model Zoo: https://modelzoo.xylolabs.com/m/tml-d24-varloop-research-mlx/
- ml-explore/mlx-lm: https://github.com/ml-explore/mlx-lm
- PR de soporte Inkling-2 loop en mlx-lm: https://github.com/ml-explore/mlx-lm/pull/2086
- Repositorio XylolabsInc/tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- MLX: https://github.com/ml-explore/mlx
- Model Acceptable Use Policy de Thinking Machines: https://thinkingmachines.ai/model-acceptable-use-policy/
