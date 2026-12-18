# ninachaubal/mvm-theta3b

## Resumen

`ninachaubal/mvm-theta3b` es el checkpoint unificado de Model Vending Machine (`mvm`), un prototipo de investigación experimental que genera pesos neuronales directamente a partir de una especificación en lenguaje natural o un prompt de una línea, sin necesidad de un conjunto de datos de entrenamiento externo. Lo desarrolla el usuario `ninachaubal` y se apoya en el modelo de espacio de pesos `weightspacelabs/theta-3B` y en el codificador de especificaciones de contexto largo `google/embeddinggemma-2` (8.192 tokens en un único forward pass nativo).

El sistema combina un `LapeFlowTransformer` con una cabeza `LatentEvalHead` y sintetiza directorios estándar de `transformers` o `peft` que se cargan sin instalar `mvm` y con `trust_remote_code=False`. Cubre tres familias: modelos de lenguaje causales de clase 1B (Llama-3.2-1B, Gemma-3-1B, Qwen3-0.6B, OLMo-2-1B), clasificadores de visión, texto y audio (ViT-Base, ModernBERT-Base, Whisper-Small) y adaptadores LoRA de rango arbitrario para modelos de hasta 26,4B-35B.

Es relevante ahora porque propone un enfoque alternativo al ajuste fino clásico: en lugar de entrenar con datos, sintetiza pesos en el espacio latente mediante flow matching rectificado, con selección de arquitectura automática en menos de 50 ms y bucle de evaluación cerrado. El repositorio ocupa 2,4 GB y se distribuye bajo licencia MIT.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `LapeFlowTransformer` + `LatentEvalHead` (generador de pesos en espacio latente con rectified flow / flow matching) |
| Parámetros totales | No disponible para el generador; los modelos vendidos van de 0,60B a 1,48B en la familia LLM |
| Parámetros activos | No disponible (no es MoE) |
| Longitud de contexto | 8.192 tokens para la especificación de entrada (`google/embeddinggemma-2`); 8.192 tokens en los clasificadores ModernBERT-Base sintetizados |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | Directorios estándar de Hugging Face `transformers` y `peft` (safetensors); el repo ocupa 2,4 GB |

## Arquitectura y entrenamiento

El núcleo es un `LapeFlowTransformer` acoplado a una cabeza `LatentEvalHead`, entrenado sobre 71 ajustes finos "wild" de clase 1B perfilados en 7 ejes, repartidos entre Llama-3.2-1B (1,24B), Gemma-3-1B (1,00B), Qwen3-0.6B (0,60B) y OLMo-2-1B (1,48B). La generación de pesos emplea flow matching rectificado sobre el espacio latente de `theta-3B`, con una modalidad `--pure-flow` de flujo latente puro de 0 pasos y una modalidad `--optimize-for` de guiado ODE por gradiente para dirigir el muestreo hacia dominios concretos (por ejemplo, código o matemáticas).

Entre las innovaciones técnicas destacadas están la selección automática de tronco (`--arch auto`) en menos de 50 ms, el deslizamiento continuo de profundidad mediante bloques repetidores (`--layers`) con partición recursiva de capas intersticiales, la ampliación de ancho oculto (`--hidden-size`) mediante cortes mutuamente ortogonales rotados con Haar de $P_\perp$ ($P_{\text{iso}}^\top P_k = 0$, $P_j^\top P_k = 0$) que llevan Llama de 1,24B a 1,85B y 2,58B y OLMo-2 de 1,48B a 2,19B y 3,03B, la absorción recursiva de documentos de referencia (`--docs`) sin ejemplos Q/A en la especificación, y la compresión de ancho preservando el 100 % de las cabezas de atención preentrenadas mediante `head_dim` desacoplado y empaquetado residual progresivo por etapas de bloque. El bucle de evaluación cerrado (`--eval`, `--candidates N`, `--json`) ordena N candidatos sobre `val` y audita una sola vez sobre `test` bloqueado, generando `eval_report.json`. La compilación de LoRA (`--lora`) produce adaptadores PEFT de rango r destilados de la especificación para LLMs de hasta 26,4B-35B en una única GPU de menos de 36 GiB.

