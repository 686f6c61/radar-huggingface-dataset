# Peymandc/MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc-GGUF

## Resumen

MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc-GGUF es la conversion a formato GGUF del modelo MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc, publicado por el usuario independiente Peymandc. Se trata de una variante "decensurada" (tambien etiquetada como abliterated o heretic) del modelo base OpenBMB/MiniCPM5-2B, en la que se ha eliminado gran parte del comportamiento de rechazo integrado mediante la herramienta Heretic v2.1.0 con la tecnica de ablacion de rango arbitrario (ARA).

El modelo conserva la arquitectura original del MiniCPM5-2B de OpenBMB: un transformer denso de 2.516.756.480 parametros totales (1.981.982.720 no de embedding), 42 capas, atencion con grouped-query attention (16 cabezas de query y 2 de KV) y una ventana de contexto nativa de 131.072 tokens. El autor reporta una tasa de rechazo de 2 sobre 100 prompts (frente a 100/100 del original) con una divergencia KL de 0,0086, lo que indica un cambio minimo en la distribucion de salida sobre prompts inocuos.

La relevancia de esta ficha radica en dos factores: por un lado, ofrece una version cuantizada en GGUF de un modelo pequeno con capacidades declaradas de razonamiento, codigo, matematicas, contexto largo y tool calling, pensada para inferencia local en hardware de consumo; por otro, ilustra el fenomeno de las variantes "abliterated" derivadas de modelos open source, con las implicaciones eticas y de licencia que ello conlleva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (clase `LlamaForCausalLM`) |
| Parametros totales | 2.516.756.480 |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | 131.072 tokens (nativo en el modelo BF16 de origen) |
| Tipos de cuantizacion | BF16, Q8_0, Q6_K, Q4_K_M |
| Idiomas soportados | en, zh |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (llama.cpp, Ollama, LM Studio) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del MiniCPM5-2B de OpenBMB: un transformer denso con 42 capas, grouped-query attention con 16 cabezas de query y 2 cabezas KV, y 2.516.756.480 parametros totales, de los cuales 1.981.982.720 corresponden a parametros no de embedding. La ventana de contexto nativa es de 131.072 tokens. No se dispone en la informacion proporcionada de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el modelo base.

La innovacion principal de esta variante es el proceso de decensurado: el autor aplico Heretic v2.1.0 con ablacion de rango arbitrario (ARA) para reducir el comportamiento de rechazo del modelo original. El resultado reportado es una tasa de rechazo de 2/100 prompts (frente a 100/100 del original) con una divergencia KL de 0,0086 respecto al modelo base en prompts inocuos. La conversion a GGUF se realizo presumiblemente con herramientas del ecosistema llama.cpp, aunque el proceso exacto no se detalla. Las cuantizaciones disponibles son BF16 (5,04 GB), Q8_0 (2,68 GB), Q6_K (2,07 GB) y Q4_K_M (1,56 GB).

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte de plantilla de chat.
- Razonamiento, codigo y matematicas segun las capacidades declaradas del modelo base MiniCPM5-2B.
- Comprension de contexto largo gracias a la ventana nativa de 131.072 tokens.
- Tool calling / function calling (segun los tags del repositorio y las capacidades del modelo base).
- Capacidades multilingues limitadas a ingles y chino.
- Orientado a inferencia en dispositivo (on-device) y edge AI por su tamano compacto.
- Comportamiento de rechazo reducido (2/100) respecto al modelo original, segun medicion del autor sobre el modelo BF16.

## Casos de uso

