# Three34562020/ira-ncm-4b-v8

## Resumen

IRA v8 (identificador `Three34562020/ira-ncm-4b-v8`) es un paquete de investigacion experimental publicado por el usuario Three34562020 que implementa una arquitectura propia denominada Next-Concept Modeling (NCM), inspirada en el paper publico de HazyResearch pero sin ser su implementacion oficial. El repositorio contiene un tokenizador, un codec de Stage 1 (version 2), configuraciones y codigo de seguridad, pero no incluye los pesos del generador de Stage 2. El autor declara explicitamente que el generador de 4B "sigue sin entrenar" y que "aqui nada puede generar texto todavia".

El modelo esta disenado como un sistema de dos etapas: un codec que comprime texto en codigos discretos (Stage 1) y un generador de 4B parametros que operaria sobre esos codigos (Stage 2). Solo la primera etapa esta implementada y evaluada; la segunda es un esqueleto sin pesos publicados. El repositorio ocupa 0,9 GB y no es cargable con `AutoModel` ni con el pipeline `text-generation` estandar.

La relevancia actual es limitada: se trata de un artefacto de investigacion que documenta un enfoque alternativo a la tokenizacion clasica, con metricas de reconstruccion del codec verificadas sobre un conjunto de evaluacion congelado. No debe confundirse con un modelo de lenguaje funcional ni emplearse en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | NCM (Next-Concept Modeling), dos etapas: codec de Stage 1 + generador de Stage 2 (no entrenado); arquitectura personalizada |
| Parametros totales | 4B (generador Stage 2, sin pesos publicados); codec Stage 1: 38,8M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | ventana del codec: 512 tokens por ventana; contexto del generador: no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), hindi (hi); el autor menciona tambien hinglish en los datos |
| Licencia | `ira-v8-terms-pending` (propietaria, pendiente de definir; ver `LICENSE.md`) |
| Formato de pesos | safetensors (codec Stage 1: `stage1/ncm_codec_v2.safetensors`); pesos del generador: no disponibles |

## Arquitectura y entrenamiento

El sistema NCM se organiza en dos etapas. La Stage 1 es un codec de audio-a-codigos adaptado a texto que convierte secuencias de tokens en 14 niveles de codebooks de 4096 entradas cada uno, con longitudes de nivel [1, 32, 64, 96, 128, 160, 208, 256, 304, 368, 432, 512, 512, 512], lo que suma 3585 codigos por ventana de 512 tokens. El codec tiene 38,8M de parametros y se entreno durante 18.016 pasos con la receta version 2.1. Soporta entrada de longitud arbitraria mediante `encode_long` (troceado en ventanas) y un modo sin perdidas `encode_exact` que anade una lista de parches dispersos (3,20% de los tokens en el conjunto de test) para reconstruccion exacta.

La Stage 2 seria un generador de 4B parametros que operaria sobre los codigos del codec, pero el autor confirma que no esta entrenado y que no se publican pesos. El entrenamiento del generador requiere una GPU CUDA con capacidad BF16 y al menos 78 GiB de VRAM con optimizador AdamW de 8 bits; el autor advierte que no cabe en una T4 de 16 GB. Los datos de entrenamiento previstos incluyen Magicoder-OSS-Instruct-75K, codeparrot-clean, ultrachat_200k, empathetic_dialogues_llm, fineweb-2 y un dataset propio ingles-hindi-hinglish. No se documenta RLHF ni DPO.

## Capacidades

- El repositorio no incluye pesos del generador, por lo que no puede generar texto ni codigo.
- Stage 1 (codec) implementa codificacion y decodificacion de texto a codigos discretos y reconstruccion exacta con parches.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (generador sin entrenar).
- Capacidades multilingues: el codec y los datos cubren ingles, hindi e hinglish; el generador no esta operativo.
- Capacidad especial: modo sin perdidas `encode_exact` con lista de parches; marcador textual `<|god_image|>` sin codificador visual asociado (el sistema es solo texto).
- Incluye un modulo de seguridad `ira_affect.py` con `generate_safe_response` que filtra texto de crisis y sanea tokens reservados.

## Casos de uso

- Investigacion sobre tokenizacion alternativa: el codec de Stage 1 puede estudiarse como sustituto de tokenizadores BPE en experimentos de compresion de texto a codigos discretos, comparando tasas de reconstruccion exacta por longitud de segmento.
- Reconstruccion sin perdidas de texto: `encode_exact` permite almacenar y recuperar secuencias de hasta 512 tokens con fidelidad exacta, util en pipelines de compresion o deduplicacion de corpus.
- Analisis de representaciones discretas: los 14 niveles jerarquicos del codec permiten estudiar como se distribuye la informacion entre niveles (accuracy por primeros k niveles: 0,0522 con 1 nivel, 0,6168 con 8, 0,982 con 14).
- Docencia y reproduccion de papers: el paquete incluye configuraciones y scripts de evaluacion (`ira_ncm_eval_cell.py`) que permiten reproducir las metricas declaradas sobre un conjunto congelado.
- Base para entrenamiento futuro de un generador NCM: quien disponga de una GPU de 78-80 GiB puede reanudar la Stage 2 desde la carpeta de checkpoint, aunque no se garantiza que quepa en todas las GPU de ese rango.
- Evaluacion de modulos de seguridad conversacional: `ira_affect.py` puede probarse de forma aislada (autotest offline con `python ira_affect.py`) como filtro de texto de crisis en ingles, hinglish y hindi devanagari.
- No es adecuado para atencion al cliente, generacion de codigo en produccion ni ninguna tarea generativa, porque no existen pesos del generador.

