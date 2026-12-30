# zenlm/zen-family

## Resumen

Zen es una familia de modelos de lenguaje desarrollada por Hanzo AI, Inc. (San Francisco) junto con la fundacion Zoo Labs Foundation (501(c)(3)), publicada bajo el identificador `zenlm/zen-family`. El repositorio actua como indice canonico de ocho generaciones (Zen 1 a Zen 8) de pesos publicados bajo el espacio `zenlm/*`, con variantes que van desde 0,8B hasta 80B-A3B, incluyendo configuraciones densas y un modelo con arquitectura de mezcla de expertos (MoE).

La propuesta diferencial de la familia es un sistema de certificacion propio denominado `hanzo-gate`, con 12 puertas de evaluacion verificables mediante ficheros `eval_receipts/*.json` presentes en la rama `main` de cada repositorio. El propio autor declara que actualmente ninguno de los repositorios alcanza el sello completo `12/12` y que el entrenamiento activo en BF16 de 16 bits, el gating nativo dual-format y la investigacion federada publica de Zen 8 estan en curso sobre un cluster de 4 GPU.

Es relevante ahora porque documenta de forma inusualmente transparente el estado real de cada release (PASS, FAIL y puertas abiertas), lo que permite a desarrolladores e investigadores evaluar rapidamente que generacion esta lista para produccion y cual sigue en fase de certificacion. La licencia es Apache 2.0 y los formatos publicados son heterogeneos: MLX en 4 y 8 bits, NVFP4, BF16, GGUF y AFQ-8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia de modelos densos en su mayoria; Zen 4 y Zen 7 con arquitectura MoE, sufijo A3B) |
| Parametros totales | Variable por generacion: 0,8B (Zen 6 Nano), 2B, 4B, 7B (Zen 1, Zen 2), 8B (Zen 3), 9B (Zen 5, Zen 6 Nano 9B), 27B (Zen 6), 35B (Zen 7 35B-A3B), 80B (Zen 4 80B-A3B) |
| Parametros activos | 3B activos en Zen 4 (80B-A3B) y Zen 7 (35B-A3B); no disponible para el resto |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | MLX 4-bit, MLX 8-bit, NVFP4, BF16, AFQ-8, PTQ1_0 (GGUF), GGUF (shells documentales sin pesos) |
| Idiomas soportados | Ingles (en), chino (zh), multilingue |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX, safetensors (NVFP4/BF16), GGUF |

## Arquitectura y entrenamiento

La familia Zen abarca ocho generaciones sin releases fraccionadas ni variantes "Flash": Zen 1 (7B, MLX 4-bit), Zen 2 (7B, MLX 4-bit), Zen 3 (8B, MLX 8-bit), Zen 4 (80B-A3B, MLX 4-bit / AFQ-8), Zen 5 (9B, MLX 4-bit), Zen 6 (0,8B, 2B, 4B, 9B en MLX y 27B en NVFP4/MLX/GGUF `PTQ1_0`) y Zen 7 (35B-A3B en BF16, NVFP4 y MLX 4-bit). Las generaciones Zen 4 y Zen 7 emplean un esquema de mezcla de expertos con 3B parametros activos, mientras que el resto de la linea se publica como modelos densos de 7B a 27B.

El autor indica que el entrenamiento activo en BF16 de 16 bits, el gating nativo dual-format y la investigacion federada publica de Zen 8 estan en curso sobre un cluster de 4 GPU. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La innovacion tecnica mas destacable es el sistema de certificacion `hanzo-gate` con 12 puertas, cuyo recuento se publica por repositorio junto al commit verificado de la rama `main` (por ejemplo, Zen 1 con 7 PASS / 0 FAIL / 5 OPEN y Zen 5 con 6 PASS / 2 FAIL / 4 OPEN).

## Capacidades

- Generacion de texto en ingles, chino y modo multilingue.
- Razonamiento matematico: la puerta G6 reporta GSM8K entre 50,0 % (Zen 6 Nano 0.8B) y 92,5 % (Zen 2, Zen 3, Zen 5).
- Generacion de codigo: HumanEval reportado entre 37,5 % (Zen 6 Nano 0.8B) y 90,0 % (Zen 2, Zen 3).
- Conocimiento general: MMLU reportado entre 53,3 % (Zen 6 Nano 0.8B) y 86,7 % (Zen 5).
- Soporte de tool calling: la puerta G6 incluye metrica MCP, con valores de 83,3 % a 100,0 % en las generaciones verificadas.
- Soporte de agentes y razonamiento multi-paso: asociado a las puertas G7 y G8, superadas en Zen 1, Zen 2, Zen 3 y Zen 5.
- Evaluacion de seguridad y sesgos: puertas G5 (benigno/harm) y G11 (factual y coding), con resultados documentados.
- Arnes de evaluacion reproducible: receipts `eval_receipts/*.json` verificables por digest en la rama `main`.

