# superbolt-labs/Qwen3.5-9B-GGUF

## Resumen

SuperBolt Dynamic GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen3.5-9B (Qwen/Qwen3.5-9B), producida por superbolt-labs y orientada a su uso con llama.cpp y servidores compatibles. Se trata de un modelo denso de 9.197.093.888 parametros con arquitectura hibrida de atencion (32 capas, de las cuales 8 son de atencion completa con GQA y 24 son lineales/SSM) y capacidad nativa de vision-lenguaje, servida mediante un proyector multimodal BF16 incluido en el repositorio.

El valor anadido no esta en el modelo base, sino en el proceso de cuantizacion: las matrices de importancia se calibraron con un imatrix de 5 dominios disjunto y cada variante se verifico con divergencia KL en FP64 contra la referencia BF16, publicando los recibos de verificacion (JSON y sumas SHA256). La escalera de cuantizaciones va de Q8_0 (10,00 GiB, KLD medio de 0,0049 y 98,85% de coincidencia en Top-1%) hasta Q2_K_XL (5,60 GiB, KLD medio de 0,1132 y 89,69% en Top-1%). Las variantes por debajo del umbral de calidad de 0,20 nats KLD (IQ2_XXS e IQ1_M) fueron descartadas explicitamente por el autor.

Es relevante ahora porque permite desplegar un modelo multimodal de 9B con contexto nativo de hasta 256K tokens en hardware consumer, con cuantizaciones de 7,18 GiB (Q4_K_XL) que admiten 453K tokens de KV Q8_0 agregado en 16 GB de VRAM. El modelo base es de Qwen y la licencia del repositorio es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso hibrido: atencion completa con GQA (8 capas) + capas lineales/SSM (24 capas); 32 capas en total |
| Parametros totales | 9.197.093.888 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 256K tokens nativo por peticion; el KV agregado por concurrencia depende de la VRAM |
| Tipos de cuantizacion | Q8_0, Q6_K_XL, Q5_K_XL, Q4_K_XL, IQ4_XS, Q3_K_XL, IQ3_XXS, Q2_K_XL (formato SuperBolt Dynamic, calibrado con imatrix) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); proyector multimodal mmproj en BF16 |

Tamano de los artefactos GGUF publicados:

| Fichero | Tamano | KLD medio | Top-1% | KLD math | KLD coding | KLD tool-use |
|---|---:|---:|---:|---:|---:|---:|
| Qwen3.5-9B-SB-Q8_0.gguf | 10,00 GiB | 0,0049 | 98,85% | 0,0014 | 0,0015 | 0,0195 |
| Qwen3.5-9B-SB-Q6_K_XL.gguf | 9,04 GiB | 0,0057 | 98,70% | 0,0021 | 0,0034 | 0,0201 |
| Qwen3.5-9B-SB-Q5_K_XL.gguf | 7,74 GiB | 0,0128 | 97,90% | 0,0021 | 0,0169 | 0,0374 |
| Qwen3.5-9B-SB-Q4_K_XL.gguf | 7,18 GiB | 0,0169 | 96,82% | 0,0050 | 0,0149 | 0,0474 |
| Qwen3.5-9B-SB-IQ4_XS.gguf | 6,84 GiB | 0,0222 | 96,02% | 0,0074 | 0,0268 | 0,0518 |
| Qwen3.5-9B-SB-Q3_K_XL.gguf | 6,38 GiB | 0,0538 | 93,77% | 0,0198 | 0,0741 | 0,1103 |
| Qwen3.5-9B-SB-IQ3_XXS.gguf | 6,02 GiB | 0,0733 | 92,83% | 0,0277 | 0,0686 | 0,1697 |
| Qwen3.5-9B-SB-Q2_K_XL.gguf | 5,60 GiB | 0,1132 | 89,69% | 0,0530 | 0,1365 | 0,1879 |

## Arquitectura y entrenamiento

El modelo base Qwen3.5-9B emplea una arquitectura densa hibrida de 32 capas: 8 capas de atencion completa con Grouped-Query Attention y 24 capas lineales/SSM con estado recurrente de tamano fijo. Esta combinacion hace que solo las 8 capas de atencion completa contribuyan al KV cache creciente con la longitud, lo que explica el coste declarado de 17,00 KiB/token en Q8_0, 32,00 KiB/token en BF16 y 9,00 KiB/token en Q4_0. El modelo es multimodal nativo (vision-lenguaje), con el proyector servido aparte.

Sobre el entrenamiento del modelo base, la informacion disponible no incluye datos sobre numero de tokens, composicion del dataset ni si hubo RLHF o DPO. Lo que si documenta el repositorio es el proceso de cuantizacion: matrices de importancia calibradas con un imatrix de 5 dominios disjunto, cuantizacion guiada por sensibilidad (SuperBolt Dynamic) y verificacion con KL divergence exacta en FP64 frente a la referencia BF16, con un umbral de calidad de 0,20 nats KLD por debajo del cual se descartan variantes (IQ2_XXS con 0,2238 y IQ1_M con 0,3636 quedaron fuera). Tambien se incluye la matriz de importancia (`model.imatrix.gguf`) y los recibos de verificacion para reproducibilidad.

## Capacidades