- Asistente conversacional local: el modelo puede mantener dialogos multi-turno en ingles o chino sobre hardware de consumo gracias a sus cuantizaciones Q4_K_M (1,56 GB) y Q6_K (2,07 GB), lo que permite ejecutarlo en portatiles sin GPU dedicada.
- Procesamiento de documentos largos: con 131.072 tokens de contexto, es adecuado para resumir o extraer informacion de contratos, articulos o transcripciones extensas en una sola pasada, siempre que el contenido este en ingles o chino.
- Generacion de codigo asistida en local: puede integrarse en editores o pipelines de desarrollo que requieran un modelo pequeno sin dependencia de la nube, usando tool calling para invocar funciones del entorno.
- Prototipado de agentes: su soporte declarado de tool calling y contexto largo permite construir agentes de multiples pasos en entornos de laboratorio o pruebas de concepto, con la advertencia de que el decensurado puede afectar a la fiabilidad de las respuestas.
- Investigacion sobre alineacion y seguridad: la variante resulta util para estudiar el efecto de la ablacion de rechazo sobre la distribucion de salidas, comparando con el modelo original de OpenBMB.
- Despliegue en edge devices: por su tamano y formato GGUF, puede ejecutarse en dispositivos con recursos limitados mediante llama.cpp u Ollama, por ejemplo en asistentes embebidos o aplicaciones de escritorio.
- Traduccion y generacion de contenido bilingue ingles-chino: el modelo cubre ambos idiomas, lo que permite tareas de traduccion o redaccion en esos pares linguisticos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas del proceso de decensurado sobre el modelo BF16: tasa de rechazo de 2/100 prompts y divergencia KL de 0,0086. No se aportan resultados de MMLU, HumanEval, GSM8K ni comparaciones cuantitativas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia (aproximada, segun tamano de archivo y overhead de contexto):
  - Q4_K_M (1,56 GB): en torno a 2-3 GB de VRAM o RAM.
  - Q6_K (2,07 GB): en torno a 2,5-3,5 GB.
  - Q8_0 (2,68 GB): en torno a 3-4 GB.
  - BF16 (5,04 GB): en torno a 6-8 GB.
  - Nota: con contexto completo de 131.072 tokens, la memoria para la cache KV puede incrementar sustancialmente estos valores.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM para cuantizaciones Q4/Q6 (por ejemplo, GTX 1650, RTX 3050, RTX 4060); para BF16 se recomienda 8 GB o mas (RTX 3060 Ti, RTX 4060 Ti, RTX 4070). En entornos profesionales, A100 o H100 no son necesarias por el tamano del modelo.
- Cabe en GPU consumer: si, en la mayoria de tarjetas con 4 GB o mas para cuantizaciones bajas.
- Opciones de despliegue: llama.cpp (con soporte de MiniCPM5), Ollama, LM Studio. No se menciona soporte de vLLM o TGI en la informacion disponible.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc-GGUF | 2,52 B | 131.072 | apache-2.0 | GGUF | Variante decensurada, 4 cuantizaciones |
| OpenBMB/MiniCPM5-2B | 2,52 B | 131.072 | no disponible en la informacion | safetensors (presumible) | Modelo base original, con rechazo integrado |
| Otros modelos ~2B (p. ej. Qwen2.5-1.5B, Gemma-2-2B) | ~1,5-2 B | variable | variable | safetensors, GGUF | No se dispone de comparacion cuantitativa en la informacion |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada. La comparacion se limita a parametros, contexto y licencia.

## Limitaciones y advertencias

- El decensurado reduce el rechazo a 2/100 prompts, lo que implica que el modelo puede generar contenido inapropiado, ofensivo o danino sin filtros. No es recomendable para aplicaciones de cara al publico sin moderacion adicional.
- La medicion de rechazo y divergencia KL corresponde al modelo BF16; el autor no ha verificado independientemente cada cuantizacion GGUF, por lo que el comportamiento puede variar entre variantes.
- Riesgo de alucinacion inherente a los modelos de 2B parametros, especialmente en tareas de razonamiento complejo o contexto muy largo.
- Soporte linguistico limitado a ingles y chino; no se garantiza un rendimiento adecuado en castellano u otros idiomas.
- La licencia apache-2.0 permite uso comercial, pero el autor del decensurado no ofrece garantias sobre el comportamiento del modelo ni sobre posibles reclamaciones derivadas del contenido generado.
- El modelo base MiniCPM5-2B es de OpenBMB; conviene verificar los terminos de la licencia original y las condiciones de uso aceptable.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere poca validacion comunitaria.
- La fecha de creacion indicada (2026-12-14) es futura respecto a la fecha habitual de consulta, lo que puede indicar un error en los metadatos del Hub.
- El soporte de la arquitectura MiniCPM5 en llama.cpp, Ollama y LM Studio depende de la version del motor; es necesario usar builds recientes.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Peymandc/MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc-GGUF
- Modelo base del decensurado: https://huggingface.co/Peymandc/MiniCPM5-2B-Uncensored-Heretic-Flawless-Peymandc
- Modelo original de OpenBMB: https://huggingface.co/openbmb/MiniCPM5-2B
- Heretic (herramienta de ablacion): https://heretic-project.org
- Pagina de soporte del autor: https://huggingface.co/spaces/Peymandc/support
