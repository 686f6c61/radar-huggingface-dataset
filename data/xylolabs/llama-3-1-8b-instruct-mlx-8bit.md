# Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit

## Resumen

Llama-3.1-8B-Instruct-MLX-8bit es una conversion cuantizada a 8 bits del modelo meta-llama/Llama-3.1-8B-Instruct, publicada por Xylolabs y empaquetada en formato MLX para su ejecucion nativa en hardware Apple Silicon. El modelo base, desarrollado por Meta, es un transformer decoder-only denso de 8.030.261.248 parametros con una ventana de contexto de 128.000 tokens y capacidades multilingues en ocho idiomas. Esta version no introduce cambios arquitectonicos: se limita a convertir los pesos a safetensors MLX y aplicar cuantizacion de 8 bits, reduciendo el peso en disco a 8,53 GB frente a los aproximadamente 16 GB del checkpoint BF16.

La relevancia de esta ficha es practica: permite ejecutar un modelo instructivo de 8B con contexto completo de 128K en equipos Mac con memoria unificada de 32 GB o superior, algo inviable con los pesos originales en precision completa. La model card documenta metricas de fidelidad frente al BF16 (divergencia KL y acuerdo top-1) que permiten evaluar la perdida de calidad introducida por la cuantizacion, un dato poco habitual en repositorios de este tipo.

El modelo resuelve tareas de generacion de texto, razonamiento, codigo y conversacion multirretorno en local, sin dependencia de API, lo que resulta util para prototipado, desarrollo en entornos sin conectividad y despliegue en estaciones de trabajo macOS. Su licencia es la Llama 3.1 Community License, con las restricciones de uso que esta impone.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.1) |
| Parametros totales | 8.030.261.248 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 128.000 tokens (122K en configuracion de 36 GB) |
| Tipos de cuantizacion | 8 bits (esta version); existen variantes MLX 4-bit del mismo autor |
| Idiomas soportados | en, de, fr, it, pt, hi, es, th |
| Licencia | Llama 3.1 Community License |
| Formato de pesos | safetensors (MLX), repositorio de 8,5 GB |
| Libreria de inferencia | mlx-lm 0.32.2 |
| Tamano de pesos en disco | 8,53 GB (8-bit) |
| Modelo base | meta-llama/Llama-3.1-8B-Instruct |

## Arquitectura y entrenamiento

La arquitectura es la del Llama 3.1 8B Instruct original de Meta: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y RoPE, sin mezcla de expertos. Xylolabs no ha reentrenado ni ajustado el modelo; su aportacion consiste en la conversion de los pesos a MLX y la cuantizacion a 8 bits, documentada en el fichero NOTICE del repositorio. Por tanto, los datos de entrenamiento, el proceso de alineacion (SFT y RLHF/DPO) y las innovaciones tecnicas son los del checkpoint de Meta, no se detallan en la informacion proporcionada y deben consultarse en la model card del modelo base.

La innovacion documentada por el autor es la evaluacion de fidelidad de la cuantizacion: se comparan las distribuciones del modelo cuantizado frente al BF16 mediante divergencia KL y acuerdo top-1 sobre tres conjuntos (WikiText-2, datos de chat y un conjunto held-out). Los resultados indican que la cuantizacion a 8 bits preserva la calidad con una divergencia KL de 0,000373 en WikiText-2 y un acuerdo top-1 del 99,15%, mientras que la variante 4-bit degrada notablemente (KL de 0,049 y top-1 del 88,53%). El autor tambien publica filas de comparacion con las conversiones de mlx-community.

## Capacidades

- Generacion de texto y conversacion multirretorno en modo instructivo.
- Razonamiento y respuesta a instrucciones complejas heredadas del ajuste del modelo base.
- Generacion de codigo y asistencia en tareas de programacion.
- Resolucion de problemas matematicos de complejidad media, segun las capacidades del 8B Instruct original.
- Capacidades multilingues en ingles, aleman, frances, italiano, portugues, hindi, espanol y tailandes.
- Soporte de contexto largo de hasta 128.000 tokens, adecuado para documentos extensos y conversaciones prolongadas.
- Ejecucion local en Apple Silicon mediante mlx-lm, con modos de generacion por linea de comandos y chat interactivo.
- No se documentan en la informacion disponible capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Asistente de desarrollo en local para Mac: con mlx-lm y el comando mlx_lm.chat, el modelo permite mantener sesiones de programacion interactivas sin enviar codigo a servicios externos, aprovechando el contexto de 128K para cargar varios ficheros de un proyecto en la misma ventana.
- Procesamiento de documentos largos: informes, contratos o articulos de hasta 128.000 tokens pueden resumirse o consultarse en una sola pasada, lo que evita tecnicas de troceado y perdida de coherencia entre fragmentos.
- Prototipado de aplicaciones conversacionales: el formato instructivo y la licencia Llama 3.1 permiten construir demos de atencion al cliente o asistentes internos en un portatil Mac antes de migrar a infraestructura de produccion.
- Traduccion y atencion multilingue: al cubrir ocho idiomas, sirve para borradores de traduccion entre espanol, ingles, aleman, frances, italiano, portugues, hindi y tailandes, con revision humana posterior.
- Generacion de codigo en flujos de desarrollo: puede integrarse en scripts de automatizacion locales para generar pruebas, documentar funciones o proponer refactorizaciones, ejecutandose en el propio equipo del desarrollador.
- Educacion y experimentacion: investigadores pueden reproducir experimentos de cuantizacion comparando esta version 8-bit con la 4-bit del mismo autor usando las metricas KL y top-1 publicadas como referencia.
- Despliegue en entornos sin conectividad: al ejecutarse completamente en local sobre hardware Apple, es adecuado para escenarios con requisitos de privacidad o redes aisladas.

