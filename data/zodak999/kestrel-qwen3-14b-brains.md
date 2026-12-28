# zodak999/kestrel-qwen3-14b-brains

## Resumen

Kestrel (v0.24.1) es una librería y un conjunto de cerebros LoRA portables por zodak999 sobre el modelo base Qwen/Qwen3-14B. El artefacto publicado en Hugging Face (zodak999/kestrel-qwen3-14b-brains) no contiene pesos completos, sino checkpoints `.pt` de adaptadores LoRA que implementan una memoria continua y "borrable" para el modelo congelado. El objetivo es dar a agentes autónomos memoria persistente sin recurrir a prompt stuffing (RAG) ni a un fine-tuning clásico que provoque olvido catastrófico.

Técnicamente, Kestrel adjunta una "corteza" LoRA de doble escala temporal: slots episódicos de rango 8 para la adquisición en línea de hechos y habilidades Python verificadas por AST, y lóbulos de dominio de rango 2 durante el proceso de "Deep Sleep", junto a una puerta de intención neuronal que enruta entre `CHAT`, `TEACH_FACT`, `CORRECT_FACT`, `TEACH_SKILL` y `FORGET_MEMORY` en 1-2 ms antes de generar texto.

Es relevante ahora porque propone una gestión explícita de memoria y desaprendizaje quirúrgico (comando `/forget`) mediante reinicio de pesos LoRA y reejecución de hermanos supervivientes, así como composición recursiva de habilidades (`FACT → CODE → CODE`) con compresión de 44× a 108× en ficheros `.pt` de 9,2 a 27,72 MB. La ficha refleja la información publicada: no hay detalles de idiomas soportados por el adaptador ni benchmarks estándar (MMLU, HumanEval, GSM8K).

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptadores LoRA sobre modelo base transformer Qwen3-14B (corteza LoRA de doble escala temporal, rango 8 episódico y rango 2 de dominio) |
| Parametros totales | No disponible para los adaptadores; modelo base Qwen/Qwen3-14B (14B declarados) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada de Qwen/Qwen3-14B, no especificada en la documentación) |
| Tipos de cuantizacion | 4-bit NF4 (bitsandbytes) en los benchmarks; tokenizador y modelo base admiten otras cuantizaciones no documentadas |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.pt` (checkpoints de cerebro LoRA portables); modelo base en safetensors en su repo original |
| Tamaño del repositorio | 0,0 GB |
| Descargas / likes | 0 / 0 |

## Arquitectura y entrenamiento

Kestrel se estructura como una capa LoRA modular sobre Qwen3-14B congelado. Una puerta de intención neuronal (sonda lineal de 5 clases sobre estados ocultos de capas intermedias, latencia 1-2 ms) decide si la petición se trata como chat, alta de hecho, corrección de hecho, alta de habilidad o borrado de memoria. Las nuevas adquisiciones se escriben en slots episódicos LoRA de rango 8 con early stopping condicionado por generación, y las habilidades Python se validan en un sandbox de AST antes de persistirlas. El proceso de Deep Sleep realiza autoreplay por lotes (`bs=8`, 10,9× más rápido en la verificación de habilidades, 17,2 s para 24 habilidades) y comprime los slots episódicos en lóbulos de dominio de rango 2; los lóbulos saturados se dividen automáticamente mediante clustering 2-means. La composición de habilidades se mantiene mediante dependencias AST `CODE → CODE` que sobreviven a Deep Sleep y a la recarga en frío, con puente `FACT → CODE → CODE` en inferencia.

No se han publicado datos sobre el número de tokens de entrenamiento, composición del dataset, uso de RLHF o DPO, ni hiperparámetros exactos de la LoRA (salvo rangos citados). El checkpoint principal citado (kestrel_v23_autonomous_14b.pt, 27,72 MB) contiene 30 hechos y 24 habilidades Python con 1 lóbulo de hechos y 1 lóbulo de código; el segundo (kestrel_v24_compounding_14b.pt, 9,20 MB) contiene 11 habilidades aeroespaciales en 3 niveles con 1 lóbulo de código. No se indica el proceso de entrenamiento del modelo base.

## Capacidades

- Adquisición en línea de hechos y habilidades (continual learning) con slots LoRA sin reentrenar el modelo base.
- Composición recursiva de habilidades Python verificadas por AST (`CODE → CODE`) y combinación `FACT → CODE → CODE` en tiempo de inferencia.
- Razonamiento multi-salto hasta profundidad 3 en tareas de dinámica aeroespacial y telemetría, recordando hasta 6 funciones auxiliares transitivas desde pesos de rango 2.
- Desaprendizaje quirúrgico de memorias concretas mediante `/forget`, con reinicio de los pesos del lóbulo objetivo y reejecución de hermanos supervivientes.
- Memoria portable: los cerebros se guardan en ficheros `.pt` de 9,20 a 27,72 MB y se recargan en frío tras borrar la RAM, manteniendo un recall ciego del 98% (49/50) y 100% (4/4, 3/3, 4/4 por nivel) respectivamente.
- Enrutado explícito de intención en 5 clases (`CHAT`, `TEACH_FACT`, `CORRECT_FACT`, `TEACH_SKILL`, `FORGET_MEMORY`) en 1-2 ms.
- Generación de código y matemáticas en el marco de las habilidades registradas; no se documentan capacidades de visión, audio ni tool calling/function calling general.
- Idiomas: no disponibles.

## Casos de uso

- Agentes de dominio con memoria persistente: un agente que atiende telemetría aeroespacial puede registrar hechos y primitivas nuevas en slots episódicos y recuperarlas tras reiniciar el proceso cargando el `.pt`, evitando reinyectar contexto en cada llamada.
- Composición de pipelines de análisis: a partir de habilidades de nivel 1 (por ejemplo, cálculo de derivas y filtros de señal), el modelo compone subsistemas de nivel 2 y tareas de misión de nivel 3 por dependencias AST, de modo que una habilidad nueva reutiliza automáticamente las auxiliares.
- Borrado por cumplimiento o privacidad: `/forget` permite eliminar un dato concreto sin reentrenar el modelo completo ni recuperar otros hechos, útil en entornos con requisitos de derecho al olvido o corrección de información sensible.
- Evaluación de despliegue en GPU de consumo: con cuantización 4-bit NF4 el modelo base y los adaptadores caben en una NVIDIA L4 (10,46 GB de VRAM pico citados), lo que permite probar agentes con memoria en estaciones de trabajo.
- Investigación en aprendizaje continuo sin olvido: la separación entre slots de rango 8 y lóbulos de rango 2, más el clustering 2-means para dividir lóbulos saturados, sirve como banco de pruebas reproducible para medir retención frente a coste de almacenamiento.
- Automatización de mantenimiento de skills en producción: el autoreplay por lotes (10,9× más rápido, 17,2 s para 24 habilidades) permite consolidar periódicamente un conjunto creciente de funciones Python verificadas en un único fichero portable.
- Docencia y demostraciones: el workbench interactivo sin login permite mostrar el ciclo `TEACH_FACT` / `TEACH_SKILL` / `Deep Sleep` / recarga en frío con un único modelo de 14B cuantizado.

## Benchmarks y rendimiento

Los únicos resultados publicados corresponden al benchmark propio de tres niveles (*Kestrel-Aero v2*, dominio ausente de los datos de preentrenamiento, Qwen3-14B en 4-bit NF4, una NVIDIA L4), comparando Qwen3-14B congelado en zero-shot frente a Kestrel v0.24.0 recargado en frío:

| Nivel de evaluacion | Qwen3-14B congelado (zero-shot) | Kestrel v0.24.0 (recarga en frio .pt) |
|---|---|---|
| Tier 1: 4 primitivas propietarias | — | 4/4 (100%) |
| Tier 2: 3 subsistemas compuestos (profundidad 1, `CODE→CODE`) | 0/3 (0%) | 3/3 (100%) |
| Tier 3: 4 tareas de mision (hasta profundidad 3, 6 auxiliares transitivas) | 0/4 (0%) | 4/4 (100%) |

Además, el checkpoint `kestrel_v23_autonomous_14b.pt` reporta 98,0% de recall ciego (49/50) tras borrar la RAM y recargar en frío, con 30 hechos y 24 habilidades y 10,46 GB de VRAM pico; `kestrel_v24_compounding_14b.pt` reporta 100% (4/4, 3/3, 4/4) con 11 habilidades. No hay resultados publicados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar.

## Requisitos de hardware

- VRAM: 10,46 GB pico citados con Qwen/Qwen3-14B en 4-bit NF4 más los adaptadores Kestrel; el peso del cerebro es de 9,20 MB o 27,72 MB según checkpoint.
- GPU probada: NVIDIA L4 (single GPU) para el benchmark de tres niveles.
- GPU recomendadas: L4 o superior; no se documentan pruebas en A100, H100 ni RTX 4090.
- ¿Cabe en GPU de consumo? No se especifica. Con cuantización 4-bit NF4 el pico citado de 10,46 GB queda por encima de GPUs de 8 GB y dentro del rango de 12 GB o más, pero no hay confirmación oficial.
- Despliegue: la vía documentada es Python con `bitsandbytes` en 4-bit NF4 y envoltorios LoRA (`KestrelBrain`); no se indica soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: aproximadamente 8,9 tok/s en batch 1 con bitsandbytes 4-bit NF4 y envoltorios Python; 11-12 s en consultas compuestas multi-salto. La puerta de intención consume 1-2 ms; la verificación de 24 habilidades en Deep Sleep tarda 17,2 s con `bs=8` (10,9× más rápida).
- Cuello de botella reconocido: servir con kernels fusionados FP8/AWQ-Marlin y multi-LoRA (Punica/S-LoRA) es el siguiente hito.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de memoria | Licencia | Disponibilidad | Rendimiento publicado |
|---|---|---|---|---|---|---|
| Kestrel v0.24.1 sobre Qwen3-14B | 14B base + LoRA (slots rango 8 / lóbulos rango 2) | No disponible | Continua, portable en `.pt`, `/forget` puntual, 44-108× compresión | MIT | Checkpoints `.pt` + SDK + workbench | 100% en Tier 1-3 de Kestrel-Aero v2; 98% recall ciego en v23 |
| Qwen/Qwen3-14B (base) | 14B | No especificado en esta ficha | No dispone de memoria continua; requiere prompt o fine-tuning | No disponible en esta ficha | Hugging Face | Zero-shot 0% en Tier 2-3 del benchmark citado |
| RAG con índice vectorial sobre LLM congelado | N/A (el del modelo base) | Limitado por longitud de contexto del base | Externa, no persistente en pesos; no soporta borrado quirúrgico a nivel de hecho | Según modelo base | Amplia | No comparable en los benchmarks citados |
| Fine-tuning clásico (LoRA convencional) | 14B base + LoRA | Según base | No modular, con riesgo de olvido catastrófico; no borra hechos puntuales | Según base | Amplia | No documentado en esta ficha |

No se dispone de comparaciones con modelos de la misma categoría que ofrezcan aprendizaje continuo con LoRA portable y desaprendizaje quirúrgico; los datos publicados solo contrastan contra el propio Qwen3-14B congelado.

## Limitaciones y advertencias

- Rendimiento muy bajo en inferencia: ~8,9 tok/s en batch 1 y 11-12 s por consulta compuesta, debido a bitsandbytes NF4 y envoltorios LoRA en Python; no apto para producción de baja latencia sin kernels fusionados.
- El benchmark de tres niveles es propio y de dominio cerrado (*Kestrel-Aero v2*); no hay evidencia de generalización a MMLU, HumanEval, GSM8K ni tareas abiertas.
- No se documentan idiomas soportados por el adaptador; la cobertura multilingüe depende de Qwen3-14B y no está verificada.
- No se detalla la longitud de contexto efectiva ni posibles degradaciones de recuperación en contextos largos.
- Los datos de entrenamiento, posibles sesgos y tasa de alucinación del adaptador no están publicados; el borrado con `/forget` se apoya en una puerta de intención clasificada y puede fallar ante formulaciones ambiguas.
- Licencia MIT declarada en la model card y en los tags, pero conviene revisar la licencia del modelo base Qwen3-14B antes de uso comercial; la ficha no la aporta.
- El repositorio tiene 0 GB y 0 descargas: los checkpoints `.pt` no se describen como subidos a Hugging Face en la información disponible, por lo que deben obtenerse desde el repositorio GitHub si están allí publicados.
- Las capacidades de vision, audio y tool calling no están documentadas; no asumirlas.
- La calidad del desaprendizaje depende de poder identificar y reiniciar el lóbulo objetivo; no hay métricas independientes de fugas tras `/forget`.
- Proyecto muy joven (v0.24.1, creado el 2026-12-27): API y formato de cerebros pueden cambiar entre versiones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zodak999/kestrel-qwen3-14b-brains
- Repositorio GitHub y SDK Python: https://github.com/zodak999/continual-learning-lab
- Workbench interactivo (demo sin login): https://kestrel-agent-one.vercel.app
- Modelo base: https://huggingface.co/Qwen/Qwen3-14B
