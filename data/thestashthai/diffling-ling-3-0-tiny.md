# thestashthai/DiffLing-Ling-3.0-tiny

## Resumen

DiffLing-Ling-3.0-tiny es un conjunto de adaptadores de investigación para decodificación especulativa mediante difusión por bloques (block diffusion) sobre el modelo base inclusionAI/Ling-3.0-tiny, un transformer de mezcla de expertos (MoE). Lo desarrolla Canopy Seed (publicado bajo el identificador thestashthai en Hugging Face) y propone un "drafter" que vive dentro del propio modelo MoE: en lugar de entrenar un segundo modelo pequeño para proponer tokens, se reutilizan las capas L4–L23 del modelo congelado junto con un adaptador de draft específico, y la verificación se hace con un forward causal ordinario del mismo modelo.

El problema que aborda es el coste de la decodificación autorregresiva en modelos MoE: la decodificación especulativa clásica requiere un modelo borrador independiente, mientras que DiffLing elimina esa necesidad al reutilizar los pesos congelados del modelo objetivo. El artefacto incluye cuatro adaptadores con distintas variantes (hints de prompt-lookup, pérdida KL ponderada por posición, copia del experto compartido solo para draft y un control LoRA de rango equivalente), cada uno con su log de entrenamiento completo.

Es relevante ahora como artefacto de investigación preliminar: los resultados son de una sola semilla, con 2 millones de tokens de entrenamiento y sin medición de velocidad en tiempo de reloj (el bucle de decodificación no tiene KV cache). El modelo base es Ling-3.0-tiny, de inclusionAI, y el repositorio ocupa 1,4 GB con licencia MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (base Ling-3.0-tiny) con drafter de difusión por bloques sobre capas L4–L23 |
| Parametros totales | no disponible (el adaptador mayor suma 47,2M parámetros; el base no se especifica) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | int8 para los expertos del modelo base (usado en las pruebas); no se detallan otras |
| Idiomas soportados | no disponible |
| Licencia | MIT (código y adaptadores, © Canopy Seed) |
| Formato de pesos | safetensors (adapter.safetensors) + log.jsonl; no compatible con PEFT ni transformers |

## Arquitectura y entrenamiento

DiffLing es un drafter de difusión por bloques que opera dentro del MoE objetivo. El mecanismo de draft introduce 8 slots `[MASK]` que pasan por las capas L4–L23 de Ling-3.0-tiny usando los pesos MoE congelados más un adaptador de draft separado; la verificación se realiza con un forward causal ordinario que comprueba el borrador de forma exacta, sin necesidad de un segundo modelo. El adaptador de referencia (2143) combina un LoRA de draft de rango 64 con hints de prompt-lookup. Las variantes añaden: pérdida KL hacia la salida autorregresiva con pesos posicionales exp(−j/4) (2210), una copia solo para draft del experto compartido en L4–L23 con 47,2M parámetros en FP32 (2231, la de mejor aceptación) y un control LoRA de rango 177 con los mismos 47,2M parámetros (2232).

El entrenamiento usa 2 millones de tokens por ejecución (45–50 minutos en una RTX 4070 Ti SUPER) sobre prompts de GSM8K, MATH, MBPP, Magicoder-OSS-Instruct y Dolly-15k, con respuestas generadas por Ling-3.0-flash vía OpenRouter. No se redistribuyen las trazas de entrenamiento, solo la receta. La evaluación se hace sobre 600 ítems retenidos (100 por dominio y modo de pensamiento, 192.395 tokens de respuesta puntuados) con respuestas del profesor y sus top-20 logprobs. La ejecución 2231 sufrió un out-of-memory en el paso ~289 y se reanudó exactamente desde el checkpoint del paso 250.

## Capacidades

- Generación de borradores especulativos de hasta 8 tokens por bloque para acelerar la decodificación del modelo base Ling-3.0-tiny.
- Verificación exacta del borrador mediante forward causal del propio modelo, sin modelo auxiliar.
- Modo de conmutación entre razonamiento y respuesta (think/answer switch mode) en el bucle de decodificación.
- Reglas de decodificación configurables: exacta, probabilidad ≥ 0,3 / 0,1, top-2 / top-4, con y sin reutilización de cola.
- Soporte de hints de prompt-lookup para mejorar la aceptación del borrador.
- Capacidad de reconstruir el modelo desde los nombres de tensores y metadatos del adaptador, incluido el experto de draft o un rango LoRA no estándar.
- No es un modelo de propósito general: no genera texto de forma autónoma ni soporta tool calling, agentes o multilingüismo por sí mismo; hereda las capacidades del base Ling-3.0-tiny solo en la medida en que este las tenga.

## Casos de uso

