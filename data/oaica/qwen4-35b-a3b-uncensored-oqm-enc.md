# oaica/qwen4-35b-a3b-uncensored-oqm-enc

## Resumen

Qwen4-35B-A3B Uncensored (OAICA `.oqm`) es una conversión del modelo abliterado AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF al contenedor propietario `.oqm` del motor de inferencia OAICA. El modelo original es un build abliterado del Qwen/Qwen4-35B-A3B, un transformer de tipo mixture-of-experts (MoE) con 35 mil millones de parámetros totales y 3 mil millones activos por token, desarrollado por el equipo Qwen. La conversión la publica el usuario `oaica` y está pensada exclusivamente para ejecutarse dentro del motor OAICA, no en runtimes estándar.

El interés de esta ficha es doble. Por un lado, documenta una variante abliterada (se han eliminado los comportamientos de rechazo del modelo original) que sigue peticiones que el Qwen base declina. Por otro, introduce un formato de pesos cifrado (ChaCha20 por extensión, con clave liberada por un servidor de licencias) que rompe la portabilidad habitual del ecosistema open source: el archivo no se puede cargar con llama.cpp, vLLM ni Transformers.

El repositorio ocupa 33,4 GB y contiene un único archivo `.enc.oqm`. La model card reporta 330 tok/s en edición de código y 141 tok/s en prosa sobre una RTX 3090 con decodificación greedy. La licencia declarada es Apache-2.0, heredada del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mixture-of-experts) con bloque MTP para decodificación especulativa |
| Parámetros totales | 35 mil millones (aproximado, según nomenclatura 35B-A3B) |
| Parámetros activos | 3 mil millones (aproximado, según nomenclatura 35B-A3B) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Mixta: expertos MoE Q4_K (repack k4r), proyecciones densas/hyper-connection/PLE/indexer Q8_0, LM head Q6_K, embeddings Q8_0, tabla n-gram (PLE) IQ4_NL |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | `.oqm` cifrado (ChaCha20 por extensión, key id 8); no compatible con GGUF ni safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura mixture-of-experts: 35 mil millones de parámetros totales de los que se activan aproximadamente 3 mil millones por token, lo que reduce el coste computacional de inferencia manteniendo capacidad paramétrica alta. La model card menciona componentes específicos: proyecciones densas, hyper-connection, PLE (probablemente "parallel layer experts" o componente similar), indexer y una tabla n-gram PLE de 11,5 GB que reside en RAM del host. También incluye un bloque MTP (multi-token prediction) usado como draft para decodificación especulativa, que afecta solo a la velocidad y no a la salida.

El proceso de conversión parte del GGUF Q8_0 de AtomicChat y recuantiza con la receta propia de OAICA: expertos a Q4_K repack para los kernels k4r del motor, capas densas a Q8_0, LM head a Q6_K, embeddings a Q8_0 y tabla n-gram a IQ4_NL. No se detallan en la información disponible los datos de entrenamiento del modelo original (número de tokens, composición del dataset) ni si hubo RLHF o DPO. La abliteración la realizó AtomicChat sobre el Qwen4 base; no se especifica la técnica exacta empleada.

## Capacidades

- Generación de texto y razonamiento general, heredadas del Qwen4-35B-A3B base.
- Generación y edición de código: la model card reporta 330 tok/s en tareas de edición de código sobre RTX 3090.
- Modo sin rechazo (abliterado): responde a peticiones que el Qwen original declina.
- Decodificación especulativa mediante bloque MTP integrado, que acelera la generación sin alterar la salida.
- Soporte de tool calling y function calling: no confirmado en la información disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Capacidades de visión o audio: no disponibles.
- Ejecución parcial en CPU: el motor puede mantener expertos y tabla n-gram en RAM del host para GPUs más pequeñas.

## Casos de uso

