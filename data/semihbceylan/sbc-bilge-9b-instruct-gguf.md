# semihbceylan/SBC-Bilge-9B-Instruct-GGUF

## Resumen

SBC-Bilge-9B-Instruct-GGUF es la distribucion en formato GGUF de SBC-Bilge-9B-Instruct, un modelo de conversacion en turco afinado por semihbceylan a partir de Bilge-9B-Base, el modelo base desarrollado por TUBITAK BILGEM. Resuelve la necesidad de ejecutar un modelo de chat en turco de forma local, sin conexion a internet, mediante llama.cpp y con distintos niveles de cuantizacion segun la memoria disponible.

El modelo cuenta con 9.031.693.312 parametros (unos 9B) y un modo de razonamiento hibrido: en preguntas dificiles genera primero un bloque de razonamiento con etiquetas think y despues responde; este modo puede desactivarse para obtener respuestas directas. Es relevante ahora porque publica mediciones en espanol de benchmarks turcos (GSM8K-TR, ARC-TR, PIQA-TR), ofrece archivos desde BF16 (18,1 GB) hasta Q2_K (3,6 GB) con valores de perplexity medidos, y ya funciona con llama.cpp a partir de la version b13209.

La ficha describe el repositorio GGUF y su modelo origen: la arquitectura exacta del transformer y los datos de preentrenamiento no se detallan en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer, no especificada en detalle (no disponible) |
| Parametros totales | 9.031.693.312 (~9B) |
| Parametros activos | No aplica (no es MoE, segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M, Q3_K_M, Q2_K (GGUF, llama.cpp) |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License, via `license: other`) |
| Formato de pesos | GGUF (BF16, Q8_0, Q4_K_M, Q3_K_M, Q2_K) |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura interna ni los datos de preentrenamiento de Bilge-9B-Base. Se sabe que SBC-Bilge-9B-Instruct es un ajuste fino sobre Bilge-9B-Base con adapter LoRA que se fusiono con el modelo base para generar los archivos GGUF; los detalles de entrenamiento se remiten a la pagina del modelo principal semihbceylan/SBC-Bilge-9B-Instruct.

En la conversion se empleo `convert_hf_to_gguf.py` de llama.cpp (commit `5303dd9c7`) para BF16 y `llama-quantize` para las demas cuantizaciones. BF16, Q8_0 y Q4_K_M no usaron imatrix; Q3_K_M y Q2_K se generaron a partir de Q8_0 con un imatrix calculado con llama.cpp 1.2.0 sobre texto de Wikipedia en turco. Los archivos incluyen el tokenizer propio de Bilge (`bilge`) y su plantilla de chat. La innovacion destacable es el modo de razonamiento hibrido (thinking mode activable/desactivable) y los ajustes recomendados de generacion incrustados en los archivos (temperature 0.6, top_p 0.9, repeat-penalty 1.0).

## Capacidades

- Generacion de texto y conversacion multi-turno en turco (pipeline `text-generation`, tipo conversacional).
- Razonamiento hibrido: en preguntas dificiles genera un bloque de razonamiento con etiquetas think antes de responder; se puede desactivar con `--chat-template-kwargs '{"enable_thinking":false}'`.
- Resolucion de problemas matematicos y de razonamiento de sentido comun, medido en GSM8K-TR, ARC-TR y PIQA-TR.
- Ejecucion local y offline via llama.cpp, sin dependencia de la nube.
- Compatible con `llama-server` (API compatible con OpenAI) y con el chat web desplegado en Hugging Face Spaces.
- Soporte de tool calling, function calling y agentes: no disponible (no se menciona en la informacion proporcionada).
- Capacidades de vision o audio: no disponibles.
- Multilingue: no, solo turco.

## Casos de uso

