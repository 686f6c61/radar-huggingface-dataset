# xand3r40r93/Qwen4-35B-A3B-Cyber-UD-GGUF

## Resumen

Qwen4-35B-A3B-Cyber-UD-GGUF es una cuantizacion GGUF en formato UD-Q4_K_XL del modelo Qwen4-35B-A3B-Cyber, un ajuste fino de tipo ciberseguridad derivado de Qwen4-35B-A3B. Lo publica el usuario xand3r40r93 el 10 de diciembre de 2026 y esta pensado para ejecucion local con llama.cpp. El modelo base es un MoE de Qwen (familia Qwen4) con 35B de parametros nominales y unos 3B activos por token, segun la nomenclatura A3B del nombre.

La particularidad de esta publicacion es el metodo de construccion: en lugar de cuantizar el modelo Cyber desde cero, el autor parte de la cuantizacion UD-Q4_K_XL de unsloth del modelo Qwen4-35B-A3B original y sustituye in situ los 84 tensores (de 1466) que difieren entre el modelo base y el ajuste Cyber. Esos tensores se convierten desde BF16 y se cuantizan con la imatrix propia del autor, manteniendo el resto de bytes identicos a la version de unsloth.

El resultado es un GGUF de 78,1 GB en el repositorio, con licencia Apache 2.0 y compatibilidad con endpoints, orientado a usos conversacionales y de ciberseguridad. No se han publicado benchmarks ni detalles sobre el dataset de ajuste del modelo Cyber original en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), derivada de Qwen4-35B-A3B |
| Parametros totales | 56.376.690.560 (56,4B segun safetensors del modelo base) |
| Parametros activos | no disponible (el nombre A3B sugiere ~3B activos, sin confirmar) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | UD-Q4_K_XL (mezcla de Q8_0, Q5_K, Q6_K en tensores editados; IQ4_NL sustituido por BF16 en el engram) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (2 archivos split, 912 tensores) |

## Arquitectura y entrenamiento

El modelo es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Qwen4, con 56,4B parametros totales y una designacion A3B que indica aproximadamente 3B parametros activos por token. Incluye un componente denominado "engram" (`per_layer_token_embd`), una tabla de embeddings por capa que en esta publicacion se mantiene en BF16 en lugar de la cuantizacion IQ4_NL por defecto de unsloth.

El ajuste fino Cyber afecta a 84 de los 1466 tensores del modelo base, concentrados en las capas 8 a 35. El autor no documenta el dataset, el metodo de entrenamiento (SFT, LoRA, DPO) ni el numero de tokens utilizados para producir ese ajuste. La cuantizacion se realizo con `llama-quantize` y una imatrix propia (`Qwen4-35B-A3B-Cyber-imatrix.gguf`), aplicando los mismos tipos de cuantizacion que unsloth usa para esos tensores. No se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional en formato chat, segun la etiqueta `conversational` del repositorio.
- Razonamiento y ajuste orientado a ciberseguridad, por herencia del modelo base Cyber.
- Soporte de tool calling y function calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.
- Ejecucion local en llama.cpp con backend Metal (probado en Apple M5 Pro).

## Casos de uso

- Analisis de seguridad asistido: el modelo puede ayudar a revisar configuraciones, politicas y hallazgos de auditoria en formato conversacional, aprovechando el ajuste Cyber del modelo base.
- Formacion y concienciacion en ciberseguridad: generacion de explicaciones y escenarios de entrenamiento para equipos, ejecutandose en local sin enviar datos a servicios externos.
- Asistencia a desarrolladores en entornos air-gapped: al ser un GGUF ejecutable con llama.cpp, puede desplegarse en maquinas sin conexion para tareas de generacion de texto y consulta tecnica.
- Prototipado de chatbots especializados: la licencia Apache 2.0 permite integrarlo en productos internos o comerciales sin restricciones de uso.
- Investigacion sobre cuantizacion MoE: el repositorio documenta un metodo reproducible de sustitucion de tensores sobre una cuantizacion existente, util para estudiar el impacto de la cuantizacion selectiva.
- Evaluacion comparativa de ajustes de seguridad: permite comparar el comportamiento del ajuste Cyber frente al Qwen4-35B-A3B original en la misma cuantizacion, al mantener identicos 1382 de los 1466 tensores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que no ejecuto pruebas de rendimiento y remite a la model card del modelo fuente para uso previsto y limitaciones.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 78,1 GB en GGUF, por lo que la inferencia completa requiere del orden de 80 GB de memoria, ya sea VRAM o memoria unificada.
- GPU recomendadas: A100 80GB, H100 80GB o configuraciones multi-GPU. En consumer, una RTX 4090 (24 GB) no puede alojar el modelo completo sin offloading a RAM del sistema.
- Memoria unificada: el autor confirma ejecucion en Apple M5 Pro con Metal, lo que sugiere que equipos con 96 GB o mas de memoria unificada pueden cargarlo.
- Opciones de despliegue: llama.cpp (probado), y por formato GGUF es compatible con Ollama y otros runners basados en llama.cpp. vLLM y TGI no soportan GGUF de forma nativa en todos los casos.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| xand3r40r93/Qwen4-35B-A3B-Cyber-UD-GGUF | 56,4B totales (MoE) | no disponible | GGUF | Apache 2.0 | Cuantizacion con 84 tensores Cyber sustituidos |
| unsloth/Qwen4-35B-A3B-GGUF | 56,4B totales (MoE) | no disponible | GGUF | Apache 2.0 | Base de la cuantizacion, sin ajuste Cyber |
| sergiogmn/Qwen4-35B-A3B-Cyber | 56,4B totales (MoE) | no disponible | safetensors (BF16) | Apache 2.0 | Modelo fuente del ajuste Cyber, mayor precision |

## Limitaciones y advertencias

- No se han ejecutado benchmarks: el rendimiento real del ajuste Cyber frente al modelo original no esta verificado.
- El autor no documenta el dataset ni el metodo de entrenamiento del ajuste Cyber, por lo que se desconocen sesgos introducidos.
- Riesgo de alucinacion inherente a los modelos de lenguaje; sin evaluacion especifica en el dominio de ciberseguridad.
- Idiomas soportados no declarados; no hay garantia de calidad fuera del ingles.
- Longitud de contexto no disponible.
- La cuantizacion Q4 puede degradar la precision respecto al modelo BF16, especialmente en tareas de razonamiento complejo.
- El componente engram se mantiene en BF16, lo que aumenta el tamano del archivo respecto a la version de unsloth.
- Licencia Apache 2.0 permite uso comercial, pero el modelo base y el ajuste fuente deben verificarse por separado.
- El modelo esta orientado a ciberseguridad; un uso indebido podria facilitar actividades ofensivas, por lo que conviene aplicar politicas de uso aceptable.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/xand3r40r93/Qwen4-35B-A3B-Cyber-UD-GGUF
- Modelo base (ajuste Cyber): https://huggingface.co/sergiogmn/Qwen4-35B-A3B-Cyber
- Cuantizacion de referencia de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Modelo original de Qwen: https://huggingface.co/Qwen/Qwen4-35B-A3B
