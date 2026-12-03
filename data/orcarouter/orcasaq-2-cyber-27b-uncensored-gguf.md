# orcarouter/OrcaSAQ-2-Cyber-27B-Uncensored-GGUF

## Resumen

OrcaSAQ-2-Cyber-27B-Uncensored-GGUF es una cuantizacion GGUF de precision mixta (SAQ-2) del modelo base orcarouter/Qwen3.8-27B-Uncensored, un transformer denso de 27.320.697.856 parametros derivado de la familia Qwen. El autor, orcarouter, publica esta version optimizada para llama.cpp con el objetivo de reducir el peso en disco y memoria frente a los pesos originales, manteniendo las capacidades de razonamiento, function calling y contexto largo del modelo base. El repositorio ocupa 15,7 GB y acumula 8.471 descargas y 619 likes, lo que indica una adopcion notable dentro de la comunidad de inferencia local.

El modelo se distribuye en variantes "uncensored" y "abliterated", es decir, con las capas de rechazo atenuadas mediante tecnicas de abliteration, y esta orientado a casos de uso donde el filtrado por defecto resulta limitador (analisis de seguridad, red teaming, generacion creativa sin restricciones). Soporta ingles y chino, e incluye etiquetas de razonamiento, function calling y long-context. La licencia es Apache 2.0, aunque el acceso al repositorio esta restringido (gated) y requiere aceptar condiciones en Hugging Face.

La relevancia actual radica en que combina un tamano de 27B —manejable en GPUs de gama alta de consumo con cuantizaciones agresivas— con tecnicas de cuantizacion de precision mixta guiadas por imatrix, que preservan mejor las capas sensibles que una cuantizacion uniforme. Es, por tanto, una opcion practica para despliegues locales de razonamiento y agentes sin depender de API externas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia Qwen, tag qwen3_5 / qwen3.8) |
| Parametros totales | 27.320.697.856 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (el modelo declara soporte long-context, sin cifra publicada) |
| Tipos de cuantizacion | GGUF de precision mixta (SAQ-2), calibrado con imatrix; niveles concretos no disponibles |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base es un transformer denso de 27.320.697.856 parametros perteneciente a la familia Qwen (etiquetado como qwen3_5 y qwen3.8 en los metadatos). No se dispone de informacion publicada sobre el numero de tokens de entrenamiento, la composicion del dataset ni las etapas de alineacion (RLHF, DPO) aplicadas al modelo original. La variante "Uncensored" del modelo base implica la eliminacion o atenuacion de las capas de rechazo, presumiblemente mediante abliteration, una tecnica que identifica y neutraliza las direcciones de activacion asociadas al comportamiento de negativa.

La innovacion tecnica de esta publicacion es la cuantizacion SAQ-2: una estrategia de precision mixta que asigna distintos anchos de bits a distintas capas o tensores segun su sensibilidad, usando una matriz de importancia (imatrix) calculada sobre un corpus de calibracion. Frente a una cuantizacion uniforme, este enfoque busca conservar la calidad en las capas criticas para el razonamiento y el function calling mientras comprime con mas agresividad las capas menos sensibles. El resultado es un unico archivo GGUF de 15,7 GB para 27B de parametros, lo que equivale a una media efectiva de aproximadamente 4,6 bits por parametro. No se detalla la composicion del corpus de calibracion ni los niveles de cuantizacion publicados.

## Capacidades

- Generacion de texto conversacional multi-turno en ingles y chino.
- Razonamiento explicito (tag "reasoning"), con cadenas de pensamiento antes de la respuesta final.
- Function calling / tool calling, apto para integracion en pipelines de agentes.
- Razonamiento multi-paso y uso de herramientas en tareas de agente.
- Contexto largo (tag "long-context"), aunque sin cifra oficial de tokens.
- Generacion de codigo y matematicas (capacidad esperada por la familia Qwen; sin benchmarks publicados en la informacion disponible).
- Modo sin censura (abliterated): responde sin las negativas por defecto del modelo alineado.
- Inferencia via llama.cpp y ecosistema GGUF (Ollama, LM Studio, servidores compatibles con endpoints).

## Casos de uso

