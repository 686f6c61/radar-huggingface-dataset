# Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4

## Resumen

Gemma 4 E2B para Tenstorrent Tensix es una cuantización del modelo base google/gemma-4-E2B, publicada por Xylolabs, orientada específicamente a la inferencia sobre aceleradores NPU de Tenstorrent (arquitecturas Wormhole y Blackhole) mediante el stack tt-metal/ttnn. El paquete redistribuye los pesos en dos formatos de coma flotante por bloques (BFP4 y BFP8), cada uno en una carpeta independiente y con una variante adicional empaquetada en tiles Tensix, de modo que el despliegue sobre hardware Tensix no requiere conversión en tiempo de ejecución.

El modelo cuenta con 5.525.831.235 parámetros totales según los safetensors del repositorio, lo que lo sitúa en la franja de modelos pequeños/medianos con pipeline declarado any-to-any (entrada y salida multimodal). La cuantización BFP4 reduce el peso empaquetado a 6,778 GB y la BFP8 a 7,556 GB, frente a los 18,8 GB del repositorio completo, con una degradación medida en términos de divergencia KL respecto a BF16 de 0,03708 y 0,00151 respectivamente sobre 8.176 posiciones de texto en inglés y coreano.

La relevancia actual del artefacto es doble: por un lado, demuestra un flujo de cuantización BFP específico para la arquitectura Tensix (block floating point nativo del hardware) con verificación tensor a tensor; por otro lado, permite ejecutar un modelo de la familia Gemma 4 sobre NPUs de Tenstorrent en lugar de GPUs convencionales, un nicho de creciente interés para inferencia de bajo consumo energético y despliegues en el borde.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de google/gemma-4-E2B); pesos cuantizados en block floating point para Tensix |
| Parametros totales | 5.525.831.235 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | bfloat4_b (MLP), bfloat8_b (atención y MLP), bf16 para el resto; variantes BFP4, BFP4-packed, BFP8 y BFP8-packed |
| Idiomas soportados | no disponible en la model card; la evaluación KL cubre inglés y coreano |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carpetas bfp4/, bfp4-packed/, bfp8/, bfp8-packed/); tiles Tensix en las variantes packed |

## Arquitectura y entrenamiento

El modelo base es google/gemma-4-E2B, un transformer de la familia Gemma 4 (Gemma Team, 2026, arXiv:2607.02770). La model card de esta cuantización no detalla la arquitectura interna del base (número de capas, dimensiones ocultas, mecanismo de atención, presencia de MoE o de atención lineal), por lo que esos datos deben consultarse en la ficha del modelo original. Lo que sí se documenta es la política de cuantización: las capas MLP se almacenan en bfloat4_b y las de atención en bfloat8_b para la variante BFP4; en la variante BFP8 tanto atención como MLP usan bfloat8_b; el resto de tensores permanece en bf16.

El proceso de cuantización es GPTQ sobre formatos block floating point propietarios del hardware Tensix, implementado en el repositorio tensix-bfp-gptq de Xylolabs. La evaluación de fidelidad se realizó con divergencia KL media sobre 8.176 posiciones de WikiText-2 (test) y Wikipedia en coreano, con un límite de referencia de 1,5 veces el KL de una cuantización Q4_K_M. Los resultados son 0,03708 para BFP4 y 0,00151 para BFP8, es decir, aproximadamente 24 veces menor error en BFP8 que en BFP4. Las variantes packed contienen exactamente los mismos valores que las grid, verificados tensor a tensor, con la única diferencia de que -0.0 se carga como +0.0.

## Capacidades

- Generación de texto autoregresiva: el modelo se distribuye como modelo preentrenado, sin plantilla de chat, por lo que su uso directo es continuación de texto.
- Pipeline any-to-any declarado: la model card etiqueta el artefacto como any-to-any, lo que implica entradas y salidas multimodales, aunque no se detallan las modalidades concretas soportadas.
- Razonamiento y conocimiento general: heredado del base Gemma 4 E2B; no se publican evaluaciones específicas en esta ficha.
- Capacidades multilingües: la evaluación KL incluye inglés y coreano, lo que confirma cobertura al menos de esos dos idiomas; el listado completo de idiomas no está disponible.
- Ejecución sobre NPU Tensix: soporte nativo de ttnn.bfloat4_b y ttnn.bfloat8_b con layout TILE, lo que permite cargar los pesos directamente en memoria DRAM del acelerador.
- Tool calling, function calling, agentes y modo thinking: no disponible en la información proporcionada.

## Casos de uso

