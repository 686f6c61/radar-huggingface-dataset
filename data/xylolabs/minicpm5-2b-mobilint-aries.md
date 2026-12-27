# Xylolabs/MiniCPM5-2B-Mobilint-ARIES

## Resumen

MiniCPM5-2B-Mobilint-ARIES es un paquete cuantizado en formato `.mxqpack` del modelo openbmb/MiniCPM5-2B, preparado por Xylolabs para ejecutarse en la NPU Mobilint ARIES (MLA100). El modelo base es un transformer denso de 2.000 millones de parametros desarrollado por OpenBMB, disenado para despliegue local y en dispositivo, con soporte para ingles, chino y otros idiomas.

La relevancia de esta ficha radica en que demuestra la portabilidad de un modelo de 2B a aceleradores NPU especificos mediante cuantizacion W8A16 (Global8), manteniendo una fidelidad de salida alta respecto al modelo FP32 original (95,31% de coincidencia top-1 en WikiText-2 y 95,70% en prompts de chat). Se distribuye bajo licencia Apache-2.0 y incluye herramientas abiertas de compilacion, runtime y driver (`aries-open-compiler`, `aries-open-runtime`, `aries-open-driver`).

El bundle ocupa 2,83 GB y consume 2,12 GiB de DRAM de la NPU, con un rendimiento medido de 22,47 tok/s en generacion (`tg128`) y 101,3 ms de TTFT con prompt de 13 tokens en una MLA100 con PCIe 4.0 x8.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia MiniCPM5, derivado de MiniCPM) |
| Parametros totales | 2B (según nomenclatura del modelo base) |
| Parametros activos | no disponible (modelo denso) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | W8A16 (Global8) en formato `.mxqpack` |
| Idiomas soportados | Ingles, chino, multilingue |
| Licencia | Apache-2.0 |
| Formato de pesos | `.mxqpack` (bundle para NPU Mobilint ARIES / MLA100) |

## Arquitectura y entrenamiento

El modelo base, openbmb/MiniCPM5-2B, es un transformer denso de 2B de parametros que escala la receta de entrenamiento de la serie MiniCPM5, iniciada con MiniCPM5-1B. OpenBMB indica que el modelo alcanza SOTA en la categoria de 2B open source y es competitivo con modelos de 4B en codigo, matematicas, comprension de contexto largo, uso de herramientas y tareas agenticas. No se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO.

Esta publicacion concreta es una version cuantizada y empaquetada por Xylolabs (Jiyong Youn / hletrd) para la NPU Mobilint MLA100. La cuantizacion es W8A16 con esquema Global8, compilada con `aries-open-compiler` (commit `ce5b43b`) y compatible con `aries-open-runtime` (>= `2933c50`) y `aries-open-driver` (`13c3856`). Se recomienda `aries-rt` v0.1.5 o posterior, ya que versiones anteriores tokenizan de forma incorrecta scripts como tailandes o hindi. La evaluacion se realizo con 8 nucleos en prefill por lotes (`M=64`) y decodificacion greedy.

## Capacidades

- Generacion de texto en ingles, chino y multilingue.
- Razonamiento, matematicas y generacion de codigo segun las capacidades del modelo base.
- Uso de herramientas (tool calling) y tareas agenticas, segun destaca la model card del modelo base.
- Comprension de contexto largo (mencionada en la model card del base).
- Ejecucion en NPU mediante el runtime `aries-rt`, no en GPU convencional.
- Modo chat mediante la bandera `--chat` de `aries-rt pack-llm`.

## Casos de uso

- Inferencia local en dispositivo con NPU: despliegue de un LLM de 2B en hardware Mobilint MLA100 para asistentes empotrados con bajo consumo (23,98 W medidos) y latencia baja (TTFT 101,3 ms).
- Atencion al cliente automatizada en ingles y chino: conversaciones multi-turno con un modelo denso de 2B que cabe en 2,12 GiB de DRAM de NPU.
- Generacion de codigo asistida en entornos con restricciones de energia: el modelo base compite con modelos de 4B en tareas de codigo, y esta version cuantizada permite su ejecucion en NPU.
- Pipelines agenticos con tool calling: integracion del bundle en `aries-rt` para tareas de varios pasos, aprovechando las capacidades agenticas del modelo base.
- Prototipado y evaluacion de modelos cuantizados: comparacion de fidelidad respecto a FP32 (KL de 0,0043 en WikiText-2) para validar esquemas de cuantizacion W8A16.
- Investigacion en despliegue NPU: uso de los repositorios `aries-open-compiler`, `aries-open-runtime` y `aries-open-driver` para reproducir el empaquetado y la evaluacion.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Precision | W8A16 (Global8) |
| Tamano del bundle | 2,83 GB |
| DRAM de NPU | 2,12 GiB |
| WikiText-2 (256 tokens) | KL 0,0043, 95,31% top-1 vs FP32 |
| Chat EN+KO | KL 0,0073, 95,70% top-1 vs FP32 |
| Throughput generacion (`tg128`) | 22,47 tok/s |
| TTFT (prompt de 13 tokens) | 101,3 ms |
| Consumo | 23,98 W |
| Eficiencia | 1,067 J/token |

