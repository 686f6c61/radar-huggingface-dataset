# Xylolabs/clef-flash-Tenstorrent-Tensix

## Resumen

Clef-Flash para Tenstorrent Tensix es una versión cuantizada del modelo Cloudflare/clef-flash, preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent (arquitectura Tensix, en concreto Blackhole). El modelo original es un "decision model" orientado a clasificación de texto, y esta variante redistribuye sus pesos en el formato nativo de mosaicos de Tenstorrent (`bfloat4_b` empaquetado en BFP4) para reducir el tamaño y permitir inferencia eficiente en hardware no-GPU.

La cuantización aplica `bfloat4_b` a las capas de atención, DeltaNet y MLP, dejando el resto de tensores en BF16, con un tamaño empaquetado de 9,14 GB. La model card reporta una divergencia media de KL de 0,008462 frente a BF16 sobre 44 registros y 55 preguntas, lo que indica una degradación muy contenida respecto al modelo original.

Su relevancia radica en que demuestra un flujo de cuantización y despliegue específico para silicio de Tenstorrent, con métricas de rendimiento y consumo energético medidas en TT-QuietBox 2, algo poco habitual en el ecosistema open source.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con capas DeltaNet y MLP (según nombres de capas en la model card; detalles completos no disponibles) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible (la evaluación cubre de 152 a 16.384 tokens) |
| Tipos de cuantizacion | BFP4 `bfloat4_b` en atención, DeltaNet y MLP; resto en BF16; empaquetado en mosaicos Tensix |
| Idiomas soportados | inglés (en), coreano (ko) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors empaquetados como mosaicos Tensix (`bfp4-packed/`); desempaquetables a BF16 |

## Arquitectura y entrenamiento

El modelo base Cloudflare/clef-flash emplea una arquitectura transformer con bloques DeltaNet (atención lineal recurrente) junto a capas de atención y MLP convencionales. La model card de esta variante no detalla el número de capas, dimensión oculta ni parámetros totales, aunque menciona que las capas 0, 16 y 31 alcanzan una PCC igual o superior a 0,999951 tras la cuantización, lo que sugiere al menos 32 capas.

El proceso de cuantización es propio de Xylolabs: convierte los tensores de atención, DeltaNet y MLP a `bfloat4_b` (block floating point de 4 bits) y los almacena como mosaicos Tensix, mientras que el resto permanece en BF16. No se dispone de información sobre el dataset de entrenamiento, número de tokens, ni si hubo RLHF o DPO. Tampoco se documentan innovaciones como decodificación especulativa (la model card indica MTP desactivado en las pruebas).

## Capacidades

- Clasificación de texto (pipeline `text-classification`) y toma de decisiones sobre opciones etiquetadas.
- Evaluación de preguntas de opción múltiple: la métrica de KL se calcula sobre distribuciones de opciones permitidas.
- Procesamiento de contextos largos, evaluados hasta 16.384 tokens.
- Soporte multilingüe limitado a inglés y coreano.
- Inferencia en hardware Tenstorrent Tensix mediante `tensix-runner`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Clasificación de documentos en inglés y coreano: el modelo puede etiquetar textos en pipelines de moderación o enrutamiento, aprovechando su ventana de hasta 16.384 tokens para documentos largos.
- Evaluación automática de opción múltiple: útil en benchmarks internos o sistemas de QA donde se necesita puntuar opciones candidatas, que es exactamente la tarea sobre la que se midió la KL.
- Despliegue en infraestructura Tenstorrent: equipos con TT-QuietBox 2 o aceleradores Blackhole pueden ejecutar el modelo con bajo consumo (69,9 W en una sola tarjeta) para tareas de clasificación en producción.
- Enrutamiento de consultas en sistemas RAG: el modelo puede decidir entre rutas o herramientas según la consulta, con latencia de decodificación de 60-132 tok/s según el número de chips.
- Filtrado previo en pipelines de datos: clasificación masiva de corpus en inglés y coreano antes de pasarlos a modelos generativos mayores.
- Investigación en cuantización de bajo bit: sirve como referencia reproducible para estudiar el impacto de BFP4 en modelos con DeltaNet, gracias a las métricas de KL y PCC publicadas.