- Inferencia en hardware Tenstorrent: cargar la carpeta bfp4-packed/ o bfp8-packed/ con tensix-runner y ejecutar el modelo sobre Wormhole o Blackhole sin conversión adicional, aprovechando el formato block floating point nativo del NPU.
- Servicio de continuación de texto y generación libre: usar la carpeta bfp4/ con transformers y dtype bfloat16 para tareas de completado, resumen o redacción donde no se requiera plantilla de chat.
- Despliegue de bajo consumo en el borde: la variante BFP4 empaquetada ocupa 8,585 GB, lo que la hace viable en plataformas con memoria limitada donde una GPU equivalente no encajaría por presupuesto energético.
- Evaluación de calidad de cuantización: comparar las salidas de bfp4/ y bfp8/ frente a BF16 usando la métrica KL documentada para decidir el compromiso precisión/tamaño en un pipeline concreto.
- Investigación en formatos block floating point: reutilizar pack_tensix.py y verify_grid.py como referencia para empaquetar otros modelos en tiles Tensix y validar la fidelidad tensor a tensor.
- Prototipado multimodal: al declararse pipeline any-to-any, sirve para experimentar con entradas y salidas multimodales sobre NPU, siempre que se consulte la ficha del modelo base para conocer las modalidades exactas.
- Fine-tuning o adaptación posterior: al estar en safetensors y licencia Apache 2.0, los pesos pueden servir de punto de partida para ajuste supervisado, aunque la cuantización BFP4 limita la precisión disponible.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 | Referencia |
|---|---|---|---|
| KL medio vs BF16 (8.176 posiciones, inglés y coreano) | 0,03708 | 0,00151 | límite 1,5x KL de Q4_K_M |
| Tamano empaquetado (GB) | 6,778 | 7,556 | — |
| Tamano packed en tiles (GB) | 8,585 | 9,364 | — |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM/DRAM estimada: 6,778 GB (BFP4 sin empaquetar), 8,585 GB (BFP4 packed), 7,556 GB (BFP8 sin empaquetar) y 9,364 GB (BFP8 packed), según los tamaños de archivo declarados.
- Aceleradores objetivo: NPUs Tenstorrent Wormhole y Blackhole con el stack tt-metal/ttnn; las variantes packed requieren tensix-runner 1cd8d64 o posterior.
- GPU convencionales: no se documenta soporte; la carga con transformers y dtype bfloat16 en device_map="auto" se describe como vía de inspección, no como despliegue optimizado.
- Cabe en GPU de consumo: no disponible; el tamaño de pesos en bf16 supera los 11 GB, por lo que requeriría al menos una GPU de 16 GB para una carga completa sin cuantización adicional.
- Opciones de despliegue: tensix-runner (nativo Tensix), ttnn para carga directa de tensores, transformers para lectura e inferencia de referencia; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Hardware objetivo |
|---|---|---|---|---|---|
| Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4 | 5.525.831.235 | no disponible | BFP4 / BFP8 | Apache 2.0 | NPU Tenstorrent |
| google/gemma-4-E2B (base) | no disponible en esta ficha | no disponible | bf16 | Apache 2.0 | GPU/CPU |
| Cuantizaciones GGUF Q4_K_M del mismo base | no disponible | no disponible | Q4_K_M | Apache 2.0 | CPU/GPU |

La comparativa se limita al modelo base y a la referencia Q4_K_M citada en la propia model card; no se dispone de datos de rendimiento de tareas para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Es un modelo preentrenado sin plantilla de chat: no está ajustado para seguir instrucciones ni para diálogo multi-turno sin un post-entrenamiento adicional.
- La cuantización BFP4 introduce un KL medio de 0,03708 frente a BF16, unas 24 veces superior al de BFP8; para tareas sensibles a la precisión conviene usar la variante BFP8.
- El soporte está atado al ecosistema Tenstorrent: fuera de tt-metal/ttnn o de tensix-runner, las ventajas de formato desaparecen y la carga en GPU requiere conversión.
- Las variantes packed exigen tensix-runner 1cd8d64 o posterior; versiones anteriores no cargarán los tiles correctamente.
- No se detallan sesgos, riesgos de alucinación ni limitaciones idiomáticas específicas más allá de la cobertura de evaluación en inglés y coreano.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso NOTICE con los cambios introducidos por Xylolabs.
- El repositorio tiene 153 descargas y 0 likes en el momento de la consulta, lo que indica una validación comunitaria todavía muy limitada.
- No hay información sobre longitud de contexto, por lo que no debe asumirse una ventana concreta en producción.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/gemma-4-E2B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/google/gemma-4-E2B
- Repositorio de cuantización: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Documentación de Tenstorrent: https://docs.tenstorrent.com
- Paper Gemma 4: https://arxiv.org/abs/2607.02770
- Benchmarks completos: BENCHMARKS.md en el repositorio del modelo
