# Xylolabs/Surogate3.7-35B-A3B-MLX-4bit

## Resumen

Surogate3.7-35B-A3B-MLX-4bit es una cuantizacion de 4 bits del modelo base surogate/Surogate3.7-35B-A3B, publicada por Xylolabs y orientada especificamente al framework MLX de Apple. El modelo base es un transformer de tipo mixture-of-experts (MoE) con arquitectura qwen3_5_moe, 34.660.608.768 parametros totales y aproximadamente 3.000 millones de parametros activos por token (de ahi el sufijo A3B). Esta version cuantizada reduce el peso del repositorio a 21,4 GB, lo que permite ejecutar un modelo de casi 35.000 millones de parametros en equipos Apple Silicon con memoria unificada de 36 GB o superior.

La relevancia de esta ficha radica en que es una de las pocas cuantizaciones MLX de 4 bits calibradas con el metodo Hessian OBS (Optimal Brain Surgeon) y evaluadas con divergencia KL frente a la referencia BF16, en lugar de limitarse a una cuantizacion affine generica. El autor reporta una divergencia KL media de 0,026673 en WikiText-2 con un 93,07 % de acuerdo top-1, y de 0,041799 en prosa reservada con un 92,94 % de acuerdo top-1, lo que indica una degradacion moderada pero medible respecto al modelo original.

El modelo se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial, y esta pensado para generacion de texto y conversacion en local sobre macOS. No se dispone de informacion sobre el proceso de entrenamiento del modelo base, los idiomas soportados ni los benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (qwen3_5_moe) |
| Parametros totales | 34.660.608.768 |
| Parametros activos | ~3.000 millones (sufijo A3B; cifra no confirmada en la model card) |
| Longitud de contexto | 32K (segun tabla de hardware del autor) |
| Tipos de cuantizacion | 4 bits mixta (4/6/8 bits, affine g=64, OBS Hessian); existe variante 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (MLX), 4 bits |
| Tamano del repositorio | 21,4 GB |
| Modelo base | surogate/Surogate3.7-35B-A3B (revision 29246e71) |
| Libreria | mlx |
| Fecha de publicacion | 2026-12-04 |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura transformer con mezcla de expertos (MoE), identificada en los tags como qwen3_5_moe, con 34.660.608.768 parametros totales y aproximadamente 3.000 millones activos por token. Esta configuracion permite un coste computacional por token comparable a un modelo denso de 3B mientras se dispone de la capacidad de representacion de un modelo de 35B, a cambio de un mayor consumo de memoria. La model card no detalla el numero de expertos, la dimension oculta, el numero de capas ni la estrategia de enrutamiento.

Sobre el entrenamiento del modelo base no hay informacion en la documentacion proporcionada: se desconoce el volumen de tokens, la composicion del dataset y si se aplicaron tecnicas de RLHF, DPO o ajuste por instrucciones. La innovacion tecnica documentada corresponde exclusivamente a la cuantizacion: Xylolabs aplica calibracion Hessian OBS con precision mixta (4, 6 y 8 bits), manteniendo normas, escalas y sesgos en BF16, y evalua la fidelidad mediante divergencia KL y acuerdo top-1 frente a la referencia BF16 en WikiText-2 y en prosa reservada. El autor publica ademas una variante de 8 bits (36,83 GB) con mejor fidelidad (KL 0,012688 en WikiText-2, 95,15 % top-1).

## Capacidades

- Generacion de texto y conversacion multi-turno, segun el pipeline declarado (text-generation) y la etiqueta conversational.
- Razonamiento y generacion de codigo: capacidades heredadas del modelo base, no verificadas con benchmarks en la informacion disponible.
- Soporte de tool calling y function calling: no disponible en la documentacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponible; los idiomas no estan declarados.
- Capacidades especiales (modo thinking, vision, audio): no disponible.
- Ejecucion local en Apple Silicon mediante MLX, con contexto de hasta 32K segun la tabla de hardware del autor.

## Casos de uso

- Asistente de desarrollo en local sobre Mac: un desarrollador puede cargar el modelo con `mlx_lm.generate` en un MacBook Pro de 36 GB de memoria unificada y usarlo para autocompletar, explicar y refactorizar codigo sin enviar datos a la nube, aprovechando la licencia Apache 2.0.
- Prototipado de aplicaciones de texto en macOS: el modelo sirve como backend de generacion en herramientas nativas de Apple Silicon, con 32K de contexto para procesar documentos medianos completos en una sola pasada.
- Procesamiento de documentos largos: con 32K tokens de ventana se pueden resumir informes, contratos o articulos de varias decenas de paginas manteniendo coherencia entre secciones.
- Generacion aumentada por recuperacion (RAG) en local: el contexto de 32K permite inyectar varios fragmentos recuperados junto con la pregunta, y la cuantizacion de 21,4 GB deja margen de memoria para el indice vectorial en equipos de 48 GB o mas.
- Evaluacion comparativa de cuantizaciones: investigadores pueden reproducir las metricas KL y top-1 del autor frente a la variante de 8 bits para estudiar el impacto de la precision mixta en tareas propias.
- Despliegue en estaciones Mac Studio para equipos pequenos: con 64 GB o 128 GB de memoria unificada se puede servir el modelo a varios usuarios internos mediante una capa de API sobre MLX, sin necesidad de GPUs dedicadas.
- Fine-tuning o adaptacion ligera: el formato safetensors y la licencia permisiva facilitan experimentar con LoRA sobre el modelo cuantizado o sobre el base, aunque el autor no documenta este flujo.