- Aceleración de inferencia de Ling-3.0-tiny en producción: el adaptador 2231 propone borradores con una aceptación media de 2,851 de 8 slots, lo que permite reducir el número de forwards autorregresivos necesarios si se integra con una caché KV propia.
- Investigación en decodificación especulativa: los cuatro adaptadores y sus logs permiten comparar variantes (hints, pérdida KL, experto de draft, control LoRA) bajo el mismo base congelado y los mismos ítems de evaluación.
- Reproducción de experimentos: el repositorio incluye los 600 ítems de evaluación exactos y la receta de datos, de modo que un equipo puede reentrenar adaptadores y puntuarlos contra el mismo conjunto.
- Estudio de arquitecturas MoE con draft interno: sirve para analizar si reutilizar las capas L4–L23 del propio MoE como drafter es viable frente a un modelo borrador separado.
- Evaluación de técnicas de control experimental: el par 2231/2232 (experto de draft frente a LoRA de rango equivalente) es un caso práctico de diseño de controles emparejados en investigación de modelos.
- Prototipado en hardware de consumo: el base ocupa unos 9 GB con expertos en int8 y el entrenamiento de una ejecución de 2M tokens cabe en una RTX 4070 Ti SUPER de 16 GB, lo que permite experimentar sin clúster.

## Benchmarks y rendimiento

| Adaptador | Aceptados medios / 8 | AR NLL | Tamano |
|---|---:|---:|---:|
| 2143-separate-hints (referencia) | 2,440 | 0,3785 | 227 MB |
| 2210-kl-gamma4 | 2,504 | 0,3786 | 227 MB |
| 2231-draft-expert | 2,851 | 0,3784 | 407 MB |
| 2232-control-lora-r177 | 2,622 | 0,3785 | 408 MB |

Referencias adicionales: Ling-3.0-tiny original obtiene 0,4047 NLL; un adaptador de una pasada del mismo tamaño LoRA sin drafting obtiene 0,3780. Los aceptados medios se miden sobre los slots líderes del borrador que coinciden con el argmax autorregresivo, con teacher forcing sobre 600 ítems retenidos (24.191 bloques), excluyendo el token de bonificación. No hay medición de velocidad en tiempo de reloj ni resultados en benchmarks de tareas downstream (MMLU, HumanEval, GSM8K).

## Requisitos de hardware

- VRAM estimada: unos 9 GB para el modelo base con expertos en int8; el adaptador mayor añade 407 MB.
- GPU probada: una NVIDIA de 16 GB con sm_89 (RTX 4070 Ti SUPER) tanto para entrenamiento como para el bench de decodificación.
- Cabe en GPU de consumo de 16 GB; no se han probado configuraciones inferiores.
- Despliegue: requiere el código propio en `code/` y los kernels de entrenamiento de InsanelyBiased-Strata-Trainer; no carga en transformers, vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el bucle de decodificación no tiene KV cache y no se ha medido speedup en tiempo de reloj.
- Entrenamiento: cada ejecución de 2M tokens tarda 45–50 minutos en una RTX 4070 Ti SUPER.

## Comparativa con modelos similares

No disponible. No se han proporcionado datos de otros drafters o modelos de decodificación especulativa comparables en la información disponible; la model card solo compara internamente sus cuatro adaptadores y el base Ling-3.0-tiny.

## Limitaciones y advertencias

- Artefacto de investigación preliminar: las cuatro variantes principales son ejecuciones únicas (semilla 1, 2M tokens), sin réplicas.
- Sin medición de speedup en tiempo de reloj; los resultados son estadísticas de aceptación, no aceleración real.
- Evaluación solo en distribución: los prompts retenidos provienen del mismo pool y las respuestas son del profesor; no hay benchmarks de tareas downstream.
- El experto de draft de 2231 cubre L4–L23 mientras que el control LoRA de 2232 cubre L4–L19, por lo que falta un control emparejado por localización.
- Contaminación: el pool de prompts incluye 300 prompts del split de test de MBPP; no deben usarse estos adaptadores para reportar resultados de MBPP.
- No son adaptadores PEFT y no cargan en transformers; requieren el código y los kernels propios, lo que limita su portabilidad.
- La ejecución 2231 se reanudó tras un OOM, lo que puede introducir diferencias frente a una ejecución continua.
- Los ítems de evaluación conservan las licencias de sus datasets de origen (los de Dolly-15k son CC BY-SA 3.0), lo que impone condiciones adicionales sobre esos datos.
- No se redistribuyen las trazas de entrenamiento; solo la receta, y una regeneración con temperatura 1.0 produce resultados distintos.
- No hay información sobre sesgos, alucinación o cobertura idiomática del modelo base en la documentación proporcionada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/thestashthai/DiffLing-Ling-3.0-tiny
- Modelo base: https://huggingface.co/inclusionAI/Ling-3.0-tiny
- Paper: https://canopyseeds.com/knowledge/diffling-in-model-diffusion-drafter/
- Repositorio de kernels de entrenamiento: https://github.com/tyoung515-svg/InsanelyBiased-Strata-Trainer