## Benchmarks y rendimiento

La model card no publica benchmarks clásicos (MMLU, HumanEval, GSM8K). Sí reporta métricas de fidelidad de cuantización y rendimiento en hardware Tenstorrent Blackhole p300c (180 W TDP, batch 1, decodificación trazada, MTP desactivado, ttnn 0.83.0):

| Metrica | Valor |
|---|---|
| Mean KL a BF16 | 0,008462 (44 registros, 55 preguntas, 40 etiquetadas, 152-16.384 tokens) |
| PCC capas 0, 16, 31 | >= 0,999951 |
| Coincidencia greedy decode | 32/32 (1 chip), 31+1/32 (2 y 4 chips) |

| Chips | pp512 (tok/s) | tg128 d=0 (tok/s) | tg128 d=4096 (tok/s) | Decode sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 3.032,29 | 60,01 | 59,52 | 64,13 | 69,9 | 1,090 |
| 2 | 4.326,19 | 88,19 | 86,32 | 94,83 | 134,1 | 1,414 |
| 4 | 5.112,71 | 118,95 | 109,09 | 131,99 | 236,9 | 1,794 |

## Requisitos de hardware

- VRAM/almacenamiento: 9,14 GB empaquetados en `bfp4-packed/`; al desempaquetar a BF16 el requisito aumenta proporcionalmente (no se indica cifra exacta).
- Hardware objetivo: aceleradores Tenstorrent Blackhole (probado en TT-QuietBox 2 con p300c); no se documenta soporte para Wormhole.
- GPU de consumo: no aplica; el formato de mosaicos Tensix no es directamente ejecutable en GPU NVIDIA/AMD sin desempaquetado previo a BF16.
- Despliegue: `tensix-runner` (commit ce67aea o posterior); desempaquetado con `python -m tensix_bfp.packed unpack` de tensix-bfp-gptq.
- Rendimiento: 3.032 tok/s en prefill (pp512) con 1 chip y 60-64 tok/s en decodificación; escalado a 4 chips alcanza 5.112 tok/s en prefill y 132 tok/s sostenidos.
- Eficiencia: 1,090 J/tok con 1 chip, 1,794 J/tok con 4 chips.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la información proporcionada. La única referencia directa es el modelo base sin cuantizar:

| Modelo | Formato | Tamano | Licencia | Hardware |
|---|---|---|---|---|
| Cloudflare/clef-flash | BF16 (original) | no disponible | Apache 2.0 | GPU/CPU estándar |
| Xylolabs/clef-flash-Tenstorrent-Tensix | BFP4 empaquetado + BF16 | 9,14 GB | Apache 2.0 | Tenstorrent Tensix |

## Limitaciones y advertencias

- La cuantización BFP4 introduce una divergencia media de KL de 0,008462 frente a BF16; en tareas sensibles puede degradar la precisión de clasificación.
- El modelo solo cubre inglés y coreano; no hay soporte documentado para castellano.
- Está diseñado para clasificación/decisión, no para generación abierta; su uso como modelo conversacional no está respaldado por la documentación.
- El formato de pesos es específico de Tenstorrent; usarlo fuera de ese hardware requiere desempaquetar a BF16, con el coste de memoria asociado.
- No se documentan sesgos conocidos ni tasas de alucinación; al ser un modelo de clasificación, el riesgo principal es de etiquetado erróneo.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda citar Cloudflare/clef-flash y revisar `NOTICE` y `CODE_LICENSE`.
- Proyecto comunitario independiente, no afiliado ni respaldado por Tenstorrent Inc.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/clef-flash-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/Cloudflare/clef-flash
- Repositorio tensix-runner: https://github.com/XylolabsInc/tensix-runner
- Repositorio tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks detallados: BENCHMARKS.md dentro del repositorio del modelo