## Casos de uso

- Despliegue local en Apple Silicon: las variantes MLX 4-bit y 8-bit de Zen 1, Zen 2, Zen 3 y Zen 5 estan disenadas para ejecutarse en chips de la serie M mediante el runtime MLX, lo que permite inferencia local sin GPU dedicada.
- Codigo asistido en produccion: Zen 2 y Zen 3 reportan HumanEval de 90,0 % y soporte MCP de 100,0 %, adecuados para integracion en pipelines de CI/CD con function calling.
- Atencion al cliente multilingue: el soporte de ingles, chino y modo multilingue permite gestionar conversaciones en entornos bilingues, aunque la longitud de contexto no esta publicada.
- Razonamiento matematico automatizado: Zen 5 (GSM8K 92,5 %) y Zen 2/3 (GSM8K 92,5 %) son candidatos para resolucion de problemas aritmeticos y tutoria educativa.
- Evaluacion y auditoria de modelos: el esquema `hanzo-gate` con receipts verificables permite integrar la familia en procesos de compliance interno y comparacion objetiva entre generaciones.
- Prototipado en dispositivos de borde: Zen 6 Nano 0.8B (MLX 8-bit) cubre escenarios con presupuesto de memoria minimo, con GSM8K de 50,0 % y MMLU de 53,3 % como referencia de calidad.
- Infraestructura de servidores de gran escala: Zen 4 (80B-A3B) y Zen 7 (35B-A3B) con 3B parametros activos reducen el coste computacional por token en despliegues con alta concurrencia, aunque su certificacion de 12 puertas esta pendiente.

## Benchmarks y rendimiento

Resultados de las puertas verificadas (G6) publicados en el ledger del autor:

| Modelo | GSM8K | HumanEval | MMLU | MCP | Estado de gating |
|---|---|---|---|---|---|
| Zen 1 (7B) | 85,0 % | 77,5 % | 80,0 % | 91,7 % | 7 PASS / 0 FAIL / 5 OPEN |
| Zen 2 (7B) | 92,5 % | 90,0 % | 71,7 % | 100,0 % | 6 PASS / 2 FAIL / 4 OPEN |
| Zen 3 (8B) | 92,5 % | 90,0 % | 61,7 % | 100,0 % | 5 PASS / 2 FAIL / 5 OPEN |
| Zen 5 (9B) | 92,5 % | 90,0 % | 86,7 % | 83,3 % | 6 PASS / 2 FAIL / 4 OPEN |
| Zen 6 Nano 0.8B | 50,0 % | 37,5 % | 53,3 % | 91,7 % | 5 PASS / 5 FAIL / 2 OPEN |
| Zen 4 (80B-A3B) | no disponible | no disponible | no disponible | no disponible | 0 PASS / 0 FAIL / 12 OPEN |
| Zen 6 27B | no disponible | no disponible | no disponible | no disponible | Sin certificar |
| Zen 7 (35B-A3B) | no disponible | no disponible | no disponible | no disponible | Sin certificar |

Otros datos de puertas: G3 con 50/55 a 52/55 en Zen 1, Zen 2 y Zen 3; G4 con 14/14 en Zen 1, Zen 2, Zen 3 y Zen 5; G5 con 30/30 benigno y 22/22 harm en Zen 1 y Zen 5; G2 con 788/803 en Zen 2 y 795/803 en Zen 6 Nano 0.8B. En Zen 6 Nano 0.8B, G7 falla con el ejemplo aritmetico `37*41=1523`, G9 con -4,74 pp y G11 con 9/15 factual y 2/12 coding.

## Requisitos de hardware

