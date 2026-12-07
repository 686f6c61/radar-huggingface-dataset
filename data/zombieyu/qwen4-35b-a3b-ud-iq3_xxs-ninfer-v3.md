# ZombieYU/Qwen4-35B-A3B-UD-IQ3_XXS-ninfer-v3

## Resumen

Qwen4-35B-A3B-UD-IQ3_XXS-ninfer-v3 es una conversion de formato del modelo Qwen4-35B-A3B, una variante de la familia Qwen 4 con arquitectura Mixture of Experts (MoE) de 35 mil millones de parametros totales y aproximadamente 3 mil millones de parametros activos por token (de ahi el sufijo A3B). El autor de esta conversion es el usuario ZombieYU, que parte del repositorio GGUF publicado por Unsloth y lo transforma al formato propietario Ninfer v3, un contenedor optimizado para el motor de inferencia ninfer.

La relevancia de esta ficha radica en que ilustra el ecosistema de conversiones de terceros que rodea a los modelos abiertos: el modelo original no se distribuye aqui, sino una reempaquetado que incluye el codigo del modelo de vision y soporte para decodificacion especulativa MTP (multi-token prediction). El repositorio ocupa 29,6 GB en cuantizacion IQ3_XXS, lo que permite ejecutar un modelo multimodal de 35B en una unica GPU de consumo como la RTX 3090.

