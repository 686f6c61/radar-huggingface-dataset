# Xylolabs/granite-3.3-8b-base-Tenstorrent-Tensix

## Resumen

Granite 3.3 8B Base para Tenstorrent Tensix es una cuantizacion del modelo base `ibm-granite/granite-3.3-8b-base` de IBM, publicada por Xylolabs y orientada especificamente al hardware de aceleradores Tensix de Tenstorrent (arquitecturas Wormhole y Blackhole). No se trata de un modelo nuevo entrenado desde cero, sino de pesos reempaquetados en formatos de bloque de coma flotante (block floating point) BFP4 y BFP8, compatibles con la pila de software `tt-metal`/`ttnn`.

El objetivo es permitir la inferencia del modelo Granite 3.3 de 8.000 millones de parametros en tarjetas Tenstorrent, un ecosistema alternativo a las GPU de NVIDIA, con formatos de cuantizacion nativos del silicio Tensix. El repositorio incluye tanto los pesos en formato de rejilla (grid) como versiones empaquetadas como tiles Tensix, ademas de scripts de empaquetado y verificacion.

La relevancia actual reside en la diversificacion del hardware de inferencia: ofrece una via para desplegar un modelo de texto de 8B con licencia Apache 2.0 sobre aceleradores no-NVIDIA, manteniendo una divergencia controlada respecto al modelo en BF16 (KL medio de 0,00103 para BFP8 y 0,05429 para BFP4 sobre 8.184 posiciones de texto en ingles y coreano).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Granite 3.3 8B Base) |
| Parametros totales | 8.000 millones (aproximado, segun modelo base) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | BFP4 (bfloat4_b), BFP8 (bfloat8_b); resto de pesos en bf16; tambien Q4_K_M via GGUF en repo separado |
| Idiomas soportados | en (ingles) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (grid y tile-packed), GGUF (repo separado) |

## Arquitectura y entrenamiento

El modelo es una cuantizacion post-entrenamiento del base `ibm-granite/granite-3.3-8b-base`. La arquitectura subyacente es un transformer decoder-only de aproximadamente 8.000 millones de parametros, preentrenado por IBM. Xylolabs no reentrena el modelo: aplica un proceso de cuantizacion basado en block floating point (BFP) sobre las matrices de atencion y MLP, dejando el resto de pesos en bf16. El metodo se documenta en el repositorio `tensix-bfp-gptq`.

Los formatos BFP4 y BFP8 son nativos del silicio Tensix: agrupan bloques de valores con un exponente compartido y mantienen la mantisa en 4 u 8 bits. El repositorio ofrece dos variantes por formato: una en rejilla estandar y otra empaquetada como tiles Tensix (`*-packed/`), que se cargan directamente con `tensix-runner`. La fidelidad se mide con divergencia KL frente al modelo en BF16 sobre 8.184 posiciones de texto en ingles y coreano: 0,00103 (BFP8) y 0,05429 (BFP4). El tokenizador y los ajustes de EOS originales se conservan.

## Capacidades

- Generacion de texto autoregresiva (modelo base, sin plantilla de chat; continua texto).
- Razonamiento y conocimiento general heredados de Granite 3.3 8B Base.
- Generacion de codigo y matematicas (capacidades del modelo base, no verificadas en esta ficha).
- Soporte multilingue limitado: la model card declara unicamente ingles.
- No incluye modo de razonamiento explicito ni etiquetas think (es un modelo base).
- No se documentan capacidades de vision, audio ni tool calling en esta cuantizacion.
- Inferencia sobre hardware Tenstorrent Tensix (Wormhole y Blackhole) mediante `ttnn`.
- Compatibilidad con `transformers` en GPU/CPU usando el formato bf16 de los pesos no cuantizados.

## Casos de uso

- Despliegue en aceleradores Tenstorrent: ejecutar un modelo de 8B sobre Wormhole o Blackhole usando los tiles empaquetados y `tensix-runner`, evitando dependencia de GPU NVIDIA.
- Investigacion en cuantizacion BFP: usar los pares BFP4/BFP8 y sus metricas KL como referencia para estudiar el impacto de la cuantizacion por bloques en tareas de generacion.
- Prototipado de continuacion de texto: al ser un modelo base sin plantilla de chat, encaja en tareas de completado, resumen extractivo o generacion de borradores donde no se requiere dialogo.
- Evaluacion de hardware alternativo: comparar latencia y fidelidad de Tensix frente a GPU consumer usando el mismo modelo base como referencia comun.
- Generacion de codigo en pipelines internos: el modelo base puede completar fragmentos de codigo, aunque sin garantias de tool calling.
- Benchmarking de infraestructura: emplear las variantes BFP4 y BFP8 para medir throughput y consumo energetico en placas Tenstorrent dentro de un banco de pruebas.
- Educacion y experimentacion: servir como ejemplo practico de flujo de cuantizacion (pack/verify) con scripts incluidos en el repositorio.

