# Xylolabs/Qwen3-4B-Uncensored-EXL3-4.0bpw

## Resumen

Xylolabs/Qwen3-4B-Uncensored-EXL3-4.0bpw es una cuantizacion de 4 bits del modelo Qwen3-4B de Alibaba Qwen, generada con la libreria exllamav3 en formato EXL3 a 4,0 bits por peso (bpw). Se trata de un modelo de generacion de texto de tipo conversacional, derivado de la familia Qwen3, que en su version original es un transformer denso de 4.000 millones de parametros con soporte nativo de razonamiento y tool calling.

La particularidad de esta ficha es doble: por un lado, es una cuantizacion EXL3 de muy bajo peso (el repositorio ocupa 2,9 GB), pensada para inferencia rapida en GPU mediante exllamav3; por otro, la etiqueta "uncensored" indica que el autor ha aplicado un proceso de eliminacion o relajacion de los filtros de rechazo del modelo base, lo que afecta al comportamiento en prompt sensible.

El acceso al repositorio esta restringido (gated) en Hugging Face y requiere aceptar condiciones. A fecha de la consulta el modelo tiene 0 descargas y 0 likes, y no se han publicado resultados de benchmarks propios en la informacion disponible. Su interes practico esta en desplegar un Qwen3 de 4B con una huella de memoria reducida sobre GPU consumer, aceptando las implicaciones de una variante sin censura.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), cuantizado a EXL3 (ExLlamaV3) |
| Parametros totales | 4B en el modelo base; el repositorio cuantizado declara 1.445.558.656 pesos almacenados |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del base Qwen/Qwen3-4B) |
| Tipos de cuantizacion | EXL3 a 4,0 bits por peso (4-bit) |
| Idiomas soportados | No disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato EXL3 de exllamav3) |

Otros datos del repositorio: tamano total 2,9 GB, libreria exllamav3, pipeline text-generation, acceso restringido (gated), creado el 2027-01-01 y actualizado el mismo dia.

## Arquitectura y entrenamiento

El modelo base, Qwen/Qwen3-4B, es un transformer denso de la familia Qwen3, entrenada por el equipo Qwen de Alibaba. Esta variante concreta no ha sido reentrenada: es una cuantizacion post-entrenamiento realizada por Xylolabs con ExLlamaV3, que comprime los pesos a 4,0 bpw en el formato EXL3. ExLlamaV3 es el motor de inferencia de ExLlamaV2/ExLlamaV3 para GPU, con kernels optimizados para cuantizacion de baja precision, y el formato EXL3 combina cuantizacion de pesos por bloques con escalado y correccion que, segun la practica habitual de la libreria, busca reducir la perdida de calidad frente a la cuantizacion naive.

No se dispone en la informacion proporcionada de datos sobre el dataset de entrenamiento del base (numero de tokens, composicion, uso de RLHF/DPO) ni de la metodologia concreta de "uncensoring" aplicada por Xylolabs (abliteracion, fine-tuning con datos sin censura, edicion de pesos o similar). Tampoco se documenta si la cuantizacion incluye calibracion especifica ni el impacto medido de la perdida de calidad respecto al modelo original.

## Capacidades

- Generacion de texto en modo conversacional (pipeline text-generation).
- Razonamiento interno heredado de Qwen3, con posible modo "thinking" mediante etiquetas think en la version base (no verificado en esta cuantizacion).
- Generacion de codigo y matematicas, capacidades propias de la familia Qwen3.
- Soporte de tool calling / function calling heredado del base (no verificado tras la cuantizacion y el proceso de uncensoring).
- Capacidades agenticas y razonamiento multi-paso, sujetas a la misma incertidumbre.
- Comportamiento sin filtros de rechazo en prompt sensible, segun la propia etiqueta "uncensored" del autor.
- Capacidades multilingues: no detalladas en la informacion proporcionada; dependen del base.

## Casos de uso

