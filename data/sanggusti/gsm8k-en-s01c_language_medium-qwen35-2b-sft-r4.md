# sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r4

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r4` es un checkpoint de ajuste fino supervisado (SFT) con LoRA sobre el modelo base `Qwen/Qwen3.5-2B`, desarrollado por el usuario sanggusti dentro de un estudio de "native-preference-tuning" (configuración `s01c_language_medium`, semilla 44). El modelo está especializado en la resolución de problemas aritméticos del conjunto GSM8K, entrenado exclusivamente con datos en inglés (`sanggusti/gsm8k-en-rft`, 914 filas) y evaluado tanto en inglés como en varios idiomas de Indonesia (bjn, id, jv, min, su) para medir transferencia multilingüe.

El interés principal del checkpoint no es su rendimiento bruto, sino su valor como artefacto de investigación: documenta con intervalos de confianza Wilson y comparaciones frente al modelo base cómo un ajuste fino pequeño (LoRA de rango 16) sobre datos en inglés afecta al razonamiento matemático en idiomas de bajos recursos. La arquitectura subyacente es la del modelo `qwen3_5_text` de Qwen, con pesos en formato safetensors y un tamaño de repositorio de 3,9 GB.

Se trata de un modelo de investigación, no de un modelo listo para producción: la model card lo declara explícitamente como "research artifact" y no proporciona información sobre licencia en la ficha de Hugging Face más allá de la etiqueta `mit` en el frontmatter del README.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia `qwen3_5_text`, según tags del repo) |
| Parametros totales | No disponible (el nombre sugiere base de 2B, recuento sin verificar) |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantización GGUF no publicada) |
| Idiomas soportados | Inglés para entrenamiento; evaluado en bjn, id, jv, min, su y en inglés |
| Licencia | MIT (según frontmatter del README); campo de licencia no disponible en la ficha de HF |
| Formato de pesos | safetensors (librería transformers) |
| Tamaño del repositorio | 3,9 GB |
| Método de ajuste | SFT con LoRA (r=16, alpha=32, dropout=0,05, all-linear) |
| Semilla | 44 |

## Arquitectura y entrenamiento

El checkpoint se construye sobre `Qwen/Qwen3.5-2B` mediante ajuste fino supervisado con LoRA. Los módulos objetivo del adaptador son `down_proj`, `k_proj`, `in_proj_b`, `gate_proj`, `in_proj_a`, `in_proj_qkv`, `in_proj_z`, `o_proj`, `up_proj`, `v_proj`, `out_proj` y `q_proj`, lo que indica que el adaptador se aplica sobre las proyecciones lineales de atención y MLP del transformer. Los hiperparámetros documentados son: batch size 4, learning rate 2e-4 con scheduler coseno (0,5 ciclos), warmup ratio 0,03, 3 épocas, weight decay 0,0, max grad norm 1,0 y `train_on_inputs=True`.

El conjunto de entrenamiento es `sanggusti/gsm8k-en-rft` (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con 914 filas y cobertura 0,914. No se documenta el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del propio SFT. El estudio se enmarca en una línea de "native-preference-tuning" con configuraciones de serie (`s01c_language_medium`), pero la model card no detalla innovaciones técnicas adicionales como decodificación especulativa o atención lineal.

## Capacidades

- Generación de texto y razonamiento aritmético orientado a problemas de tipo GSM8K (problemas verbales de matemáticas de nivel escolar).
- Resolución de problemas matemáticos de varios pasos con respuesta numérica final, evaluada mediante el scorer `numeric_match_locale`.
- Transferencia multilingüe parcial: el modelo fue entrenado solo en inglés pero se evalúa en bjn, id, jv, min y su, mostrando mejoras moderadas frente al base en esos idiomas.
- Decodificación determinista soportada (evaluación a temperatura 0,0, máximo 2048 tokens).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think) en la información disponible.
- Capacidades multilingües: limitadas a las lenguas evaluadas; no hay declaración formal de idiomas soportados más allá de `en` en el frontmatter.

## Casos de uso

- Investigación sobre transferencia multilingüe en razonamiento matemático: usar el checkpoint como punto de comparación frente al base `Qwen/Qwen3.5-2B` en los splits `gsm8k-en`, `gsm8k-id`, `gsm8k-jv`, `gsm8k-min`, `gsm8k-su` y `gsm8k-bjn`, replicando la evaluación con `numeric_match_locale` y temperatura 0,0.
- Estudio de ajuste fino de bajo coste: servir como referencia reproducible (semilla 44, hiperparámetros documentados) para experimentos de LoRA con r=16 sobre modelos de ~2B en tareas de aritmética.
- Evaluación de "round-trip" multilingüe: emplear los splits `*-rt` para medir si el modelo mantiene la coherencia cuando el problema se reformula entre idiomas.
- Prototipado educativo de resolución de problemas GSM8K en inglés: el modelo alcanza 0,7968 de exactitud en el split nativo en inglés, adecuado para demos internas de razonamiento matemático paso a paso.
- Análisis de sesgo lingüístico: comparar las deltas por idioma (por ejemplo +4,25 en jv frente a +0,61 en en) para estudiar cómo el ajuste en inglés afecta de forma desigual a lenguas de bajos recursos.
- Benchmark interno de pipelines de evaluación: integrar el checkpoint en un arnés de evaluación con `transformers` para validar métricas de exactitud numérica con intervalos Wilson.

## Benchmarks y rendimiento

Evaluación con scorer `numeric_match_locale`, temperatura 0,0, máximo 2048 tokens, intervalos Wilson al 95 %, n=1319 en todos los splits. Delta = checkpoint menos base en puntos de exactitud.

| Eval | Condición | Exactitud | Base | Delta |
|---|---|---|---|---|
| bjn | ancla inglesa | 0,3730 [0,347; 0,399] | 0,3450 | +2,81 |
| bjn (rt) | round-trip | 0,6452 [0,619; 0,671] | no disponible | no disponible |
| en | nativo | 0,7968 [0,774; 0,818] | 0,7908 | +0,61 |
| en (pro1) | nativo, re-instanciación pro1 | 0,7582 [0,734; 0,780] | 0,7460 | +1,21 |
| id | ancla inglesa | 0,7036 [0,678; 0,728] | 0,6619 | +4,17 |
| id (rt) | round-trip | 0,7362 [0,712; 0,759] | no disponible | no disponible |
| jv | ancla inglesa | 0,2775 [0,254; 0,302] | 0,2350 | +4,25 |
| jv (rt) | round-trip | 0,6914 [0,666; 0,716] | no disponible | no disponible |
| min | ancla inglesa | 0,2980 [0,274; 0,323] | 0,2775 | +2,05 |
| min (rt) | round-trip | 0,6406 [0,614; 0,666] | no disponible | no disponible |
| su | ancla inglesa | 0,2782 [0,255; 0,303] | 0,2441 | +3,41 |
| su (rt) | round-trip | 0,6854 [0,660; 0,710] | no disponible | no disponible |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El repositorio ocupa 3,9 GB en safetensors; el tamaño del modelo base no está confirmado en la información proporcionada, por lo que no se infiere VRAM a partir del recuento de parámetros.
- GPU recomendadas: no disponible. Al tratarse de un modelo de la familia 2B, cabría esperar ejecución en GPU de consumo, pero no hay datos verificados en la ficha.
- Cabe en GPU de consumo: no confirmado en la información disponible.
- Opciones de despliegue: `transformers` (librería declarada en la ficha). No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K en | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este checkpoint (LoRA SFT sobre Qwen3.5-2B) | ~2B (sin verificar) | no disponible | 0,7968 (split nativo) | MIT (frontmatter) | Hugging Face, 82 descargas |
| `Qwen/Qwen3.5-2B` (base) | ~2B (sin verificar) | no disponible | 0,7908 (mismo split) | no disponible en la ficha | Hugging Face |
| Otros checkpoints de la serie `s01c_language_medium` | ~2B (sin verificar) | no disponible | no disponible | no disponible | Hugging Face (autor sanggusti) |

No se dispone de datos verificados de modelos comparables de otros autores en la información proporcionada.

## Limitaciones y advertencias

- Artefacto de investigación: la model card lo declara explícitamente como "research artifact"; no está validado para producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de tasas de alucinación; en tareas aritméticas el scorer solo mide coincidencia numérica final.
- Rendimiento bajo en idiomas de bajos recursos: exactitudes de 0,2775 (jv), 0,2782 (su), 0,2980 (min) y 0,3730 (bjn) en el ancla inglesa, muy por debajo del 0,7968 en inglés.
- Mejora marginal en el idioma de entrenamiento: delta de +0,61 puntos en `en` nativo, dentro o cerca del margen de los intervalos Wilson.
- Contexto máximo no documentado: no se especifica la longitud de contexto soportada, lo que impide planificar cargas de trabajo con secuencias largas.
- Licencia: el frontmatter del README indica MIT, pero el campo de licencia de la ficha de Hugging Face figura como no disponible; conviene verificar antes de uso comercial.
- Idiomas: solo `en` está declarado en el frontmatter; las evaluaciones en bjn, id, jv, min y su son de transferencia, no de soporte garantizado.
- Adaptador LoRA: el repositorio contiene un checkpoint ajustado con LoRA; no se documenta si los pesos están fusionados o si requieren cargar el adaptador sobre el base.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-qwen35-2b-sft-r4
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft
- Splits de evaluación: `sanggusti/gsm8k-en`, `sanggusti/gsm8k-en-pro1`, `sanggusti/gsm8k-bjn`, `sanggusti/gsm8k-bjn-rt`, `sanggusti/gsm8k-id`, `sanggusti/gsm8k-id-rt`, `sanggusti/gsm8k-jv`, `sanggusti/gsm8k-jv-rt`, `sanggusti/gsm8k-min`, `sanggusti/gsm8k-min-rt`, `sanggusti/gsm8k-su`, `sanggusti/gsm8k-su-rt` (repositorios de datasets en Hugging Face del mismo autor).
