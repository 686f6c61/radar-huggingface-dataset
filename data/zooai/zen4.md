# zooai/zen4

## Resumen

Zen 4 (80B-A3B) es un modelo de lenguaje de tipo Mixture-of-Experts disperso de cuarta generacion de la familia Zen, desarrollado por Hanzo AI y distribuido por Zoo Labs Foundation. Esta ficha concreta corresponde a la variante `zooai/zen4`, un empaquetado en formato MLX con cuantizacion afin de 4 bits destinada a ejecucion en Apple Silicon, derivada del modelo maestro `zenlm/zen4`.

La arquitectura es un transformer hibrido de MoE disperso con 80.000 millones de parametros totales y 3.000 millones activos por token, 48 capas, tamano oculto de 2.048 y una ventana de contexto de hasta 262.144 tokens. Resuelve el problema de servir modelos de gran escala en hardware de consumo: al activar solo 3B de parametros por token, el coste computacional se reduce drasticamente frente a un modelo denso equivalente, manteniendo la capacidad de representacion de un modelo de 80B.

Es relevante ahora porque combina una licencia permisiva (Apache 2.0), soporte multilingue (ingles, chino y multilenguaje) y un empaquetado de 45,23 GB en 9 shards safetensors que permite ejecucion local en equipos con memoria unificada de Apple. La model card indica que el modelo proviene de un finetune sobre `zenlm/zen4` y esta orientado a investigacion abierta y computo federado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer hibrido con Mixture-of-Experts disperso (Zen 4 Hybrid Sparse MoE) |
| Parametros totales | 80B |
| Parametros activos | 3B |
| Longitud de contexto | Hasta 262.144 tokens |
| Capas / tamano oculto | 48 capas / 2.048 |
| Tipos de cuantizacion | MLX affine 4-bit por defecto (`group_size=64`), 8-bit en modulos seleccionados |
| Idiomas soportados | Ingles, chino y multilenguaje |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (MLX, 9 shards, 45,23 GB) |
| Biblioteca | mlx / mlx-lm |
| Modelo base | zenlm/zen4 (relacion: finetune) |
| Tamano del repositorio | 45,2 GB |

## Arquitectura y entrenamiento

Zen 4 emplea un transformer hibrido con capas de Mixture-of-Experts disperso. De los 80B de parametros totales solo 3B se activan por token, lo que reduce el coste de inferencia al nivel de un modelo de 3B efectivos. La configuracion indicada es de 48 capas con dimension oculta de 2.048, una ventana de contexto de hasta 262.144 tokens y una cuantizacion MLX afin de 4 bits con `group_size=64` y 8 bits en modulos seleccionados. La model card no detalla el numero de expertos por capa, la estrategia de enrutamiento ni la composicion del dataset de entrenamiento.

No se ha publicado en la informacion disponible el numero de tokens de entrenamiento, la composicion del corpus ni si se emplearon tecnicas de RLHF, DPO u otras fases de alineacion. Tampoco se describen innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. La tag `hybrid-moe` sugiere una mezcla de capas densas y capas MoE, pero no se detalla su distribucion. El modelo parte de `zenlm/zen4` como finetune, sin que la model card especifique el objetivo de ese ajuste ni los datos utilizados.

## Capacidades

- Generacion de texto conversacional en ingles, chino y multilenguaje.
- Razonamiento y conversacion multi-turno con contexto muy largo (hasta 262.144 tokens).
- Procesamiento de prompts extensos que requieren retener informacion distribuida a lo largo de decenas o cientos de miles de tokens.
- Uso en tareas de investigacion abierta y computo federado, segun el proposito declarado de la distribucion.
- Ejecucion local en Apple Silicon mediante MLX y `mlx-lm`.
- No se documentan en la informacion disponible capacidades de vision, audio, tool calling, function calling ni modos de razonamiento explicito (etiquetas think).

## Casos de uso

