# Xylolabs/Muse-Glimmer-1.5-30B-Mobilint-ARIES

## Resumen
Muse-Glimmer-1.5-30B-Mobilint-ARIES es una compilaci\u00f3n cuantizada en formato `.mxqpack` del modelo de texto `meta-models/Muse-Glimmer-1.5-30B`, empaquetada por Xylolabs para ejecutarse en la NPU Mobilint ARIES (MLA100). El modelo base tiene 30.000 millones de par\u00e1metros y resuelve generaci\u00f3n de texto con un modo de razonamiento previo a la respuesta ("piensa antes de contestar"), pero esta variante solo conserva la parte de texto: no procesa im\u00e1genes.

La relevancia de esta ficha radica en que el artefacto est\u00e1 pensado para hardware de inferencia no convencional (NPUs ARIES de Mobilint) con calificaci\u00f3n mixta de 4 y 6 bits en pesos y activaciones de 16 bits, lo que reduce el consumo a unos 25,1 W en decodificaci\u00f3n. La distribuci\u00f3n round-trip es escasa: el repositorio tiene 18,4 GB y 0 descargas en el momento de la consulta, y no se publican datos sobre arquitectura interna, longitud de contexto ni idiomas soportados.

La licencia es Apache 2.0, heredando la pol\u00edtica de uso del modelo original, lo que la hace apta para uso comercial siempre que se respete dicha pol\u00edtica.

## Especificaciones t\u00e9cnicas

| Par\u00e1metro | Valor |
|---|---|
| Arquitectura | Transformer (decoder-only, no detallada en la informaci\u00f3n disponible) |
| Par\u00e1metros totales | 30.000 millones (seg\u00fan nombre del modelo base) |
| Par\u00e1metros activos | No aplica / no disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizaci\u00f3n | Pesos 4-bit y 6-bit, activaciones 16-bit (W4W6A16) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 (con pol\u00edtica de uso del modelo original) |
| Formato de pesos | `.mxqpack` (formato propietario de Mobilint; no es safetensors ni GGUF) |

## Arquitectura y entrenamiento
La informaci\u00f3n proporcionada no detalla la arquitectura interna (tipo de atenci\u00f3n, normalizaci\u00f3n, n\u00famero de capas o dimensiones) ni los datos de entrenamiento del modelo base `meta-models/Muse-Glimmer-1.5-30B`. Se sabe que se trata de un modelo de generaci\u00f3n de texto de 30B par\u00e1metros con un modo de razonamiento previo a la respuesta, y que esta variante cuantizada conserva \u00fanicamente la torre de texto, descartando la capacidad de visi\u00f3n del modelo original.

El empaquetado `.mxqpack` aplica cuantizaci\u00f3n de pesos mixta (4 y 6 bits) con activaciones en 16 bits y un esquema de grupo "global8". El script de referencia (`tensix-bfp-gptq`) sugiere una pipeline de cuantizaci\u00f3n post-entrenamiento tipo GPTQ/BFP orientada a NPU. El modelo "piensa antes de responder", por lo que su inferencia incluye una fase de razonamiento interna (etiquetas think en el modelo original). No se ha publicado informaci\u00f3n sobre RLHF, DPO ni composici\u00f3n del dataset de entrenamiento en la informaci\u00f3n disponible.

## Capacidades
- Generaci\u00f3n de texto con fase de razonamiento previo a la respuesta (modo "pensar antes de contestar").
- Razonamiento multi-paso (inferido del modo de razonamiento; sin datos de benchmark que lo confirmen).
- Generaci\u00f3n de c\u00f3digo: no confirmado expl\u00edcitamente en la informaci\u00f3n disponible.
- Visi\u00f3n: no soportada (la variante contiene \u00faltamente la parte de texto; "no toma im\u00e1genes").
- Tool calling / function calling: no disponible en la informaci\u00f3n.
- Soporte de agentes: s\u00ed en la pr\u00e1ctica del flujo de quickstart (se propone un agente que lanza `aries-open-runtime`), pero no como capacidad del modelo en s\u00ed.
- Multiling\u00fce: no disponible (los idiomas no est\u00e1n listados).
- Ejecuci\u00f3n orientada a NPU Mobilint ARIES MLA100 mediante `aries-rt` (v0.4.1 o superior) y `aries-open-driver`.

## Casos de uso
- Inferencia sobre NPU ARIES: el pack est\u00e1 pensado para desplegar un LLM de 30B en una NPU MLA100 con 14,57 GiB de DRAM y 25,1 W en decodificaci\u00f3n, ideal para entornos con restricciones de consumo el\u00e9ctrico.
- Asistente de razonamiento offline: el modo de "pensar antes de contestar" permite resolver preguntas de varios pasos en entornos sin GPU, siempre que la latencia de 32,2 s al primer token sea aceptable.
- Evaluaci\u00f3n de cuantizaci\u00f3n W4W6A16: el repositorio incluye m\u00e9tricas KL frente al original FP32 (0,0441 en WikiText-2 y 0,0497 en chat) \u00fatiles para validar pipelines de cuantizaci\u00f3n en NPUs.
- Automatizaci\u00f3n de agentes de codificaci\u00f3n: el prompt de quickstart permite que un agente descargue el modelo y lo ejecute con `aries-rt`, encajando en flujos de CI con hardware NPU.
- Chat interactivo de baja concurrencia: con un throughput sostenido de 3,73 tok/s en decodificaci\u00f3n y 128 tokens de salida, sirve para prototipos de chat en local en una NPU dedicada.
- Plataformas edge o embebidas con presupuesto t\u00e9rmico: el consumo de 25,1 W lo hace apto para cajas compactas y despliegues en industria sin refrigeraci\u00f3n activa agresiva.

