# yhavinga/gemma-4-31b-it-en-nl-lora

## Resumen

El modelo `yhavinga/gemma-4-31b-it-en-nl-lora` es un adaptador LoRA de traducción inglés→neerlandés construido sobre el modelo base `google/gemma-4-31B-it`. Lo desarrolla el usuario de Hugging Face yhavinga y resuelve un problema muy concreto: producir traducciones al neerlandés naturales e idiomáticas, en lugar de traducciones literales palabra por palabra, aprovechando la capacidad multilingüe del modelo base de Google. Es relevante porque aplica un pipeline de destilación de preferencias sobre las propias salidas del modelo base (best-of-8 con juez LLM y filtro de calidad MetricX-24), lo que evita depender de traducciones de referencia de baja calidad.

El adaptador ocupa 1,0 GB en el repositorio y añade 244,9 millones de parámetros entrenables sobre las proyecciones de atención y MLP de las 60 capas del decodificador de texto. El entrenamiento se realizó sobre 24.000 pasajes fuente en inglés procedentes de cinco corpus neerlandeses (actas parlamentarias, información municipal, webs del Gobierno, jurisprudencia y FineWeb-2) más prompts de `flan-nl`, con secuencias de hasta 4.096 tokens.

Se distribuye como adaptador PEFT con pesos en safetensors y licencia Apache 2.0, y el autor ofrece variantes complementarias: una versión GRPO entrenada con refuerzo online y versiones GGUF (Q4_K_M y Q8_0) fusionadas con el modelo base para llama.cpp y LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA sobre transformer decoder-only (Gemma 4 31B-it), con 60 capas y 10 capas de atención global |
| Parametros totales | 244,9 M en el adaptador (el modelo base `google/gemma-4-31B-it` no declara su recuento en la informacion disponible) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Secuencias de entrenamiento de hasta 4.096 tokens; la ventana maxima del modelo base no esta disponible en la informacion proporcionada |
| Tipos de cuantizacion | Adaptador en float32; variantes GGUF del modelo fusionado en Q4_K_M y Q8_0; inferencia en bf16 |
| Idiomas soportados | Ingles (entrada) y neerlandes (salida) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA); GGUF en el repositorio gemma-4-31b-it-en-nl-GGUF |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango 32 y alpha 16 (escala 0,5) aplicado a las proyecciones `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj` y `down_proj` de las 60 capas del decodificador de texto. Las 10 capas de atención global carecen de `v_proj` (sus valores provienen de `k_proj`), por lo que el adaptador cubre 410 modulos. Los embeddings permanecen congelados y el dropout es 0. La optimizacion usa AdamW con LR constante de 5e-5.

El entrenamiento es un SFT best-of-8 con destilacion de preferencias. Para cada una de las 24.000 fuentes en ingles se generaron 8 candidatos con temperatura 1; el propio Gemma 4 31B-it actuo como juez por pares frente a su traduccion greedy, con rubrica centrada primero en fidelidad y despues en naturalidad del neerlandes, evaluando en ambos ordenes. Un candidato se conservo como objetivo solo si el juez lo prefirio (probabilidad media > 0,5) y su calidad MetricX-24 no era peor que la de la traduccion greedy. El resultado fueron 15.194 objetivos, el 63% de las fuentes; el resto se descarto. Es destacable que los objetivos no son la columna neerlandesa original de los corpus, sino las traducciones seleccionadas del propio modelo base.

## Capacidades

- Traduccion ingles→neerlandes con instruccion de naturalidad idiomatica, conservando nombres, numeros, matices, tono y formato (parrafos y saltos de linea).
- Generacion de texto y razonamiento heredados del modelo base Gemma 4 31B-it (no evaluados especificamente en este adaptador).
- Modo thinking del modelo base disponible pero desactivado por defecto; el autor recomienda inferencia con thinking off y decodificacion greedy.
- Procesamiento de entradas de hasta 4.096 tokens, adecuado para parrafos y documentos de extension media.
- Capacidad multilingue limitada al par en→nl; no se documentan otras direcciones ni idiomas.
- No se documenta soporte de tool calling, function calling, agentes ni vision en la informacion disponible para este adaptador.

## Casos de uso

