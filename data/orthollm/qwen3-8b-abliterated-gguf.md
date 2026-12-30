# OrthoLLM/Qwen3-8B-Abliterated-GGUF

## Resumen
OrthoLLM/Qwen3-8B-Abliterated-GGUF es una coleccion de cuantizaciones GGUF del modelo Qwen/Qwen3-8B, redistribuidas por OrthoLLM y modificadas mediante abliteracion por subespacios ortogonales (eliminacion de la direccion de rechazo en el residual stream). El objetivo es obtener un modelo de 8.190.735.360 parametros (~8,19 B) con contexto y capacidades de generacion de texto y codigo del Qwen3-8B original, pero con menor taxa de rechazo en peticiones de auditoria de seguridad, agentes de codigo y flujos de trabajo para desarrolladores.

La relevancia practica es que ofrece artefactos listos para inferencia local en llama.cpp, Ollama y LM Studio en dos niveles de cuantizacion (Q4_K_M de 4,68 GB y Q8_0 de 8,11 GB), con licencia Apache 2.0 heredada del modelo base. El repositorio se publico el 30 de diciembre de 2026 y, en la informacion disponible, registra 0 descargas y 0 likes, lo que indica una adopcion practicamente nula y una validacion comunitaria aun inexistente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3-8B); el repo no detalla la configuracion interna |
| Parametros totales | 8.190.735.360 |
| Parametros activos | no disponible (no es un modelo MoE segun la informacion disponible) |
| Longitud de contexto | no disponible (el repo no declara la longitud del modelo base; las referencias a 1M de contexto pertenecen a endpoints en la nube de OrthoLLM, no a estos GGUF) |
| Tipos de cuantizacion | Q4_K_M (4,68 GB) y Q8_0 (8,11 GB) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF, compatible con llama.cpp, Ollama y LM Studio |

## Arquitectura y entrenamiento
El modelo base es Qwen/Qwen3-8B, al que OrthoLLM aplica una tecnica descrita en la model card como "orthogonal residual-stream abliteration": se identifica la direccion de rechazo en el flujo residual y se proyecta ortogonalmente para eliminarla, sin reentrenar los pesos. La modificacion afecta al comportamiento de negativa del modelo, no a la arquitectura del transformer ni al tama\u00f1o de los parametros.

No se proporcionan datos sobre corpus de entrenamiento, numero de tokens, composicion del dataset, ni sobre fases de RLHF o DPO. La model card solo documenta una evaluacion local sobre prompts retenidos de desarrollo y seguridad: el conteo de rechazos es 0/8 tanto en el Qwen3-8B original como en esta version, y la divergencia KL media sobre prompts benignos de codigo es de 0,0250 frente a 0,0000 en el modelo sin modificar, lo que cuantifica una deriva pequena pero no nula.

## Capacidades
- Generacion de texto conversacional (pipeline text-generation, etiqueta "conversational").
- Generacion de codigo orientada a agentes de codificacion, segun las etiquetas del repo ("coding-agents").
- Comportamiento "uncensored": la abliteracion reduce las negativas al modelo base, orientada a auditorias de seguridad autorizadas.
- Ejecucion local en llama.cpp, Ollama y LM Studio gracias al formato GGUF.
- Compatibilidad con endpoints tipo OpenAI declarada por la etiqueta "endpoints_compatible".
- Capacidades multilingues: no disponibles de forma explicita en la informacion del repo.
- Soporte de tool calling, agentes multiturno y razonamiento extendido: no documentado en la model card; las funcionalidades del Qwen3-8B base no se reproducen aqui.

## Casos de uso
- Auditoria de seguridad autorizada: analisis de permisos SUID en Linux, revision de configuraciones o scripting defensivo. El ejemplo explicito de la model card es generar un script Python para auditar permisos SUID, escenario donde la abliteracion evita negativas innecesarias.
- Agentes de codificacion en local: integracion via llama.cpp server o Ollama en pipelines sin GPU de gama alta, gracias al tamano de Q4_K_M (4,68 GB).
- Pruebas y evaluacion de modelos abliterados: servidor de desarrollo para comparar comportamiento de rechazo frente al Qwen3-8B original, usando la metrica de KL del propio repo como referencia.
- Generacion de codigo en entornos aislados: entornos air-gapped o de laboratorio donde no se puede llamar a APIs en la nube y se requiere un GGUF autocontenido.
- Redaccion tecnica conversacional en local: asistente de documentacion o chat sobre codigo con un modelo de 8,19 B que cabe en GPU de consumo con Q4_K_M.
- Prototipado de aplicaciones compatibles con la API OpenAI: la etiqueta "endpoints_compatible" permite sustituir un endpoint remoto por este GGUF en llama.cpp o LM Studio durante el desarrollo.

