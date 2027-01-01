# Xylolabs/Hy4.1-flash-Strata

## Resumen
Hy4.1-flash-Strata es una distribucion cuantizada y empaquetada del modelo multimodal tencent/Hy4.1-flash, publicada por Xylolabs para ejecutarse con el runtime Strata (una extension sobre llama.cpp/GGUF orientada a modelos MoE de gran tamano). El modelo original es un MoE de 220.000 millones de parametros totales con 12.000 millones de parametros activos por token, 42 capas (1 capa densa y 41 capas MoE), ventana de contexto de hasta 1M de tokens y entrada nativa de texto e imagen con salida de texto.

El empaquetado Strata separa los pesos backbone entre VRAM y memoria RAM, y lee la tabla de consulta Engram de 35,640 GB directamente de disco con cache en RAM, lo que permite ejecutar el modelo en GPU NVIDIA de consumo profesional (H200) y en estaciones de trabajo con memoria unificada como DGX Spark. Xylolabs publica varias cuantizaciones (IQ2_M, IQ3_XXS, Q4_K_M) con metricas de error KL frente al BF16 original, lo que permite escoger el compromiso entre precision y memoria de forma cuantificada.

Es relevante ahora porque ofrece un modelo de frontera de 220B totales y capacidad multimodal (incluida la capacidad reportada de computer use y desarrollo frontend) en entornos donde no caben los pesos completos en VRAM, con soporte de decodificacion especulativa DFly2.1 y un plan de contexto configurable hasta 131.072 tokens en el caso H200 documentado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con 42 capas de lenguaje (1 capa densa + 41 MoE), Hyper-Connections de identidad (iHC), encoder de vision SigLIP2-So400m-Patch16-R y tabla Engram de 35,640 GB |
| Parametros totales | 220B (incluye 64B de parametros Engram) |
| Parametros activos | 12B por token |
| Longitud de contexto | Hasta 1M tokens (modelo base); 131.072 tokens en el ejemplo de despliegue H200; 69.632 en el ejemplo DGX Spark |
| Tipos de cuantizacion | IQ2_M, IQ3_XXS, Q4_K_M (GGUF); otros formatos publicados: NVFP4, INT4, MLX, EXL3, Sushi y Basalt |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Tencent Hy License, Version 1.0 (license_name: tencent-hy-license) |
| Formato de pesos | Strata/GGUF; tambien GGUF estandar, NVFP4, INT4, MLX, EXL3, Sushi y Basalt en repositorios hermanos |

## Arquitectura y entrenamiento
El backbone de lenguaje tiene 42 capas: una capa densa de feed-forward y 41 capas MoE, con Hyper-Connections de identidad (iHC) que gestionan el flujo de informacion entre capas. El total de parametros es de 220B, de los que 64B pertenecen a la tabla Engram, una estructura de consulta de 35,640 GB que Strata lee de disco con cache en RAM en lugar de mantenerla residente. Se activan 12B parametros por token, lo que reduce el coste computacional por token pese al tamano total. La parte multimodal incorpora un encoder de vision derivado de SigLIP2-So400m-Patch16-R para entrada de imagen.

La model card de Xylolabs no detalla cifras de tokens de entrenamiento, composicion del dataset ni si hubo RLHF o DPO; esos datos corresponden al modelo base tencent/Hy4.1-flash y no se reproducen en la informacion disponible. En la parte de inferencia, la innovacion destacable del empaquetado es el particionado de pesos entre GPU y RAM, la lectura bajo demanda de la tabla Engram y la decodificacion especulativa DFly2.1 (drafter incluido), que segun la model card casi elimina la penalizacion de velocidad: en DGX Spark, 21,0 tokens/s sin drafting frente a 29,3 tokens/s con DFly2.1 en ejecuciones de 64K.