- Traduccion de documentacion tecnica: el adaptador traduce manuales y guias del ingles al neerlandes manteniendo terminologia, numeros y estructura de parrafos, gracias a la instruccion de conservar formato y detalles.
- Localizacion de sitios web institucionales: encaja en la traduccion de contenido de administraciones publicas, ya que parte de corpus como `rijksoverheid-websites-nl-en-gemma4` y `openraadsinformatie-nl-en-gemma4`.
- Traduccion de textos legales y jurisprudencia: el entrenamiento incluye `rechtspraak-nl-en-gemma4`, lo que lo hace adecuado para dominios juridicos donde la fidelidad de nombres y cifras es critica.
- Subtitulado y traduccion de contenido editorial: con salidas concisas y sin comentarios anadidos, se integra en pipelines que requieren solo el texto traducido.
- Traduccion de actas y debates parlamentarios: el corpus `handelingen-tweede-kamer-nl-en-gemma4` aporta registro formal adecuado para transcripciones politicas.
- Procesamiento por lotes de corpus: al ser un adaptador ligero (1,0 GB) sobre un modelo de 31B, permite servir traduccion masiva con vLLM o llama.cpp usando la variante GGUF Q4_K_M para reducir requisitos de memoria.
- Evaluacion comparativa de estrategias de alineacion: junto con la variante GRPO del mismo autor, sirve para estudiar SFT best-of-8 frente a refuerzo online en tareas de traduccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en bf16: aproximadamente 62 GB de memoria de acelerador o CPU, segun indica el autor en la model card.
- GPU recomendadas: A100 80 GB o H100 para bf16 sin cuantizar; configuraciones multi-GPU con `device_map="auto"`.
- GPU de consumo: la variante GGUF Q4_K_M del repositorio `gemma-4-31b-it-en-nl-GGUF` reduce el peso lo suficiente para GPUs de consumo de gama alta, aunque el autor no publica cifras exactas de VRAM.
- Opciones de despliegue: `transformers` + `peft`, fusion con `merge_and_unload()`, llama.cpp y LM Studio mediante los GGUF, y potencialmente vLLM con el modelo fusionado (no confirmado en la informacion disponible).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| yhavinga/gemma-4-31b-it-en-nl-lora | 244,9 M de adaptador sobre Gemma 4 31B-it | 4.096 tokens de entrenamiento | SFT best-of-8 con juez LLM y MetricX-24 | Apache 2.0 | Hugging Face (PEFT) |
| yhavinga/gemma-4-31b-it-en-nl-grpo-lora | Adaptador sobre el mismo base | No disponible | GRPO online | Apache 2.0 | Hugging Face (PEFT) |
| yhavinga/gemma-4-31b-it-en-nl-GGUF | Modelo fusionado cuantizado | No disponible | Inferencia local | Apache 2.0 | Hugging Face (GGUF) |

No se dispone de datos de benchmarks que permitan comparar el rendimiento de traduccion frente a otros sistemas en la informacion proporcionada.

## Limitaciones y advertencias

- Solo traduce en la direccion ingles→neerlandes; no se documenta la direccion inversa ni otros pares de idiomas.
- Los objetivos de entrenamiento son salidas del propio modelo base, no traducciones humanas de referencia, lo que puede propagar sesgos o errores estilisticos del modelo base.
- El 37% de las fuentes (8.806 de 24.000) se descarto por no superar el filtro de calidad, lo que puede reducir la diversidad de estilos cubiertos.
- Entrenado con secuencias de hasta 4.096 tokens; textos mas largos requieren troceado y pueden perder coherencia entre fragmentos.
- Riesgo de alucinacion y de omision o adicion de contenido inherente a los modelos generativos; el prompt exige explicitamente no anadir ni omitir, pero no lo garantiza.
- Requiere el prompt exacto y decodificacion greedy para reproducir el comportamiento esperado; otros ajustes de muestreo pueden degradar la calidad.
- La licencia del adaptador es Apache 2.0, pero el uso comercial depende tambien de los terminos del modelo base `google/gemma-4-31B-it`, que no se detallan en la informacion disponible.
- Uso en bf16 exige unos 62 GB de memoria, lo que limita el despliegue a hardware de gama alta o a las variantes cuantizadas.

## Enlaces

- Adaptador LoRA: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-lora
- Modelo base: https://huggingface.co/google/gemma-4-31B-it
- GGUF del adaptador fusionado: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-GGUF
- Variante GRPO: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-lora
- GGUF de la variante GRPO: https://huggingface.co/yhavinga/gemma-4-31b-it-en-nl-grpo-GGUF
- Coleccion de traductores en→nl: https://huggingface.co/collections/yhavinga/gemma-4-31b-it-englishdutch-translators-6b0953b29019075d9704f0a0
- Coleccion de corpus neerlandeses con traduccion al ingles: https://huggingface.co/collections/yhavinga/dutch-originals-with-english-translations-gemma-4-6af71821b216382e74d50896
- Dataset fineweb-2-nl-en-gemma4: https://huggingface.co/datasets/yhavinga/fineweb-2-nl-en-gemma4
- Dataset handelingen-tweede-kamer-nl-en-gemma4: https://huggingface.co/datasets/yhavinga/handelingen-tweede-kamer-nl-en-gemma4
- Dataset openraadsinformatie-nl-en-gemma4: https://huggingface.co/datasets/yhavinga/openraadsinformatie-nl-en-gemma4
- Dataset rijksoverheid-websites-nl-en-gemma4: https://huggingface.co/datasets/yhavinga/rijksoverheid-websites-nl-en-gemma4
- Dataset rechtspraak-nl-en-gemma4: https://huggingface.co/datasets/yhavinga/rechtspraak-nl-en-gemma4
- Dataset flan-nl: https://huggingface.co/datasets/yhavinga/flan-nl