Condiciones de medida: Mobilint MLA100 (PCIe 4.0 x8, firmware 1.2.8), Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS, decodificacion greedy, prefill por lotes Global8 con `M=64`. No se han publicado resultados de benchmarks del modelo base (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Requiere una NPU Mobilint ARIES (MLA100) accesible en `/dev/aries0`; no esta pensado para ejecucion en GPU convencional.
- DRAM de NPU necesaria: 2,12 GiB para el bundle W8A16.
- Tamano en disco del bundle: 2,83 GB.
- Software requerido: `aries-open-driver` (commit `13c3856`), `aries-open-runtime` (>= `2933c50`) y `aries-rt` v0.1.5 o posterior.
- Entorno de medida: PCIe 4.0 x8, firmware 1.2.8, Ryzen 5 9600X, 64 GB DDR5, Ubuntu 26.04.1 LTS.
- Rendimiento medido: 22,47 tok/s en generacion, TTFT de 101,3 ms con prompt de 13 tokens, 23,98 W de consumo.
- No se dispone de datos de despliegue en vLLM, llama.cpp, Ollama o TGI para este bundle especifico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MiniCPM5-2B-Mobilint-ARIES | 2B (denso) | no disponible | `.mxqpack` (W8A16) | Apache-2.0 | HF (Xylolabs) |
| openbmb/MiniCPM5-2B | 2B (denso) | no disponible | safetensors (FP, segun repo base) | Apache-2.0 | HF (OpenBMB) |
| openbmb/MiniCPM5-1B | 1B (denso) | no disponible | no disponible | no disponible | HF (OpenBMB) |

No se dispone en la informacion proporcionada de resultados numericos comparativos con otros modelos de 2B o 4B.

## Limitaciones y advertencias

- El bundle esta ligado a hardware especifico (NPU Mobilint MLA100) y al runtime `aries-rt`; no es portable a GPU sin reconversion.
- Versiones de `aries-rt` anteriores a v0.1.5 tokenizan incorrectamente scripts como tailandes o hindi.
- La cuantizacion W8A16 introduce una pequena perdida de fidelidad respecto a FP32 (KL 0,0043 en WikiText-2, KL 0,0073 en chat).
- No se dispone de datos sobre sesgos, tasas de alucinacion ni longitud de contexto del modelo base en la informacion disponible.
- El proyecto es una iniciativa comunitaria independiente, no afiliada ni respaldada por Mobilint, Inc.; Mobilint y ARIES son marcas de Mobilint.
- Aunque la licencia es Apache-2.0, conviene revisar el archivo NOTICE para atribuciones y marcas.
- El numero de descargas y likes del repositorio es 0 en el momento de la consulta, lo que indica un modelo muy reciente y poco validado por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/MiniCPM5-2B-Mobilint-ARIES
- Modelo base: https://huggingface.co/openbmb/MiniCPM5-2B
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
- Repo MiniCPM: https://github.com/OpenBMB/MiniCPM
- Wiki MiniCPM: https://openbmb.cn/docs/
- UltraData: https://ultradata.openbmb.cn/
- Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- arXiv 2602.09003 (referenciado en tags)
- aries-open-compiler: https://github.com/XylolabsInc/aries-open-compiler
- aries-open-runtime: https://github.com/XylolabsInc/aries-open-runtime
- aries-open-driver: https://github.com/XylolabsInc/aries-open-driver
- npu-benchmarks: https://github.com/XylolabsInc/npu-benchmarks
- tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del bundle: BENCHMARKS.md y MANIFEST en el repositorio de Hugging Face