## Benchmarks y rendimiento

La model card no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K). Publica metricas de fidelidad de cuantizacion frente al BF16:

| Variante | Tamano | WikiText-2 KL | top-1 | Chat KL | top-1 | Held-out KL | top-1 |
|---|---:|---:|---:|---:|---:|---:|---:|
| MLX 8-bit (esta version) | 8,53 GB | 0,000373 | 99,15% | 0,000300 | 99,02% | 0,000483 | 98,59% |
| mlx-community 8-bit | 8,53 GB | 0,000328 | 99,17% | 0,000335 | 99,10% | 0,000530 | 98,84% |
| MLX 4-bit | 4,64 GB | 0,049026 | 88,53% | 0,045901 | 91,61% | 0,046646 | 89,28% |
| mlx-community 4-bit | 4,52 GB | 0,072660 | 87,02% | 0,070731 | 87,47% | 0,113526 | 82,71% |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 8,53 GB de pesos; el autor indica que con 36 GB de memoria unificada se alcanza un contexto de 122K y con 48 GB o mas, los 128K completos.
- Hardware objetivo: Apple Silicon exclusivamente (MLX no soporta CUDA ni CPU x86 de forma nativa). El autor documenta Mac Studio M5 Max y M5 Ultra con memorias unificadas de 32 a 512 GB.
- Cabe en equipos consumer Apple: cualquier Mac con 16 GB o mas de memoria unificada puede cargar los pesos, aunque el contexto completo de 128K requiere 48 GB segun la tabla del autor.
- No es ejecutable en GPU NVIDIA (A100, H100, RTX 4090) en formato MLX; para ese hardware habria que usar el checkpoint original o conversiones GGUF/AWQ.
- Opciones de despliegue: mlx-lm 0.32.2 (comandos mlx_lm.generate y mlx_lm.chat). No se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI en la informacion disponible.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Xylolabs Llama-3.1-8B-Instruct MLX 8-bit | 8,03B | 128K | MLX safetensors | Llama 3.1 | KL 0,000373 en WikiText-2 |
| mlx-community Llama-3.1-8B-Instruct 8-bit | 8,03B (base) | 128K | MLX safetensors | Llama 3.1 | KL 0,000328; ligeramente mejor en WikiText-2, peor en held-out |
| Xylolabs Llama-3.1-8B-Instruct MLX 4-bit | 8,03B (base) | 128K | MLX safetensors | Llama 3.1 | 4,64 GB; KL 0,049, top-1 88,53% |
| meta-llama Llama-3.1-8B-Instruct (BF16) | 8,03B | 128K | safetensors | Llama 3.1 | Referencia de calidad; ~16 GB de pesos |

No se dispone de datos de benchmarks de tareas para comparar el rendimiento funcional con modelos de otros fabricantes.

## Limitaciones y advertencias

- La cuantizacion a 8 bits introduce una degradacion medible aunque pequena: acuerdo top-1 del 98,59% en el conjunto held-out, inferior al 98,84% de la conversion de mlx-community.
- Dependencia exclusiva de MLX y Apple Silicon: no es utilizable en GPU NVIDIA ni en servidores x86 convencionales sin reconvertir los pesos.
- Riesgo de alucinacion inherente al modelo base de 8B, especialmente en tareas de conocimiento factual y contextos largos donde la informacion relevante queda dispersa.
- Sesgos heredados de los datos de entrenamiento de Llama 3.1, no evaluados ni mitigados en esta conversion.
- Cobertura multilingue desigual: los ocho idiomas declarados no implican el mismo nivel de calidad; el modelo base esta optimizado principalmente para ingles.
- Restricciones de la Llama 3.1 Community License: incluye politica de uso aceptable (USE_POLICY.md) y obligaciones de atribucion ("Built with Llama"); debe revisarse antes de uso comercial.
- El repositorio tiene un volumen de descargas bajo (143) y ningun like, por lo que la validacion comunitaria es escasa.
- No se documentan garantias de soporte ni mantenimiento por parte del autor mas alla de las actualizaciones registradas en diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit
- Modelo base: https://huggingface.co/meta-llama/Llama-3.1-8B-Instruct
- Repositorio MLX: https://github.com/ml-explore/mlx
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
- Grafico de divergencia KL: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit/resolve/main/accuracy-kl-dark.png
- Grafico de acuerdo top-1: https://huggingface.co/Xylolabs/Llama-3.1-8B-Instruct-MLX-8bit/resolve/main/accuracy-top1-dark.png