## Benchmarks y rendimiento

Metricas del codec de Stage 1 (version 2) sobre conjunto de test congelado y hasheado, segun la model card:

| Metrica | Valor |
|---|---|
| Precision de token (test) | 0,9820 |
| Ventanas exactas de 512 tokens | 0,0404 |
| Segmentos exactos de 64 tokens | 0,4578 |
| Segmentos exactos de 128 tokens | 0,2640 |
| Segmentos exactos de 256 tokens | 0,1276 |
| Documentos cortos 33-64 tokens (precision / exacto) | 0,995 / 0,809 |
| Documentos 65-128 tokens (precision / exacto) | 0,996 / 0,688 |
| Documentos 129-256 tokens (precision / exacto) | 0,993 / 0,465 |
| Documentos 257-512 tokens (precision / exacto) | 0,985 / 0,070 |
| Precision con primeros k niveles (k=1/2/3/4/6/8/10/12/13/14) | 0,0522 / 0,0987 / 0,142 / 0,2008 / 0,3678 / 0,6168 / 0,8629 / 0,9557 / 0,9735 / 0,982 |
| Tasa de parches en modo sin perdidas | 3,20% de tokens |

No se han publicado resultados de benchmarks de generacion (MMLU, HumanEval, GSM8K) porque el generador de Stage 2 no esta entrenado. El autor indica que las cifras deben citarse desde `eval_report.json` y no desde la model card.

## Requisitos de hardware

- VRAM para inferencia: no aplica, no hay pesos del generador; el codec de Stage 1 (38,8M) cabe en cualquier GPU consumer.
- VRAM para entrenamiento de Stage 2: al menos 78 GiB, con GPU compatible con BF16 y AdamW de 8 bits.
- GPU recomendadas para Stage 2: A100 80 GB, H100 80 GB; el autor advierte que el umbral de 78-80 GiB es una proteccion, no una garantia.
- GPU consumer: el codec Stage 1 funciona en cualquier GPU consumer; el generador de 4B no cabe en una T4 de 16 GB segun el autor.
- Opciones de despliegue: no disponible para el generador (no es cargable con `AutoModel`); el codec se carga mediante `huggingface_hub` y un script propio (`stage1/ira_ncm_codec_v2.py`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (codecs de texto a codigos discretos con generador NCM de 4B), y el generador no esta operativo para comparar rendimiento.

## Limitaciones y advertencias

- Artefacto de investigacion: el generador de Stage 2 esta inicializado aleatoriamente y no entrenado; no es un asistente capaz.
- No es cargable con `AutoModel` ni con el pipeline `text-generation` estandar.
- El autor declara que no hereda los resultados de benchmarks del paper original de NCM ni es la implementacion oficial de HazyResearch.
- El filtro de crisis es basado en palabras clave y expresiones regulares (ingles, hinglish, hindi devanagari); falla ante parafrasis y errores ortograficos.
- Los numeros de lineas de ayuda son de India con un respaldo internacional corto; deben reverificarse antes de cualquier despliegue.
- La unica comprobacion en la salida es la regla de no diagnostico.
- Licencia pendiente (`ira-v8-terms-pending`): no se permite uso comercial hasta que el propietario defina los terminos; los datasets de terceros tienen sus propias licencias que deben revisarse antes de distribuir pesos entrenados.
- El repositorio `ira-50m-v5` ya no es accesible desde la cuenta; no debe descargarse nada de el.
- El marcador `<|god_image|>` es solo texto; no hay codificador CLIP ni de pixeles, y los ejemplos de imagen no se usan para entrenamiento.
- El antiguo `ira_runtime.py` no es compatible con este generador.
- Riesgo de alucinacion: no evaluable al no existir generador entrenado.

## Enlaces

- Hugging Face: https://huggingface.co/Three34562020/ira-ncm-4b-v8
- Licencia (referenciada en la model card): `LICENSE.md` dentro del repositorio
- Script del codec Stage 1: `stage1/ira_ncm_codec_v2.py`
- Configuracion Stage 1: `stage1/stage1_config.json`
- Pesos del codec: `stage1/ncm_codec_v2.safetensors`
- Script de evaluacion: `ira_ncm_eval_cell.py`
- Modulo de seguridad: `ira_affect.py`
- Paper de referencia NCM (HazyResearch): no disponible en la informacion proporcionada
- Repositorio oficial de HazyResearch: no disponible en la informacion proporcionada
