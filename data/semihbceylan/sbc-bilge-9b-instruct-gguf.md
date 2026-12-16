# semihbceylan/SBC-Bilge-9B-Instruct-GGUF

## Resumen

SBC-Bilge-9B-Instruct-GGUF es la distribucion en formato GGUF del modelo SBC-Bilge-9B-Instruct, un modelo de chat en turco de 9.031.693.312 parametros derivado de Bilge-9B-Base, desarrollado por TUBITAK BILGEM. La version GGUF ha sido generada por el usuario semihbceylan y permite ejecutar el modelo en local con llama.cpp sin conexion a internet, lo que facilita su despliegue en equipos de consumo.

El modelo resuelve el problema de disponer de un asistente conversacional de calidad en turco con capacidad de razonamiento hibrido: en preguntas complejas activa un modo de pensamiento interno (etiquetas think) antes de responder, y puede desactivarse para obtener respuestas directas. Es relevante porque combina un tamano manejable (9B) con cuantizaciones que caben en GPUs de consumo (Q4_K_M ocupa 5,5 GB y requiere unos 6 GB de RAM/VRAM), manteniendo un rendimiento solido en tareas de matematicas y razonamiento en turco.

La ficha se centra en la version GGUF publicada en Hugging Face, cuyos archivos incluyen Q4_K_M, Q8_0 y BF16, con tokenizer y plantilla de chat propios de Bilge.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Bilge-9B-Base; detalles internos no disponibles) |
| Parametros totales | 9.031.693.312 |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M, Q8_0, BF16 |
| Idiomas soportados | Turco (tr) |
| Licencia | bilge-community-1.0 (TUBITAK Bilge Community License) con Acceptable Use Policy |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es Bilge-9B-Base, desarrollado por TUBITAK BILGEM, y sobre el se aplico un ajuste fino con LoRA para obtener SBC-Bilge-9B-Instruct. La model card no detalla la arquitectura interna (numero de capas, dimensiones de atencion, tipo de atencion o si emplea innovaciones como atencion lineal), ni el numero de tokens de entrenamiento, la composicion del dataset o si se uso RLHF/DPO. Tampoco se especifica la longitud de contexto soportada.

La innovacion destacable es el modo de razonamiento hibrido: el modelo puede generar razonamiento interno (etiquetas think) antes de la respuesta final en preguntas dificiles, y este comportamiento se puede desactivar mediante `--chat-template-kwargs '{"enable_thinking":false}'` para obtener respuestas directas. Los archivos GGUF se generaron con llama.cpp (commit `5303dd9c7`) usando `convert_hf_to_gguf.py` (BF16) y `llama-quantize` sin imatrix; conservan el tokenizer `bilge` y la plantilla de chat original. Los parametros de muestreo recomendados (temperature 0.6, top_p 0.9, repeat-penalty 1.0) estan incluidos en los archivos.

## Capacidades

- Generacion de texto y conversacion multi-turno en turco.
- Razonamiento hibrido con modo de pensamiento activable o desactivable.
- Resolucion de problemas matematicos (GSM8K-TR) y razonamiento comun (ARC-TR, PIQA-TR).
- Generacion de codigo y asistencia tecnica (capacidad inferida del pipeline text-generation; no se detalla en la model card).
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al turco segun los metadatos (`language: tr`).
- Capacidades especiales: modo de pensamiento (thinking mode) con etiquetas think; sin vision ni audio indicados.

## Casos de uso

- Asistente conversacional en turco para atencion al cliente: el modelo gestiona conversaciones multi-turno con contexto conversacional y puede desactivar el modo de pensamiento para respuestas rapidas y directas en consultas sencillas, activandolo en consultas complejas.
- Resolucion de problemas matematicos en turco: con un 74,0% en GSM8K-TR en modo pensamiento, es adecuado para tutoria o generacion de explicaciones paso a paso en educacion.
- Generacion de codigo y asistencia tecnica en turco: puede integrarse en editores o pipelines para explicar errores y proponer soluciones, aunque conviene validar la calidad fuera del turco.
- Despliegue local sin conexion: gracias a la cuantizacion Q4_K_M (5,5 GB) se ejecuta en portatiles con llama.cpp, ideal para entornos con requisitos de privacidad o sin internet.
- Servidor de API compatible con OpenAI: mediante `llama-server` se expone en `http://localhost:8080` para integrarlo en aplicaciones existentes que consuman APIs de chat.
- Razonamiento en dominio educativo y divulgativo en turco: su rendimiento en ARC-TR (76,3%) lo hace util para responder preguntas de conocimiento general con explicaciones.
- Prototipado de agentes conversacionales en turco: como base para experimentacion con tool calling y flujos multi-paso, siempre que se valide el soporte real de herramientas.