- Analisis de documentos largos en local: con 262.144 tokens de contexto, el modelo puede procesar libros tecnicos, historiales de repositorios o expedientes completos en un solo prompt sin trocear y perder coherencia entre secciones.
- Investigacion academica con datos sensibles: al ejecutarse en Apple Silicon via MLX, permite trabajar con corpus que no deben salir de la maquina, manteniendo la licencia Apache 2.0 sin restricciones de uso comercial.
- Asistencia conversacional multilingue (ingles-chino): adecuado para entornos bilingues donde se necesita alternar idiomas dentro de la misma conversacion sin salida degradada.
- Prototipado de aplicaciones de texto generativas en portatiles Mac: el empaquetado de 4 bits (45,23 GB) hace viable cargar un modelo de 80B-A3B en equipos con memoria unificada alta, sin depender de GPU dedicada.
- Generacion y resumen de codigo en un asistente de desarrollo local: aunque no se documenta tool calling, el modelo puede usarse para resumir diffs extensos, explicar documentacion tecnica larga y redactar notas de release.
- Computo federado y experimentacion colectiva: el modelo forma parte de una distribucion orientada a investigacion descentralizada en `zoo.network`, por lo que encaja en proyectos de evaluacion distribuida y fine-tuning colaborativo.
- Destilacion o investigacion sobre arquitecturas MoE: con 80B totales y 3B activos, sirve como referencia para estudiar enrutamiento disperso y comparar comportamiento entre variantes del mismo modelo base.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El empaquetado MLX 4-bit pesa 45,23 GB en disco (9 shards safetensors). La VRAM o memoria unificada necesaria para inferencia debe presupuestarse por encima de esa cifra para incluir cache KV y memoria de trabajo; la model card no publica cifras de consumo en ejecucion.
- La biblioteca objetivo es MLX, lo que implica ejecucion en Apple Silicon (chips de la serie M con memoria unificada). No se documentan rutas de despliegue en GPU NVIDIA o AMD.
- Herramientas de despliegue indicadas: `mlx_lm.generate` y `hanzo-engine serve --model zooai/zen4`. No se mencionan vLLM, llama.cpp, Ollama ni TGI para esta variante.
- En consumer GPU (RTX 4090, 24 GB) no cabe la variante 4-bit tal cual, dado el footprint de 45,23 GB. Haria falta otra cuantizacion no publicada o hardware con mas memoria.
- Latencia y throughput: no disponibles en la informacion proporcionada.
- La model card incluye un procedimiento de verificacion de integridad con `SHA256SUMS` al descargar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|
| Zen 4 (80B-A3B) MLX 4-bit (`zooai/zen4`) | 80B total / 3B activos | 262.144 tokens | Apache 2.0 | Hugging Face (MLX) | No disponible |
| Zen 4 maestro (`zenlm/zen4`) | 80B total / 3B activos | 262.144 tokens | Apache 2.0 | Hugging Face | No disponible |
| Alternativas de la misma categoria | no disponible | no disponible | no disponible | no disponible | no disponible |

No se proporcionan datos de rendimiento ni de otros modelos comparables en la informacion disponible; la unica referencia directa es el modelo maestro `zenlm/zen4` del que esta variante es finetune.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero un modelo entrenado en ingles y chino tiene previsiblemente un rendimiento inferior en el resto de idiomas del tag `multilingual`.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad; como en cualquier modelo generativo, la salida debe verificarse en contextos factuales.
- El contexto nominal es de 262.144 tokens, pero no hay datos que confirmen la calidad de recuperacion a esa longitud.
- La distribucion MLX esta ligada a Apple Silicon; en otras plataformas no se ha documentado ejecucion de este empaquetado.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar el fichero NOTICE del modelo maestro para atribuciones de terceros.
- El recuento de parametros esta marcado como no verificado en los metadatos de Hugging Face.
- Se trata de una distribucion orientada a investigacion abierta; no hay garantias de soporte ni de mantenimiento documentadas.
- El modelo no documenta capacidades de vision, audio ni tool calling, por lo que no debe asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zooai/zen4
- Modelo base: https://huggingface.co/zenlm/zen4
- Licencia (Apache 2.0): https://huggingface.co/zenlm/zen4/raw/main/LICENSE
- Avisos y atribuciones (NOTICE): https://huggingface.co/zenlm/zen4/raw/main/NOTICE
- Hanzo AI: https://hanzo.ai
- Zen LM: https://zenlm.io
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
