# superbolt-labs/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-GGUF

## Resumen

Repositorio de cuantizaciones GGUF del modelo NVIDIA Nemotron 3.5 Bolt E4B (BF16) publicado por superbolt-labs, un tercero especializado en cuantización. El modelo original lo desarrolla NVIDIA y emplea una arquitectura híbrida Mamba-Transformer de 42 capas con 7.518.069.290 parámetros en pesos completos según los metadatos del Hub. Las cuantizaciones están pensadas para ejecutarse con llama.cpp en hardware de consumo y servidores modestos.

El valor diferencial de esta publicación es la metodología de cuantización: matrices de importancia guiadas por sensibilidad calibradas sobre cinco dominios disjuntos (matemáticas, código, uso de herramientas y dos dominios adicionales no detallados), con verificación de la divergencia KL en FP64 exacta frente a la referencia BF16. El autor publica la escalera completa de cuantizaciones con sus métricas medidas (KLD medio, coincidencia Top-1 %, capacidad KV disponible) y aplica una puerta de calidad de 0,20 nats de KLD que excluye explícitamente las variantes de 3 y 2 bits.

Es relevante ahora porque permite desplegar un modelo híbrido de NVIDIA con ventana de contexto nativa de 64K y capa de atención completa solo en 7 de las 42 capas, lo que reduce drásticamente el coste del KV cache, en formatos de 5,6 a 8,0 GiB. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que debe tratarse como una publicación reciente sin validación comunitaria todavía.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-Transformer, 42 capas (7 de atención global completa y 35 de ventana deslizante con w=512) |
| Parametros totales | 7.518.069.290 (según metadatos del Hub) |
| Parametros activos | No disponible (no consta que sea MoE en la información proporcionada) |
| Longitud de contexto | 64K nativo por petición; el total agrupado de KV varía según la cuantización y la memoria disponible |
| Tipos de cuantizacion | SB-Q8_0, SB-Q6_K_XL, SB-Q5_K_XL, SB-Q4_K_XL, SB-IQ4_XS (formatos GGUF con imatrix) |
| Idiomas soportados | No disponible |
| Licencia | other |
| Formato de pesos | GGUF (llama.cpp); modelo base en BF16 |

Detalle de la escalera de cuantizaciones publicada:

| Fichero GGUF | Tamano | KLD medio | Top-1% | Math KLD | Coding KLD | Tool-Use KLD |
|---|---:|---:|---:|---:|---:|---:|
| `NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-SB-Q8_0.gguf` | 8.04 GiB | 0.0046 | 98.34% | 0.0031 | 0.0021 | 0.0020 |
| `NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-SB-Q6_K_XL.gguf` | 6.75 GiB | 0.0078 | 97.53% | 0.0044 | 0.0039 | 0.0046 |
| `NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-SB-Q5_K_XL.gguf` | 6.21 GiB | 0.0190 | 96.00% | 0.0099 | 0.0135 | 0.0107 |
| `NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-SB-Q4_K_XL.gguf` | 5.86 GiB | 0.0453 | 93.76% | 0.0285 | 0.0302 | 0.0356 |
| `NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-SB-IQ4_XS.gguf` | 5.62 GiB | 0.0661 | 92.25% | 0.0409 | 0.0456 | 0.0515 |

## Arquitectura y entrenamiento

El modelo base es NVIDIA Nemotron 3.5 Bolt E4B, una arquitectura híbrida Mamba-Transformer de 42 capas. La atención se distribuye de forma asimétrica: únicamente 7 capas emplean atención global completa, mientras que las 35 restantes usan ventana deslizante limitada a 512 tokens. Este diseño reduce el crecimiento del KV cache con la longitud de contexto. Según las notas del repositorio, el coste de KV es de 14,88 KiB por token en Q8_0, 28,00 KiB por token en BF16 y 7,88 KiB por token en Q4_0.

En cuanto al entrenamiento del modelo original, la información disponible no detalla el número de tokens, la composición del dataset ni si hubo etapas de RLHF o DPO: no disponible. Sí se documenta el proceso de cuantización: matrices de importancia imatrix calibradas con cinco dominios disjuntos, cuantización guiada por sensibilidad ("SuperBolt Dynamic") y verificación mediante divergencia KL en FP64 exacta frente a la referencia BF16. Las variantes por debajo de 4 bits efectivos (SB-Q3_K_XL con 0,4766 nats, SB-IQ3_XXS con 0,2636 nats, SB-Q2_K_XL con 0,5075 nats, SB-IQ2_XXS con 1,4076 nats y SB-IQ1_M con 2,0138 nats) superaron la puerta de 0,20 nats y fueron excluidas voluntariamente de la publicación.