## Benchmarks y rendimiento

Resultados medidos con el archivo Q8_0 en conjuntos de test completos en turco, modo greedy:

| Test | Bilge-9B-Base | Instruct, sin pensamiento | Instruct, con pensamiento |
|---|---|---|---|
| GSM8K-TR (1314 preguntas) | 56,2% | 67,4% | 74,0% |
| ARC-TR (1167 preguntas) | 76,0% | 71,3% | 76,3% |
| PIQA-TR (1833 preguntas) | 69,7% | 69,8% | No disponible |

El modo de pensamiento mejora GSM8K-TR en 6,6 puntos porcentuales respecto al modo directo y 17,8 puntos respecto al modelo base. En ARC-TR el modo directo empeora ligeramente respecto al base (71,3% frente a 76,0%), mientras que con pensamiento se recupera hasta 76,3%.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ~6 GB, Q8_0 ~10,5 GB, BF16 ~19 GB (segun la model card).
- GPU recomendadas: no se especifican modelos concretos; por tamano, Q4_K_M cabe en GPUs de consumo con 8 GB o mas (por ejemplo RTX 3060/4060/4090), Q8_0 requiere 12 GB o mas, y BF16 requiere 24 GB o mas (A100, H100, RTX 4090).
- Cabe en GPU de consumo: si, con la cuantizacion Q4_K_M en GPUs de 8 GB o superiores.
- Opciones de despliegue: llama.cpp (`llama-cli`, `llama-server`), con soporte de API compatible con OpenAI; no se mencionan vLLM, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: ~19 tokens/s con Q4_K_M en un Mac M4 (dato de la model card). No se proporcionan datos para GPU.
- Nota: se requiere la rama `master` de llama.cpp hasta la siguiente release.

## Comparativa con modelos similares

No se han publicado comparativas con modelos alternativos en la informacion disponible. Como referencia de categoria, el propio modelo base Bilge-9B-Base se incluye en la tabla de benchmarks anterior (GSM8K-TR 56,2%, ARC-TR 76,0%, PIQA-TR 69,7%), pero no se dispone de datos de otros modelos comparables de 9B en turco.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la informacion proporcionada.
- Riesgo de alucinacion: inherente a los modelos de lenguaje; no se aportan medidas especificas.
- Limitaciones de contexto e idioma: solo se declara soporte de turco (`language: tr`); la longitud de contexto no se especifica. El rendimiento fuera del turco no esta evaluado.
- Restricciones de licencia: licencia `bilge-community-1.0` con Acceptable Use Policy; es necesario revisar `LICENSE` y `NOTICE` antes de uso comercial.
- Caveat de autoria: es un trabajo comunitario independiente, sin afiliacion ni aprobacion de TUBITAK BILGEM.
- En ARC-TR el modo sin pensamiento rinde por debajo del modelo base; conviene activar el modo de pensamiento para tareas de razonamiento.
- Requiere version `master` de llama.cpp hasta la proxima release, lo que puede implicar inestabilidad en entornos de produccion.
- Los archivos GGUF no usan imatrix, por lo que la calidad de las cuantizaciones puede diferir de las generadas con esa tecnica.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-GGUF
- Modelo base (Instruct): https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct
- Modelo Bilge-9B-Base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Archivo Q4_K_M: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-GGUF/blob/main/SBC-Bilge-9B-Instruct-Q4_K_M.gguf
- Archivo Q8_0: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-GGUF/blob/main/SBC-Bilge-9B-Instruct-Q8_0.gguf
- Archivo BF16: https://huggingface.co/semihbceylan/SBC-Bilge-9B-Instruct-GGUF/blob/main/SBC-Bilge-9B-Instruct-BF16.gguf
