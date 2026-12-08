# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4

## Resumen

Llama-3.1-8B-Tenstorrent-Tensix-BFP4 es una cuantizacion del modelo meta-llama/Llama-3.1-8B realizada por Xylolabs, optimizada especificamente para aceleradores Tenstorrent Tensix (Wormhole y Blackhole). El modelo emplea formatos de coma flotante por bloques (block-floating-point, BFP) propios del hardware Tensix: bfloat4_b y bfloat8_b, que son los formatos nativos que las unidades de computo Tensix procesan de forma eficiente en memoria DRAM.

El problema que resuelve es la brecha entre los pesos en bf16 que publica Meta y el formato que el silicio de Tenstorrent necesita para operar con buen rendimiento y baja huella de memoria. En lugar de recurrir a cuantizacion entera (INT4/INT8) o a GGUF, Xylolabs empaqueta los tensores en el layout de tiles y en los formatos BFP que ttnn consume directamente, de modo que el modelo puede cargarse en la NPU sin conversion en tiempo de ejecucion.

El repositorio incluye dos variantes: BFP4 (atencion y MLP gate/up en bfloat4_b, MLP down en bfloat8_b, resto en bf16) con 6,967 GB empaquetados y una divergencia KL media de 0,03860 frente a BF16, y BFP8 (atencion y MLP en bfloat8_b, resto en bf16) con 9,517 GB y una KL de 0,00095. Es un modelo base de 8.030.261.248 parametros, sin plantilla de chat, pensado para continuacion de texto y para servir como punto de partida de ajuste fino o despliegue en hardware Tenstorrent.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.1), pesos cuantizados en block-floating-point para Tensix |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Llama 3.1 soporta 128k tokens, pero la ficha no lo confirma para esta cuantizacion) |
| Tipos de cuantizacion | BFP4 (bfloat4_b en atencion y MLP gate/up, bfloat8_b en MLP down, resto bf16); BFP8 (bfloat8_b en atencion y MLP, resto bf16) |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (con metadatos de cuantizacion en quant4.json e index de safetensors); compatible con ttnn y con transformers cargando en bfloat16 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.1 8B: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA), normalizacion RMSNorm y activacion SwiGLU en el MLP. Xylolabs no reentrena el modelo; su aportacion es el empaquetado de pesos. Cada matriz se convierte al formato BFP del hardware Tensix: bfloat4_b usa un exponente compartido por bloque de 16 valores con mantisa de 4 bits, y bfloat8_b hace lo analogo con mantisa de 8 bits. El repositorio incluye un fichero quant4.json que declara, capa por capa, que formato usa cada matriz, y scripts pack_tensix.py y verify_grid.py (Apache-2.0) para empaquetar y verificar el round-trip contra la NPU.

No hay datos de entrenamiento adicionales, RLHF ni DPO en esta publicacion: es una transformacion de pesos del checkpoint base. La innovacion tecnica relevante es el uso de formatos BFP nativos de Tensix en lugar de cuantizacion entera, lo que permite cargar los tensores con ttnn.as_tensor directamente en DRAM con layout TILE_LAYOUT. La validacion de calidad se hace mediante divergencia KL sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), con un limite de KL media de 1,5 veces la referencia Q4_K_M; BFP4 queda en 0,03860 y BFP8 en 0,00095.

## Capacidades

- Generacion de texto autoregresiva y continuacion de texto (modelo base, sin plantilla de chat).
- Razonamiento y conocimiento general heredados de Llama 3.1 8B.
- Generacion de codigo y matematicas basicas, segun las capacidades del modelo base.
- Soporte multilingue para en, de, fr, it, pt, hi, es y th.
- Ejecucion en aceleradores Tenstorrent Tensix (Wormhole, Blackhole) mediante ttnn y tt-metal.
- Carga en transformers en bfloat16 para inspeccion o uso en GPU/CPU, con device_map="auto".
- No incluye modo thinking, vision, audio ni tool calling especifico en esta publicacion.
- No dispone de plantilla de chat: requiere aplicar el formato de Llama 3.1 manualmente si se usa conversacionalmente.

## Casos de uso