- Chat local en turco sin conexion: con `llama-cli -hf semihbceylan/SBC-Bilge-9B-Instruct-GGUF:Q4_K_M` se obtiene asistente conversacional en portatil o escritorio, evitando enviar datos a servicios externos.
- Atencion al cliente en turco: via `llama-server` con API compatible con OpenAI se puede servir un endpoint HTTP (http://localhost:8080) para integrarlo en backends de chat con llamadas conversacionales.
- Educacion y tutoria de matematicas de primaria y secundaria: en modo con razonamiento alcanza un 74,0 % en GSM8K-TR (1314 preguntas), lo que lo hace adecuado para explicaciones paso a paso de problemas aritmeticos en turco.
- Prototipado de aplicaciones en Hugging Face Spaces: el autor publica una demo web, por lo que es facil probar el modelo antes de desplegar o integrar el endpoint.
- Evaluacion de cuantizaciones para desarrollo: los valores de perplexity en Wikipedia en turco (13,48 en Q8_0, 13,75 en Q4_K_M, 14,00 en Q3_K_M, 15,14 en Q2_K) permiten elegir el equilibrio calidad/memoria en pipelines de desarrollo y pruebas comparativas.
- Despliegue en dispositivos con memoria limitada: la variante Q2_K (3,6 GB, ~4 GB de RAM/VRAM) permite ejecutar el modelo en equipos modestos, aceptando cierta perdida de calidad.
- Integracion en flujos de razonamiento offline (QA sobre documentos en turco, clasificacion de preguntas, generacion de resumenes): el modo think puede activarse en los casos mas complejos y desactivarse en los rutinarios para reducir latencia.

## Benchmarks y rendimiento

Mediciones del autor con el archivo Q8_0 sobre conjuntos de prueba completos en turco, decodificacion greedy:

| Prueba | Bilge-9B-Base | Instruct sin pensar | Instruct pensando |
|---|---|---|---|
| GSM8K-TR (1314 preguntas) | 56,2 % | 67,4 % | 74,0 % |
| ARC-TR (1167 preguntas) | 76,0 % | 71,3 % | 76,3 % |
| PIQA-TR (1833 preguntas) | 69,7 % | 69,8 % | – |

Perplexity en texto de Wikipedia en turco (menor es mejor): Q8_0 13,48; Q4_K_M 13,75; Q3_K_M 14,00; Q2_K 15,14; BF16 no medido.

## Requisitos de hardware

- Memoria estimada por archivo (RAM/VRAM): BF16 18,1 GB / ~19 GB; Q8_0 9,6 GB / ~10,5 GB; Q4_K_M 5,5 GB / ~6 GB (recomendado); Q3_K_M 4,5 GB / ~5 GB; Q2_K 3,6 GB / ~4 GB.
- Cabe en GPU de consumo: Q4_K_M (~6 GB) entra en RTX 3060 12 GB, RTX 4060 Ti 16 GB y RTX 4090; Q2_K (~4 GB) en tarjetas de 4-6 GB. No se indican modelos de GPU especificos en la informacion disponible.
- Opciones de despliegue: llama.cpp b13209 o superior (`llama-cli`, `llama-server`); compilacion con `-DGGML_CUDA=ON` para NVIDIA; Ollama, vLLM y TGI no se mencionan como soportados en la informacion disponible.
- Rendimiento conocido: ~19 tokens/s con Q4_K_M en un M4 Mac. No hay datos de latencia ni throughput en otras plataformas.
- Ajustes recomendados ya incrustados en los archivos: temperature 0.6, top_p 0.9, repeat-penalty 1.0.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en turco | Licencia | Formato |
|---|---|---|---|---|---|
| SBC-Bilge-9B-Instruct-GGUF | 9,03B | No disponible | GSM8K-TR 74,0 %; ARC-TR 76,3 % | bilge-community-1.0 | GGUF |
| Bilge-9B-Base | ~9B (base) | No disponible | GSM8K-TR 56,2 %; ARC-TR 76,0 % | bilge-community-1.0 | Safetensors no confirmado |
| SBC-Bilge-9B-Instruct | ~9B | No disponible | Mismos datos que la version GGUF | bilge-community-1.0 | No disponible |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El modelo esta entrenado solo en turco; su rendimiento en castellano u otros idiomas no esta documentado.
- Los resultados de benchmarks se midieron con el archivo Q8_0; en Q2_K y Q3_K_M la perplexity empeora (15,14 y 14,00 frente a 13,48) y la perdida de calidad es perceptible, especialmente en Q2_K.
- No hay datos de longitud de contexto, posibles sesgos, ni tasa de alucinacion en la informacion disponible.
- Restricciones legales: rige la TUBITAK Bilge Community License (`bilge-community-1.0`) y su Acceptable Use Policy; deben revisarse los archivos LICENSE y NOTICE antes de cualquier uso comercial o redistribucion, ya que no se detallan las condiciones en la informacion disponible.
- El modo de razonamiento con etiquetas think anade latencia en las respuestas; para aplicaciones sensibles a latencia conviene desactivarlo con `enable_thinking: false`.
- Es una compilacion comunitaria de semihbceylan, sin afiliacion ni aprobacion de TUBITAK BILGEM.
- Requiere llama.cpp b13209 o version superior; versiones anteriores no soportan la arquitectura Bilge.

## Enlaces

- Repositorio GGUF: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-GGUF
- Modelo origen (Instruct): https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Demo en el navegador: https://huggingface.co/spaces/semihbceylan/SBC-Bilge-9B-Instruct
- Licencia Bilge: https://bilge.gov.tr/license
- Releases de llama.cpp: https://github.com/ggml-org/llama.cpp/releases
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