## Benchmarks y rendimiento
Se han publicado m\u00e9tricas de cuantizaci\u00f3n y velocidad, pero no benchmarks est\u00e1ndar (MMLU, HumanEval, GSM8K).

| M\u00e9trica | Valor |
|---|---|
| Archivo | `muse_glimmer15_30b_w4w6a16o16_global8.mxqpack` |
| Tama\u00f1o en disco | 18,39 GB |
| DRAM de NPU | 14,57 GiB |
| KL divergencia WikiText-2 / chat | 0,0441 / 0,0497 (sobre 256 tokens, frente a FP32) |
| Top-1 WikiText-2 / chat | 93,4% / 89,1% |
| Velocidad de decodificaci\u00f3n | 3,73 tok/s (128 tokens generados tras prompt de 128 tokens) |
| Tiempo al primer token | 32,2 s |
| Consumo en decodificaci\u00f3n | 25,1 W |

Nota: el prompt se procesa token a token, por lo que prompts largos encarecen la latencia de prefill.

## Requisitos de hardware
- NPU objetivo: Mobilint ARIES (MLA100), con 14,57 GiB de DRAM de NPU para el paquete W4W6A16.
- No cabe en GPU de consumo: el formato `.mxqpack` no es compatible con vLLM, llama.cpp, Ollama ni TGI.
- Despliegue \u00fanicamente mediante `aries-rt` (v0.4.1+) y `aries-open-driver`, en el runtime oficial de Xylolabs.
- Requisito de descarga: 18,4 GB de almacenamiento local.
- Rendimiento esperado en MLA100: 3,73 tok/s de decodificaci\u00f3n, 32,2 s hasta el primer token despu\u00e9s de un prompt de 128 tokens y 25,1 W en decodificaci\u00f3n.

## Comparativa con modelos similares

| Modelo | Par\u00e1metros | Contexto | Licencia | Hardware objetivo | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Mobilint-ARIES | 30B (W4W6A16) | No disponible | Apache 2.0 | NPU Mobilint ARIES (MLA100) | 0 descargas, 0 likes |
| meta-models/Muse-Glimmer-1.5-30B (base) | 30B | No disponible | Apache 2.0 (pol\u00edtica de uso) | GPU/NPU gen\u00e9rica | Repositorio original en Hugging Face |
| Alternativas de 30B cuantizadas (p. ej. familia Llama/Qwen) | No disponible en esta b\u00fasqueda | No disponible | Var\u00eda | GPU (GGUF, AWQ, GPTQ) | P\u00fablicas en Hugging Face |

No se dispone de datos en la informaci\u00f3n entregada para comparar rendimiento num\u00e9rico con modelos de la misma categor\u00eda.

## Limitaciones y advertencias
- El artefacto solo contiene la parte de texto: no admite entrada de im\u00e1genes, a diferencia del modelo base.
- El formato `.mxqpack` est\u00e1 atado a la NPU ARIES y al runtime de Mobilint; no es portable a GPU sin recuantizar.
- La latencia de prefill (token a token) puede ser prohibitiva en prompts largos; no se informa la longitud de contexto soportada.
- Los idiomas soportados no est\u00e1n listados, por lo que el multiling\u00fce no puede garantizarse.
- La cuantizaci\u00f3n W4W6A16 introduce una p\u00e9rdida medible: KL de 0,0441 en WikiText-2 y Top-1 del 89,1% en chat frente al original FP32.
- Riesgo de alucinaci\u00f3n no evaluado en la informaci\u00f3n proporcionada; el modo de razonamiento previo no elimina este riesgo.
- Licencia Apache 2.0 pero con la pol\u00edtica de uso del modelo original: revisar `USAGE_POLICY.md` antes de uso comercial.
- Proyecto comunitario independiente; no hay afiliaci\u00f3n ni respaldo de Mobilint, Inc. "Mobilint" y "ARIES" son marcas de Mobilint.
- Repositorio sin tracci\u00f3n (0 descargas, 0 likes) y con fecha de creaci\u00f3n reciente: sin validaci\u00f3n p\u00fablica de terceros.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Mobilint-ARIES
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B/tree/4bc2b4050e6e7ea0d989131dbe55d7eb5b1a72aa
- Gu\u00eda del Model Zoo: https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-mobilint-aries/
- Repositorio aries-open-suite: https://github.com/XylolabsInc/aries-open-suite
- Runtime aries-open-runtime: https://github.com/XylolabsInc/aries-open-runtime
- Driver aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- Repositorio de cuantizaci\u00f3n tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Archivos de referencia en el repo: `BENCHMARKS.md`, `accuracy-by-size.csv`, `MANIFEST`, `LICENSE`, `USAGE_POLICY.md`, `NOTICE`
