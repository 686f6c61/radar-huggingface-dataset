# oneiron-dev/Qwen3.8-27B-RedHatAI-DFlash2-GGUF

## Resumen

Qwen3.8-27B-RedHatAI-DFlash2-GGUF es un modelo *drafter* (borrador) en formato GGUF publicado por el usuario oneiron-dev, diseñado para acelerar la inferencia de Qwen/Qwen3.8-27B mediante decodificación especulativa con el mecanismo DFlash-2 en llama.cpp. No es un modelo autónomo: propone varios tokens candidatos que el modelo objetivo verifica en paralelo y acepta hasta el primer desacuerdo.

El artefacto se distribuye con 1.976.834.560 parámetros en pesos (cerca de 2.000 millones) y un tamaño de repositorio de 9,2 GB, con dos variantes de cuantización (Q4_0_D2 y Q3_K_M_D2). Su relevancia práctica es de rendimiento: en una RTX 4090 con decodificación greedy sobre 80 prompts reservados de IFEval, el autor reporta 140,12 tokens/s frente a 51,94 tokens/s del modelo objetivo sin drafter, un factor de 2,6978x.

La licencia es Apache 2.0 y el modelo base declarado es Qwen/Qwen3.8-27B, con relación `drafter`. El repositorio está etiquetado como compatible con endpoints y orientado a generación de texto en inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo drafter para decodificacion especulativa DFlash-2 sobre Qwen3.8-27B); detalles internos no disponibles |
| Parametros totales | 1.976.834.560 (pesos del drafter, segun metadatos del Hub) |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible como valor propio; el ejemplo de despliegue usa `-c 4096` con el modelo objetivo |
| Tipos de cuantizacion | Q4_0_D2 (variante rapida) y Q3_K_M_D2 (menor huella); el benchmark usa Q4_0_D2 |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (`Qwen3.8-27B-RedHatAI-DFlash2-Q4_0.gguf`, `Qwen3.8-27B-RedHatAI-DFlash2-Q3_K_M.gguf`) |

## Arquitectura y entrenamiento

El modelo es un drafter especulativo para el esquema DFlash-2 implementado en llama.cpp (`--spec-type draft-dflash2`). El mecanismo funciona asi: el drafter genera hasta 7 tokens candidatos (`--spec-draft-n-max 7`, `--spec-draft-p-min 0`) y el modelo objetivo Qwen3.8-27B los verifica en una sola pasada, conservando la prefijacion correcta hasta el primer token discrepante. Esto reduce el numero de pasos de decodificacion secuencial del modelo grande, que es el cuello de botella en inferencia autoregresiva con un solo usuario.

La model card menciona un ajuste de vocabulario denominado VocaTrim d2t-98K sobre la cabeza Q4_0 aplicada a Q4_0_D2/Q3_K_M_D2, con una mejora declarada de 1,0447x frente al drafter de z-lab en un conjunto fresco de IFEval-80. No se publican datos sobre tokens de entrenamiento, composicion del dataset, uso de RLHF/DPO ni detalles de la arquitectura interna del drafter (numero de capas, dimensiones, atencion). El autor indica que el drafter no puede responder por si solo y que debe cargarse junto al modelo objetivo.

## Capacidades

- Generacion de tokens candidatos para decodificacion especulativa sobre Qwen3.8-27B en llama.cpp.
- Verificacion conjunta de hasta 7 tokens propuestos por paso (`--spec-draft-n-max 7`).
- Compatibilidad con el formato conversacional del modelo objetivo (`--jinja`, pipeline `text-generation`).
- Funcionamiento en modo servidor de texto (`llama-server`) con un solo slot (`-np 1`).
- Soporte de cuantizacion Q4_0_D2 y Q3_K_M_D2 para equilibrios distintos de velocidad y memoria.
- No dispone de capacidades propias de razonamiento, codigo, matematicas, vision, tool calling ni agentes: esas capacidades residen en el modelo objetivo Qwen3.8-27B.
- No es un modelo autonomo: no puede usarse sin el modelo base.

## Casos de uso

- Inferencia local interactiva para un unico usuario: el drafter reduce el tiempo entre tokens en un 2,70x segun el autor, lo que hace viable la conversacion fluida con un modelo de 27B cuantizado en una GPU de consumo como la RTX 4090.
- Chat con contexto conversacional de hasta 4096 tokens: la configuracion recomendada (`-c 4096 -np 1 -fa on --cache-type-k q8_0 --cache-type-v q8_0`) mantiene el uso de VRAM por debajo de los 18,3 GB medidos, permitiendo sesiones de chat multi-turno en memoria de 24 GB.
- Despliegue de servidor de texto personal con llama-server: el comando documentado descarga objetivo y drafter y arranca el servidor sin proyector de vision (`--no-mmproj`), adecuado para asistentes de texto en estaciones de trabajo.
- Evaluacion comparativa de tecnicas de decodificacion especulativa: el repositorio sirve como referencia reproducible para medir el impacto de DFlash-2 frente a decodificacion plana o frente al drafter de z-lab en el mismo hardware.
- Prototipado de pipelines de generacion de texto en ingles donde la latencia por token es critica y el throughput de un solo flujo importa mas que el procesamiento por lotes.
- Integracion en entornos de desarrollo con llama.cpp compilado con CUDA y soporte de Qwen3.8 y `draft-dflash2` (el autor uso la build `b13171`), como banco de pruebas para ajustar parametros de especulacion (`n-max`, `p-min`).
- Escenarios con restriccion de memoria: la variante Q3_K_M_D2 ocupa menos disco y algo menos de VRAM (18.086 MiB de pico frente a 18.238 MiB de Q4_0_D2), util en GPUs con margen ajustado.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados, `verified: false`) sobre 80 prompts reservados de IFEval con decodificacion greedy en una RTX 4090:

| Metrica | Valor |
|---|---|
| Tasa de decodificacion ponderada con Q4_0_D2 | 140,12 tokens/s |
| Tasa de decodificacion sin drafter (UD-Q4_K_M plano) | 51,94 tokens/s |
| Aceleracion Q4_0_D2 frente a UD-Q4_K_M plano | 2,6978x |
| Aceleracion frente al drafter de z-lab en IFEval-80 fresco (tras VocaTrim d2t-98K) | 1,0447x |
| VRAM pico con la variante rapida | 18.238 MiB |
| VRAM pico con la variante compacta (Q3_K_M_D2) | 18.086 MiB |

El autor indica que en una prueba matematica mas pequena el drafter de z-lab fue mas rapido, y que estas cifras miden velocidad de decodificacion, no tiempo hasta el primer token. No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: 18.238 MiB de pico con Q4_0_D2 y 18.086 MiB con Q3_K_M_D2, sumando el modelo objetivo Qwen3.8-27B en UD-Q4_K_M y el drafter.
- GPU recomendadas: RTX 4090 (24 GB) es el hardware de referencia del benchmark; caben tambien en GPUs de 24 GB o superiores (RTX 3090, A10G, L4 no por memoria, A100/H100 con holgura amplia).
- Cabe en GPU de consumo: si, en tarjetas de 24 GB como la RTX 4090, siempre que se use el modelo objetivo en cuantizacion Q4 y se limite el contexto.
- Opciones de despliegue: llama.cpp con compilacion CUDA que incluya soporte de Qwen3.8 y `draft-dflash2` (build `b13171` usada por el autor); `llama-server` con `-md` para cargar el drafter; no se documentan opciones para vLLM, Ollama ni TGI.
- Parametros de ejecucion recomendados: `-ngl 99 -ngld 99 -c 4096 -np 1 -t 1 -tb 1 -b 512 -ub 512 -fa on --cache-type-k q8_0 --cache-type-v q8_0 --cache-ram 0 --no-cache-idle-slots --jinja --no-webui --poll 0`.
- Latencia y throughput: 140,12 tokens/s de decodificacion ponderada en RTX 4090 con un usuario y greedy; el tiempo hasta el primer token no se ha medido ni reportado.
- El autor desaconseja el drafter para servir por lotes o cuando se requiera literalmente la redaccion original de Qwen, ya que una eleccion de token cercana puede alterar el resto de la respuesta.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oneiron-dev/Qwen3.8-27B-RedHatAI-DFlash2-GGUF | 1.976.834.560 (drafter) | No disponible (ejemplo con 4096) | 140,12 tok/s; 2,6978x sobre plano; 1,0447x sobre z-lab en IFEval-80 | Apache 2.0 | GGUF en Hugging Face |
| z-lab/Qwen3.8-27B-DFlash2-GGUF | No disponible | No disponible | Mas rapido que este modelo en una prueba matematica pequena segun el autor; 1,0447x por debajo en IFEval-80 | No disponible | GGUF en Hugging Face |
| Qwen/Qwen3.8-27B (objetivo, sin drafter) | No disponible | No disponible | 51,94 tok/s en RTX 4090 con UD-Q4_K_M plano | No disponible | Hugging Face |

## Limitaciones y advertencias

- El modelo no puede usarse de forma autonoma: requiere Qwen3.8-27B como modelo objetivo y una version de llama.cpp con soporte de `draft-dflash2`.
- La decodificacion especulativa puede alterar la salida respecto a la decodificacion plana: una eleccion de token aproximada modifica el resto de la respuesta, por lo que no es adecuado cuando se exige fidelidad literal al modelo base.
- El rendimiento cae en escenarios de servicio por lotes; el autor recomienda arrancar sin drafter en esos casos.
- Las cifras de benchmark son declaradas por el autor y no estan verificadas (`verified: false`); ademas, se midio velocidad de decodificacion, no tiempo hasta el primer token.
- El modelo esta etiquetado solo en ingles; no se declara soporte multilingue.
- Los detalles de arquitectura, entrenamiento y sesgos del drafter no estan disponibles, lo que limita la evaluacion de riesgos de alucinacion o sesgo introducidos por el propio drafter.
- La licencia Apache 2.0 del drafter no cubre por si sola el uso del modelo base Qwen3.8-27B, cuyas condiciones deben verificarse por separado.
- El uso de VRAM pico de 18,2 GB deja poco margen en GPUs de 24 GB si se amplia el contexto o se activa el proyector de vision.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/oneiron-dev/Qwen3.8-27B-RedHatAI-DFlash2-GGUF
- Metadatos de la release en JSON: https://huggingface.co/oneiron-dev/Qwen3.8-27B-RedHatAI-DFlash2-GGUF/resolve/main/oneiron-release.json
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- GGUF del modelo objetivo: https://huggingface.co/unsloth/Qwen3.8-27B-GGUF
- Drafter alternativo de z-lab: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2-GGUF
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Dataset de evaluacion: https://huggingface.co/datasets/google/IFEval
