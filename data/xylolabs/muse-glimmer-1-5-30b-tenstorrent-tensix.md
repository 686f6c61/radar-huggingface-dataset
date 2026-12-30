# Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix

## Resumen

Muse-Glimmer-1.5-30B-Tenstorrent-Tensix es una exportacion cuantizada de `meta-models/Muse-Glimmer-1.5-30B` (commit `4bc2b4050e6e`) realizada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent de arquitectura Tensix (generacion Blackhole, p. ej. TT-QuietBox 2). El modelo base tiene 30B parametros y es un modelo de generacion de texto; en esta variante se sirve unicamente el submodelo de texto (entrada texto, salida texto), mientras que el codificador de vision, los embeddings, las normas y la LM head permanecen en BF16.

La relevancia de este repositorio no esta en un modelo nuevo, sino en el formato: emplea cuantizacion de bloque de coma flotante propietaria de Xylolabs (`bfloat8_b` y `bfloat4_b`) sobre los bloques de atencion y MLP, con empaquetado optimizado para la pila `tt-metal`/`ttnn`. Se publican tres variantes con distinto compromiso memoria-fidelidad: BFP8 (35,991 GB empaquetados, 98,60 % top-1), BFP4-mlp (25,624 GB, 91,07 %) y BFP4 (23,409 GB, 89,82 %), medidas frente al original BF16 sobre 15.112 posiciones de WikiText-2 y Wikipedia en coreano.

La ficha es util para equipos que evaluan despliegues on-premise sobre hardware no-GPU: el repo incluye scripts de inicio rapido con `tensix-runner`, kernels versionados y metricas de rendimiento y consumo energetico por chip (potencia y J/token), datos poco habituales en exportaciones cuantizadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en la informacion proporcionada (modelo base de 30B parametros, transformador de texto; el export mantiene codificador de vision en BF16 pero solo sirve texto) |
| Parametros totales | 30B (denominacion del modelo base; recuento exacto no disponible) |
| Parametros activos | No disponible (no se indica que el modelo sea MoE) |
| Longitud de contexto | No disponible de forma explicita; el ejemplo de cache corresponde a 32K tokens (1,7 GB de cache) |
| Tipos de cuantizacion | Bloque de coma flotante: `bfloat8_b` (BFP8) y `bfloat4_b` (BFP4, BFP4-mlp); embeddings, normas, LM head y codificador de vision en BF16 |
| Idiomas soportados | No disponible (las evaluaciones de fidelidad incluyen WikiText-2 en ingles y Wikipedia en coreano) |
| Licencia | Apache 2.0, con politica de uso adicional (`USAGE_POLICY.md`) |
| Formato de pesos | Safetensors empaquetado por carpetas: `bfp8-packed/`, `bfp4-mlp-packed/`, `bfp4-packed/`; desembalaje a BF16 con `tensix_bfp.packed unpack` |

## Arquitectura y entrenamiento

El repositorio no documenta el proceso de entrenamiento del modelo base: no se informa del numero de tokens, la composicion del dataset ni el uso de RLHF, DPO u otras tecnicas de alineamiento. Lo que si se detalla es la arquitectura del export: se cuantizan de forma selectiva los pesos de atencion y de las capas MLP con formatos de coma flotante por bloques (`bfloat8_b`, `bfloat4_b`), mientras que las capas sensibles (embeddings, normas, LM head y codificador de vision) se mantienen en BF16 para preservar la fidelidad numerica.

Las tres variantes permiten elegir el equilibrio precision/memoria: BFP8 es la "por defecto y mas cercana al original" (KL medio 0,00464, top-1 98,60 %), BFP4-mlp cuantiza solo el MLP a 4 bits (KL 0,07303, top-1 91,07 %) y BFP4 cuantiza atencion y MLP (KL 0,09073, top-1 89,82 %). La ejecucion se realiza con los kernels `tensix-kernels` v0.4.0 sobre TT-NN 0.83.0, con decodificacion trazada y sin MTP; la primera ejecucion compila los kernels. El tamano de repositorio completo es de 66,5 GB.

## Capacidades

