# UraionLabs/Ling-3.0-tiny-oQ8e

## Resumen

Ling-3.0-tiny-oQ8e es una cuantizacion de 8 bits del modelo Ling-3.0-tiny, desarrollado originalmente por el equipo Ant Ling de Ant Group (organizacion inclusionAI). Esta version concreta la publica UraionLabs y esta optimizada especificamente para Macs con Apple Silicon (M1/M2/M3/M4) mediante el framework MLX y su herramienta oMLX. El modelo base es un MoE disperso de 7.900 millones de parametros totales con solo 1.300 millones de parametros activos por token.

El problema que resuelve esta variante es claro: permitir ejecutar un modelo MoE de clase 8B con capacidades de razonamiento y uso de herramientas en memoria unificada de 16 GB, manteniendo velocidades de entre 86 y 105 tokens por segundo en chips M-series. La cuantizacion oQe (outlier-aware con calibracion por matriz de importancia) se aplica sobre las 8.928 matrices de expertos del MoE, con el objetivo declarado de preservar capacidades matematicas y de codigo.

La relevancia actual radica en que combina tres tendencias: inferencia local en dispositivos de consumo, arquitecturas MoE eficientes en parametros activos y modos de razonamiento hibridos. El contexto declarado alcanza 131K-256K tokens, y la licencia MIT facilita su uso comercial. El peso del repositorio es de 8,4 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE disperso con atencion hibrida lineal (3:1 KDA-MLA), etiquetada como bailing_hybrid |
| Parametros totales | 7.893.392.800 (7,9B) |
| Parametros activos | 1,3B (8 expertos enrutados + 1 compartido de 128 totales) |
| Longitud de contexto | 131K-256K tokens (segun model card) |
| Tipos de cuantizacion | 8 bits (oQ8e, outlier-aware con matriz de importancia); el repo contiene unicamente esta variante |
| Idiomas soportados | Ingles (en), chino (zh) |
| Licencia | MIT |
| Formato de pesos | safetensors (formato MLX), libreria mlx |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura hibrida que combina atencion lineal y atencion completa en una proporcion 3:1 (KDA-MLA), junto con una capa FFN de tipo sparse MoE con 128 expertos, de los cuales se activan 8 enrutados mas 1 compartido por token. Esta configuracion reduce el coste computacional por token a los 1,3B parametros activos, mientras que la capacidad total del modelo se mantiene en 7,9B. La model card del repositorio cuantizado atribuye al equipo Ant Ling el diseno de la arquitectura, el corpus de preentrenamiento, la destilacion de razonamiento y el alineamiento del modo thinking; no se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

La innovacion principal de esta variante es la cuantizacion oQe aplicada por UraionLabs: cuantizacion de 8 bits outlier-aware con calibracion mediante matriz de importancia sobre las 8.928 matrices de expertos del MoE, usando el conjunto de calibracion `oqe_code_multilingual`. El autor afirma que esta tecnica evita la degradacion en matematicas, codigo y razonamiento multi-paso, aunque no se aportan mediciones comparativas que lo respalden en la informacion disponible. No se documentan en esta ficha detalles sobre RLHF, DPO ni decodificacion especulativa del modelo base.

## Capacidades

- Generacion de texto conversacional con plantilla de chat propia basada en etiquetas de rol (`<role>`, `<|role_end|>`).
- Razonamiento con modo thinking hibrido: permite alternar entre respuesta directa y cadena de pensamiento extendida mediante etiquetas think.
- Capacidades de codigo y matematicas, reforzadas segun el autor por la calibracion de la cuantizacion en un conjunto multilingue de codigo.
- Tool calling y function calling, orientado a flujos agenticos.
- Razonamiento multi-paso y soporte de agentes, con contexto de 131K-256K tokens para sesiones prolongadas.
- Multilinguee limitado a ingles y chino.
- Inferencia local en Apple Silicon mediante MLX, con servidor compatible con API de OpenAI a traves de omlx o mlx_lm.server.

## Casos de uso