## Benchmarks y rendimiento

La model card solo publica metricas de fidelidad de cuantizacion (divergencia KL y acuerdo top-1 frente a BF16), no benchmarks de capacidad como MMLU, HumanEval o GSM8K.

| Metrica | MLX 4-bit OBS | MLX 8-bit |
|---|---:|---:|
| Tamano | 21,39 GB | 36,83 GB |
| WikiText-2 KL | 0,026673 | 0,012688 |
| WikiText-2 top-1 | 93,07 % | 95,15 % |
| Prosa reservada KL | 0,041799 | 0,014562 |
| Prosa reservada top-1 | 92,94 % | 95,72 % |

No se han publicado resultados de benchmarks de capacidad (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada minima: 36 GB en MacBook Pro para la variante de 4 bits con contexto de 32K, segun la tabla del autor.
- Equipos recomendados por el autor: MacBook Pro o Mac mini con 48 GB, MacBook Pro o Mac Studio con 64 GB, Mac Studio con 128 GB y Mac Studio Ultra con 256 GB, todos con contexto de 32K.
- GPU dedicadas (A100, H100, RTX 4090): no aplicables; el formato MLX esta pensado para Apple Silicon y no se documenta soporte CUDA.
- Despliegue: `mlx_lm.generate` es el metodo documentado. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- Alternativa de mayor fidelidad: la variante de 8 bits requiere 36,83 GB de almacenamiento y, por tanto, equipos con 48 GB o mas de memoria unificada para dejar margen al contexto.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Fidelidad / notas |
|---|---|---|---|---|---|
| Xylolabs Surogate3.7-35B-A3B MLX 4-bit | 34,66B totales, ~3B activos | 32K | MLX safetensors 4-bit | Apache 2.0 | KL 0,0267 en WikiText-2 |
| Xylolabs Surogate3.7-35B-A3B MLX 8-bit | 34,66B totales, ~3B activos | 32K | MLX safetensors 8-bit | Apache 2.0 | KL 0,0127 en WikiText-2; 36,83 GB |
| surogate/Surogate3.7-35B-A3B (base) | 34,66B totales, ~3B activos | no disponible | safetensors BF16 | Apache 2.0 | Referencia de fidelidad |

No se dispone de informacion sobre otros modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion de 4 bits introduce degradacion medible: 93,07 % de acuerdo top-1 en WikiText-2 implica que aproximadamente 7 de cada 100 tokens predichos difieren del modelo BF16, con impacto potencial en tareas de razonamiento o codigo sensible a la precision.
- La ventana de contexto de 32K es inferior a la de muchos modelos actuales de su categoria; no se documenta si el modelo base soporta contextos mayores.
- No hay informacion sobre sesgos, idiomas soportados ni calidad en lenguas distintas del ingles; la evaluacion del autor se limita a WikiText-2 y prosa en ingles.
- Riesgo de alucinacion: no cuantificado en la informacion disponible.
- El modelo esta atado al ecosistema MLX y Apple Silicon; no se documenta compatibilidad con CUDA, ROCm ni con motores de inferencia habituales en servidores.
- Aunque la licencia Apache 2.0 permite uso comercial, el autor no ofrece garantias sobre el rendimiento en produccion ni sobre el cumplimiento normativo en dominios regulados.
- El modelo tiene un volumen de descargas muy bajo (70) y ningun like, por lo que la validacion por parte de la comunidad es practicamente inexistente.
- No se documentan limitaciones especificas del modelo base (por ejemplo, filtros de seguridad o politicas de uso).

## Enlaces

- Hugging Face (esta cuantizacion): https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-4bit
- Variante 8 bits: https://huggingface.co/Xylolabs/Surogate3.7-35B-A3B-MLX-8bit
- Modelo base: https://huggingface.co/surogate/Surogate3.7-35B-A3B
- Repositorio de la herramienta de cuantizacion (Xylolabs tensix-bfp-gptq): https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHMARKS.md y graficas de precision: incluidas en el repositorio de Hugging Face de esta cuantizacion (accuracy-mean-kl-dark.png, accuracy-top1-dark.png)