- Inferencia rapida en GPU consumer: la cuantizacion a 4,0 bpw reduce la huella de memoria a 2,9 GB, lo que permite ejecutar un modelo de 4B en tarjetas como RTX 3060, RTX 4060 Ti o RTX 4090 con exllamav3 y dejar espacio en VRAM para contexto largo.
- Prototipado de agentes con tool calling: sobre el base Qwen3-4B se puede construir un agente de varios pasos con llamadas a funciones; la cuantizacion abarata cada iteracion durante el desarrollo, aunque la calidad del tool calling debe validarse en esta variante.
- Generacion de codigo en local: para autocompletado de codigo o generacion de scripts sobre datos que no pueden salir de la maquina o del servidor corporativo, el modelo cabe en una unica GPU y no requiere conexion externa.
- Asistentes de texto libre sin rechazos: en tareas editoriales o de investigacion donde las politicas de seguridad del base bloquean peticiones legitimas (ficcion violenta, personajes malvados, analisis de contenido sensible), la variante uncensored evita rechazos sistematicos.
- Investigacion sobre seguridad y red-teaming: como sujeto de pruebas para estudiar el efecto de la cuantizacion y del uncensoring en la tasa de respuestas dañinas o sesgadas respecto al Qwen3-4B original.
- Servidor de chat multi-cliente de bajo coste: con exllamav3 y batching, un unico modelo de 2,9 GB puede atender varios usuarios concurrentes para tareas de conversacion general en entornos de baja exigencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. En particular, no constan metricas del modelo base Qwen3-4B ni de la perdida de calidad provocada por la cuantizacion EXL3 a 4,0 bpw o por el proceso de uncensoring.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 3 a 4,5 GB para los pesos cuantizados (repo de 2,9 GB) mas el contexto KV cache; con contexto medio, 6 a 8 GB de VRAM es una estimacion razonable (cifra orientativa, no documentada).
- GPU recomendadas: cualquier GPU NVIDIA con soporte de exllamav3 y al menos 8 GB, como RTX 3060/3060 Ti, RTX 4060/4060 Ti, RTX 4070; sobrada en RTX 4090, L40S, A100 o H100.
- Cabe en GPU consumer: si, en practicamente cualquier tarjeta NVIDIA con 8 GB o mas; el cuello de botella sera la longitud de contexto elegida, no los pesos.
- Opciones de despliegue: exllamav3 (formato nativo), servidor TabbyAPI de ExLlamaV3 para API compatible con OpenAI. No es compatible con llama.cpp, Ollama ni vLLM en su formato EXL3 sin reconvertir a GGUF u otro formato, conversion que los metadatos no documentan.
- Latencia y throughput: no disponibles; no se han publicado mediciones para esta cuantizacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Uncensored-EXL3-4.0bpw | 4B (1.445.558.656 pesos almacenados) | No disponible | EXL3 safetensors 4,0 bpw | apache-2.0 | Acceso gated, 0 descargas, sin benchmarks |
| Qwen/Qwen3-4B (base oficial) | 4B | Contexto definido en la model card oficial de Qwen3 | Safetensors BF16 | apache-2.0 | Referencia sin cuantizar ni uncensoring, ampliamente evaluada |
| Cuantizaciones GGUF de Qwen3-4B (p. ej. Q4_K_M) | 4B | El mismo que el base | GGUF | apache-2.0 (heredada) | Compatibles con llama.cpp y Ollama, ecosistema mas amplio |
| Otras cuantizaciones EXL3 de Qwen3-4B | 4B | El mismo que el base | EXL3 | apache-2.0 (heredada) | Alternativas sin proceso de uncensoring; calidad equiparable o superior al no alterar el base |

No hay datos de rendimiento comparativo en la informacion disponible; la comparativa se limita a parametros, formato, licencia y disponibilidad.

## Limitaciones y advertencias

- El proceso de "uncensoring" elimina o reduce los mecanismos de rechazo del base, por lo que aumenta la probabilidad de respuestas ofensivas, peligrosas o incumplidoras de politicas en produccion; no es apto para aplicaciones abiertas al publico sin filtros adicionales.
- Riesgo de alucinacion inherente a modelos de 4B, potencialmente aggravated por la cuantizacion a 4,0 bpw y por el uncensoring, que puede reducir la fidelidad ante prompt ambiguo.
- No se ha publicado la metodologia de uncensoring ni evaluacion de su impacto en capacidades como tool calling o razonamiento; debe validarse antes de usar en pipelines agenticos.
- La cuantizacion EXL3 no esta cuantificada oficialmente en calidad aqui: no hay benchmarks de perdida respecto al base.
- Licencia apache-2.0 heredada del base, pero el acceso esta restringido (gated); conviene revisar las condiciones de uso de Hugging Face y la model card al aceptar.
- Idiomas soportados no documentados; el comportamiento multilingue depende del base Qwen3-4B.
- Contexto maximo no documentado en esta ficha; consultar la model card oficial de Qwen3-4B y verificar que el archivo de configuracion EXL3 preserve la longitud correcta.
- Ecosistema limitado: el formato EXL3 solo se ejecuta en exllamav3/TabbyAPI; para llama.cpp, Ollama o vLLM sera necesario reconvertir.
- Repositorio recien creado, con 0 descargas y 0 likes: madurez y reproducibilidad no verificadas por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Uncensored-EXL3-4.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- ExLlamaV3 (libreria exllamav3): https://github.com/turboderp-org/exllamav3
- TabbyAPI (servidor compatible OpenAI para ExLlama): https://github.com/theroyallab/tabbyAPI

No se han encontrado otros enlaces relevantes (papers, blogs o demos) en la informacion disponible.