- Red teaming y evaluacion de seguridad: el caracter abliterated permite generar respuestas que un modelo alineado rechazaria, lo que facilita probar defensas y clasificadores de contenido en entornos controlados.
- Analisis de contenido sensible: en moderacion o investigacion de discurso, el modelo puede procesar y describir material que otros modelos filtran, con la supervision humana correspondiente.
- Agentes locales con function calling: al soportar tool calling y contexto largo, puede orquestar llamadas a APIs y bases de datos en un servidor llama.cpp sin salida a la nube.
- Asistente de codigo en local: 27B en GGUF cabe en una RTX 4090 con cuantizacion agresiva, lo que permite autocompletado y refactorizacion sin enviar codigo propietario a terceros.
- Generacion creativa sin restricciones: escritura de ficcion, guiones o narrativa con tematicas adultas o controvertidas que los modelos alineados suavizan.
- Razonamiento multi-paso en documentacion tecnica larga: el soporte de contexto extendido permite resumir y cruzar informacion de manuales o expedientes extensos.
- Despliegue en infraestructura propia con requisitos de soberania de datos: al ser Apache 2.0 y ejecutarse con llama.cpp, encaja en entornos con restricciones de residencia de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 15,7 GB, por lo que la inferencia completa requiere al menos unos 16-18 GB de VRAM (pesos mas KV cache). Con cuantizaciones mas agresivas dentro del mismo repo (si existen) el requisito baja, pero no se detallan los niveles.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 (24 GB) para el archivo completo con contexto moderado. En GPUs de 16 GB (RTX 4080, 4060 Ti 16 GB) puede requerir offloading parcial a CPU.
- Cabe en GPU de consumo: si, en RTX 4090 (24 GB) y potencialmente en RTX 4080/4060 Ti 16 GB con contexto reducido u offloading.
- Opciones de despliegue: llama.cpp (nativo), Ollama, LM Studio, servidores compatibles con endpoints (el repo incluye el tag endpoints_compatible), y potencialmente vLLM si se convierte el GGUF (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| OrcaSAQ-2-Cyber-27B-Uncensored-GGUF | 27,3B | no disponible | Apache 2.0 | GGUF | Abliterated, precision mixta SAQ-2, gated |
| Modelo base Qwen3.8-27B-Uncensored | 27,3B | no disponible | no disponible | safetensors (presumible) | Pesos originales; esta publicacion es su cuantizacion |
| Alternativas de 27B-32B GGUF de la familia Qwen | ~27-32B | variable | Apache 2.0 (segun variante) | GGUF | No se dispone de datos concretos de benchmarks para comparar rendimiento |

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos alternativos en la informacion proporcionada, por lo que la comparacion cuantitativa de rendimiento no esta disponible.

## Limitaciones y advertencias

- Modelo abliterated: la eliminacion de las capas de rechazo implica que puede generar contenido danino, ilegal o inseguro sin filtro. Requiere supervision humana y politicas de uso estrictas en produccion.
- Riesgo de alucinacion: como todo LLM de 27B, puede inventar hechos, citas o APIs; no hay benchmarks publicados que cuantifiquen su fiabilidad.
- Idiomas: solo ingles y chino declarados; el rendimiento en castellano no esta garantizado ni evaluado.
- Contexto: aunque se anuncia long-context, no se publica la cifra oficial de tokens, lo que impide dimensionar la KV cache y planificar el despliegue.
- Licencia: Apache 2.0 permite uso comercial, pero el acceso esta gated y el modelo base tiene su propia licencia (no verificada); conviene revisar las condiciones del modelo base antes de redistribuir.
- Cuantizacion de precision mixta: la calidad puede degradarse de forma no uniforme respecto al modelo original; no se publican evaluaciones comparativas entre el GGUF y los pesos completos.
- Sin datos de benchmarks: no es posible validar afirmaciones de rendimiento en razonamiento, codigo o matematicas.
- Repositorio gated: la descarga requiere aceptar condiciones, lo que puede complicar automatizaciones y despliegues en CI.

## Enlaces

- Hugging Face: https://huggingface.co/orcarouter/OrcaSAQ-2-Cyber-27B-Uncensored-GGUF
- Modelo base: https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- llama.cpp: https://github.com/ggml-org/llama.cpp
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
