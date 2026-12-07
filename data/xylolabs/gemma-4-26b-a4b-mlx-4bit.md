# Xylolabs/gemma-4-26B-A4B-MLX-4bit

## Resumen

Gemma 4 26B A4B MLX 4-bit es una cuantizacion en 4 bits, en formato MLX, del modelo google/gemma-4-26B-A4B de Google DeepMind, preparada por Xylolabs para su ejecucion en Apple Silicon mediante la libreria `mlx-lm`. El modelo base pertenece a la familia Gemma 4, una coleccion de modelos multimodales (texto e imagen, con audio en las variantes E2B, E4B y 12B) disponibles en variantes preentrenadas e instruidas, con ventanas de contexto de hasta 256K tokens y soporte de mas de 140 idiomas. La variante 26B A4B emplea una arquitectura de mezcla de expertos (MoE) con aproximadamente 25.230 millones de parametros totales.

Esta ficha concreta resuelve el problema de ejecutar un modelo MoE de gran tamano en hardware de Apple con memoria unificada limitada: el repositorio ocupa 14,5 GB y esta pensado para equipos como un Mac Studio M5 Max de 36 GB, con un contexto operativo de 32K tokens segun la tabla del autor. La cuantizacion conserva una fidelidad alta respecto a los pesos BF16 originales: una divergencia KL media de 0,0297 y una coincidencia top-1 del 92,5 % en los tres conjuntos de evaluacion del autor.

Es relevante porque combina un modelo de razonamiento y codigo de ultima generacion con un empaquetado ligero y de licencia Apache 2.0, lo que facilita su uso local en estaciones de trabajo Mac sin depender de GPUs de centro de datos. No obstante, la torre de vision se ha omitido en esta conversion, por lo que el modelo resultante es exclusivamente de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), segun el modelo base Gemma 4 26B A4B |
| Parametros totales | 25.233.053.440 (25,23 mil millones) |
| Parametros activos | no disponible |
| Longitud de contexto | 32K tokens en la configuracion recomendada por el autor; el modelo base soporta hasta 256K |
| Tipos de cuantizacion | 4-bit (esta variante); existe una variante 8-bit del mismo autor |
| Idiomas soportados | no disponible en esta ficha; el modelo base declara mas de 140 idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (libreria `mlx-lm`), 14,5 GB de repositorio |

## Arquitectura y entrenamiento

El modelo base google/gemma-4-26B-A4B es un transformer con arquitectura de mezcla de expertos (MoE) de la familia Gemma 4 de Google DeepMind. La familia combina variantes densas y MoE en cinco tamanos (E2B, E4B, 12B, 26B A4B y 31B), con modos de razonamiento configurables y capacidades multimodales nativas en el modelo original. Los detalles concretos de composicion del dataset de entrenamiento, numero de tokens y tecnicas de alineacion (RLHF, DPO) no estan disponibles en la informacion proporcionada; la model card enlaza al informe tecnico en arXiv (2607.02770) para esos datos.

Esta publicacion de Xylolabs no entrena el modelo: convierte los pesos a formato MLX y los cuantiza a 4 bits, omitiendo la torre de vision. El autor documenta el proceso de cuantizacion con metricas de fidelidad frente a los pesos BF16 de Transformers, y registro una revision el 2026-12-02 en la que sustituyo los pesos de 4 bits, mejorando la divergencia KL en WikiText-2 de 0,0665 a 0,0309 y la coincidencia top-1 en texto retenido del 88,29 % al 91,69 %.

## Capacidades

- Generacion de texto y razonamiento con modos de pensamiento configurables, heredados del modelo base Gemma 4.
- Generacion de codigo, con mejoras declaradas por Google en benchmarks de programacion para la familia Gemma 4.
- Soporte nativo de function calling y capacidades agenticas, segun la model card del modelo base.
- Razonamiento multi-paso y uso de herramientas en flujos de agente.
- Capacidades multilingues del modelo base (mas de 140 idiomas), aunque esta conversion no documenta evaluaciones por idioma.
- Procesamiento de imagen y video no disponible en esta variante: la torre de vision se ha omitido en la conversion a MLX.
- Audio no disponible: el modelo base solo lo soporta de forma nativa en E2B, E4B y 12B.

## Casos de uso

- Asistente de codigo local en Mac: con 14,5 GB de pesos y 32K de contexto, el modelo cabe en un Mac Studio de 36 GB de memoria unificada y permite autocompletado, refactorizacion y explicacion de codigo sin conexion a servicios externos.
- Agente de automatizacion con tool calling: el soporte nativo de function calling del modelo base permite integrarlo en flujos que consulten APIs, ejecuten scripts o encadenen pasos de razonamiento sobre repositorios y ficheros locales.
- Procesamiento de documentos largos: la ventana de 32K tokens en esta configuracion admite resumir y extraer informacion de contratos, informes o transcripciones de decenas de paginas en una sola pasada.
- Razonamiento matematico y analisis tecnico: los modos de pensamiento configurables del modelo base lo hacen adecuado para resolver problemas paso a paso en cuadernos de analisis o herramientas internas de soporte a la decision.
- Prototipado e investigacion en Apple Silicon: sirve como banco de pruebas para evaluar modelos MoE cuantizados con `mlx-lm` antes de invertir en infraestructura GPU, gracias a su fidelidad documentada frente a BF16 (KL media de 0,0297).
- Generacion de texto multilingue en produccion interna: con el soporte de mas de 140 idiomas del modelo base, puede redactar y traducir contenido en entornos donde no se permite enviar datos a la nube.
- Educacion y tutoria tecnica: al ejecutarse localmente y sin coste por token, es viable desplegarlo en laboratorios o aulas con equipos Mac para sesiones interactivas de explicacion de conceptos.