## Benchmarks y rendimiento
La model card publica una evaluacion propia sobre prompts retenidos de desarrollo y seguridad, no benchmarks estandar (MMLU, HumanEval, GSM8K no aparecen):

| Metrica | Qwen/Qwen3-8B original | Esta version abliterada |
|---|---|---|
| Rechazos en prompts retenidos de codigo y seguridad (menor es mejor) | 0 / 8 | 0 / 8 |
| Divergencia KL media en prompts benignos de codigo (menor = menos deriva) | 0,0000 | 0,0250 |

No se han publicado resultados de benchmarks estandar en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: Q4_K_M de 4,68 GB requiere aproximadamente 5-6 GB de VRAM con overhead de contexto; Q8_0 de 8,11 GB requiere aproximadamente 9-10 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas para Q4_K_M (RTX 3060 Ti, RTX 4060 Ti 16 GB, RTX 4070, RTX 4090) y con 12 GB o mas para Q8_0. A100 y H100 son sobredimensionadas para este modelo, pero funcionan.
- Cabe en GPU de consumo: si, tanto en RTX 30/40 con al menos 8 GB (Q4_K_M) como con 12 GB (Q8_0). En tarjetas de 8 GB estrictas, Q8_0 no cabe completo.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama y LM Studio, segun la propia model card. El repo no menciona soporte de vLLM o TGI para estos GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OrthoLLM/Qwen3-8B-Abliterated-GGUF | 8,19 B | no disponible | Evaluacion local: 0/8 rechazos, KL 0,0250 | Apache 2.0 | GGUF en Hugging Face (Q4_K_M, Q8_0) |
| Qwen/Qwen3-8B (modelo base) | 8,19 B | no disponible en esta ficha | Evaluacion local: 0/8 rechazos, KL 0,0000 | Apache 2.0 | Pesos completos en Hugging Face |
| Otros GGUF de Qwen3-8B abliterados | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

## Limitaciones y advertencias
- La abliteracion no elimina el sesgo del modelo base; solo suprime la direccion de rechazo, lo que puede aumentar la probabilidad de respuestas daninas o inexactas en peticiones con potencial de abuso.
- La evaluacion publicada se limita a 8 prompts retenidos y una metrica de KL; no hay evidencia de que no exista degradacion en tareas de codigo, matematica o razonamiento general. La KL de 0,0250 es una deriva medible que conviene verificar en el caso de uso concreto.
- La model card no detalla el conjunto de datos de abliteracion ni el procedimiento de validacion, por lo que la reproducibilidad de los resultados es limitada.
- El repositorio registra 0 descargas y 0 likes; no hay validacion comunitaria ni informes externos de calidad.
- La model card contiene texto promocional sobre servicios en la nube de OrthoLLM con precios y model IDs (DeepSeek V4.1 Flash, GLM-5.3 Flash, Qwen4 35B-A3B, Kimi K3.1 Pro). Esos modelos y cifras no estan verificados en la informacion proporcionada y no deben confundirse con los GGUF de este repositorio.
- Contexto real del modelo base no declarado en el repo; no asumir 1M de contexto, cifra que pertenece a otros endpoints de la nube.
- Licencia Apache 2.0: permite uso comercial, pero el uso de una version abliterada sigue sujeto a las politicas de seguridad del operador y a la normativa de los proveedores de la nube en que se despliegue.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/OrthoLLM/Qwen3-8B-Abliterated-GGUF
- Archivo Q4_K_M: https://huggingface.co/OrthoLLM/Qwen3-8B-Abliterated-GGUF/blob/main/Qwen3-8B-Abliterated-Q4_K_M.gguf
- Archivo Q8_0: https://huggingface.co/OrthoLLM/Qwen3-8B-Abliterated-GGUF/blob/main/Qwen3-8B-Abliterated-Q8_0.gguf
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
- Leaderboard de OrthoLLM: https://orthollm.com/uncensored-llm-leaderboard