## Capacidades

- Generación de texto conversacional en formato de instrucciones (pipeline `text-generation`, etiqueta `conversational`).
- Razonamiento matemático: el autor mide explícitamente KLD del dominio de matemáticas en cada cuantización.
- Generación de código: dominio de código medido con KLD específico, con valores de 0,0021 en Q8_0 y 0,0302 en Q4_K_XL.
- Uso de herramientas (tool calling): dominio de tool-use medido con KLD específico (0,0020 en Q8_0, 0,0356 en Q4_K_XL).
- Compatibilidad con plantillas de chat estilo Jinja (`--jinja` en el ejemplo de llama.cpp) y con endpoints compatibles (`endpoints_compatible` en los tags del Hub).
- Contexto nativo de 64K por petición; el pooling de KV permite más capacidad total en despliegues concurrentes.
- Capacidades multilingües: no disponible.

## Casos de uso

- Asistente local en estación de trabajo: con el GGUF Q4_K_XL (5,86 GiB) el modelo cabe en una GPU de consumo con 8-12 GB de VRAM y ofrece 64K de contexto nativo, suficiente para asistencia de código y consultas sobre ficheros de proyecto sin salir de la máquina.
- Servicio de chat multi-turno autoalojado: las 35 capas de ventana deslizante capping a 512 tokens limitan el coste de KV; con KV en Q8_0 (14,88 KiB/token) se puede mantener una ventana de 64K por sesión y decenas de sesiones concurrentes en un servidor de 32 GB.
- Enrutado y agentes con tool calling: el modelo está calibrado específicamente sobre el dominio de uso de herramientas y la cuantización Q5_K_XL conserva un KLD de tool-use de 0,0107 nats, por lo que es adecuado para agentes que invocan APIs y encadenan varios pasos.
- Asistente de matemáticas y resolución de problemas: la divergencia de matemáticas está medida y acotada (0,0099 nats en Q5_K_XL), lo que permite usar la cuantización en demostraciones y ejercicios con una degradación controlada respecto al BF16.
- Generación y revisión de código en pipelines de CI/CD: el GGUF Q6_K_XL (6,75 GiB, 97,53% de coincidencia Top-1) mantiene un KLD de código de 0,0039 nats y puede servirse con llama-server expuesto como endpoint HTTP compatible con clientes de chat.
- Despliegue en portátiles con 16 GB de memoria unificada: la variante Q4_K_XL deja 8,8 GiB de memoria libre para KV, lo que equivale a unos 606K tokens de capacidad agrupada en Q8_0, útil para procesar documentos largos por lotes.
- Evaluación reproducibilidad de cuantizaciones: los ficheros `model.imatrix.gguf`, `gguf_5domain_kld.json` y `SHA256SUMS.txt` permiten verificar integridad y reproducir las métricas en un entorno propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. El autor publica únicamente métricas de fidelidad de cuantización (KLD y coincidencia Top-1) frente al modelo base BF16:

| Cuantizacion | KLD medio (nats) | Top-1 % | KLD math | KLD coding | KLD tool-use |
|---|---:|---:|---:|---:|---:|
| SB-Q8_0 | 0.0046 | 98.34% | 0.0031 | 0.0021 | 0.0020 |
| SB-Q6_K_XL | 0.0078 | 97.53% | 0.0044 | 0.0039 | 0.0046 |
| SB-Q5_K_XL | 0.0190 | 96.00% | 0.0099 | 0.0135 | 0.0107 |
| SB-Q4_K_XL | 0.0453 | 93.76% | 0.0285 | 0.0302 | 0.0356 |
| SB-IQ4_XS | 0.0661 | 92.25% | 0.0409 | 0.0456 | 0.0515 |

Capacidad de KV declarada por el autor (16G / 32G en Q8_0): Q8_0 455K/1,58M tokens; Q6_K_XL 544K/1,67M; Q5_K_XL 582K/1,71M; Q4_K_XL 606K/1,73M; IQ4_XS 622K/1,75M. Estas cifras corresponden a capacidad agrupada de KV entre flujos concurrentes, no a una ventana única: el límite nativo por petición es de 64K.

## Requisitos de hardware