## Capacidades

- Generación de modelos de lenguaje causales de clase 1B (`AutoModelForCausalLM`) en cuatro familias: Llama, Gemma, Qwen y OLMo.
- Enrutado automático de arquitectura (`--arch auto`) con selección de tronco en menos de 50 ms.
- Guiado por dominio (`--optimize-for`) hacia código, matemáticas y tool calling mediante ODE guiado por gradiente.
- Síntesis de clasificadores sin solapamiento de roster en visión (ViT-Base 224×224, 85,8M), texto (ModernBERT-Base de 8.192 de contexto, 149,6M) y audio (Whisper-Small a 16 kHz, 88,4M) con listas de clases arbitrarias de tamaño K (`--labels`).
- Deslizamiento de profundidad (`--layers`) y ampliación o compresión de ancho oculto (`--hidden-size`) sobre el espacio latente de `theta-3B`.
- Absorción recursiva de documentación de referencia (`--docs`) sin ejemplos Q/A en la especificación.
- Compilación de adaptadores LoRA PEFT de rango arbitrario (`--lora`) para cualquier CausalLM de Hugging Face.
- Bucle de evaluación cerrado con ranking de candidatos sobre `val` y auditoría única sobre `test` bloqueado.
- Carga de los artefactos generados en `transformers` estándar con `trust_remote_code=False` y `USE_HUB_KERNELS=0`.

## Casos de uso

- Prototipado rápido de modelos de dominio: a partir de un `spec.md` de hasta 8.192 tokens se sintetiza un CausalLM de clase 1B ajustado al dominio sin recolectar ni etiquetar datos, lo que permite validar una hipótesis de producto en minutos en lugar de semanas.
- Generación de clasificadores de visión con clases a medida: con `--arch vit --labels "airplane,ship,truck"` se obtiene un ViT-Base de 85,8M para clasificación aérea y marítima sin conjunto de entrenamiento, útil en prototipos de inspección industrial o teledetección.
- Clasificación de texto de contexto largo: el ModernBERT-Base sintetizado admite 8.192 tokens, adecuado para enrutado de documentos legales, triaje de incidencias o categorización de contratos completos en una sola pasada.
- Clasificación de audio a 16 kHz: el Whisper-Small sintetizado permite etiquetar segmentos de audio con clases arbitrarias para moderación de contenido o monitorización de llamadas.
- Ajuste eficiente de LLMs grandes mediante AutoLoRA: `--lora --base-model ... --lora-rank 4` compila un adaptador PEFT sin datos para modelos de hasta 26,4B-35B en una GPU de menos de 36 GiB, lo que rebaja el coste de personalización en producción.
- Selección de arquitectura en pipelines de evaluación: `--eval --candidates 3 --json` permite comparar tres candidatos generados y elegir el mejor sobre `val` con auditoría única sobre `test`, integrándose en un flujo de CI para decidir qué checkpoint promocionar.
- Investigación en espacio de pesos: el deslizamiento de profundidad y la ampliación ortogonal de ancho permiten estudiar cómo varía el rendimiento al escalar un modelo sin reentrenar, como banco de pruebas para hipótesis de scaling.

## Benchmarks y rendimiento

Resultados publicados en la model card para `v0.7.0` sobre `split="test"` bloqueado (`zero_shot_report_v7.json`):

| Familia / configuración | Cargador / flags | Parámetros | Resultado en `test` | Manifold $R^2$ |
|---|---|---|---|---|
| `--arch auto` (enrutado) | `AutoModelForCausalLM` | 0,60B - 1,48B | Código → `gemma` ($R^2 = 0{,}930$); matemáticas y tool calling → `qwen` ($R^2 = 0{,}973$) | 0,930 - 0,973 |
| `qwen_0p6b` | `AutoModelForCausalLM` | 0,60B | 47,22 % MBPP; 35,00 % GSM8K (`####`); 64,29 % (métrica no especificada en el extracto) | No disponible |