- Asistente de codigo local en Mac: el modelo puede generar y revisar codigo en el IDE sin conexion, aprovechando los 1,3B parametros activos para mantener respuestas interactivas a 86-105 tokens/s en chips M-series.
- Revision de multiples archivos y repositorios: la ventana de 131K-256K tokens permite cargar varios ficheros de codigo en una sola peticion para detectar inconsistencias entre modulos.
- Agentes autonomos en local: el soporte de tool calling y razonamiento multi-paso permite construir agentes que invocan funciones locales (shell, APIs internas) sin enviar datos a la nube.
- Analisis de documentos largos: informes, contratos o documentacion tecnica de decenas de miles de tokens pueden procesarse en una unica pasada gracias al contexto extendido.
- Atencion al cliente multilinguee ingles-chino: conversaciones multi-turno con contexto largo para soporte tecnico en ambos idiomas.
- Prototipado y experimentacion en investigacion: al ser un MoE de 7,9B con 1,3B activos y licencia MIT, resulta adecuado para estudiar tecnicas de cuantizacion, enrutamiento de expertos o razonamiento hibrido en hardware de consumo.
- Despliegue en edge/on-device: integracion en aplicaciones de escritorio macOS que requieran un LLM privado con requisitos de memoria de unos 8,4 GB.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente declara velocidades de inferencia de 86-105+ tokens/s en Apple Silicon (probado en M4 Pro y otros chips M-series), sin cifras de MMLU, HumanEval, GSM8K ni comparaciones numericas con otros modelos.

## Requisitos de hardware

- Memoria unificada: aproximadamente 8,39 GB de pesos; el autor indica que funciona con holgura en Macs de 16, 24, 36, 48, 64 y 128 GB.
- GPU compatibles: exclusivamente Apple Silicon (M1, M2, M3, M4) mediante Metal; no esta pensado para GPU NVIDIA.
- GPU de consumo: si, en cualquier Mac con al menos 16 GB de memoria unificada.
- Despliegue: mlx-lm (CLI y API Python), servidor `mlx_lm.server` compatible con API de OpenAI, y servidor `omlx` de alto rendimiento.
- Rendimiento estimado: 86-105+ tokens/s en M4 Pro y otros chips M-series segun el autor; no se aportan datos de latencia de primer token.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Ling-3.0-tiny-oQ8e (esta ficha) | 7,9B | 1,3B | 131K-256K | MIT | MLX, Apple Silicon |
| inclusionAI/Ling-3.0-tiny (base) | 7,9B | 1,3B | 131K-256K | MIT | safetensors, SGLang, OpenRouter |
| Alternativas de tamano similar | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone en la informacion proporcionada de datos de rendimiento de modelos comparables que permitan una comparacion cuantitativa fiable.

## Limitaciones y advertencias

- Solo soporta ingles y chino; no hay soporte declarado de castellano ni de otros idiomas.
- Exclusivo para Apple Silicon: no puede ejecutarse en GPU NVIDIA ni en CPU x86 con MLX; requiere alternativas como llama.cpp o vLLM con los pesos originales para otras plataformas.
- Riesgo de alucinacion inherente a los modelos generativos, no cuantificado en la informacion disponible.
- La afirmacion de "zero degradation" de la cuantizacion oQe no viene acompanada de mediciones publicadas; conviene validar la calidad en tareas propias antes de usarla en produccion.
- El contexto de 256K puede degradar la calidad en tareas de recuperacion de informacion en posiciones intermedias, algo comun en modelos de contexto extendido; no se aportan datos al respecto.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse principalmente con datos en ingles y chino, es previsible un sesgo cultural hacia esas comunidades.
- Licencia MIT permite uso comercial, pero el autor de la cuantizacion no ofrece garantias sobre el rendimiento ni sobre la fidelidad respecto al modelo base.
- Repositorio con pocas descargas (70) y un solo like en el momento de la consulta; menor validacion comunitaria que el modelo base.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/UraionLabs/Ling-3.0-tiny-oQ8e
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Organizacion inclusionAI: https://huggingface.co/inclusionAI
- ModelScope: https://modelscope.cn/organization/inclusionAI
- OpenRouter API: https://openrouter.ai/inclusionai/ling-3.0-tiny:free
- Recetas SGLang: https://docs.sglang.io/cookbook/autoregressive/InclusionAI/Ling-3.0-tiny
- Framework MLX: https://github.com/ml-explore/mlx
- Licencia MIT: https://opensource.org/licenses/MIT
- Sitio del autor: https://www.uraionlabs.com