- VRAM estimada para inferencia: entre 5,6 GiB (IQ4_XS) y 8,0 GiB (Q8_0) para los pesos, más KV cache. Con KV en Q8_0 el coste es de 14,88 KiB por token; con BF16, 28,00 KiB por token; con Q4_0, 7,88 KiB por token.
- GPUs recomendadas: A100/H100 para despliegues de alta concurrencia con contexto largo y KV en BF16; RTX 4090 (24 GB) para servir Q6_K_XL o Q8_0 con decenas de miles de tokens de KV; GPUs de 12 GB para Q4_K_XL con contexto moderado.
- Cabe en GPU de consumo: sí. Q4_K_XL (5,86 GiB) e IQ4_XS (5,62 GiB) entran en GPUs de 8 GB con KV en Q8_0 y ventana reducida; Q5_K_XL (6,21 GiB) y Q6_K_XL (6,75 GiB) requieren 12 GB para operar con holgura.
- Opciones de despliegue: llama.cpp (`llama-server` y `llama-cli`), Ollama por importación directa del GGUF y cualquier otro runtime que consuma GGUF con soporte Mamba/híbrido. TGI y vLLM no se mencionan en la información disponible.
- Latencia y throughput estimados: no disponible.

Ejemplo de arranque documentado por el autor:

```bash
llama-server -m NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-SB-Q4_K_XL.gguf \
  -ngl 99 -fa 1 -c 131072 -ctk q8_0 -ctv q8_0 --jinja --host 0.0.0.0 --port 8080
```

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Rendimiento declarado | Disponibilidad |
|---|---|---|---|---|---|---|
| superbolt-labs Nemotron 3.5 Bolt E4B GGUF (Q4_K_XL) | 7.52B | 64K nativos (KV agrupado 606K a 16 GB) | GGUF | other | KLD 0.0453 nats, Top-1 93.76% vs BF16 | Repositorio recién publicado, 0 descargas |
| nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16 | 7.52B | 64K nativos | BF16 | other (heredada del original) | Referencia de fidelidad | Disponible en Hugging Face |
| Nemotron 3.5 Bolt E4B cuantizaciones GGUF de otros autores | 7.52B | 64K nativos | GGUF | other | No disponible | No disponible en la información proporcionada |
| Modelos densos de 7-8B en GGUF (clase general) | 7-8B | variable | GGUF | variable | No disponible | No disponible |

La comparación cuantitativa frente a otras cuantizaciones GGUF del mismo modelo u otros modelos de 7-8B no está disponible en la información proporcionada; el autor solo publica sus propias métricas KLD frente al BF16.

## Limitaciones y advertencias

- Licencia `other`: no se incluyen los términos completos en la información disponible. Es obligatorio revisar los archivos de licencia del modelo base de NVIDIA antes de cualquier uso comercial; la licencia de la cuantización no sustituye a la del modelo original.
- Sesgos conocidos: no disponible. Se heredan los del modelo base de NVIDIA y conviene evaluar sesgos socialmente relevantes antes de desplegar en producción.
- Riesgo de alucinación: no disponible. El autor no publica métricas de veracidad; la cuantización añade una degradación adicional medible (KLD de 0,0046 a 0,0661 nats según la variante).
- Limitaciones de contexto: 64K nativos por petición. Las cifras de "capacidad KV" (455K a 1,75M tokens) corresponden a pooling entre flujos concurrentes y no deben interpretarse como longitud de contexto por petición.
- Limitaciones de idioma: no disponible qué idiomas soporta el modelo; no hay garantías documentadas para castellano.
- Cuantizaciones de 3 bits y 2 bits excluidas: SB-Q3_K_XL, SB-IQ3_XXS, SB-Q2_K_XL, SB-IQ2_XXS y SB-IQ1_M superaron el límite de 0,20 nats de KLD y no se publican; no subir a esas variantes si se necesita fidelidad al BF16.
- Repositorio recién creado (creado el 2026-12-30, 0 descargas, 0 likes): no existe validación comunitaria independiente de las métricas KLD declaradas ni de la integridad de los ficheros más allá de los `SHA256SUMS.txt` del propio autor.
- Soporte híbrido: la arquitectura Mamba-Transformer requiere una versión de llama.cpp con soporte de capas Mamba e hybrid KV; utilice la opción `-fa 1` y KV cuantizado según el ejemplo del autor, y verifique que su runtime soporta la plantilla Jinja (`--jinja`).
- El repositorio ocupa 34,9 GB en total porque incluye todas las cuantizaciones, la imatrix y las recepciones de verificación; descargue solo el fichero de su cuantización elegida.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3.5-Bolt-E4B-BF16
- Colección de la familia: https://huggingface.co/collections/superbolt-labs/nvidia-nemotron-35-bolt-e4b-6b358a2259d043023577230b
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Ficheros auxiliares en el repositorio: `model.imatrix.gguf`, `gguf_5domain_kld.json`, `SHA256SUMS.txt`
- Imágenes de referencia de calidad: `assets/overview_light.png`, `assets/quality_frontier_light.png`, `assets/domain_kld_profile_light.png` (y variantes `_dark`)