No se han publicado en la información disponible resultados completos de benchmarks para el resto de familias (Llama, Gemma, OLMo), para los clasificadores ViT, ModernBERT y Whisper, ni comparativas numéricas frente a modelos de referencia.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita. Como referencia, los CausalLM vendidos de 0,60B a 1,48B en `bfloat16` requieren aproximadamente entre 1,2 y 3 GB de pesos, más overhead de activaciones y KV cache; los modelos ampliados por `--hidden-size` llegan a 1,85B-2,58B (Llama) y 2,19B-3,03B (OLMo-2), con un consumo proporcionalmente mayor.
- GPU recomendadas: no se especifican modelos concretos. La compilación de AutoLoRA para LLMs de 26,4B-35B se declara viable en una única GPU de menos de 36 GiB.
- GPU de consumo: no disponible. Los modelos de 0,60B-1,48B en `bfloat16` o cuantizados caben previsiblemente en GPUs de consumo de 8-16 GB, pero la información proporcionada no lo confirma.
- Opciones de despliegue: los artefactos generados son directorios estándar de `transformers` (`trust_remote_code=False`, `USE_HUB_KERNELS=0`) y `peft`, por lo que son compatibles con el ecosistema habitual (vLLM, TGI, llama.cpp, Ollama) siempre que la arquitectura subyacente esté soportada; la información no detalla compatibilidad verificada con cada uno.
- Latencia y throughput: no disponible. Solo se indica que la selección de tronco `--arch auto` tarda menos de 50 ms.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `ninachaubal/mvm-theta3b` | Generador; salidas de 0,60B a 1,48B (hasta 3,03B ampliado) | 8.192 tokens de especificación | Generación de pesos por flow matching en espacio latente | MIT | Hugging Face y GitHub |
| `weightspacelabs/theta-3B` | No disponible | No disponible | Modelo base de espacio de pesos sobre el que se construye `mvm` | No disponible | Hugging Face |
| `google/embeddinggemma-2` | No disponible | 8.192 tokens | Codificador de especificaciones de contexto largo | No disponible | Hugging Face |

La información disponible no permite establecer una comparativa de rendimiento frente a alternativas de la misma categoría (generadores de pesos o modelos de 1B ajustados de forma convencional), ya que no se han publicado resultados comparativos.

## Limitaciones y advertencias

- Es un prototipo de investigación experimental: el autor advierte de interfaces en evolución, asperezas y cambios activos entre versiones (`v0.3` a `v0.7.0`).
- No se han publicado datos sobre sesgos del modelo generador ni de los artefactos sintetizados.
- Riesgo de alucinación: no evaluado en la información disponible; los modelos sintetizados no han pasado por un proceso de alineación documentado.
- Idiomas soportados: no disponibles; no hay garantía de cobertura multilingüe más allá de la de los modelos base.
- Dependencia de modelos base de terceros (`weightspacelabs/theta-3B` y `google/embeddinggemma-2`) cuyas licencias no se detallan en la información proporcionada; la licencia MIT del checkpoint no cubre necesariamente los derechos sobre los modelos base.
- Los modelos vendidos heredan las limitaciones de sus arquitecturas de destino (Llama-3.2-1B, Gemma-3-1B, Qwen3-0.6B, OLMo-2-1B), incluidas sus licencias respectivas, que no se especifican aquí.
- El rendimiento en `test` bloqueado solo está publicado para `qwen_0p6b` y para el enrutado `--arch auto`; el resto de configuraciones carece de métricas verificables.
- El repositorio ocupa 2,4 GB y requiere instalar el paquete `mvm` desde GitHub para la generación, aunque los artefactos resultantes se cargan sin él.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ninachaubal/mvm-theta3b
- Repositorio de código y CLI: https://github.com/ninachaubal/mvm
- Recetas y changelog: https://github.com/ninachaubal/mvm/blob/main/RECIPES.md
- Changelog: https://github.com/ninachaubal/mvm/blob/main/CHANGELOG.md
- Modelo base de espacio de pesos: https://huggingface.co/weightspacelabs/theta-3B
- Codificador de especificaciones: https://huggingface.co/google/embeddinggemma-2
