# Ninnix96/Muse-Glimmer-1.5-30B-DFlash2-GGUF

## Resumen

Muse-Glimmer-1.5-30B-DFlash2-GGUF es un repositorio de cabezas borrador (draft heads) de cinco capas para decodificacion especulativa del modelo Muse Glimmer 1.5 30B, publicado por el usuario Ninnix96 bajo licencia Apache 2.0. No es un modelo completo: contiene los pesos de un modulo auxiliar que acelera la inferencia del modelo objetivo Muse Glimmer 1.5 30B en el runtime QuarkStar (q36) sobre Vulkan.

Las cabezas comparten los embeddings de tokens y los pesos de salida del modelo objetivo y conservan el vocabulario completo de 202.048 tokens. El modelo objetivo verifica cada borrador generado, de modo que la salida final no depende de la calidad del borrador, solo de su tasa de aceptacion. Se ofrecen dos variantes en formato GGUF con cuantizacion Q2 nativa de QuarkStar: una de 596,8 MB con seleccion calibrada de canales FFN (13.184 por capa), recomendada para la GPU BC-250, y otra de 787,3 MB que conserva el ancho FFN original (19.968 canales).

Su relevancia es practica: en una BC-250, la cabeza pequena elevo la decodificacion greedy de 23,82 a 31,72 tokens/s (1,33x) en cuatro prompts cortos de historia, prosa, codigo y razonamiento, con 96 tokens generados por prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cabezas borrador de 5 capas para decodificacion especulativa (DFlash2) sobre modelo transformer objetivo |
| Parametros totales | 2.094.845.184 (metadatos del Hub; corresponden al conjunto del repo, no al modelo objetivo de 30B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la ficha; el ejemplo de ejecucion usa `--ctx 8192` |
| Tipos de cuantizacion | Q2 nativa de QuarkStar (48 tensores Q2 y 33 tensores F32 por archivo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (dos archivos: Q2-600M y Q2 full width) |

## Arquitectura y entrenamiento

El repositorio contiene cabezas borrador de cinco capas disenadas para decodificacion especulativa en QuarkStar. Cada cabeza comparte los embeddings de tokens y los pesos de salida del modelo objetivo Muse Glimmer 1.5 30B y mantiene el vocabulario completo de 202.048 tokens. El modelo objetivo verifica cada borrador, por lo que el mecanismo es seguro respecto a la distribucion del modelo base cuando se usa decodificacion greedy con margen cero.

La variante Q2-600M aplica una seleccion calibrada de canales feed-forward (13.184 por capa), mientras que la variante Q2 full width conserva el ancho FFN original (19.968 canales) y ocupa unos 190,5 MB mas. Ambas se convirtieron desde los pesos BF16 del borrador de Unsloth mediante el conversor `muse_dflash.py` de QuarkStar en su formato Q2 nativo. No se dispone de informacion sobre datos de entrenamiento, numero de tokens, composicion del dataset ni si hubo RLHF o DPO.

## Capacidades

- Aceleracion de decodificacion especulativa del modelo objetivo Muse Glimmer 1.5 30B en QuarkStar sobre Vulkan.
- Generacion de borradores de hasta 4 tokens por paso (`--mtp-draft 4`) verificados por el modelo objetivo.
- Compatibilidad con decodificacion greedy y margen cero (`--mtp-margin 0`), donde QuarkStar comprueba los borradores contra las elecciones greedy del objetivo.
- Conservacion del vocabulario completo de 202.048 tokens del modelo objetivo.
- No es un modelo autonomo: no genera texto por si mismo sin el modelo objetivo.
- No dispone de tool calling, capacidades de agente, vision, audio ni modo de razonamiento propios.

## Casos de uso

- Inferencia local acelerada en GPU BC-250: usar la cabeza Q2-600M junto al objetivo UD-IQ3_XXS en QuarkStar con Vulkan para aumentar el throughput de decodificacion greedy de 23,82 a 31,72 tokens/s en prompts cortos.
- Generacion de codigo en local: el ejemplo oficial ejecuta un prompt de escritura de una funcion Python para fusionar dos listas ordenadas, escenario donde la decodificacion especulativa reduce la latencia percibida.
- Razonamiento y prosa en equipos con poca memoria: la cabeza calibrada de 596,8 MB cabe junto al objetivo cuantizado en el presupuesto de memoria de una BC-250.
- Evaluacion de decodificacion especulativa: comparar la tasa de aceptacion y la velocidad de la cabeza Q2-600M frente a la Q2 full width en el mismo prompt y hardware.
- Despliegue en pipelines de generacion por lotes: la aceleracion de decodificacion reduce el tiempo total por peticion en cargas con prompts cortos y salidas de unos 100 tokens.
- Experimentacion con el formato DFlash2: servir como referencia para validar soporte de este layout y de la cuantizacion Q2 en runtimes derivados de QuarkStar.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Throughput sin cabeza borrador (BC-250, greedy) | 23,82 tokens/s |
| Throughput con Q2-600M (BC-250, greedy) | 31,72 tokens/s |
| Aceleracion | 1,33x |
| Configuracion del test | 4 prompts cortos (historia, prosa, codigo, razonamiento), 96 tokens generados por prompt, `--mtp-draft 4`, `--mtp-margin 0` |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. La tasa de aceptacion depende del prompt y del hardware, segun el autor.

## Requisitos de hardware

- VRAM adicional para la cabeza borrador: 596,8 MB (Q2-600M) o 787,3 MB (Q2 full width), sumados a la memoria del modelo objetivo de 30B cuantizado (UD-IQ3_XXS en el ejemplo oficial).
- GPU recomendada por el autor: BC-250, con la cabeza Q2-600M como opcion oficialmente soportada.
- La cabeza Q2 full width se indica para usuarios con mas memoria, como opcion experimental de descarga manual.
- No hay datos sobre compatibilidad con A100, H100 o RTX 4090 en la informacion disponible.
- Opciones de despliegue: QuarkStar (q36) con backend Vulkan y soporte para el layout DFlash2 y la cuantizacion Q2. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 31,72 tokens/s en BC-250 con la cabeza Q2-600M en el test citado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-DFlash2-Q2-600M | 596,8 MB (cabeza borrador) | no disponible | 31,72 tokens/s en BC-250 | Apache 2.0 | Hugging Face |
| Muse-Glimmer-1.5-30B-DFlash2-Q2 (full width) | 787,3 MB (cabeza borrador) | no disponible | no disponible (experimental) | Apache 2.0 | Hugging Face, descarga manual |
| unsloth/Muse-Glimmer-1.5-30B-GGUF (borrador BF16) | no disponible | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos de otros modelos comparables de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo autonomo: requiere el modelo objetivo Muse Glimmer 1.5 30B y un runtime con soporte para el layout DFlash2 y la cuantizacion Q2.
- La tasa de aceptacion y la velocidad dependen del prompt y del hardware; la aceleracion de 1,33x corresponde a un test concreto en BC-250.
- La variante Q2 full width es experimental y de descarga manual.
- Riesgo de sesgos y alucinacion: no disponible; el borrador se verifica contra el modelo objetivo en decodificacion greedy con margen cero, pero no hay informacion sobre el comportamiento con otras configuraciones de muestreo.
- Idiomas soportados: no disponible.
- Licencia Apache 2.0: permite uso comercial, pero el modelo objetivo tiene su propia licencia que debe verificarse por separado.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay validacion comunitaria publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Ninnix96/Muse-Glimmer-1.5-30B-DFlash2-GGUF
- Modelo objetivo original (Meta Superintelligence Labs): https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Pesos BF16 del borrador (Unsloth): https://huggingface.co/unsloth/Muse-Glimmer-1.5-30B-GGUF/blob/main/dflash/dflash-Muse-Glimmer-1.5-30B-BF16.gguf
- Repositorio QuarkStar: https://github.com/Ninnix/q36
- Conversor DFlash2: https://github.com/Ninnix/q36/blob/main/gguf-tools/muse_dflash.py
- Notas de benchmark: https://github.com/Ninnix/q36/tree/main/speed-bench#muse-dflash2