- Despliegue en hardware Tenstorrent: cargar el modelo en una NPU Wormhole o Blackhole usando ttnn y los pesos BFP4 para inferencia de texto con menor huella de DRAM que la variante bf16.
- Servicio de continuacion de texto en produccion: usar el modelo base para tareas de autocompletado, resumen o generacion de parrafos donde no se necesita dialogo multi-turno.
- Prototipado de pipelines de cuantizacion BFP: emplear pack_tensix.py y verify_grid.py como referencia para empaquetar otros modelos Llama en formatos bfloat4_b y bfloat8_b.
- Evaluacion comparativa de calidad de cuantizacion: usar las metricas KL publicadas (0,03860 en BFP4, 0,00095 en BFP8) para decidir que variante desplegar segun tolerancia a la degradacion.
- Investigacion en aceleradores: medir throughput y latencia de un transformer de 8B en silicio Tensix con pesos en el formato nativo del hardware.
- Generacion multilingue en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes en entornos con NPU Tenstorrent.
- Base para ajuste fino o destilacion: partir del checkpoint cuantizado para experimentos que no requieran el modelo completo en bf16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica de calidad publicada es la divergencia KL frente a BF16:

| Variante | Tamano empaquetado (GB) | KL media a BF16 |
|---|---|---|
| BFP4 | 6,967 | 0,03860 |
| BFP8 | 9,517 | 0,00095 |

La KL se calcula sobre 8.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano), en texto plano, con un limite de KL media de 1,5 veces la referencia Q4_K_M.

## Requisitos de hardware

- VRAM/DRAM: BFP4 ocupa 6,967 GB empaquetados; BFP8 ocupa 9,517 GB. La huella en DRAM de la NPU debe cubrir el peso empaquetado mas el estado de activaciones.
- Hardware objetivo: aceleradores Tenstorrent Tensix, familias Wormhole y Blackhole, mediante tt-metal y ttnn.
- Carga en GPU/CPU: al cargar en transformers con dtype="bfloat16" el modelo ocupa aproximadamente 16 GB, por lo que cabe en GPUs consumer de 24 GB (RTX 3090, RTX 4090) y en A100/H100.
- Despliegue en Tensix: usar ttnn.as_tensor con dtype bfloat4_b o bfloat8_b, layout TILE_LAYOUT y DRAM_MEMORY_CONFIG, segun el ejemplo de la model card.
- Despliegue en GPU: transformers con device_map="auto"; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato/cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-Tenstorrent-Tensix-BFP4 (este) | 8,03 B | No disponible | BFP4/BFP8 para Tensix | Llama 3.1 | Hugging Face, 157 descargas |
| meta-llama/Llama-3.1-8B | 8,03 B | 128k (segun modelo base) | bf16 safetensors | Llama 3.1 | Hugging Face, oficial |
| Cuantizaciones GGUF Q4_K_M de Llama 3.1 8B | 8,03 B | 128k | INT4/INT8 GGUF | Llama 3.1 | Multiples repositorios |

La comparativa se limita al modelo base y a cuantizaciones estandar, ya que no se dispone de otros modelos empaquetados para Tensix en la informacion proporcionada. La ventaja de esta variante es el formato nativo Tensix; la desventaja es que no es portable a GPUs sin reconvertir a bf16.

## Limitaciones y advertencias

- Es un modelo base sin plantilla de chat: no sigue instrucciones ni mantiene dialogos sin un ajuste fino previo o un formateo manual.
- La cuantizacion BFP4 introduce una divergencia KL media de 0,03860 frente a BF16, superior a la de BFP8 (0,00095); puede degradar tareas sensibles a precision.
- Los pesos estan empaquetados para Tensix: fuera de ese hardware deben cargarse en bf16, perdiendo el beneficio de memoria y rendimiento.
- Solo se valido la calidad en ingles y coreano; el resto de idiomas declarados no tienen metrica publicada.
- Riesgo de alucinacion y sesgos heredados del modelo base Llama 3.1 8B, no mitigados en esta publicacion.
- Licencia Llama 3.1 Community License con Acceptable Use Policy: el uso comercial esta permitido con condiciones (atribucion "Built with Llama", limite de 700 millones de usuarios mensuales para el licenciatario, etc.); revisar el texto completo antes de produccion.
- Los scripts pack_tensix.py y verify_grid.py tienen licencia Apache-2.0, distinta de la de los pesos.
- No se documentan integraciones con servidores de inferencia estandar (vLLM, TGI), lo que limita el despliegue fuera del ecosistema Tenstorrent.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Repositorio de codigo: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion Tenstorrent: https://docs.tenstorrent.com
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix/blob/main/LICENSE
- Benchmark completo: BENCHMARKS.md dentro del repositorio de Hugging Face