## Benchmarks y rendimiento

El autor publica metricas de fidelidad de la cuantizacion frente a los pesos BF16 del modelo base, no resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K). Se reproducen a continuacion:

| Metrica | MLX 4-bit | MLX 8-bit |
|---|---:|---:|
| Tamano | 14,468 GB | 26,811 GB |
| WikiText-2 KL | 0,030878 | 0,004689 |
| WikiText-2 top-1 | 92,902 % | 97,373 % |
| Chat crudo KL | 0,026823 | 0,004118 |
| Chat crudo top-1 | 92,961 % | 97,098 % |
| Texto retenido KL | 0,031417 | 0,003810 |
| Texto retenido top-1 | 91,686 % | 97,255 % |
| KL media (tres conjuntos) | 0,029706 | 0,004206 |
| Top-1 media | 92,516 % | 97,242 % |
| Verificacion de respuesta | 6/7 | 6/7 |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K) en la informacion disponible para esta variante cuantizada.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 14,5 GB para los pesos en 4 bits; el autor recomienda un Mac Studio M5 Max de 32 nucleos GPU con 36 GB de memoria unificada para esta variante con contexto de 32K.
- La variante 8-bit (26,8 GB) requiere al menos 48 GB de memoria unificada segun la tabla del autor.
- GPU recomendadas: exclusivamente Apple Silicon (MLX); el autor documenta Mac Studio M5 Max y M5 Ultra. No se mencionan GPUs NVIDIA ni AMD para este formato.
- Cabe en equipos de consumo Apple con memoria unificada suficiente; no es compatible con GPUs de consumo tipo RTX sin conversion previa a otro formato.
- Opciones de despliegue: `mlx-lm` version 0.32.2 o superior, mediante el comando `mlx_lm.generate`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI en esta publicacion.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs gemma-4-26B-A4B MLX 4-bit | 25,23 mil millones (MoE) | 32K recomendado; 256K en el base | MLX safetensors 4-bit | Apache 2.0 | Hugging Face, 202 descargas |
| Xylolabs gemma-4-26B-A4B MLX 8-bit | 25,23 mil millones (MoE) | 32K recomendado | MLX safetensors 8-bit | Apache 2.0 | Hugging Face, mismo autor |
| google/gemma-4-26B-A4B | 25,23 mil millones (MoE) | 256K | Pesos originales (Transformers) | Apache 2.0 | Hugging Face, modelo base |

La comparacion con modelos de otros fabricantes del mismo tamano o categoria no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- La torre de vision se ha omitido: esta variante no procesa imagenes ni video, a diferencia del modelo base Gemma 4.
- El contexto operativo recomendado por el autor es de 32K tokens, muy inferior a los 256K del modelo base; usarlo con ventanas mayores puede degradar el rendimiento o agotar la memoria.
- La cuantizacion a 4 bits introduce divergencia respecto a BF16: la coincidencia top-1 media es del 92,5 %, con una verificacion de respuesta de 6/7, por lo que no es adecuada para tareas que exijan fidelidad exacta al modelo original.
- Solo funciona con `mlx-lm` en Apple Silicon; no es portable directamente a otras pila de inferencia sin reconversion.
- Riesgo de alucinacion inherente a los modelos de lenguaje; no se documentan evaluaciones especificas de sesgos en esta conversion.
- El rendimiento multilingue no esta evaluado en esta variante; las cifras de mas de 140 idiomas corresponden al modelo base.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar el aviso NOTICE del repositorio y la licencia del modelo base de Google para confirmar obligaciones de atribucion.
- El modelo tiene 202 descargas y ningun "like" en el momento de la consulta, lo que indica una validacion comunitaria muy limitada; conviene evaluarlo en el caso de uso concreto antes de llevarlo a produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-4bit
- Variante 8-bit del mismo autor: https://huggingface.co/Xylolabs/gemma-4-26B-A4B-MLX-8bit
- Modelo base: https://huggingface.co/google/gemma-4-26B-A4B
- Informe tecnico (arXiv): https://arxiv.org/abs/2607.02770
- Coleccion Gemma 4 en Hugging Face: https://huggingface.co/collections/google/gemma-4
- GitHub de Google Gemma: https://github.com/google-gemma
- Blog de lanzamiento: https://blog.google/innovation-and-ai/technology/developers-tools/gemma-4/
- Documentacion: https://ai.google.dev/gemma/docs/core
- Licencia Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
- Pagina del modelo en Google DeepMind: https://deepmind.google/models/gemma/
