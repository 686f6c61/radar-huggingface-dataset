# Xylolabs/Cosmos3-Nano-Text-MLX-4bit

## Resumen

Cosmos3-Nano-Text-MLX-4bit es una cuantizacion de 4 bits en formato MLX del modelo de texto nvidia/Cosmos3-Nano, publicada por Xylolabs para ejecucion nativa en Apple Silicon mediante la libreria ml-explore/mlx-lm. El objetivo es llevar un modelo de la familia Cosmos3 de NVIDIA a portatiles y equipos de sobremesa con memoria unificada, manteniendo una fidelidad alta frente a la referencia en BF16.

La cuantizacion emplea una mezcla de precisiones 4/6/8 bits con cuantizacion affine de grupo g=64 y parametros OBS (optimal brain surgeon) para decidir los pesos a degradar, dejando normas, escalas y sesgos en BF16. El repositorio ocupa 4,72 GB, lo que permite cargarlo con 16 GB de memoria unificada en un MacBook Air o Mac mini, con una ventana de contexto indicada de 32K.

Su relevancia es practica: demuestra que modelos propietarios o con licencia restrictiva de NVIDIA pueden ejecutarse en local en hardware de consumo Apple con una perdida media de KL de 0,023 sobre WikiText-2 y una coincidencia top-1 del 92,75%, frente a un 8-bit de referencia que ofrece 0,0014 y 98,08% a cambio de 8,7 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivada de Qwen3 (segun el tag `qwen3`); detalles de capas no disponibles |
| Parametros totales | no disponible (el recuento de parametros del repo esta sin verificar) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware de la model card) |
| Tipos de cuantizacion | 4-bit MLX con precisiones mixtas 4/6/8 bits, cuantizacion affine con grupo g=64, metodo OBS, normas/escalas/sesgos en BF16 |
| Idiomas soportados | no disponible |
| Licencia | other (heredada del modelo base nvidia/Cosmos3-Nano) |
| Formato de pesos | safetensors en formato MLX (libreria `mlx`) |

## Arquitectura y entrenamiento

La model card identifica el modelo como derivado de Qwen3 y cuantizado a partir de nvidia/Cosmos3-Nano, pero no documenta el numero de capas, dimension de atencion, cabeza de atencion ni la composicion del dataset de entrenamiento original. No hay informacion sobre RLHF, DPO ni sobre el numero de tokens empleados en el preentrenamiento.

La innovacion tecnica visible esta en el pipeline de cuantizacion: se usan precisiones mixtas 4/6/8 bits decididas mediante OBS (busqueda de fallo de segundo orden) con cuantizacion affine de grupo 64 y normas, escalas y sesgos en BF16, y se publica una comparativa de precision frente a la version 8-bit del mismo modelo sobre WikiText-2 y prosa retenida. No se documenta decodificacion especulativa ni attention lineal en los archivos disponibles.

## Capacidades

- Generacion de texto conversacional: el pipeline declarado es `text-generation` y los tags incluyen `conversational`.
- Ejecucion local en Apple Silicon mediante MLX y mlx-lm, con carga directa desde Hugging Face.
- Inferencia con ventana de 32K segun el fabricante.
- Uso en flujos de agentes de codigo: la model card incluye un prompt de inicio rapido para agentes que ejecutan el modelo via mlx-lm.
- Capacidades multilingues: no disponibles (no se listan idiomas).
- Soporte de tool calling y function calling: no disponible.
- Modo thinking o razonamiento explicito: no disponible.
- Vision y audio: no disponible; esta es la variante solo texto del base nvidia/Cosmos3-Nano.

## Casos de uso

- Asistentes conversacionales locales en macOS: el modelo cabe en 16 GB de memoria unificada y se carga con `mlx_lm.generate`, lo que permite mantener un chat cerrado sin envio de datos a servicios externos.
- Procesamiento de documentos largos en portatil: con 32K de contexto se pueden resumir contratos, informes o articulos de varios miles de tokens directamente en un MacBook Air.
- Agentes de codigo en escritorio: la combinacion de mlx-lm y el prompt de inicio documentado permite integrar el modelo en editores o plugins de agentes sin salir de la maquina del desarrollador.
- Generacion de texto en pipelines de investigacion sobre hardware de bajo coste: el modelo sirve de base para experimentos de prompting y evaluacion alno requerir GPU dedicada.
- Clasificacion y etiquetado de texto en local para prototipos: la ventana de 32K y la licencia heredada de NVIDIA permiten usar el modelo como cota base en evaluaciones internas cuando el uso encaja con los terminos del modelo base.
- Comparacion de calidad de cuantizaciones: al publicarse junto a la version 8-bit y con metricas KL y top-1 frente a BF16, el modelo es util para medir el compromiso memoria/calidad en despliegues Apple.
- Relleno y autocompletado de texto en entornos offline: util en entornos sin conectividad o con politicas de privacidad estrictas.