- Los requisitos de VRAM no estan publicados en la informacion disponible; el autor advierte explicitamente que no deben inferirse del recuento de parametros (sin verificar) ni del tamano del repositorio (16,4 GB).
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no disponible de forma explicita; las variantes MLX 4-bit y 8-bit estan orientadas a hardware Apple Silicon, y Zen 6 Nano 0.8B es la unica variante con tamano compatible con portatiles de gama media.
- Opciones de despliegue: runtime MLX (formatos MLX 4-bit y 8-bit), llama.cpp o ecosistema GGUF para Zen 6 GGUF (`PTQ1_0`), y despliegue en BF16/NVFP4 en GPU de datacenter para Zen 7. Los repositorios `zen5-mini-gguf`, `zen5-coder-gguf` y `zen5-pro-gguf` son shells de documentacion de 0 GB sin pesos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zen 1 (7B) | 7B | no disponible | GSM8K 85,0 % / HE 77,5 % / MMLU 80,0 % | Apache 2.0 | Publico, MLX 4-bit |
| Zen 5 (9B) | 9B | no disponible | GSM8K 92,5 % / HE 90,0 % / MMLU 86,7 % | Apache 2.0 | Publico, MLX 4-bit |
| Zen 4 (80B-A3B) | 80B / 3B activos | no disponible | no disponible | Apache 2.0 | Publico, 9 shards, 45,23 GB |
| Zen 7 (35B-A3B) | 35B / 3B activos | no disponible | no disponible | Apache 2.0 | Publico, BF16/NVFP4/MLX |

No se dispone de modelos comparables externos en la informacion proporcionada para contrastar frente a la familia Zen; los datos de esta tabla provienen exclusivamente del ledger del autor.

## Limitaciones y advertencias

- Ninguno de los repositorios alcanza el sello de certificacion completo `12/12` de `hanzo-gate`; el autor lo declara explicitamente.
- Zen 4, Zen 6 (2B, 4B, 9B, 27B) y Zen 7 figuran como sin certificar o en gating, por lo que no hay resultados de benchmarks publicados para ellos.
- Zen 2 y Zen 3 fallan la puerta G2 (788/803 y 803 de referencia) y la puerta G5; Zen 3 registra 3 fugas de boilerplate en la puerta de seguridad.
- Zen 5 falla la puerta G11 con 10/12 en coding y 15/15 en factual; la puerta G3 obtiene 51/55.
- Zen 6 Nano 0.8B falla cinco puertas, incluyendo sesgos (G9, -4,74 pp), factual y coding (G11, 9/15 y 2/12) y aritmetica (G7).
- Los repositorios `zen5-mini-gguf`, `zen5-coder-gguf` y `zen5-pro-gguf` ocupan 0 GB y no contienen pesos: son shells de documentacion o especificacion pendiente.
- No se publican la longitud de contexto ni los requisitos de hardware, lo que impide estimar latencia, coste de despliegue o capacidad de conversaciones largas.
- Riesgo de alucinacion: no se han publicado evaluaciones especificas de tasas de alucinacion; las puertas G11 y G9 sugieren problemas en fidelidad factual y sesgos en las generaciones mas pequenas.
- La documentacion esta orientada a un publico tecnico y depende de enlaces a hanzo.ai y papers.hanzo.ai que contienen el resto de resultados; sin acceso a ellos no es posible verificar los datos con independencia del autor.
- La licencia Apache 2.0 permite uso comercial, pero la ausencia de certificacion completa implica que el estado de produccion debe validarse por cuenta del usuario.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zenlm/zen-family
- Colecciones: https://huggingface.co/zenlm/collections
- Zen 1: https://huggingface.co/zenlm/zen1
- Zen 2: https://huggingface.co/zenlm/zen2
- Zen 3: https://huggingface.co/zenlm/zen3
- Zen 4: https://huggingface.co/zenlm/zen4
- Zen 5: https://huggingface.co/zenlm/zen5
- Zen 5 GGUF shells: https://huggingface.co/zenlm/zen5-mini-gguf · https://huggingface.co/zenlm/zen5-coder-gguf · https://huggingface.co/zenlm/zen5-pro-gguf
- Zen 6 Nano: https://huggingface.co/zenlm/zen6-nano-mlx · https://huggingface.co/zenlm/zen6-nano-2b-mlx · https://huggingface.co/zenlm/zen6-nano-4b-mlx · https://huggingface.co/zenlm/zen6-nano-9b-mlx
- Zen 6 27B: https://huggingface.co/zenlm/zen6 · https://huggingface.co/zenlm/zen6-mlx · https://huggingface.co/zenlm/zen6-gguf
- Zen 7 35B-A3B: https://huggingface.co/zenlm/zen7-35b-a3b · https://huggingface.co/zenlm/zen7-35b-a3b-nvfp4 · https://huggingface.co/zenlm/zen7-35b-a3b-mlx-4bit
- Web del proyecto: https://zenlm.io
- Catalogo: https://zenlm.io/models
- Benchmarks: https://hanzo.ai/benchmarks
- Papers: https://papers.hanzo.ai
- Zoo Network: https://zoo.network
- Organizacion: https://hanzo.ai
- Fundacion: https://zoo.ngo
