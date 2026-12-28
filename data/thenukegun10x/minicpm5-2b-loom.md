# thenukegun10x/MiniCPM5-2B-Loom

## Resumen

MiniCPM5-2B-Loom es una conversión no oficial, empaquetada y cuantizada a INT8, del modelo openbmb/MiniCPM5-2B y de su modelo borrador (draft) openbmb/MiniCPM5-2B-DSpark, preparada por el usuario thenukegun10x para el motor de inferencia Loom (versión 0.0.2-alpha). El objetivo no es mejorar el modelo original, sino ofrecer artefactos listos para usar en formato `.loom` sobre AMD RDNA 4 (`gfx1201`, Windows x64), con cuantización simétrica por canal INT8 y con el tokenizador y la plantilla de chat embebidos.

Se trata de un decodificador denso de 2B parámetros de estilo Llama (42 capas, RMSNorm, RoPE, GQA, SwiGLU) acompañado de un modelo borrador específico para decodificación especulativa (DSpark), que acelera la generación autoregresiva. La relevancia radica en que permite ejecutar esta pila en GPUs de consumo AMD con aceleración especulativa fuera de ecosistemas CUDA.

Es un repositorio de tipo alpha, con 0 descargas y 0 likes en el momento de la consulta, creado el 25 de diciembre de 2026, por lo que debe evaluarse como experimental. El modelo base se presenta como llama-style en las etiquetas, pero la arquitectura detallada del MiniCPM5 original y sus datos de entrenamiento no se documentan en esta ficha.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decodificador denso estilo Llama (42 capas, RMSNorm, RoPE, GQA, SwiGLU) + modelo borrador DSpark de 5 capas (`Qwen3DSparkModel`, block=7, taps=[1,10,20,30,39], markov_rank=256) |
| Parametros totales | 2B (según MiniCPM5-2B); parámetros exactos no disponibles |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 4096 tokens (valor usado en los ejemplos de `--max-seq`); contexto máximo soportado no disponible |
| Tipos de cuantizacion | INT8 simétrico por canal (`int8_sym_pc_fp16`) con rotación RWHT-128 en atención, MLP denso y `lm_head`; embeddings y normas en BF16; borrador INT8 sin rotación |
| Idiomas soportados | Inglés (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.loom` (`minicpm5-2b-i8.loom`, 2,60 GiB; `minicpm5-2b-dspark-i8.loom`, 341,15 MiB) |

## Arquitectura y entrenamiento

El modelo principal (`minicpm5-2b-i8.loom`) contiene 676 tensores y corresponde a un decodificador denso de tipo Llama con 42 capas, Normalización RMSNorm, codificación posicional rotatoria (RoPE), atención con consultas agrupadas (GQA) y bloques MLP SwiGLU. La cuantización es INT8 simétrico por canal con rotación Hadamard (RWHT-128) aplicada en atención, MLP y `lm_head`, dejando embeddings y normas en BF16. Incluye tokenizador y plantilla de chat embebidos (formato `TTOK`).

El componente sindicado (`minicpm5-2b-dspark-i8.loom`, 108 tensores) es un modelo borrador `Qwen3DSparkModel` de 5 capas con ventanas `block=7`, `taps=[1,10,20,30,39]` y `markov_rank=256`, cuantizado a INT8 simétrico por canal sin rotación. Comparte los embeddings y el `lm_head` con el modelo objetivo. Su función es implementar decodificación especulativa: el borrador propone varios tokens y el modelo objetivo los verifica a continuación, reduciendo el coste por token generado.

No se dispone de información sobre el dataset de entrenamiento del modelo base (número de tokens, composición, métodos de ajuste por RLHF o DPO) ni sobre innovaciones técnicas del MiniCPM5 original, más allá de los detalles de cuantización y del mecanismo especulativo descritos en este repositorio.

## Capacidades

- Generación de texto en inglés y chino.
- Generación de código y resolución de problemas básicos mediante prompting directo (los ejemplos del autor incluyen generación de una función Python de primalidad).
- Decodificación especulativa con el modelo borrador DSpark, con tasas de aceptación medidas entre el 61,3 % y el 72,2 % en los workloads probados.
- Servicio HTTP con API compatible con `/v1/responses` de OpenAI mediante `loom_serve.exe`.
- Inferencia con KV cache en BF16 a 4096 tokens de secuencia máxima configurada.
- No se documentan capacidades de tool calling, agentes, visión, audio, modo de razonamiento extenso (etiquetas think) ni otros modos especiales.

## Casos de uso

- Generación de código en local sobre GPUs de consumo AMD: el modelo puede ejecutarse con `loom_run.exe` en Windows x64 sobre RDNA 4, generando fragmentos de código cortos con baja latencia gracias a la cuantización INT8 y a la decodificación especulativa DSpark (más de 500 tokens/s en los workloads probados).
- Asistente de texto en chino e inglés para aplicaciones pequeñas: el modelo base de 2B maneja conversaciones de varios turnos dentro de la ventana configurada de 4096 tokens, útil en herramientas internas sin acceso a servicios en la nube.
- Servirtorio de modelos autogestionado compatible con la API de OpenAI: `loom_serve.exe` expone `/v1/responses`, permitiendo sustituir endpoints de OpenAI en aplicaciones existentes sin reescribir el cliente.
- Pruebas de decodificación especulativa en investigación: el repositorio incluye el borrador DSpark y los comandos exactos para reproducir los benchmarks de aceptación (61,3 % a 72,2 %) con `--draft`, lo que resulta útil para quienes estudian técnicas de aceleración de inferencia.
- Prototipado en hardware AMD RDNA 4: sirve como ejemplo funcional de cuantización con rotación Hadamard (RWHT-128) y empaquetado `.loom`, útil para desarrolladores que transpilan modelos entre runtimes.
- Evaluación de inferencia a baja temperatura (temperature=0) en tareas de código: el ejemplo del autor usa temperature=0 para obtener salidas deterministas en tareas de programación puntuales.
- Despliegue en equipos de sobremesa con una RX 9070 XT: el tamaño total de pesos (unos 2,94 GiB para modelo y borrador combinados) deja margen de VRAM para la KV cache en tarjetas de gama alta doméstica.

## Benchmarks y rendimiento

Los únicos datos medidos disponibles corresponden a rendimiento en hardware AMD RX 9070 XT (`gfx1201`, Windows x64, KV en BF16), versión 0.0.1-alpha del motor:

| Carga de trabajo | Resultado |
|---|---|
| Prefill M=1024 (chunk) | 31,4 ms (~32.660 tok/s) |
| Decode autoregresivo, caso `2+2` (31 tok, en frío) | 190,7 tok/s (5,24 ms/tok) |
| Decode autoregresivo, caso `prime_py` (199 tok) | 202,4 tok/s (4,94 ms/tok) |
| DSpark, `2+2` (31 tok, 72,2 % aceptación, draft 1,39 ms / verify 6,31 ms) | 532,2 tok/s (1,88 ms/tok, 3,71 tok/ronda) |
| DSpark, `prime_py` (199 tok, 61,3 % aceptación, draft 1,36 ms / verify 6,14 ms) | 514,9 tok/s (1,94 ms/tok, 3,17 tok/ronda) |

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: pesos cuantizados INT8 ~2,60 GiB (modelo principal) + ~341 MiB (borrador), más KV cache BF16 para 4096 tokens; la memoria total dependerá del tamaño de la KV cache y no se especifica exactamente.
- GPUs recomendadas: RX 9070 XT (16 GB, `gfx1201`) probada; Radeon AI PRO R9700 (32 GB, `gfx1201`) compatible binariamente pero sin probar.
- Compatibilidad con GPUs de consumo: sí, probado en una GPU de gama alta para consumidor (RX 9070 XT). No se documenta soporte en otras GPUs AMD ni en NVIDIA/CUDA.
- Opciones de despliegue: motor Loom (`loom_run.exe` para CLI y `loom_serve.exe` para servicio HTTP, con endpoint `/v1/responses`). No se documentan adaptadores para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: disponibles en la tabla de benchmarks con las cifras indicadas arriba.
- Requisitos de sistema: Windows x64 (binarios `loom-0.0.2-alpha-windows-x64-gfx1201.zip`), librería `loom`; el repositorio indica 3,2 GB de tamaño total.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Porcentaje / notas |
|---|---|---|---|---|
| MiniCPM5-2B-Loom (esta ficha) | 2B denso + borrador DSpark | 4096 configurado | Apache 2.0 | Formato `.loom`, INT8, probado en AMD RDNA 4; alpha no oficial |
| openbmb/MiniCPM5-2B | 2B denso | No disponible | Apache 2.0 | Modelo base original; pesos sin cuantizar, sin empaquetado Loom |
| openbmb/MiniCPM5-2B-DSpark | No disponible | No disponible | Apache 2.0 | Modelo borrador original para decodificación especulativa |
| Otras alternativas de la misma categoría | No disponible | No disponible | No disponible | No se dispone de datos comparables en la información proporcionada |

No se dispone de datos de evaluación de calidad de ninguno de los modelos para comparar rendimiento.

## Limitaciones y advertencias

- Es una conversión no oficial y no está afiliada a OpenBMB; conviene verificar la integridad de los ficheros con `SHA256SUMS.txt`, ya que `minicpm5-2b-i8.loom` se empaquetó con `--no-checksums` (sin CRC32C interno).
- El borrador `minicpm5-2b-dspark-i8.loom` está ligado por UUID a `minicpm5-2b-i8.loom` y no puede emparejarse con otras compilaciones `.loom`.
- Versión alpha (0.0.2-alpha): la documentación indica limitaciones conocidas en el README de Loom. Existe un fallo cosmético de etiqueta de metadatos en `0.0.1-alpha` que muestra `model.quant_codec = "int4_sym_g32_fp16"` en `loom_inspect`, aunque el runtime usa `QMET` (INT8).
- Solo se ha probado en Windows x64 y GPU AMD `gfx1201` (RX 9070 XT); no hay pruebas documentadas en otras plataformas.
- Idiomas limitados a inglés y chino; no se documenta cobertura de otros idiomas.
- Riesgo de alucinación no cuantificado: no hay evaluaciones de calidad, sesgos ni tasas de error publicadas.
- El contexto máximo real del MiniCPM5-2B no está documentado; los ejemplos usan 4096 tokens.
- La licencia Apache 2.0 permite uso comercial, con las obligaciones habituales de atribución y conservación de avisos; el repositorio incluye `LICENSE` y `NOTICE`.
- No se documentan capacidades de tool calling, visión ni agentes, por lo que no debería asumirse su disponibilidad sin verificación.

## Enlaces

- Hugging Face: https://huggingface.co/thenukegun10x/MiniCPM5-2B-Loom
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- Modelo borrador: https://huggingface.co/openbmb/MiniCPM5-2B-DSpark
- Repositorio del motor Loom: https://github.com/Thenukegun10x/Loom
- Publicación Loom v0.0.2-alpha: https://github.com/Thenukegun10x/Loom/releases/tag/v0.0.2-alpha
- Limitaciones conocidas de Loom: https://github.com/Thenukegun10x/Loom#known-limitations
