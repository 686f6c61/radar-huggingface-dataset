# semihbceylan/SBC-Bilge-9B-Instruct-GGUF

## Resumen

SBC-Bilge-9B-Instruct-GGUF es la version cuantizada en formato GGUF de SBC-Bilge-9B-Instruct, un modelo de chat en turco afinado por el usuario semihbceylan a partir de Bilge-9B-Base, el modelo base de 9.031.693.312 parametros desarrollado por TUBITAK BILGEM. El modelo resuelve la necesidad de disponer de un asistente conversacional en turco que pueda ejecutarse localmente sin conexion mediante llama.cpp, con soporte de razonamiento hibrido (modo con etiquetas think activado o desactivado).

La relevancia actual radica en que ofrece una alternativa abierta y ejecutable en hardware de consumo para tareas en turco, con resultados medidos en conjuntos de prueba completos en turco (GSM8K-TR, ARC-TR, PIQA-TR). El repositorio incluye tres cuantizaciones (Q4_K_M, Q8_0 y BF16) con tamanos de 5,5 GB, 9,6 GB y 18,1 GB respectivamente, lo que permite desplegarlo desde un portatil con Apple Silicon hasta una GPU con 19 GB de VRAM.

Se trata de un trabajo comunitario independiente, no afiliado ni respaldado por TUBITAK BILGEM, distribuido bajo la licencia TUBITAK Bilge Community License 1.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base Bilge-9B-Base de TUBITAK BILGEM; no se detalla en la informacion proporcionada) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 |
| Idiomas soportados | turco (tr) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License) |
| Formato de pesos | GGUF (llama.cpp) |
| Tokenizer | propio de Bilge (`bilge`) |
| Version minima de llama.cpp | b13209 |
| Ajustes recomendados | temperature 0.6, top_p 0.9, repeat-penalty 1.0 (incluidos en los archivos) |

## Arquitectura y entrenamiento

No se dispone de detalles sobre la arquitectura interna del modelo base Bilge-9B-Base en la informacion proporcionada (tipo de transformer, atencion, datos de entrenamiento, numero de tokens, uso de RLHF o DPO). Lo que si se documenta es el proceso de construccion de esta version GGUF: el adaptador LoRA de SBC-Bilge-9B-Instruct se fusiono con Bilge-9B-Base, y el modelo resultante se convirtio a GGUF mediante `convert_hf_to_gguf.py` (BF16) con llama.cpp en el commit `5303dd9c7`, y posteriormente se cuantizo con `llama-quantize` sin usar imatrix. Los archivos conservan el tokenizer propio de Bilge y su plantilla de chat.

La innovacion tecnica destacable es el modo de razonamiento hibrido: el modelo puede responder directamente o bien generar un bloque de razonamiento interno delimitado por etiquetas think antes de la respuesta final. Este comportamiento se controla mediante el parametro `enable_thinking` en la plantilla de chat (`--chat-template-kwargs '{"enable_thinking":false}'` para respuestas directas). Segun los resultados publicados, el modo con razonamiento mejora de forma notable el rendimiento en matematicas (GSM8K-TR pasa de 67,4 % a 74,0 %).

## Capacidades