## Capacidades
- Generacion de texto e ingesta de imagen (pipeline image-text-to-text).
- Razonamiento y trabajo de conocimiento general, segun la seccion "Everyday knowledge work" de la model card del modelo base.
- Desarrollo frontend: el modelo base destaca mejoras especificas en esta area.
- Computer use: capacidad reportada en la model card del modelo base.
- Conversaciones multi-turno con ventanas de contexto muy largas (hasta 1M en el modelo base; 131.072 tokens en el plan de contexto H200).
- Capacidades multilingues limitadas a ingles y chino.
- Despliegue con servidor compatible con OpenAI (/v1 en http://127.0.0.1:8080/v1) y chat web integrado.
- Decodificacion especulativa con DFly2.1.

No se documentan en la informacion disponible capacidades de tool calling, agentes o modo thinking; habria que verificarlas en el modelo base.

## Casos de uso
- Atencion al cliente multilingue en ingles y chino: el modelo gestiona conversaciones largas con un contexto de hasta 131.072 tokens en el despliegue H200, suficiente para historiales extensos y bases de conocimiento pegadas al prompt.
- Analisis de documentos con imagenes: al aceptar entrada de imagen y texto, puede procesar capturas de interfaz, diagramas o extractos escaneados junto con texto para generar resumenes o respuestas.
- Automatizacion de computer use: el modelo base declara capacidad de computer use, lo que permite pilotar flujos sobre interfaces graficas en tareas de automatizacion de escritorio.
- Asistencia a desarrollo frontend: generacion de componentes y maquetado a partir de especificaciones o capturas de diseno, aprovechando las mejoras del modelo base en frontend.
- Implantacion on-premise en estaciones de trabajo: gracias al reparto VRAM/RAM de Strata, cabe en una DGX Spark con 62,1 GB de memoria unificada pico a cuantizacion IQ2_M, util para entornos con requisitos de privacidad.
- Generacion acelerada con decodificacion especulativa: el drafter DFly2.1 incluido permite alcanzar 30,8 tokens/s en 4K con DGX Spark, adecuado para aplicaciones interactivas.
- Investigacion con modelos de frontera en hardware acotado: servir un MoE de 220B en una sola GPU H200 (60,5 GiB de VRAM en IQ2_M sin drafting) permite reproducir experimentos de modelos de gran tamano sin infraestructura de cluster.

## Benchmarks y rendimiento
La model card de Xylolabs no incluye benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) del modelo cuantizado; los enlaces a BENCHMARKS.md y accuracy-by-size.csv contienen curvas de calidad por cuantizacion (KL), no evaluaciones de tareas.

Si se dispone de metricas de calidad de cuantizacion (KL medio frente al BF16 de Tencent):

| Cuantizacion | Backbone (GB) | Ambos shards (GB) | Mean KL |
|---|---:|---:|---:|
| IQ2_M | 56,261 | 91,901 | 0,1339 |
| IQ3_XXS | 64,887 | 100,527 | 0,0623 |
| Q4_K_M | 97,813 | 133,453 | 0,0175 |

No se han publicado resultados de benchmarks de tareas en la informacion disponible.

