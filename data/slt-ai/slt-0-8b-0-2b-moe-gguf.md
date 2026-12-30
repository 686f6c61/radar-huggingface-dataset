# SLT-AI/SLT-0.8B-0.2B-MOE-GGUF

## Resumen

SLT-0.8B-0.2B-MOE-GGUF es la distribucion en formato GGUF del modelo MoE SLT-AI/SLT-0.8B-0.2B-MOE-safetensors, publicado por SLT-AI. Se trata de un modelo de generacion de texto con arquitectura PhiMoE de aproximadamente 0,8 mil millones de parametros totales y 0,2 mil millones de parametros activos, con 4 capas, dimension oculta de 2048 y atencion GQA con 16 cabezas de consulta y 4 de clave/valor, ademas de 2 de 8 expertos activados por token. Los idiomas principales son ruso e ingles.

El repositorio ofrece cuantizaciones desde IQ1_S hasta Q8_0 generadas con matriz de importancia (imatrix) sobre un corpus de calibracion ampliado, ademas de F16, BF16 y F32. Su relevancia tecnica radica en dos detalles: la implementacion de PhiMoE en llama.cpp no era equivalente a la de transformers (RMSNorm frente a LayerNorm con bias, softmax con normalizacion top-2 frente a sparsemixer, y escala RoPE `attn_factor`), por lo que el autor distribuye un parche necesario para obtener resultados coherentes.

La revision de pesos es `f85ba529` (30.12.2026) y la licencia es Apache 2.0, lo que permite uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE PhiMoE (transformer disperso), 4 capas, hidden 2048, GQA 16/4 |
| Parametros totales | ~0,8 mil millones (aprox.; recuento sin verificar) |
| Parametros activos | ~0,2 mil millones (2 de 8 expertos por token) |
| Longitud de contexto | no disponible (la perplejidad se midio con contexto de 512) |
| Tipos de cuantizacion | IQ1_S, IQ1_M, TQ1_0, TQ2_0, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, IQ3_S, IQ3_M, Q3_K_S, Q3_K_M (y superiores hasta Q8_0), con imatrix; F32, BF16 y F16 sin cuantizar |
| Idiomas soportados | Ruso e ingles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un MoE de tipo PhiMoE con 4 capas, dimension oculta de 2048 y atencion por grupos (GQA) con 16 cabezas de consulta y 4 de clave/valor. Activa 2 de 8 expertos por token, lo que da unos 0,8 B de parametros totales y unos 0,2 B activos. En el GGUF se aplica un `attn_factor` de 1.243163 en los metadatos, coherente con el `short_mscale = long_mscale = 1.243163` del config del modelo, en lugar del valor 1.190238 que el conversor stock calculaba con longrope.

Los datos de entrenamiento (numero de tokens, composicion del corpus, uso de RLHF o DPO) no estan disponibles en la informacion proporcionada. Las cuantizaciones se generaron con imatrix calculada sobre un corpus de calibracion ampliado, y la perplejidad se evaluo sobre articulos del texto ruso de Wikipedia excluidos de la calibracion, con contexto de 512. La conversacion usa un formato de chat propio con marcadores de usuario, fin de turno (`<|end|>`, id 32007) y asistente.

## Capacidades

- Generacion de texto conversacional en ruso e ingles.
- Formato de chat con turnos de usuario y asistente (pipeline `text-generation`, etiqueta `conversational`).
- Inferencia local eficiente por la combinacion de MoE con 0,2 B activos y cuantizaciones de bajo bit.
- Compatibilidad con llama.cpp previa aplicacion del parche distribuido.
- Capacidades de razonamiento, codigo, matematicas, tool calling, uso de agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Chat local en ruso con recursos muy limitados: con Q4_K_M (516 MiB) o IQ4_XS (439 MiB) el modelo se ejecuta en memoria RAM de un portatil o en una CPU moderna sin GPU; su ventana activa de 0,2 B parametros reduce el coste por token frente a un modelo denso equivalente.
- Asistentes de escritorio y aplicaciones de linea de comandos integradas con llama.cpp: al usar el formato de chat documentado y un unico archivo GGUF, se distribuye como binario portable sin servidor de inferencia.
- Prototipado de pipelines RAG bilingues ruso-ingles: el modelo como generador de respuestas cortas a partir de contexto recuperado, con cuantizacion Q4_K_M como compromiso de tamano y calidad (PPL 516 MiB, delta moderado frente a F16).
- Despliegue en entornos con memoria restringida (edge, contenedores pequenos, emulacion en Raspberry Pi): las variantes IQ1_S e IQ2_M ocupan entre 274 MiB y 333 MiB, al precio de mayor perplejidad (45,52 en IQ1_S frente a 33,66 en F16).
- Investigacion sobre cuantizacion y MoE: el repositorio publica perplejidad rusa y bits por peso para multiples formatos, lo que sirve como catalogo comparativo de perdida de calidad en cuantizacion imatrix.
- Base de partida para fine-tuning ligero: las variantes F16, BF16 y F32 se ofrecen explicitamente para reconversion o entrenamiento posterior, y la licencia Apache 2.0 no restringe el uso comercial.

