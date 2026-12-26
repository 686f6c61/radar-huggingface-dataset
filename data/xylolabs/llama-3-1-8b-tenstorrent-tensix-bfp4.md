# Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4

## Resumen
Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4 es una cuantizacion de los pesos de meta-llama/Llama-3.1-8B preparada especificamente para las NPU Tensix de Tenstorrent (Wormhole y Blackhole). El modelo lo mantiene Xylolabs, una comunidad independiente sin afiliacion con Tenstorrent Inc., y empaqueta los tensores como tiles Tensix con precisiones de bloque (block floating point): `bfloat4_b` en la atencion y las proyecciones gate/up del MLP, `bfloat8_b` en la proyeccion down y `bf16` en el resto.

Se distribuye en dos carpetas (`bfp4-packed/` y `bfp8-packed/`) con una precision por carpeta: la version BFP4 ocupa 6,985 GB empaquetados y la BFP8 9,535 GB, frente al tamano del repositorio (14,4 GB) que incluye ambas. La cuantizacion se ha validado midiendo la divergencia KL sobre 8.184 posiciones de WikiText-2 y Wikipedia en coreano, y se ha comprobado que la decodificacion greedy de 32 tokens coincide con el modelo original en transformers.

La relevancia practica es que permite ejecutar un modelo de lenguaje de 8.000 millones de parametros en aceleradores Tenstorrent, una alternativa a GPU, con consumos y tasas de generacion documentadas por numero de chips (de 1 a 4 Blackhole en un TT-QuietBox 2). Es un caso poco comun de cuantizacion orientada a hardware, no a un runtime generalista.

## Especificaciones tecnicas
| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama-3.1-8B), cuantizada con block floating point para tiles Tensix |
| Parametros totales | 8B (modelo base); recuento de parametros del repositorio sin verificar |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | `bfloat4_b` (block floating point 4 bits), `bfloat8_b` (8 bits) y `bf16`; una precision por carpeta, empaquetada en tiles Tensix |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License + Acceptable Use Policy |
| Formato de pesos | Tensix tiles empaquetados en carpetas (`bfp4-packed/`, `bfp8-packed/`), no fichas safetensors convencionales; se pueden desempaquetar a BF16 con `tensix-bfp-gptq` |

## Arquitectura y entrenamiento
El modelo es una cuantizacion post-entrenamiento (GPTQ-style, segun apunta el nombre del repositorio `tensix-bfp-gptq`) del Llama-3.1-8B de Meta, sin reentrenamiento ni fine-tuning adicional. La arquitectura base es un transformer decoder-only denso de 8.000 millones de parametros con atencion causal estandar; el cambio introducido por Xylolabs es unicamente el formato numerico de los pesos y su disposicion en tiles Tensix, que requieren las NPU Wormhole y Blackhole.

La asignacion de precision es mixta: la atencion y las proyecciones gate/up del MLP emplean `bfloat4_b`, la proyeccion down del MLP usa `bfloat8_b` y el resto de tensores se mantiene en `bf16`. No hay informacion sobre datos de entrenamiento propios (ya que solo se ha cuantizado) ni sobre ciclos de RLHF/DPO anadidos por Xylolabs. Se ha verificado la fidelidad numerica de las versiones de 1, 2 y 4 chips y BFP4 con 4 chips frente a transformers: 32/32 tokens greedy coincidentes y un PCC minimo por capa de 0,999978.

## Capacidades
- Generacion de texto autoregresiva en 8 idiomas (en, de, fr, it, pt, hi, es, th).
- Razonamiento y comprension general: hereda las capacidades del Llama-3.1-8B original (cuantificado, sin cambios de vocabulario ni arquitectura).
- Generacion de codigo, matematicas y conocimiento general, sujetas a la precision reducida de BFP4.
- Soporte de tool calling y function calling: no disponible explicitamente en la informacion proporcionada; depende de la plantilla de chat del modelo base.
- Uso en agentes multi-paso: factible si se usa el prompt/plantilla de Llama 3.1; no se documentan utilidades extra por parte del autor.
- Decodificacion de un token por paso; en el benchmark de Blackhole se usa decodificacion trazada simple con MTP desactivado.
- Desempaquetado a BF16 para inspeccion o uso fuera de Tensix mediante `tensix-bfp-gptq`.