## Requisitos de hardware
- VRAM en NVIDIA H200 (v0.2.46), sin drafting / con DFly2.1: IQ2_M 60,5 / 61,2 GiB; IQ3_XXS 68,6 / 69,2 GiB.
- Memoria unificada pico en DGX Spark (Strata v0.2.47, swap desactivado): 62,1 GB con IQ2_M; con bounce.so y v0.2.46, 60,8 GB bajo tope de 64 GiB y 67,7 GB sin tope.
- GPU recomendadas: NVIDIA H200 (dado como referencia), DGX Spark (memoria unificada). El repositorio no declara compatibilidad con RTX 4090 u otras GPU de consumo; dado que los shards de cuantizacion minima ocupan 91,901 GB en disco y el backbone 56,261 GB, no es viable en una GPU de consumo de 24 GB.
- Requisitos de software: Linux x86-64 o ARM64, GPU NVIDIA con driver CUDA 13 compatible, curl, tar y sha256sum.
- Opciones de despliegue: runtime Strata (v0.2.47, y v0.2.46 segun el script), con serve.sh como entrada rapida y API OpenAI-compatible en el puerto 8080. El modelo base tencent/Hy4.1-flash documenta despliegue con vLLM y SGLang, pero el cuantizado Strata se distribuye especificamente para Strata.
- Latencia y throughput: en H200 con v0.2.46, arranque de 108 s y 3,3 s por respuesta (KV int8, vision en GPU, DFly2.1). En DGX Spark, 30,8 tokens/s en prompts de 4K con DFly2.1 y v0.2.47; en 64K con v0.2.46 y preload, 21,0 tokens/s sin drafting y 29,3 tokens/s con DFly2.1.
- La variable de entorno CTX sobreescribe el plan de contexto automatico.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Hy4.1-flash-Strata (este) | 220B totales / 12B activos | Hasta 1M en base; 131.072 en H200 | Tencent Hy License 1.0 | Cuantizado, multimodal, runtime Strata |
| tencent/Hy4.1-flash (base) | 220B totales / 12B activos | Hasta 1M tokens | Tencent Hy License 1.0 | BF16, despliegue con Transformers, vLLM, SGLang |
| Alternativas de cuantizacion publicadas por Xylolabs (GGUF, NVFP4, INT4, MLX, EXL3, Sushi, Basalt) | Mismo modelo base | Mismo | Tencent Hy License 1.0 | Distintos formatos y motores de inferencia |

No se dispone de datos de rendimiento por tarea para comparar correctamente con otros modelos de 200B+ de la misma categoria; por tanto, las alternativas cuantitativas no estan disponibles.

## Limitaciones y advertencias
- El modelo solo cubre ingles y chino de forma declarada; no hay soporte de castellano documentado.
- Los datos de entrenamiento, sesgos y procedencia del dataset del modelo base no estan documentados en la informacion disponible.
- Riesgo de alucinacion propio de modelos generativos; no se han publicado evaluaciones de tasa de alucinacion.
- Licencia Tencent Hy License 1.0: existen terminos de uso comercial y restricciones especificas que deben revisarse en LICENSE y NOTICE antes de desplegar en produccion.
- El empaquetado Strata depende del runtime Strata v0.2.47 (o v0.2.46 segun configuracion) y de drivers CUDA 13; no es portable a otros motores sin usar el GGUF estandar.
- El acceso a la tabla Engram de 35,640 GB es desde disco: el rendimiento depende de la velocidad de almacenamiento y de la cache en RAM; un disco lento degrada considerablemente la generacion.
- Con cuantizacion IQ2_M el error KL medio es 0,1339, considerablemente mayor que en Q4_K_M (0,0175): IQ2_M ahorra memoria a costa de fidelidad.
- El contexto maximo efectivo depende del plan automatico y de la variable CTX; alcanzar 1M tokens no esta documentado en el binario Strata incluido.
- Tamano del repo reportado de 0,0 GB porque los pesos y el runtime se descargan en tiempo de ejecucion mediante serve.sh: el despliegue requiere red y preparar mas de 91,9 GB de disco en el caso IQ2_M.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Hy4.1-flash-Strata
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Guia de ejecucion Model Zoo: https://modelzoo.xylolabs.com/m/hy4.1-flash-strata/
- Pesos GGUF alternativos: https://huggingface.co/Xylolabs/Hy4.1-flash-GGUF/tree/cf766d0487acc37178da0f315c1176c80e08ce60
- Release de Strata v0.2.47: https://github.com/Niko1221/Strata/releases/tag/v0.2.47
- README en chino del modelo base: https://huggingface.co/tencent/Hy4.1-flash/blob/main/README_CN.md
- ModelScope del modelo base: https://modelscope.cn/models/Tencent-Hunyuan/Hy4.1-flash
- AtomGit del modelo base: https://ai.gitcode.com/tencent_hunyuan/Hy4.1-flash
- Sitio oficial del modelo: https://hunyuan.tencent.com/model/hy-model/update-log
- GitHub de Hy4.1-flash: https://github.com/Tencent-Hunyuan/Hy4.1-flash
- Lista de formatos publicados: https://huggingface.co/Xylolabs/models?search=Hy4.1-flash