## Benchmarks y rendimiento

| Variante | Tamano empaquetado (GB) | KL medio vs BF16 |
|---|---|---|
| Xylolabs BFP4 (`bfp4/`) | 4,886 | 0,05429 |
| Xylolabs BFP4 packed (`bfp4-packed/`) | 5,291 | 0,05429 |
| Xylolabs BFP8 (`bfp8/`) | 8,871 | 0,00103 |
| Xylolabs BFP8 packed (`bfp8-packed/`) | 9,275 | 0,00103 |
| Xylolabs Q4_K_M (llama.cpp) | 4,943 | 0,05298 |

La metrica KL cubre 8.184 posiciones de texto en ingles y coreano. No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible; el repositorio remite a `BENCHMARKS.md` para la comparacion completa con rivales.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent Wormhole y Blackhole (silicio Tensix).
- VRAM/memoria: los pesos empaquetados ocupan entre 4,886 GB (BFP4) y 9,275 GB (BFP8); se requiere memoria de dispositivo suficiente para pesos, activaciones y cache KV.
- GPU consumer: no es el objetivo; la variante Q4_K_M (4,943 GB) publicada en repo GGUF separado permite inferencia en llama.cpp sobre hardware convencional.
- Despliegue: `ttnn`/`tt-metal` con `tensix-runner` para Tensix; `transformers` para la variante bf16; llama.cpp para el GGUF Q4_K_M.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Hardware objetivo |
|---|---|---|---|---|
| Xylolabs Granite 3.3 8B Base Tensix (esta ficha) | ~8B | no disponible | Apache 2.0 | Tenstorrent Tensix |
| ibm-granite/granite-3.3-8b-base | ~8B | no disponible | Apache 2.0 | GPU/CPU generico |
| Xylolabs granite-3.3-8b-base-GGUF (Q4_K_M) | ~8B | no disponible | Apache 2.0 | CPU/GPU via llama.cpp |

La comparativa se limita al ecosistema Granite 3.3 8B; no se dispone de datos de rendimiento de tareas para comparar con alternativas de otros fabricantes.

## Limitaciones y advertencias

- Modelo base sin plantilla de chat: no esta ajustado para instrucciones ni dialogo; produce continuaciones de texto.
- Idiomas: la model card declara unicamente ingles; el coreano aparece solo en el conjunto de evaluacion KL, no como idioma soportado oficialmente.
- Cuantizacion BFP4 con divergencia notable (KL 0,05429): puede degradar la calidad en tareas sensibles; BFP8 es la opcion conservadora.
- Dependencia de hardware y software especificos: los tiles empaquetados requieren `tensix-runner` (version 1cd8d64 o posterior) y la pila `tt-metal`/`ttnn`.
- Riesgo de alucinacion inherente al modelo base; no se documentan mitigaciones adicionales.
- Sesgos: no se detallan en la informacion proporcionada; se heredan los del modelo base de IBM.
- Licencia Apache 2.0 permite uso comercial, pero conviene revisar el archivo `NOTICE` por los cambios introducidos por Xylolabs.
- No se documentan benchmarks de tareas ni latencias, lo que dificulta estimar el rendimiento en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-3.3-8b-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/ibm-granite/granite-3.3-8b-base
- Repositorio de codigo de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Tensix runner: https://github.com/XylolabsInc/tensix-runner/tree/1cd8d64fb829993e939e63bf24aa222678e4f3c6
- Variante GGUF Q4_K_M: https://huggingface.co/Xylolabs/granite-3.3-8b-base-GGUF
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Benchmarks completos: https://huggingface.co/Xylolabs/granite-3.3-8b-base-Tenstorrent-Tensix/blob/main/BENCHMARKS.md
- Licencia: https://huggingface.co/Xylolabs/granite-3.3-8b-base-Tenstorrent-Tensix/blob/main/LICENSE