- Generacion de texto conversacional en turco, con soporte de conversaciones multi-turno.
- Razonamiento hibrido: modo con etiquetas think (razonamiento previo a la respuesta) y modo directo sin razonamiento, seleccionable por parametro.
- Razonamiento matematico en turco (evaluado en GSM8K-TR).
- Razonamiento de sentido comun y comprension linguistica en turco (evaluado en ARC-TR y PIQA-TR).
- Ejecucion local sin conexion a internet mediante llama.cpp.
- Servidor compatible con API de OpenAI mediante `llama-server` (endpoint en http://localhost:8080).
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Capacidad multilingue: limitada al turco segun los metadatos del modelo.
- No se documentan capacidades de vision, audio, tool calling ni uso de agentes en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en turco: el modelo puede atender conversaciones multi-turno completamente sin conexion mediante `llama-cli` o `llama-server`, lo que lo hace adecuado para entornos con requisitos de privacidad o sin acceso a internet.
- Resolucion de problemas matematicos en turco: con el modo de razonamiento activado alcanza un 74,0 % en GSM8K-TR, por lo que es util como tutor o asistente de calculo para usuarios turcohablantes.
- Integracion en aplicaciones mediante API compatible con OpenAI: `llama-server` expone un endpoint local que permite sustituir llamadas a APIs en la nube en prototipos y herramientas internas.
- Despliegue en portatiles Apple Silicon: con la cuantizacion Q4_K_M (5,5 GB) se obtienen aproximadamente 19 token/s en un M4 Mac, lo que permite usar el modelo como asistente personal en equipos de consumo.
- Evaluacion y experimentacion con razonamiento hibrido: la posibilidad de activar o desactivar el modo think permite comparar calidad frente a latencia en un mismo modelo, util para investigacion sobre tecnicas de razonamiento.
- Procesamiento de texto en turco en entornos con GPU limitada: la version Q4_K_M cabe en unos 6 GB de RAM/VRAM, lo que permite ejecutarlo en GPUs de gama media o incluso en CPU.
- Demo interactiva en navegador: el autor ofrece un Space de Hugging Face para probar el modelo sin instalacion, util para evaluacion rapida antes de desplegarlo.

## Benchmarks y rendimiento

Resultados medidos con el archivo Q8_0 de este repositorio, en conjuntos de prueba completos en turco y con decodificacion greedy:

| Test | Bilge-9B-Base | Instruct, sin razonamiento | Instruct, con razonamiento |
|---|---|---|---|
| GSM8K-TR (1314 preguntas) | 56,2 % | 67,4 % | 74,0 % |
| ARC-TR (1167 preguntas) | 76,0 % | 71,3 % | 76,3 % |
| PIQA-TR (1833 preguntas) | 69,7 % | 69,8 % | no disponible |

Rendimiento de inferencia declarado: aproximadamente 19 token/s con Q4_K_M en un M4 Mac. No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion: Q4_K_M unos 6 GB; Q8_0 unos 10,5 GB; BF16 unos 19 GB.
- GPU recomendadas: no se especifican modelos concretos en la informacion proporcionada; por tamano, las cuantizaciones Q4_K_M y Q8_0 caben en GPUs de consumo con 8-12 GB de VRAM, y BF16 requiere aproximadamente 19 GB (por ejemplo, GPUs de 24 GB).
- Compatibilidad con GPU de consumo: si, con Q4_K_M (5,5 GB) y Q8_0 (9,6 GB); BF16 (18,1 GB) queda fuera de la mayoria de GPUs de consumo.
- Despliegue: llama.cpp (version b13209 o superior), con `llama-cli` para chat y `llama-server` para API compatible con OpenAI; compilacion con `-DGGML_CUDA=ON` para NVIDIA.
- Latencia y throughput: aproximadamente 19 token/s con Q4_K_M en un M4 Mac; no se proporcionan datos para GPU.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La unica comparacion documentada es interna, entre el modelo base Bilge-9B-Base y las dos variantes de Instruct (con y sin razonamiento), reflejada en la tabla de benchmarks.

## Limitaciones y advertencias

- Idioma: el modelo esta disenado y evaluado exclusivamente para turco (tag `tr`); no se documenta rendimiento en otros idiomas.
- Riesgo de alucinacion: no se documenta una evaluacion especifica de alucinacion; como modelo de 9B, cabe esperar errores factuales en dominios no cubiertos por sus datos de entrenamiento.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada.
- Licencia: se aplica la TUBITAK Bilge Community License 1.0 junto con una Acceptable Use Policy; es necesario revisar `LICENSE` y `NOTICE` antes de cualquier uso comercial, ya que las condiciones concretas no se detallan en la informacion proporcionada.
- Caracter comunitario: es un trabajo independiente no afiliado ni respaldado por TUBITAK BILGEM; la calidad del afinado no esta avalada por el desarrollador del modelo base.
- Cuantizacion sin imatrix: los archivos se generaron con `llama-quantize` sin imatrix, lo que puede implicar una perdida de calidad algo mayor en las cuantizaciones bajas respecto a metodos con calibracion.
- Requiere llama.cpp b13209 o superior; versiones anteriores no soportan el modelo.
- No se documenta la longitud de contexto maxima ni capacidades de tool calling o agentes, por lo que no deben asumirse en produccion.
- El modo de razonamiento incrementa la latencia al generar tokens adicionales dentro de las etiquetas think; para respuestas directas debe desactivarse explicitamente.

## Enlaces

- Repositorio GGUF: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-GGUF
- Modelo Instruct original: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Demo en navegador (Space): https://huggingface.co/spaces/semihbceylan/SBC-Bilge-9B-Instruct
- Licencia: https://bilge.gov.tr/license
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