## Benchmarks y rendimiento

Unica metrica publicada: perplejidad (`llama-perplexity`, compilacion parcheada) sobre texto ruso de Wikipedia ajeno a la calibracion, contexto 512.

| Variante | Bits/peso | Tamano | PPL (ru) | Delta vs F16 |
|---|---:|---:|---:|---:|
| F32 | 32,01 | 3062,3 MiB | 33,65 ± 0,70 | -0,01 |
| BF16 | 16,01 | 1531,8 MiB | 33,67 ± 0,70 | +0,01 |
| F16 | 16,01 | 1531,8 MiB | 33,66 ± 0,70 | 0,00 |
| IQ1_S | 2,87 | 274,1 MiB | 45,52 ± 0,91 | +11,86 |
| TQ1_0 | 3,14 | 300,0 MiB | 1311,38 ± 20,29 | +1277,73 |
| TQ2_0 | 3,35 | 320,3 MiB | 1313,47 ± 20,30 | +1279,81 |
| IQ2_M | 3,48 | 332,5 MiB | 36,06 ± 0,74 | +2,40 |
| Q3_K_M | 4,34 | 415,3 MiB | 34,36 | no indicado |

No se han publicado resultados de benchmarks tipo MMLU, HumanEval o GSM8K en la informacion disponible. Las variantes TQ1_0 y TQ2_0 se descartan expresamente por el autor (perplejidad del orden de 1300, "basura").

## Requisitos de hardware

- VRAM/RAM: el peso en cuantizacion Q4_K_M son 516 MiB e IQ4_XS 439 MiB; IQ2_M 332,5 MiB; IQ1_S 274,1 MiB; F16/BF16 1531,8 MiB; F32 3062,3 MiB. Hay que sumar la cache KV, que depende del contexto y no esta cuantificada en los datos ofrecidos.
- Cabe en cualquier GPU de consumo: desde tarjetas de 4 GB o incluso iGPU/CPU, y con margen amplio en RTX 3060, 4060, 4090, A100 o H100.
- Despliegue: llama.cpp (obligatorio compilarlo con el parche `slt-phimoe-llama.cpp.patch`; un llama.cpp stock produce logits incorrectos y texto incoherente). No hay datos de soporte en vLLM, TGI u Ollama en la informacion disponible.
- Ejecucion en CPU: viable por el tamano reducido; `llama-cli` con `-st` y el prompt de chat es el flujo documentado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|---|
| SLT-0.8B-0.2B-MOE | ~0,8 B (MoE) | ~0,2 B | no disponible | ru, en | Apache 2.0 | Requiere llama.cpp parcheado |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados en la informacion proporcionada |

No se dispone de datos de modelos comparables verificados en la documentacion consultada, por lo que no se incluyen cifras.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la informacion proporcionada; al entrenar principalmente con datos rusos e ingleses, es previsible un rendimiento pobre fuera de esos dos idiomas.
- Riesgo de alucinacion: no se han publicado evaluaciones de factualidad; los modelos de este tamano tienden a generar contenido inventado en preguntas abiertas.
- Contexto: la longitud maxima de contexto no se declara; la evaluacion se hizo a 512 tokens, por lo que ventanas mayores no estan verificadas.
- Compatibilidad de inferencia: con llama.cpp stock el modelo produce texto incoherente por tres discrepancias (RMSNorm frente a LayerNorm con bias, routing top-2 softmax frente a sparsemixer, y `attn_factor`). Es imprescindible aplicar el parche y usar el GGUF con el metadato `attn_factor = 1.243163`.
- Cuantizaciones: TQ1_0 y TQ2_0 son inutilizables; IQ1_S pierde 11,86 puntos de PPL y no deberia emplearse salvo por limites estrictos de memoria.
- Licencia: Apache 2.0 permite uso comercial y modificaciones; no se indica ninguna restriccion adicional.
- Recuento de parametros sin verificar segun la propia metainformacion del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-GGUF
- Modelo base (safetensors): https://huggingface.co/SLT-AI/SLT-0.8B-0.2B-MOE-safetensors
- Parche de llama.cpp incluido en el repo: `slt-phimoe-llama.cpp.patch`
- Paper, blog o demo adicionales: no disponibles en la informacion proporcionada.
