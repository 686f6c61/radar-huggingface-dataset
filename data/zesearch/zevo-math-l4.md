# Zesearch/Zevo-Math-L4

## Resumen

Zevo-Math-L4 es un adaptador LoRA de razonamiento matemático publicado por Zesearch (Zevo) y desarrollado mediante un proceso de evolución autónoma de modelos en nivel de autonomía L4, en el que el sistema elige el modelo base, el método de entrenamiento, los datos y los detalles de ejecución. El adaptador se aplica sobre Qwen/Qwen2.5-Math-7B-Instruct, un transformer denso de 7.000 millones de parámetros con ventana de contexto de 4.096 tokens (dato heredado del modelo base, no confirmado en la model card).

El checkpoint publicado corresponde a la iteración 15 del run `e0abbe99-8afd-4caa-b8bb-3d48f6a2ce78`, entrenada con GRPO (Group Relative Policy Optimization) y seleccionada por validación, no por ser la última iteración entrenada. El resultado es un adaptador de 0,3 GB que mejora ligeramente el baseline del modelo base en la suite de test (53,45 % frente a 52,10 %) y supera la referencia humana de entrenamiento del paper (49,88 %).

Su relevancia es metodológica más que de rendimiento bruto: documenta de forma reproducible un pipeline de evolución autónoma con journal público, y ofrece un caso de estudio sobre cuánto puede ganar un modelo matemático de 7B mediante RL con GRPO sin cambiar el modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen2.5-Math-7B-Instruct) con adaptador LoRA |
| Parametros totales | 7B en el modelo base; el adaptador ocupa 0,3 GB en disco (número de parámetros del adaptador no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (al ser adaptador PEFT, la cuantización se aplica al modelo base) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base por separado |
| Libreria | peft |
| Modelo base | Qwen/Qwen2.5-Math-7B-Instruct |
| Metodo de entrenamiento | GRPO (iteración seleccionada: 15) |
| Tamano del repositorio | 0,3 GB |

## Arquitectura y entrenamiento

El modelo es un adaptador LoRA sobre Qwen2.5-Math-7B-Instruct, un transformer decoder-only denso de 7B parámetros especializado en matemáticas. El adaptador no contiene copia de los pesos base: hay que cargar Qwen2.5-Math-7B-Instruct y superponer el adaptador con `PeftModel.from_pretrained`.

El entrenamiento se realizó con GRPO, un algoritmo de optimización de política relativa a grupo que refuerza respuestas correctas dentro de un grupo de muestras generadas para el mismo prompt, sin necesidad de un modelo crítico separado. La iteración publicada es la 15 del run, elegida por validación; la model card indica explícitamente que los resultados de test se evaluaron de forma independiente y no se usaron para seleccionar el checkpoint. No se detallan en la información disponible el número de tokens de entrenamiento, la composición del dataset ni si hubo fases previas de SFT o DPO.

La innovación destacable no es arquitectónica sino de proceso: el pipeline de evolución autónoma de Zevo decide base, método, datos y ejecución, y publica el journal del run y el historial de entrenamiento en un panel público.

## Capacidades

- Generación de texto en inglés con foco en razonamiento matemático y resolución de problemas.
- Resolución de problemas aritméticos y de matemáticas de competición (GSM8K, MATH-500, AMC, AIME, Olympiad).
- Conversación multi-turno mediante plantilla de chat (el repositorio incluye tokenizer y chat template propios).
- Generación determinista con `do_sample=False` en el ejemplo de carga, adecuada para evaluación reproducible.
- No se documenta soporte de tool calling, function calling ni uso como agente.
- No se documenta modo de razonamiento explícito con etiquetas think ni capacidades de visión o audio.
- Capacidades multilingües limitadas al inglés según el campo `language`.

## Casos de uso

- Evaluación de pipelines de RL matemático: el adaptador sirve como referencia reproducible para comparar GRPO frente a otros métodos sobre el mismo modelo base, con journal público del run.
- Investigación en evolución autónoma de modelos: permite analizar qué decisiones tomó el sistema (base, datos, hiperparámetros) y contrastarlas con checkpoints de otros niveles de autonomía.
- Resolución de problemas aritméticos en producción interna: con 95,98 % en GSM8K, es adecuado para tareas de cálculo y problemas de primaria/secundaria en inglés, siempre con verificación posterior.
- Generación de soluciones paso a paso para MATH-500 (80,20 %): útil como generador de borradores de solución que un verificador simbólico o un corrector humano valida antes de publicar.
- Benchmarking de adaptadores LoRA: su tamaño de 0,3 GB facilita probar múltiples adaptadores sobre el mismo base en una sola GPU, cambiando el adaptador en caliente.
- Docencia e investigación académica: material para estudiar cómo GRPO afecta a distintos subconjuntos (por ejemplo, el bajo rendimiento en Minerva, 33,46 %, frente al alto en Hendrycks, 88,89 %).
- Filtrado de datos matemáticos: usar el modelo como generador de soluciones candidatas para curar datasets, descartando las que no pasen verificación.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; las suites de validación y test usan conjuntos distintos y no son intercambiables):