- Generacion de texto autoregresiva (pipeline `text-generation`), con plantilla de chat admitida: las metricas se midieron tambien en modo chat-templated.
- Modo "plain" y modo chat con plantilla, segun la metodologia de evaluacion del autor.
- Inferencia de una sola pasada sobre Tenstorrent Blackhole, con paralelismo tensorial (TP2, TP4) y decodificacion trazada.
- Cache de contexto largo: el ejemplo de cache para una ventana de 32K ocupa 1,7 GB.
- Vision: el export conserva el codificador de vision en BF16, pero la tarjeta indica explicitamente que solo se sirve el modelo de texto (texto a texto); no se documenta uso multimodal.
- Tool calling, function calling y capacidades de agentes: no disponibles en la informacion proporcionada.
- Idiomas y capacidades multilingues: no disponibles; solo hay evidencia indirecta de evaluacion en ingles y coreano.
- Think mode, audio u otras capacidades especiales: no disponibles.

## Casos de uso

- Inferencia on-premise sobre aceleradores Tenstorrent: despliegue del modelo en Blackhole (TT-QuietBox 2) usando `tensix-runner` y `tensix-kernels`, con la variante BFP4 en un solo chip (25,2 GB con cache de 32K) o BFP8 en cuatro chips en TP4 (37,7 GB).
- Evaluacion de consumo energetico por token: la tarjeta publica potencia y J/token por configuracion (p. ej. 3,273 J/token en BFP4 con un chip, 82,3 W; 6,812 J/token en BFP8 con TP4, 282,4 W), lo que permite dimensionar costes energeticos de un servicio de generacion de texto.
- Prototipado de cuantizacion de bloques: investigar el impacto de `bfloat8_b`/`bfloat4_b` frente a BF16 con metricas objetivas de KL y top-1, y desembalar los pesos a BF16 con `tensix_bfp.packed unpack` para analisis.
- Servicio de chat interno con ventana de 32K: usar la plantilla de chat y el modo trazado para atender conversaciones de contexto largo, eligiendo BFP4-mlp (25,624 GB empaquetados) si se requiere mejor fidelidad que BFP4.
- Generacion de texto por lotes de alto throughput: en BFP4 con TP4 el modelo alcanza 2.164,01 tok/s en prefill (pp512) y 55,04 tok/s sostenidos en generacion (tg128), adecuado para tareas de resumen o clasificacion en cola.
- Integracion en pipelines con agentes de codigo: la tarjeta propone un flujo en el que un agente descarga el modelo y sigue las instrucciones de inicio rapido, util para aprovisionamiento automatizado de entornos de desarrollo y pruebas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Se publican, en cambio, metricas de fidelidad frente al BF16 original y de rendimiento en hardware:

Fidelidad de cuantizacion (frente al BF16 original, 15.112 posiciones de WikiText-2 y Wikipedia en coreano, plain y chat-templated):

| Carpeta | Formato | Tamano empaquetado (GB) | Top-1 (%) | KL medio |
|---|---|---:|---:|---:|
| `bfp8-packed/` | Atencion y MLP `bfloat8_b` | 35,991 | 98,60 | 0,00464 |
| `bfp4-mlp-packed/` | MLP `bfloat4_b`, atencion `bfloat8_b` | 25,624 | 91,07 | 0,07303 |
| `bfp4-packed/` | Atencion y MLP `bfloat4_b` | 23,409 | 89,82 | 0,09073 |

Rendimiento en Tenstorrent Blackhole (TT-QuietBox 2, p300c con limite de placa de 180 W, batch 1, decodificacion trazada sin MTP, `tensix-kernels` sobre TT-NN 0.83.0):