## Benchmarks y rendimiento

Unica tabla publicada: divergencia KL media y acuerdo top-1 frente a la referencia BF16.

| Variante | Tamano | WikiText-2 KL | WikiText-2 top-1 | Held-out KL | Held-out top-1 |
|---|---:|---:|---:|---:|---:|
| MLX 4-bit OBS | 4,72 GB | 0,023283 | 92,75% | 0,019598 | 93,70% |
| MLX 8-bit | 8,7 GB | 0,0013939 | 98,0784% | 0,0011967 | 98,3137% |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- Memoria unificada: 16 GB minimo segun la model card (MacBook Air, Mac mini), con margen creciente en 24, 36, 48, 64, 128 y 256 GB.
- Tamano de pesos: 4,72 GB en disco para la variante 4-bit; la 8-bit ocupa 8,7 GB.
- Objetivo de despliegue: Apple Silicon exclusivamente via MLX; no hay soporte documentado para GPU NVIDIA o AMD en esta variante.
- Opciones de despliegue: `mlx-lm` (comando `mlx_lm.generate`) y el flujo de Model Zoo de Xylolabs.
- Latencia y throughput: no disponibles.
- CPU/GPU no Apple: no disponible; la cuantizacion MLX no es portable a llama.cpp ni vLLM tal cual.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Tamano | Licencia | Precision reportada |
|---|---|---|---|---|---|---|
| Xylolabs/Cosmos3-Nano-Text-MLX-4bit | no disponible | 32K | MLX 4/6/8 mixed OBS | 4,72 GB | other | KL 0,0233 WT2 / top-1 92,75% |
| Xylolabs/Cosmos3-Nano-Text-MLX-8bit | no disponible | 32K (mismo base) | MLX 8-bit | 8,7 GB | other | KL 0,00139 WT2 / top-1 98,08% |
| nvidia/Cosmos3-Nano (BF16 base) | no disponible | no documentado aqui | ninguna (BF16) | no disponible | other | referencia |

Alternativas de terceros (por ejemplo cuantizaciones GGUF para llama.cpp de la misma base) no aparecen en la informacion disponible.

## Limitaciones y advertencias

- La licencia es `other`, heredada de nvidia/Cosmos3-Nano; las condiciones exactas de uso comercial no estan documentadas en la model card facilitada y deben consultarse en el repo original.
- El acuerdo top-1 del 92,75% frente a BF16 implica que aproximadamente uno de cada catorce tokens puede diferir en la distribucion de salida; los errores se acumulan en generaciones largas.
- El deterioro de KL (0,023 frente a 0,0014 de la variante 8-bit) puede traducirse en menor coherencia en tareas de razonamiento o de codigo sensibles a la precision numerica.
- El repositorio indica explicitamente que el recuento de parametros sin verificar no debe usarse para inferir tamano de pesos ni VRAM.
- No se documentan sesgos, idiomas ni resultados de evaluacion de seguridad.
- La cuantizacion MLX esta orientada a Apple Silicon; no se garantiza funcionamiento en GPU de servidor ni en otros runtimes.
- No hay evidencia publicada de soporte de tool calling ni de roles conversacionales especificos mas alla del tag `conversational`.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit
- Modelo base: https://huggingface.co/nvidia/Cosmos3-Nano
- Variante 8-bit: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-8bit
- Guia de ejecucion en Model Zoo: https://modelzoo.xylolabs.com/m/cosmos3-nano-text-mlx-4bit/
- Repositorio mlx-lm: https://github.com/ml-explore/mlx-lm
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
- Benchmarks del autor: https://huggingface.co/Xylolabs/Cosmos3-Nano-Text-MLX-4bit/blob/main/BENCHMARKS.md