- Edición de código asistida de alto throughput: con 330 tok/s en una RTX 3090 para tareas de code edit, el modelo es adecuado para autocompletado y refactorización en IDE o pipelines de CI/CD donde la latencia importa.
- Generación de prosa a gran escala: 141 tok/s en prosa permite redactar documentación, artículos o borradores largos con una sola GPU de consumo.
- Investigación sobre alineación y abliteración: permite estudiar empíricamente cómo cambia el comportamiento de un modelo al eliminar los rechazos, comparando contra el Qwen4 base.
- Despliegue en hardware de consumo: el motor OAICA puede colocar expertos y tabla n-gram en RAM del host, de modo que el modelo corre en GPUs de 24 GB o menos.
- Experimentación con decodificación especulativa: el bloque MTP integrado sirve para medir ganancias de throughput en distintos escenarios sin cambiar el modelo.
- Evaluación de formatos cifrados en producción: útil para equipos que necesitan control de licencias y claves en el despliegue, aunque a costa de perder portabilidad.
- Prototipado de asistentes sin restricciones de contenido: en entornos controlados de investigación donde se requiere estudiar respuestas a peticiones sensibles.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo reporta métricas de velocidad medidas en una RTX 3090 (24 GB), decodificación greedy y arranque por defecto:

| Métrica | Valor |
|---|---|
| Throughput en edición de código | 330 tok/s |
| Throughput en prosa | 141 tok/s |
| GPU de medida | 1 × RTX 3090 (24 GB) |
| Estrategia de decodificación | Greedy |
| Configuración | Arranque por defecto |

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 33,4 GB, pero la tabla n-gram PLE (11,5 GB) puede residir en RAM del host, lo que reduce la VRAM necesaria. No se especifica la VRAM mínima exacta.
- GPU recomendadas: RTX 3090 (24 GB) es la configuración medida por el autor. GPUs con más VRAM (A100, H100) deberían funcionar con mayor margen, aunque no hay datos publicados.
- Cabe en GPU de consumo: sí, al menos en RTX 3090 con el motor OAICA y la tabla n-gram en RAM del host.
- Opciones de despliegue: exclusivamente el motor OAICA con una licencia válida. No es cargable con llama.cpp, vLLM, Ollama ni Transformers; para esos runtimes hay que usar el GGUF o safetensors originales de AtomicChat.
- Latencia y throughput: 330 tok/s en edición de código y 141 tok/s en prosa sobre RTX 3090, según la model card.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| oaica/qwen4-35b-a3b-uncensored-oqm-enc | 35B totales / 3B activos | no disponible | `.oqm` cifrado | Apache-2.0 | Solo motor OAICA con licencia |
| AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF | 35B totales / 3B activos | no disponible | GGUF (Q8_0) | Apache-2.0 (heredada) | Pública, runtimes estándar |
| Qwen/Qwen4-35B-A3B | 35B totales / 3B activos | no disponible | safetensors | Apache-2.0 | Pública, runtimes estándar |

La diferencia principal frente a los dos modelos de referencia no está en capacidades sino en el empaquetado: el `.oqm` cifrado añade control de licencias a cambio de perder portabilidad, mientras que las versiones de AtomicChat y Qwen son abiertas y ejecutables en el ecosistema habitual.

## Limitaciones y advertencias

- Modelo abliterado: se ha eliminado el comportamiento de rechazo, por lo que responderá a peticiones que el Qwen original declina. El uso es responsabilidad del operador y debe cumplir la ley aplicable.
- Formato cerrado: el archivo está cifrado con ChaCha20 y requiere una licencia válida del servidor OAICA. No es inspeccionable, no se puede convertir a GGUF y no funciona fuera del motor OAICA.
- Riesgo de alucinación: no cuantificado en la información disponible; como todo modelo generativo, puede producir contenido falso con aparente seguridad.
- Sesgos: no documentados. La abliteración puede alterar la distribución de respuestas y amplificar sesgos presentes en el modelo base.
- Idiomas: no se especifican los idiomas soportados ni la calidad por idioma.
- Contexto: no se publica la longitud máxima de contexto, dato crítico para planificar aplicaciones de contexto largo.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el cifrado y el servidor de licencias de OAICA añaden una capa contractual que conviene revisar antes de producción.
- Reproducibilidad: al no poder inspeccionar los pesos, no es posible verificar de forma independiente la recuantización ni la integridad del bloque MTP más allá del MD5 publicado.
- Métricas limitadas: solo hay datos de velocidad en una GPU concreta; no hay benchmarks de calidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/oaica/qwen4-35b-a3b-uncensored-oqm-enc
- Modelo base abliterado (GGUF): https://huggingface.co/AtomicChat/Qwen4-35B-A3B-Uncensored-GGUF
- Modelo original Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