| Carpeta | Chips | pp512 (tok/s) | tg128 d0 (tok/s) | tg128 d4096 (tok/s) | tg sostenido (tok/s) | Potencia (W) | Energia (J/tok) |
|---|---:|---:|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 4 (TP4) | 1.678,72 | 39,20 | 38,61 | 41,46 | 282,4 | 6,812 |
| `bfp4-packed/` | 1 | 1.227,93 | 24,84 | 23,98 | 25,15 | 82,3 | 3,273 |
| `bfp4-packed/` | 2 (TP2) | 1.790,81 | 40,79 | 40,03 | 42,67 | 164,5 | 3,855 |
| `bfp4-packed/` | 4 (TP4) | 2.164,01 | 50,99 | 49,87 | 55,04 | 277,3 | 5,038 |
| `bfp4-mlp-packed/` | 4 (TP4) | 2.061,44 | 48,34 | 47,30 | 52,00 | 271,8 | 5,226 |

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Tensix, generacion Blackhole (32 GB por chip). No se documenta soporte para GPU convencional.
- BFP8: 37,7 GB con cache para 32K de contexto; requiere al menos dos chips y se probo en cuatro (TP4).
- BFP4-mlp: 27,4 GB con cache de 32K; probado en cuatro chips (TP4).
- BFP4: 25,2 GB con cache de 32K; cabe en un solo chip, con 24,84 tok/s en tg128 y 82,3 W.
- Paralelismo: TP2 y TP4 validados para BFP4; TP4 para BFP8 y BFP4-mlp.
- Software: `tensix-runner` (tag v0.4.0 en el ejemplo), `tensix-kernels` v0.4.0, TT-NN 0.83.0; oTensix como alternativa (`otensix run muse-glimmer1.5:30b`).
- Latencia/throughput: ver tabla de benchmarks; la primera ejecucion compila los kernels, por lo que la latencia inicial es mayor.
- No se documentan opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI para este export.

## Comparativa con modelos similares

No se dispone de datos de otros modelos comparables en la informacion proporcionada. La comparativa interna entre las tres variantes del export se recoge en las tablas anteriores:

| Variante | Tamano con cache 32K (GB) | Chips minimos | Top-1 (%) | tg sostenido 4 chips (tok/s) | Energia 1 chip (J/tok) |
|---|---:|---:|---:|---:|---:|
| `bfp8-packed/` | 37,7 | 2 | 98,60 | 41,46 | no disponible (no se probo en 1 chip) |
| `bfp4-mlp-packed/` | 27,4 | no disponible (probado en 4) | 91,07 | 52,00 | no disponible |
| `bfp4-packed/` | 25,2 | 1 | 89,82 | 55,04 | 3,273 |

## Limitaciones y advertencias

- Solo texto: el export conserva el codificador de vision en BF16, pero la tarjeta indica que sirve unicamente el modelo de texto (entrada texto, salida texto); no hay evidencia de capacidades multimodales utilizables.
- Fidelidad reducida en BFP4: con `bfloat4_b` el top-1 baja al 89,82 % y el KL medio sube de 0,00464 a 0,09073 frente a BFP8; no es adecuado para tareas sensibles a la precision numerica.
- Evaluacion de fidelidad limitada: las metricas proceden de 15.112 posiciones de WikiText-2 y Wikipedia en coreano; no hay benchmarks de tarea (razonamiento, codigo, matematicas) ni datos de idiomas soportados.
- Modelo base no documentado en este repo: no consta el entrenamiento, el dataset, ni politicas de alineamiento; se hereda la licencia y la politica de uso del base (`USAGE_POLICY.md`).
- Dependencia de hardware especifico: requiere Tenstorrent Blackhole (32 GB por chip) y la pila `tt-metal`/`ttnn`; no hay ruta documentada a GPU.
- Primera ejecucion costosa en tiempo: compila los kernels antes de responder.
- Metodologia de rendimiento acotada: batch 1, decodificacion trazada y MTP desactivado; los valores no extrapolan a batch grande ni a decodificacion especulativa.
- Licencia: Apache 2.0 con politica de uso adicional; revisar `LICENSE`, `USAGE_POLICY.md` y `NOTICE` antes de uso comercial.
- Aviso de marcas: proyecto comunitario independiente no afiliado a Tenstorrent Inc.; Tenstorrent, Tensix, Blackhole y Wormhole son marcas de Tenstorrent Inc.
- Repositorio sin traccion: 0 descargas y 0 likes en el momento de la consulta, lo que implica baja validacion comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Xylolabs/Muse-Glimmer-1.5-30B-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Guia de ejecucion (Model Zoo): https://modelzoo.xylolabs.com/m/muse-glimmer-1.5-30b-tenstorrent-tensix/
- Runner: https://github.com/XylolabsInc/tensix-runner
- Kernels (tag v0.4.0): https://github.com/XylolabsInc/tensix-kernels
- Herramientas de empaquetado/desempaquetado: https://github.com/XylolabsInc/tensix-bfp-gptq
- Detalle de benchmarks: `BENCHMARKS.md` en el repositorio
- Licencia y politica de uso: `LICENSE`, `USAGE_POLICY.md`, `NOTICE` en el repositorio