- Generacion de texto conversacional en modo chat, con plantilla Jinja (`--jinja` en llama-server).
- Razonamiento, matematicas y codigo evaluados de forma separada en la verificacion KLD (dominios math, coding y tool-use con divergencia reportada por cuantizacion).
- Multimodal vision-lenguaje nativo mediante el proyector `Qwen3.5-9B-mmproj-BF16.gguf`.
- Soporte de tool calling / function calling (dominio tool-use verificado explicitamente en los recibos).
- Contexto largo: hasta 256K tokens nativos por peticion, con KV cache agregado escalable en funcion de la VRAM.
- Capacidades multilingues: no disponible en la informacion del repositorio.
- Modo thinking y otras capacidades especiales del modelo base: no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente local de vision por documentos: con el mmproj BF16 y Q4_K_XL se pueden procesar imagenes de facturas, capturas de pantalla o paginas escaneadas y extraer campos estructurados, manteniendo el modelo completo en 8 GB de VRAM.
- Atencion al cliente con contexto largo: la ventana de 256K tokens permite arrastrar historiales de conversacion extensos o documentacion de producto completa sin truncar, usando Q8_0 KV cache para reducir el coste por token a 17 KiB.
- Agentes con tool calling: el dominio tool-use esta medido en la verificacion (KLD 0,0474 en Q4_K_XL), lo que permite construir pipelines de function calling sobre llama-server con endpoint compatible con la API de OpenAI.
- Generacion y revision de codigo en local: Q5_K_XL mantiene un KLD de 0,0169 en codigo con 7,74 GiB, adecuado para asistentes de edicion integrados en IDE sin depender de la nube.
- Procesamiento de matematicas asistido: el KLD en el dominio math es el mas bajo de todos (0,0050 en Q4_K_XL), lo que hace viable resolver problemas paso a paso en entornos educativos o de verificacion de calculos.
- Despliegue con multiples flujos concurrentes: los calculos de KV indican 453K tokens de capacidad agregada en 16 GB de VRAM con Q4_K_XL y Q8_0 KV, suficiente para servir varios usuarios simultaneos en una workstation.
- Prototipado en portatiles con GPU consumer: IQ4_XS (6,84 GiB) e IQ3_XXS (6,02 GiB) caben en GPU de 8 GB con contexto moderado, utiles para evaluacion rapida antes de escalar a produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El repositorio publica unicamente metricas de fidelidad de cuantizacion frente a la referencia BF16, que se recogen en la tabla de especificaciones: KLD medio global, coincidencia Top-1% y KLD desglosado por dominio (math, coding, tool-use).

## Requisitos de hardware

- VRAM para inferencia: el peso del modelo ocupa entre 5,60 GiB (Q2_K_XL) y 10,00 GiB (Q8_0); hay que sumar el proyector multimodal BF16 si se usa vision y el KV cache.
- KV cache Q8_0: 17,00 KiB/token para las 8 capas de atencion completa; 9,00 KiB/token en Q4_0 y 32,00 KiB/token en BF16. La capacidad agregada declarada es de 453K tokens (7,5 GiB libres) con Q4_K_XL en 16 GB de VRAM y 1,44M tokens con 32 GB.
- GPU recomendadas: A100 40/80 GB o H100 para maximizar concurrencia y contexto; RTX 4090 (24 GB) permite Q8_0 con contexto muy largo; GPU consumer de 8-12 GB admiten IQ4_XS, Q3_K_XL o IQ3_XXS con contexto reducido.
- Cabe en GPU consumer: si, desde 8 GB con cuantizaciones IQ3_XXS/IQ4_XS; 12-16 GB permiten Q4_K_XL o Q5_K_XL con contexto amplio.
- Opciones de despliegue: llama.cpp (llama-server con `-ngl 99 -fa 1 -ctk q8_0 -ctv q8_0 --jinja`), Ollama y cualquier servidor compatible con GGUF y mmproj. vLLM y TGI no estan mencionados en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos comparativos con otros modelos en la informacion disponible. Los unicos puntos de referencia publicados son las propias cuantizaciones de la escalera, comparadas entre si por tamano, KLD y coincidencia Top-1% (ver tabla de especificaciones).

## Limitaciones y advertencias

- Las cuantizaciones agresivas degradan de forma no uniforme: en Q2_K_XL el KLD de coding (0,1365) y tool-use (0,1879) es entre 25 y 37 veces mayor que el de Q8_0, por lo que no son recomendables para agentes o generacion de codigo.
- Las variantes IQ2_XXS (0,2238 nats) e IQ1_M (0,3636 nats) superan el umbral de calidad de 0,20 nats y no se publican; no debe asumirse que existan alternativas mas pequenas con calidad aceptable.
- El contexto nativo por peticion esta limitado a 256K tokens; los totales superiores que aparecen en la tabla se refieren a capacidad agregada de KV entre flujos concurrentes, no a una sola peticion.
- La licencia Apache 2.0 del repositorio cubre la cuantizacion, pero conviene verificar la licencia y las condiciones del modelo base Qwen/Qwen3.5-9B antes de uso comercial.
- Riesgo de alucinacion y sesgos conocidos: no documentados en la informacion disponible.
- Idiomas soportados: no disponible, por lo que no hay garantia documentada de cobertura multilingue.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta: carece de validacion por parte de la comunidad, asi que en produccion conviene reproducir los recibos KLD y las sumas SHA256 antes de confiar en los artefactos.
- El uso de vision exige cargar el proyector BF16 adicional, lo que aumenta el consumo de VRAM respecto a las cifras de los GGUF.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/superbolt-labs/Qwen3.5-9B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Coleccion SuperBolt Labs: https://huggingface.co/collections/superbolt-labs/qwen35-9b-6b358d4135060a9cdaf37af1
- Recetas y lanzadores: https://github.com/superbolt-labs/recipes
- Recibos de verificacion y sumas SHA256: `gguf_5domain_kld.json`, `SHA256SUMS.txt` (en el propio repositorio)