| Metrica | Score (%) |
|---|---:|
| Media suite de validacion | 56,41 |
| Media suite de test | 53,45 |
| Baseline inicial Test (comparacion del paper) | 52,10 |
| Human Ref. Test (comparacion del paper) | 49,88 |

Benchmarks de validación:

| Benchmark | Score (%) |
|---|---:|
| val-omni | 23,94 |
| val-hendrycks | 88,89 |

Benchmarks de test:

| Benchmark | Score (%) |
|---|---:|
| gsm8k | 95,98 |
| math500 | 80,20 |
| minerva | 33,46 |
| olympiad | 41,33 |
| aime2426 | 12,22 |
| amc23 | 57,50 |

Notas de la model card: el baseline y la referencia humana siguen las tablas del paper; los baselines compartidos del modelo inicial se promedian entre sus evaluaciones de referencia y se excluye el baseline flagged de Medicine L2. "Human Ref." denota un checkpoint de referencia entrenado por humanos, no precisión humana, y las comparaciones pueden implicar modelos base distintos.

## Requisitos de hardware

- VRAM estimada para inferencia: al ser un adaptador sobre un base de 7B, los requisitos son los del base. En FP16/BF16, aproximadamente 14-16 GB de VRAM para pesos más overhead de activaciones y KV cache; en cuantización de 4 bits (NF4/GPTQ/AWQ sobre el base), aproximadamente 5-7 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servido en producción; RTX 4090 (24 GB) para FP16 con margen amplio.
- GPU de consumo: cabe en RTX 4090 en FP16; en RTX 3090 (24 GB) y RTX 4080 (16 GB) en cuantización de 8 bits o 4 bits; en GPUs de 8-12 GB solo con cuantización de 4 bits y contexto reducido.
- Opciones de despliegue: vLLM y TGI no soportan adaptadores PEFT de forma nativa en todas las versiones, por lo que la ruta más directa es `transformers` + `peft`; también es posible fusionar el adaptador en el base (`merge_and_unload`) y exportar a GGUF para llama.cpp/Ollama, o servirlo con vLLM tras la fusión.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento matemático | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Zevo-Math-L4 | 7B (base) + LoRA | No disponible | GSM8K 95,98 %; MATH-500 80,20 %; AIME 12,22 % | Apache 2.0 | Hugging Face (adaptador) |
| Qwen2.5-Math-7B-Instruct | 7B | No disponible en esta ficha | Baseline de referencia del paper: 52,10 % en la suite de test | Apache 2.0 (según el modelo base) | Hugging Face |
| Human Ref. (checkpoint del paper) | No disponible | No disponible | 49,88 % en la suite de test | No disponible | No disponible |

La comparación directa con otros modelos matemáticos de 7B (por ejemplo, variantes de DeepSeek-Math o Llama-3 matemáticos) no está disponible en la información proporcionada. Los únicos puntos de comparación documentados son el baseline del modelo base y el checkpoint de referencia humana del paper, ambos evaluados con la misma suite.

## Limitaciones y advertencias

- Es un adaptador LoRA, no un modelo completo: no funciona sin cargar Qwen/Qwen2.5-Math-7B-Instruct y respetar su licencia y términos.
- El rendimiento cae drásticamente en problemas de matemáticas de competición de alto nivel: 12,22 % en AIME 2024-2026, 41,33 % en Olympiad y 33,46 % en Minerva. No es fiable para matemáticas avanzadas sin verificación.
- El modelo está entrenado y etiquetado solo en inglés; el rendimiento en otros idiomas no está evaluado.
- La model card advierte de que las puntuaciones describen la suite de evaluación reportada y no garantizan fiabilidad en entradas arbitrarias; las salidas pueden ser incorrectas o sesgadas.
- Las comparaciones del paper pueden implicar modelos base distintos, por lo que las cifras no son estrictamente equivalentes.
- La selección del checkpoint fue por validación, no por test; aun así, el margen sobre el baseline (53,45 % frente a 52,10 %) es de 1,35 puntos, dentro del ruido razonable de suites pequeñas.
- El repositorio excluye el estado del optimizador y los logs internos de ejecución; solo contiene pesos de inferencia, tokenizer/configuración y metadatos de evaluación.
- Uso previsto declarado: investigación sobre evolución autónoma de modelos. No hay validación de producción documentada.
- El número de descargas (35) y likes (0) indica un modelo muy reciente y poco adoptado; no hay evidencia comunitaria de estabilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Zesearch/Zevo-Math-L4
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Math-7B-Instruct
- Paper: https://arxiv.org/pdf/2612.22933
- Run público: https://console.zevoai.dev/runs/e0abbe99-8afd-4caa-b8bb-3d48f6a2ce78?from=public
- Colección Zevo: https://huggingface.co/collections/Zesearch/zevo-6b14a9ed6ba099b8ab318b5f
- Colección Math: https://huggingface.co/collections/Zesearch/zevo-math-6b14a9ed5aa894b8be7969f6