## Casos de uso
- Inferencia en NPU Tenstorrent: ejecutar un LLM de 8B en Wormhole o Blackhole sin GPU, usando `tensix-runner` con la carpeta `bfp4-packed/` (6,985 GB) o `bfp8-packed/` (9,535 GB) segun el presupuesto de memoria y calidad.
- Despliegues en borde o en centros con aceleradores Tenstorrent: cargas alimentadas por placas Blackhole p300c con limite de 180 W y 1-4 chips que ofrecen entre 54 y 125 tokens/s de tasa de generacion estimada en los benchmarks del autor.
- Servicio de chat multilingue en 8 idiomas: atender consultas en castellano, ingles, aleman, frances, italiano, portugues, hindi y tailandes, aprovechando el vocabulario y los datos del Llama 3.1 base.
- Razonamiento de bajo coste energetico: el autor reporta 1,101 J/token con un chip Blackhole en BFP4 y 1,564 J/token en BFP8, lo que permite dimensionar costes para inferencia continua.
- Prototipado de cuantizacion en bloques para investigacion: evaluar el impacto de BFP4 frente a BFP8 en la divergencia KL (0,03860 frente a 0,00095 en 8.184 posiciones de WikiText-2 y Wikipedia coreana) y usar esos datos para investigacion sobre cuantizacion de bajo bit.
- Uso en pipelines que necesitan reproducibilidad frente a transformers: los benchmarks del autor confirman coincidencia de 32/32 tokens greedy frente a transformers en 1 chip, 2 chips y BFP4 con 4 chips.
- Integracion con agentes de codigo que lancen el modelo mediante `tensix-runner`: el README incluye un prompt de "quickstart for agents" para que un agente lo despliegue automaticamente.

## Benchmarks y rendimiento
El autor publica mediciones en Blackhole p300c (limite de 180 W por placa), batch 1, decodificacion trazada simple (MTP desactivado), sobre TT-NN 0.83.0:

| Carpeta | Chips | pp512 (tok/s) | tg128 (tok/s) | d4096 (tok/s) | Steady (tok/s) | Vatios | J/tok |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp4-packed/` | 1 | 2.767,92 | 57,48 | 57,13 | 72,53 | 79,8 | 1,101 |
| `bfp8-packed/` | 1 | 3.594,48 | 54,05 | 46,19 | 54,03 | 84,4 | 1,564 |
| `bfp4-packed/` | 2 | 2.988,91 | 98,83 | 86,12 | 106,74 | 139,3 | 1,305 |
| `bfp8-packed/` | 2 | 4.963,78 | 88,21 | 79,77 | 92,75 | 153,8 | 1,659 |
| `bfp4-packed/` | 4 | 8.649,45 | 118,14 | 105,50 | 124,96 | 236,7 | 1,894 |
| `bfp8-packed/` | 4 | 7.014,75 | 105,97 | 91,01 | 104,39 | 224,1 | 2,147 |

Resultados de calidad de cuantizacion publicados por el autor:

| Carpeta | Mean KL (8.184 posiciones, WikiText-2 + Wikipedia KO) | Tamano empaquetado (GB) |
|---|---:|---:|
| `bfp4-packed/` | 0,03860 | 6,985 |
| `bfp8-packed/` | 0,00095 | 9,535 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware
- VRAM: no disponible (no se usa VRAM; el modelo se ejecuta en NPU Tensix, no en GPU).
- Aceleradores compatibles: NPU Tenstorrent Wormhole y Blackhole (TT-QuietBox 2); no hay soporte GPU documentado.
- Memoria aproximada del modelo: 6,985 GB empaquetados en BFP4 y 9,535 GB en BFP8; el repositorio completo ocupa 14,4 GB.
- Escalado: desde 1 chip (Blackhole p300c, 180 W) hasta 4 chips (236,7 W en BFP4 con 4 chips), con throughput creciente tanto en prefill como en decodificacion.
- Despliegue: `tensix-runner` (repositorio https://github.com/XylolabsInc/tensix-runner); el modelo se descarga con `hf download` filtrando por carpeta; para inspeccion o uso fuera de NPU se desempaqueta a BF16 con `python -m tensix_bfp.packed unpack` de https://github.com/XylolabsInc/tensix-bfp-gptq.
- Stack: TT-NN 0.83.0; no se documenta soporte en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: segun la tabla de benchmarks del autor (57,48 tok/s en 1 chip, 98,83 en 2 chips, 118,14 en 4 chips con BFP4).

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Tenstorrent-Tensix-BFP4 | 8B densos, cuantizacion BFP4/BFP8 | No disponible | 57,48 tok/s (1 chip), 124,96 steady tok/s (4 chips), J/tok 1,101-1,894 | Llama 3.1 Community | Hugging Face (26 descargas) |
| meta-llama/Llama-3.1-8B | 8B densos, BF16 | 128k (base) segun ficha oficial de Meta; no confirmado aqui | No disponible en esta ficha | Llama 3.1 Community | Hugging Face |
| Llama-3.1-8B en formato GGUF (cuantizaciones Q4/Q8, terceros) | 8B | 128k base | No comparable en NPU Tensix | Segun derivacion (normalmente Llama 3.1) | Muy extendida |
| Otros modelos 8B (p. ej. Qwen2.5-7B) | 7B | No disponible en esta ficha | No comparable en NPU Tensix | Apache 2.0 en el caso de Qwen | Muy extendida |

La diferencia clave frente al Llama 3.1-8B oficial y frente a GGUF es la orientacion exclusiva a NPU Tenstorrent y la cuantizacion en bloques BFP4/BFP8; no existen cifras comparativas publicadas por el autor frente a otros modelos en la misma clase.

## Limitaciones y advertencias
- Cuantizacion agresiva: `bfloat4_b` introduce una divergencia KL media de 0,03860 sobre 8.184 posiciones; para tareas sensibles conviene `bfp8-packed/` (KL 0,00095) o el modelo BF16 original.
- No hay soporte documentado para GPU, CPU ni runtimes convencionales; la inferencia esta limitada a Tenstorrent Wormhole y Blackhole y al stack `tensix-runner`/TT-NN.
- Modelo denso sin modo thinking, sin vision, sin audio y sin capacidades multimodales; solo generacion de texto.
- No se documentan resultados de benchmarks estandar (MMLU, HumanEval, GSM8K), por lo que la comparacion en calidad frente a otros modelos no puede hacerse con datos duros.
- Riesgo de alucinacion: heredado del Llama-3.1-8B de Meta; no hay datos de mitigacion.
- Licencia: Llama 3.1 Community License y Acceptable Use Policy; requiere cumplir las condiciones de Meta para uso comercial. El autor senala que las modificaciones se recogen en `NOTICE` ("Built with Llama").
- Este es un proyecto comunitario independiente, sin afiliacion ni respaldo de Tenstorrent Inc.; el autor advierte de que Tenstorrent, Tensix, Blackhole y Wormhole son marcas registradas de Tenstorrent Inc.
- El repositorio tiene pocas descargas (26) y 0 likes; conviene verificar el soporte del stack antes de produccion.
- Los benchmarks del autor usan decodificacion trazada simple con MTP desactivado y batch 1; no se informa del comportamiento con batching alto ni de limites de contexto.

## Enlaces
- Hugging Face del modelo: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B
- Runner de Tenstorrent: https://github.com/XylolabsInc/tensix-runner
- Herramientas de cuantizacion (tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/llama-3.1-8b-tenstorrent-tensix/
- Tabla comparativa completa de benchmarks: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4/blob/main/BENCHMARKS.md (segun referencia del README `BENCHMARKS.md`)
- Licencia: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4/blob/main/LICENSE
- Policy de uso aceptable: https://huggingface.co/Xylolabs/Llama-3.1-8B-Tenstorrent-Tensix-BFP4/blob/main/USE_POLICY.md
