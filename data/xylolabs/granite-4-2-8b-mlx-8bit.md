# Xylolabs/granite-4.2-8b-MLX-8bit

## Resumen

Granite-4.2-8b-MLX-8bit es una cuantizacion de 8 bits del modelo ibm-granite/granite-4.2-8b de IBM, publicada por Xylolabs y optimizada para el framework MLX de Apple Silicon. El modelo resuelve el problema de ejecutar un LLM de 8.790 millones de parametros en hardware Apple (MacBook, Mac mini, Mac Studio) con una perdida de calidad minima respecto a la referencia BF16, manteniendo un tamano de repositorio de 9,3 GB.

La relevancia de esta ficha radica en que no es una cuantizacion generica: el autor documenta la fidelidad de la cuantizacion mediante divergencia KL y acuerdo top-1 frente a la referencia BF16 sobre WikiText-2 y prosa reservada, con valores de KL de 0,009481 y 97,12% de acuerdo top-1 en WikiText-2. Esto permite evaluar el coste real de la cuantizacion antes de desplegar.

El modelo hereda la arquitectura y capacidades del base Granite 4.2 de 8B de IBM (licencia Apache 2.0), pero la informacion proporcionada no detalla la arquitectura interna, el contexto nativo ni los datos de entrenamiento del modelo original. Los datos de arquitectura y entrenamiento que aparecen a continuacion son los que constan en la informacion disponible; el resto se marca como no disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de ibm-granite/granite-4.2-8b; detalles internos no disponibles) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | hasta 32K segun memoria unificada (8K en equipos de 16 GB) |
| Tipos de cuantizacion | 8-bit affine con grupo de 64, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria MLX) |

## Arquitectura y entrenamiento

La informacion proporcionada no detalla la arquitectura interna del modelo base (tipo de atencion, numero de capas, dimension oculta ni si incorpora innovaciones como atencion lineal o decodificacion especulativa). Lo que si se documenta es el proceso de cuantizacion: se aplica cuantizacion affine de 8 bits con tamano de grupo 64, manteniendo normas, escalas y sesgos en BF16. El autor indica que la version de 4 bits se calibro con OBS (Hessian-based) y que la evaluacion de fidelidad se realizo contra la referencia BF16.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base uso RLHF o DPO. Estos datos corresponden al modelo original de IBM y no se incluyen en la model card de esta cuantizacion.

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline text-generation y la etiqueta conversational.
- Capacidades propias del modelo base Granite 4.2 de 8B (razonamiento, codigo, matematicas): no detalladas en la informacion disponible.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible (idiomas no listados).
- Capacidades especiales (thinking mode, vision, audio): no disponible.

## Casos de uso

- Asistente conversacional local en Mac: el modelo se ejecuta con `mlx_lm.generate` en equipos Apple Silicon desde 16 GB de memoria unificada, lo que permite desplegar un chatbot privado sin conexion a servicios en la nube.
- Prototipado rapido en portatiles Apple: con 8K de contexto en un MacBook Air de 16 GB, sirve para iterar sobre prompts y flujos conversacionales antes de escalar a infraestructura mayor.
- Procesamiento de documentos de longitud media: con 32K de contexto en equipos de 24 GB o mas, puede resumir o extraer informacion de contratos, informes o articulos sin trocear en exceso.
- Generacion de codigo en local: al ser una cuantizacion fiel (97,12% de acuerdo top-1 en WikiText-2), es adecuada para autocompletado y generacion de fragmentos en editores integrados en macOS.
- Evaluacion de calidad de cuantizaciones: los datos de KL y top-1 permiten usarlo como referencia para comparar otras tecnicas de cuantizacion (4-bit OBS, GPTQ, etc.) en el mismo hardware.
- Educacion e investigacion: permite a estudiantes e investigadores experimentar con un LLM de 8,8B en hardware de consumo Apple sin GPU dedicada, con licencia Apache 2.0 para uso academico y comercial.
- Despliegue en Mac mini como servicio interno: con 24 GB o mas, se puede exponer como endpoint de generacion de texto para herramientas internas de un equipo pequeno.

## Benchmarks y rendimiento

Los unicos datos de rendimiento publicados son las metricas de fidelidad de cuantizacion frente a la referencia BF16:

| Metrica | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|
| MLX 8-bit (este modelo) | 0,009481 | 97,12% | 0,004258 | 97,50% |
| MLX 4-bit (OBS, referencia del autor) | 0,081666 | 90,02% | 0,044837 | 91,72% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 9,34 GB de pesos en 8 bits; el consumo total depende del contexto y de la implementacion.
- Equipos Apple Silicon compatibles segun el autor:
  - 16 GB de memoria unificada (MacBook Air, Mac mini): contexto de 8K.
  - 24 GB o mas (MacBook Pro, Mac mini, Mac Studio): contexto de 32K.
- No esta pensado para GPU NVIDIA/AMD; requiere el framework MLX de Apple.
- Despliegue: `mlx_lm.generate --model Xylolabs/granite-4.2-8b-MLX-8bit --prompt "Hello"`.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---:|---|---|---|---|
| Xylolabs/granite-4.2-8b-MLX-8bit | 8,79B | hasta 32K | MLX safetensors 8-bit | Apache 2.0 | Este modelo; KL 0,009481 en WikiText-2 |
| Xylolabs/granite-4.2-8b-MLX-4bit | 8,79B | no disponible | MLX safetensors 4-bit | Apache 2.0 | Mismo autor; KL 0,081666, 6,55 GB |
| ibm-granite/granite-4.2-8b | 8,79B | no disponible | safetensors BF16 | Apache 2.0 | Modelo base de referencia |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con otras alternativas de la misma categoria.

## Limitaciones y advertencias

- La cuantizacion introduce una perdida medible de fidelidad: 97,12% de acuerdo top-1 en WikiText-2 implica que aproximadamente 3 de cada 100 tokens predichos difieren de la referencia BF16.
- Sesgos conocidos: no disponibles en la informacion proporcionada; se heredan del modelo base de IBM.
- Riesgo de alucinacion: no cuantificado en la informacion disponible; aplicable el riesgo habitual de los LLM.
- Idiomas soportados no documentados; no se puede garantizar calidad fuera de los idiomas del modelo base.
- Contexto limitado a 8K en equipos de 16 GB de memoria unificada, lo que restringe casos de uso con documentos largos en hardware de gama baja.
- Dependencia exclusiva del ecosistema MLX y hardware Apple Silicon; no es desplegable directamente en vLLM, TGI o llama.cpp.
- Licencia Apache 2.0 permite uso comercial, pero conviene verificar las condiciones del modelo base de IBM antes de produccion.
- El repositorio tiene pocas descargas (65) y cero likes, por lo que la validacion por parte de la comunidad es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-8bit
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Version 4-bit del mismo autor: https://huggingface.co/Xylolabs/granite-4.2-8b-MLX-4bit
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md: incluido en el repositorio del modelo (ruta relativa ./BENCHMARKS.md)
