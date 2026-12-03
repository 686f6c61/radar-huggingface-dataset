# RecursiveSI/flint-v1.1-int4

## Resumen

Flint 1.1 INT4 es una distribucion de pesos en formato MLX cuantizados a INT4 del modelo Recursive Flint 1.1, desarrollado por RecursiveSI. Su proposito es permitir la inferencia local del modelo en hardware Apple Silicon (familias M1, M2, M3 y M4), donde los pesos en BF16 originales resultarian demasiado pesados para la memoria unificada de un equipo de sobremesa. El repositorio ocupa aproximadamente 25,1 GB y se distribuye bajo licencia Apache 2.0.

A diferencia de una conversion post-entrenamiento, los pesos INT4 se obtuvieron mediante destilacion con reconocimiento de cuantizacion (quantization-aware distillation) a partir de Flint 1.1, seguida de destilacion on-policy. Esto significa que el modelo fue entrenado directamente en el formato cuantizado, lo que habitualmente reduce la degradacion de calidad respecto a una simple cuantizacion del checkpoint BF16.

La model card de este repositorio remite a la ficha del modelo base Flint 1.1 para los detalles de arquitectura, configuracion de generacion, convenciones de chat y limitaciones. La informacion disponible en este repositorio no incluye el numero de parametros, la longitud de contexto ni los resultados de benchmarks, por lo que esos datos se marcan como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (hereda la de Flint 1.1; no especificada en esta ficha) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | INT4 con cuantizacion afin por grupos de 32 (group-32 affine INT4) en proyecciones y expertos; embeddings en INT8 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria mlx) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo base Flint 1.1, mas alla de la mencion a "proyecciones y expertos", terminologia que sugiere una arquitectura con componentes de mezcla de expertos (MoE), aunque el dato no se confirma explicitamente. Los pesos de esta distribucion aplican cuantizacion afin INT4 con tamano de grupo 32 sobre proyecciones y expertos, y mantienen los embeddings en INT8, una combinacion habitual en el ecosistema MLX para equilibrar tamano y fidelidad numerica en Apple Silicon.

El aspecto mas relevante del entrenamiento es que los pesos INT4 no son una conversion posterior del checkpoint BF16: fueron entrenados en ese formato mediante destilacion con reconocimiento de cuantizacion desde Flint 1.1 y, a continuacion, destilacion on-policy. Los datos de entrenamiento del modelo base incluyen documentos web publicos y rastreados, texto y codigo, datos con licencia comercial y datos sinteticos generados por IA; el post-entrenamiento incluyo ajuste por instrucciones, aprendizaje por refuerzo y datos de preferencias humanas.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es text-generation y el modelo esta etiquetado como conversational.
- Inferencia local en Apple Silicon mediante la libreria MLX.
- Ejecucion a traves de Rec, la herramienta del autor, con integracion en los entornos pi y OpenCode.
- Capacidades especificas de razonamiento, codigo, matematicas, vision, audio o tool calling: no disponibles en la informacion proporcionada.
- Soporte multilingue: no disponible; la ficha no declara idiomas.
- Modo thinking, agentes o razonamiento multi-paso: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en un Mac con Apple Silicon: el formato MLX e INT4 permite cargar el modelo en memoria unificada de equipos de sobremesa, evitando depender de GPUs dedicadas o de servicios en la nube.
- Asistencia de programacion en el editor: la model card documenta el lanzamiento mediante `rec launch opencode`, lo que permite usar el modelo como backend conversacional dentro de un entorno de desarrollo integrado.
- Prototipado de agentes conversacionales: el pipeline text-generation y la etiqueta conversational lo hacen adecuado para construir asistentes de chat multi-turno en local antes de escalar a produccion.
- Desarrollo y evaluacion offline: al ejecutarse sin conexion, sirve para probar prompts, convenciones de chat y configuraciones de generacion en un entorno controlado y reproducible.
- Investigacion sobre cuantizacion: al ser un modelo entrenado en INT4 mediante destilacion con reconocimiento de cuantizacion, es un caso de estudio util para comparar la calidad frente a conversiones post-entrenamiento.
- Flujos de trabajo con pi: la integracion con la herramienta pi de Rec permite incorporar el modelo a pipelines de automatizacion locales gestionados por el usuario.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: aproximadamente 25,1 GB solo para los pesos, a los que hay que sumar la memoria para el contexto KV y el overhead del runtime; en la practica se recomienda un equipo con al menos 32 GB de memoria unificada y, preferiblemente, 36-48 GB para contextos largos.
- Hardware objetivo: Apple Silicon (familias M1, M2, M3 y M4) mediante MLX; la model card no menciona soporte para GPUs NVIDIA o AMD.
- GPU consumer: no aplica segun la informacion disponible; el formato MLX esta orientado a Apple Silicon.
- Opciones de despliegue: libreria MLX y la herramienta Rec (`rec launch pi`, `rec launch opencode`). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de arquitectura, parametros ni rendimiento del modelo base Flint 1.1, ni de alternativas comparables, por lo que no es posible establecer una comparacion rigurosa.

## Limitaciones y advertencias

- La cuantizacion INT4, aunque se haya entrenado con reconocimiento de cuantizacion, puede introducir perdida de calidad frente al checkpoint BF16 original; no se publican metricas que cuantifiquen esa diferencia.
- El modelo base se entrena con datos web rastreados y datos sinteticos, lo que implica riesgos de sesgos y de alucinacion no cuantificados en esta ficha.
- No se declaran idiomas soportados, por lo que el rendimiento en castellano u otros idiomas distintos del ingles no esta garantizado.
- La longitud de contexto no esta documentada en este repositorio; conviene consultar la ficha de Flint 1.1 antes de disenar flujos con contextos largos.
- El formato MLX limita el despliegue a Apple Silicon; no es directamente portable a entornos con GPU NVIDIA sin conversion adicional.
- La licencia Apache 2.0 permite uso comercial, pero el autor remite a la ficha del modelo base para el reporte de incidencias y posibles condiciones adicionales.
- El repositorio tiene un volumen de descargas bajo (156) y solo 2 likes en el momento de la consulta, lo que sugiere una adopcion limitada y menos validacion por parte de la comunidad.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/RecursiveSI/flint-v1.1-int4
- Modelo base Flint 1.1: https://huggingface.co/RecursiveSI/flint-v1.1
- Model card del modelo base Flint: https://huggingface.co/RecursiveSI/flint
- Repositorio de Rec: https://github.com/recursive-oss/rec
- Guia de la CLI de Hugging Face: https://huggingface.co/docs/huggingface_hub/guides/cli
