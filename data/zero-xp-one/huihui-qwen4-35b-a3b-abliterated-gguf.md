# zero-xp-one/Huihui-Qwen4-35B-A3B-abliterated-GGUF

## Resumen

Huihui-Qwen4-35B-A3B-abliterated-GGUF es una variante "abliterated" (con los mecanismos de rechazo suprimidos) del modelo multimodal Qwen4-35B-A3B de Alibaba Qwen, publicada por el usuario zero-xp-one en Hugging Face. El proceso de abliteration elimina las direcciones de activacion asociadas a la negativa a responder, de modo que el modelo deja de rechazar peticiones que el modelo original filtraria. La model card indica que solo se ablacionaron las capas 3 a 31 (indexadas desde 0), lo que reduce el alcance del modificado respecto a una abliteration completa.

El modelo base es un Mixture of Experts (MoE) de Qwen con 35B parametros totales y 3B activos por token, disenado para tareas image-text-to-text (vision y lenguaje). La variante aqui descrita se distribuye en formato GGUF, con cuantizaciones procedentes del repositorio unsloth/Qwen4-35B-A3B-GGUF, lo que permite ejecucion local con llama.cpp. La licencia declarada es Apache 2.0.

Es relevante para investigadores que necesitan estudiar el comportamiento de modelos sin filtrado de seguridad, para tareas de red teaming y evaluacion de alineamiento, y para desarrolladores que quieran ejecutar un MoE multimodal de 35B en hardware de consumo mediante cuantizacion agresiva (IQ1_S). No obstante, la propia model card advierte de que es una prueba de concepto y desaconseja su uso en produccion o en aplicaciones comerciales de cara al publico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer multimodal, derivada de Qwen4-35B-A3B |
| Parametros totales | 35B |
| Parametros activos | 3B (por token) |
| Longitud de contexto | 262.144 tokens (segun el ejemplo de llama-cli con `-c 262144`) |
| Tipos de cuantizacion | GGUF, incluyendo UD-IQ1_S (procedente de unsloth) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal); el modelo base en transformers/safetensors |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer con arquitectura Mixture of Experts: 35B parametros totales de los cuales solo 3B se activan por token, lo que reduce el coste computacional de inferencia manteniendo la capacidad de un modelo de mayor tamano. Es multimodal (image-text-to-text), por lo que integra un codificador visual junto al decoder de lenguaje. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion de esta variante es la abliteration: se identifican y eliminan las direcciones de activacion responsables de las negativas a responder, aplicando la tecnica del repositorio remove-refusals-with-transformers. Segun la model card, solo se ablacionaron las capas 3 a 31 (indexadas desde 0), lo que constituye una intervencion parcial. Las cuantizaciones GGUF bajo el directorio `unsloth` provienen del repositorio de unsloth y no han sido regeneradas por el autor de esta variante.

## Capacidades

- Generacion de texto y razonamiento en el modelo base Qwen4-35B-A3B.
- Procesamiento multimodal image-text-to-text: acepta imagenes junto a texto.
- Generacion de codigo y resolucion de problemas matematicos (heredadas del modelo base).
- Ventana de contexto larga de hasta 262.144 tokens, apta para documentos extensos.
- Ausencia de rechazos ante peticiones que el modelo original filtraria (abliterated).
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Red teaming y evaluacion de alineamiento: el modelo permite estudiar como responde un LLM sin filtrado de seguridad, comparando sus salidas con las del Qwen4-35B-A3B original para identificar las direcciones de activacion suprimidas.
- Investigacion sobre abliteration: al estar ablacionadas solo las capas 3 a 31, sirve para analizar el efecto parcial de la tecnica y validar metodologias de eliminacion de rechazos.
- Ejecucion local de un MoE multimodal de 35B: gracias a la cuantizacion UD-IQ1_S en GGUF, puede desplegarse con llama.cpp en equipos con recursos limitados, usando el comando de ejemplo de la model card.
- Procesamiento de documentos largos con imagenes: la ventana de 262.144 tokens permite analizar informes extensos que combinen texto y figuras en un unico contexto.
- Pruebas controladas de generacion de contenido sensible: en entornos de laboratorio aislados, para medir la robustez de filtros y clasificadores de seguridad frente a modelos sin censura.
- Desarrollo de pipelines de investigacion con llama.cpp: integracion en scripts de evaluacion automatizada que requieran un modelo multimodal sin restricciones de contenido, siempre en entornos controlados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma oficial; para un MoE de 35B en cuantizacion IQ1_S el peso ronda los 10-12 GB, aunque la VRAM adicional para contexto y cache depende de la longitud de secuencia.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Cabe en GPU de consumo: previsiblemente si en cuantizaciones muy bajas (IQ1_S) con GPUs de 16-24 GB, aunque el dato no esta confirmado por el autor.
- Opciones de despliegue: llama.cpp (comando documentado en la model card); vLLM, Ollama y TGI no se mencionan.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Huihui-Qwen4-35B-A3B-abliterated-GGUF | 35B | 3B | 262.144 | Apache 2.0 | GGUF | Abliterated, capas 3-31 |
| Qwen/Qwen4-35B-A3B | 35B | 3B | no disponible | Apache 2.0 | transformers | Modelo base con filtrado |
| unsloth/Qwen4-35B-A3B-GGUF | 35B | 3B | no disponible | Apache 2.0 | GGUF | Cuantizaciones del base |

## Limitaciones y advertencias

- Filtrado de seguridad reducido: la abliteration suprime los rechazos, por lo que puede generar contenido sensible, controvertido o inapropiado.
- No apto para todas las audiencias: la model card advierte que las salidas pueden no ser adecuadas para entornos publicos, menores o aplicaciones de alta seguridad.
- Responsabilidad legal y etica: el usuario debe cumplir la legislacion local; el autor declina cualquier responsabilidad sobre las consecuencias del uso.
- Uso recomendado solo para investigacion y entornos controlados; se desaconseja su empleo en produccion o en aplicaciones comerciales de cara al publico.
- Abliteration parcial: solo se ablacionaron las capas 3 a 31, por lo que el comportamiento puede ser inconsistente y conservar rechazos residuales.
- Riesgo de alucinacion: inherente al modelo base; no se documentan mitigaciones adicionales.
- Idiomas soportados no documentados: no hay informacion sobre cobertura multilingue.
- Cuantizaciones de terceros: las versiones GGUF provienen de unsloth y no han sido validadas por el autor de esta variante.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: sin validacion comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zero-xp-one/Huihui-Qwen4-35B-A3B-abliterated-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Cuantizaciones GGUF de unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Documentacion de unsloth: https://unsloth.ai/docs/models/Qwen4-35B-A3B
- Repositorio de abliteration: https://github.com/Sumandora/remove-refusals-with-transformers
- llama.cpp: https://github.com/ggml-org/llama.cpp