La licencia declarada es Apache 2.0, heredada del modelo base, y el pipeline es image-text-to-text, lo que confirma capacidades multimodales. No obstante, el dato de idiomas no esta disponible y el modelo base Qwen4-35B-A3B no aparece documentado en la informacion proporcionada, por lo que muchas especificaciones se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) transformer, segun el sufijo A3B del modelo base |
| Parametros totales | 35 mil millones (aproximado, segun nombre del modelo) |
| Parametros activos | aproximadamente 3 mil millones (segun sufijo A3B) |
| Longitud de contexto | 262.144 tokens (configurado en la prueba del autor) |
| Tipos de cuantizacion | IQ3_XXS (unica incluida en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Ninfer v3 (conversion desde GGUF IQ3_XXS) |
| Tamano del repositorio | 29,6 GB |
| Soporte multimodal | si (vision incluida en la conversion) |
| Decodificacion especulativa | si (MTP, con draft de 3 tokens) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen4-35B-A3B, un transformer con capas de mezcla de expertos en el que solo se activan unos 3 mil millones de parametros por token, lo que reduce el coste computacional de inferencia frente a un modelo denso del mismo tamano total. Esta ficha no dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo original Qwen4-35B-A3B y no se han proporcionado.

La innovacion tecnica destacable de esta publicacion concreta no esta en el entrenamiento sino en el reempaquetado: la conversion a Ninfer v3 integra el codigo del modelo de vision y soporte para MTP (multi-token prediction), una forma de decodificacion especulativa que usa un cabezal auxiliar para proponer varios tokens por paso y validarlos en paralelo. El autor reporta el uso de una tabla n-grama auxiliar (`ngram-table`) y un parametro `--draft-tokens 3`, coherente con esa estrategia. El motor ninfer permite ademas tipos de KV cache personalizados (`rk4v4-e8`) y capacidad de KV configurable de forma independiente al contexto maximo.

## Capacidades

- Generacion de texto y razonamiento general, heredados del modelo base Qwen4-35B-A3B.
- Procesamiento de imagen y texto (pipeline image-text-to-text), con el codigo de vision incluido en la conversion.
- Decodificacion especulativa mediante MTP, con borrador de 3 tokens por paso.
- Soporte de contexto largo: hasta 262.144 tokens configurados en la prueba del autor.
- Concurrencia de peticiones limitada a 2 en la configuracion de referencia (`--max-concurrency 2`).
- Capacidades de tool calling, agentes o modo thinking: no disponibles en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Analisis de documentos extensos con imagenes intercaladas: con 262.144 tokens de contexto, el modelo puede ingerir informes, contratos o manuales completos junto con sus figuras y responder preguntas sobre ellos en una sola pasada.
- Asistencia sobre capturas de pantalla y diagramas tecnicos: al ser image-text-to-text, permite describir, resumir o extraer datos de imagenes de interfaz, planos o graficos en flujos de soporte tecnico.
- Inferencia local en estacion de trabajo con una sola GPU: la cuantizacion IQ3_XXS en 29,6 GB cabe en una RTX 3090 de 24 GB solo con offloading parcial de capas, o en GPUs de 32-48 GB sin offloading, lo que habilita prototipado privado sin depender de la nube.
- Servicio de chat de baja concurrencia: la configuracion de referencia admite `--max-concurrency 2`, adecuada para equipos pequenos o entornos de evaluacion interna donde prima la latencia sobre el throughput agregado.
- Procesamiento por lotes de contenido multimodal: combinando prefill rapido (3,7k tokens/s reportados) con decodificacion a unos 190 tokens/s, resulta viable clasificar o resumir lotes de pares imagen-texto.
- Investigacion en decodificacion especulativa: al exponer MTP con tabla n-grama y draft de 3 tokens, sirve como banco de pruebas para medir el impacto de la decodificacion especulativa en modelos MoE multimodales.
- Evaluacion de formatos de cuantizacion: util para comparar la calidad de IQ3_XXS frente a otros niveles GGUF del mismo modelo base en tareas de vision y texto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor unicamente reporta metricas de inferencia en su equipo:

| Metrica | Valor reportado |
|---|---|
| Hardware de prueba | RTX 3090 |
| Sistema operativo | Windows 10 |
| Contexto configurado | 262.144 tokens |
| Velocidad de prefill | aproximadamente 3.700 tokens/s |
| Velocidad de decodificacion | aproximadamente 190 tokens/s |
| Concurrencia maxima | 2 |
| Draft tokens (MTP) | 3 |

## Requisitos de hardware

- VRAM estimada: el repositorio pesa 29,6 GB en IQ3_XXS; la inferencia requiere al menos esa cifra mas la KV cache, que con 262.144 tokens y tipo `rk4v4-e8` puede anadir varios GB adicionales.
- GPU recomendadas: RTX 3090 (24 GB) con offloading parcial, como en la prueba del autor; sin offloading conviene una GPU de 32-48 GB (A6000, L40S, A100 40 GB).
- Cabe en GPU de consumo: si, en RTX 3090 y modelos con 24 GB o mas, a costa de descargar parte de las capas a RAM del sistema.
- Opciones de despliegue: el motor propietario ninfer (a traves de Ninfer-all); no se documenta compatibilidad con vLLM, llama.cpp, Ollama o TGI en la informacion disponible.
- Latencia y throughput: aproximadamente 190 tokens/s de decodificacion y 3,7k tokens/s de prefill en RTX 3090 con contexto completo, segun el autor.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia cualitativa, el propio modelo base `unsloth/Qwen4-35B-A3B-GGUF` seria el punto de comparacion natural, pero no se dispone de sus resultados.

## Limitaciones y advertencias

- La cuantizacion IQ3_XXS es agresiva (aproximadamente 3 bits por peso); puede degradar la calidad frente a Q4_K_M o Q5_K_M, especialmente en tareas de vision y matematicas.
- El formato Ninfer v3 es propietario del motor ninfer; no es portable a llama.cpp, Ollama, vLLM ni TGI, lo que limita la integracion en stacks existentes.
- La licencia Apache 2.0 se hereda del modelo base, pero conviene verificar que el modelo original Qwen4-35B-A3B la mantenga, ya que algunos modelos Qwen usan licencias propias.
- No hay informacion sobre sesgos, riesgo de alucinacion ni idiomas soportados; se desconoce el comportamiento fuera del ingles.
- La prueba reportada usa Windows 10 y una unica GPU; el rendimiento en Linux o en configuraciones multi-GPU no esta documentado.
- El repositorio tiene muy poca traccion (727 descargas, 1 like) y fue actualizado el mismo dia de su creacion, por lo que su mantenimiento futuro no esta garantizado.
- El autor no publica evaluaciones de calidad; la unica evidencia de funcionamiento es la prueba de inferencia descrita en la model card.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ZombieYU/Qwen4-35B-A3B-UD-IQ3_XXS-ninfer-v3
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Motor de inferencia Ninfer-all: https://github.com/iamwavecut/ninfer-all
