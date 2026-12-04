# w3joe/Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-GGUF es una cuantizacion en formato GGUF de un modelo de lenguaje derivado de la familia Qwen4, publicada por el usuario w3joe. El modelo base es una version "abliterated" (con las direcciones de rechazo suprimidas mediante tecnicas de edicion de pesos) del modelo Qwen4-35B-A3B, un transformer de tipo Mixture-of-Experts desarrollado originalmente por el equipo Qwen de Alibaba Cloud. El repositorio ofrece dos cuantizaciones listas para usar con llama.cpp: Q4_K_M (36,08 GB) y Q8_0 (59,98 GB).

El modelo resuelve el problema de desplegar un MoE de gran tamano en hardware con recursos limitados, manteniendo la mayor parte de la capacidad del modelo BF16 original. La variante "abliterated" elimina los comportamientos de rechazo del modelo alineado, lo que lo hace relevante para investigadores que estudian seguridad, alineacion y mecanismos de refusal, asi como para aplicaciones donde las politicas de rechazo del modelo base resultan demasiado restrictivas.

Es importante senalar que este repositorio es una cuantizacion de terceros (no oficial de Alibaba) con cero descargas y cero likes en el momento de la consulta, publicada en diciembre de 2026. Los datos de arquitectura, contexto y rendimiento no estan detallados en la model card del repositorio GGUF, por lo que muchos parametros se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE), segun la nomenclatura A3B del modelo base |
| Parametros totales | 56.376.690.560 (~56,4 mil millones, dato de safetensors del modelo base) |
| Parametros activos | no disponible (la nomenclatura A3B sugiere ~3B activos, sin confirmar en la informacion) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M (36,08 GB) y Q8_0 (59,98 GB) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura Mixture-of-Experts, tal como indica la nomenclatura "A3B" (aproximadamente 3 mil millones de parametros activos por token sobre un total de unos 56,4 mil millones). Esta configuracion permite un coste de inferencia por token mucho menor que el de un modelo denso del mismo tamano total, ya que solo se activa una fraccion de los expertos en cada paso. El modelo original fue creado por el equipo Qwen de Alibaba Cloud.

La variante "abliterated" se obtiene mediante tecnicas de edicion de direcciones de activacion que suprimen el comportamiento de rechazo del modelo alineado, sin reentrenamiento completo. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si hubo fases de RLHF o DPO en el modelo original. Las cuantizaciones GGUF han sido verificadas por el autor con pruebas separadas de carga y generacion, segun la model card.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento y respuesta multi-turno, heredado del modelo base Qwen4.
- Compatibilidad con endpoints (tag endpoints_compatible).
- Ejecucion local mediante llama.cpp en formato GGUF.
- Comportamiento sin rechazo (abliterated): el modelo no aplica las negativas tipicas del modelo alineado.
- Capacidades multilingues: no confirmadas en la informacion disponible.
- Tool calling, agentes, vision o audio: no disponibles en la informacion proporcionada.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como se comporta un LLM sin las capas de refusal, comparandolo con el modelo base alineado para analizar mecanismos de rechazo.
- Despliegue local en estaciones de trabajo: la cuantizacion Q4_K_M (36,08 GB) permite ejecutar un MoE de ~56B parametros en equipos con 48 GB de VRAM o con offloading a RAM, usando llama.cpp.
- Generacion de texto creativo sin restricciones: util para escritura de ficcion o guiones donde las politicas del modelo alineado limitarian el contenido.
- Experimentacion con decodificacion y sampling: al ser un MoE con pocos parametros activos, permite probar estrategias de generacion con throughput razonable en hardware de consumo alto.
- Prototipado de asistentes conversacionales: el tag conversational y la compatibilidad con endpoints facilitan integrarlo en pipelines de prueba con llama.cpp o servidores compatibles con OpenAI.
- Evaluacion comparativa de cuantizaciones: los dos ficheros (Q4_K_M y Q8_0) permiten medir la perdida de calidad frente al BF16 en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el modelo BF16 base reporta benchmarks de rechazo y capacidad, pero no se incluyen cifras en el repositorio GGUF.

## Requisitos de hardware

- VRAM estimada: Q4_K_M ~36 GB de pesos; Q8_0 ~60 GB de pesos, mas overhead de contexto y cache KV.
- GPU recomendadas: A100 80 GB o H100 para Q8_0 con contexto amplio; A100 40 GB, RTX A6000 48 GB o RTX 6000 Ada para Q4_K_M.
- GPU de consumo: Q4_K_M no cabe en una RTX 4090 (24 GB) sin offloading parcial a RAM; con offloading es viable pero con latencia mayor.
- Opciones de despliegue: llama.cpp (formato nativo), Ollama y servidores compatibles con la API de OpenAI que acepten GGUF.
- Latencia y throughput: no disponibles; al ser MoE con ~3B activos, se espera un throughput superior al de un denso de 56B, pero sin cifras confirmadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen4-35B-A3B-abliterated-GGUF (este) | ~56,4B totales (MoE) | no disponible | Apache 2.0 | GGUF | Cuantizacion de terceros, abliterated |
| Qwen4-35B-A3B-abliterated (BF16) | ~56,4B totales (MoE) | no disponible | Apache 2.0 | safetensors | Modelo base de este repo, mayor precision |
| Modelo Qwen4-35B-A3B original | ~56,4B totales (MoE) | no disponible | Apache 2.0 | safetensors | Version alineada con refusal |

No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo "abliterated": la supresion del rechazo elimina salvaguardas del modelo alineado, lo que aumenta el riesgo de generar contenido danino, sesgado o inapropiado sin filtro.
- Riesgo de alucinacion: inherente a los LLM; no hay evaluaciones publicadas en este repositorio que lo cuantifiquen.
- Cuantizacion de terceros: no es una publicacion oficial de Alibaba Cloud; la calidad y fidelidad respecto al BF16 no estan verificadas de forma independiente.
- Cero descargas y cero likes: sin validacion de la comunidad en el momento de la consulta.
- Idiomas y contexto no documentados: no se puede garantizar el soporte multilingue ni la ventana de contexto real.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias sobre el comportamiento del modelo abliterated en produccion.
- Requisitos de memoria elevados: incluso en Q4_K_M, 36 GB de pesos exigen hardware de gama alta o offloading.

## Enlaces

- Repositorio GGUF: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated-GGUF
- Modelo base BF16: https://huggingface.co/w3joe/Qwen4-35B-A3B-abliterated
