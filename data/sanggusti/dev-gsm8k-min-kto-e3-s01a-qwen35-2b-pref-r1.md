# sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de investigación derivado de Qwen/Qwen3.5-2B mediante ajuste fino con KTO (Kahneman-Tversky Optimisation), una técnica de optimización de preferencias alineada con la de DPO pero diseñada para funcionar con señal binaria de "bueno/malo". Lo publica el usuario sanggusti dentro de un estudio de ajuste fino con preferencias nativas (`native-preference-tuning`) orientado a idiomas con pocos recursos, en este caso el minangkabau (código `min`), sobre datos GSM8K de aritmética escolar.

El modelo es un adaptador LoRA sobre la base Qwen3.5-2B, con rango 16 y alpha 32, aplicado a los módulos de proyección del transformer (atención y MLP). Su peculiaridad es que combina un benchmark de razonamiento matemático (GSM8K) con un idioma de bajos recursos: la evaluación reporta 27,8% de acierto en minangkabau frente a 79,8% en inglés sobre el mismo conjunto de 1319 ejemplos, lo que evidencia una brecha lingüística fuerte y lo convierte en un artefacto útil para estudiar el efecto del ajuste de preferencias en lenguas de bajos recursos.

Es relevante ahora porque documenta, con intervalos de confianza Wilson al 95% y trazabilidad de revisiones de datos, una línea de trabajo reproducible en la que el ajuste de preferencias se aplica explícitamente a la capa lingüística en lugar de solo a la tarea. Su uso recomendado es de investigación, no de producción.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer text-only `qwen3_5_text` (base Qwen/Qwen3.5-2B) con adaptador LoRA |
| Parametros totales | no disponible (el recuento no está verificado; el repo ocupa 3,9 GB) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se publican variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | minangkabau (`min`); la model card solo declara ese idioma |
| Licencia | MIT |
| Formato de pesos | safetensors (librería `transformers`) |

Configuración del adaptador LoRA declarada: `lora_r` = 16, `lora_alpha` = 32, `lora_dropout` = 0,05. Módulos objetivo: `up_proj`, `down_proj`, `gate_proj`, `q_proj`, `k_proj`, `v_proj`, `o_proj`, `in_proj_a`, `in_proj_b`, `in_proj_qkv`, `in_proj_z`, `out_proj`.

## Arquitectura y entrenamiento

Se trata de un checkpoint de ajuste fino con preferencias sobre Qwen/Qwen3.5-2B, un transformer de solo texto de la familia Qwen3.5 en su variante de 2 000 millones de parámetros. La técnica empleada es KTO, publicada como alternativa a DPO en la que cada ejemplo se etiqueta individualmente como deseable o indeseable en lugar de requerir pares emparejados, algo especialmente práctico en conjuntos de pocos recursos donde construir pares de preferencia es costoso.

El entrenamiento se enmarca en la configuración de serie `s01a_language_medium` de un estudio de ajuste de preferencias nativas. La model card indica que los datos de entrenamiento no están registrados en el repositorio para esta ejecución y que no se anotan hiperparámetros más allá de la configuración del adaptador, por lo que se desconoce el número de tokens, la composición del dataset y si hubo etapas previas de SFT o RLHF. Las revisiones de datos fijadas se documentan en `data/dataset_revisions.json` y el registro de experimentos en `docs/experiments.md` (sección 3). El checkpoint se identifica explícitamente como de desarrollo (`dev`), de una ejecución piloto o de prueba de humo.

## Capacidades

- Generación de texto en minangkabau y, por herencia de la base, en los idiomas cubiertos por Qwen3.5 (aunque no se documentan).
- Razonamiento aritmético de problemas de nivel escolar (GSM8K): el checkpoint se entrena y evalúa específicamente sobre esa tarea.
- Conversacional: el tag `conversational` está presente en el repositorio.
- Ajuste de preferencias simplificado: la señal de entrenamiento es binaria por ejemplo, no por par.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible.
- Capacidades de visión o audio: no disponibles (la arquitectura es de solo texto, `qwen3_5_text`).

## Casos de uso

- Investigación sobre lenguas de bajos recursos: el checkpoint permite medir cuantitativamente cuánto ayuda el ajuste de preferencias KTO a un modelo de 2B en minangkabau, comparando el 0,2782 de acierto frente al 0,7976 en inglés sobre el mismo conjunto.
- Reproducción de estudios de alineamiento: se puede usar como punto de partida para replicar las series `s01a_language_medium` con otros idiomas o métodos (DPO, ORPO) y comparar curvas de aprendizaje.
- Evaluación de brechas lingüísticas en benchmarks numéricos: sirve para cuantificar el deterioro del razonamiento aritmético cuando el enunciado pasa de inglés a una lengua con pocos recursos.
- Base para experimentos de curricula de entrenamiento: al tener el adaptador separado y rango bajo (16), se puede fusionar, conmutar o continuar `trainer` con nuevos conjuntos de preferencias sin reentrenar la base.
- Estudio de técnicas de optimización con señal binaria: útil para quien quiera comparar KTO frente a DPO en un escenario concreto y con métricas reproducibles (scorer `numeric_match_locale`, intervalos Wilson al 95%).
- Aplicación en entornos de despliegue de baja latencia: al partir de Qwen3.5-2B, cabe en hardware de consumo y puede servir para validar pipelines de inferencia en servidor antes de escalar a los checkpoints finales del estudio.
- Documentación metodológica de un ajuste LoRA sobre modelos Qwen3.5, con lista explícita de módulos objetivo, útil para plantillas de entrenamiento propias.

## Benchmarks y rendimiento

El evaluador principal es `numeric_match_locale`, con intervalos de confianza Wilson al 95%. No hay referencia disponible de la base (evaluaciones de desarrollo fuera de la matriz de comparación).

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| min | dev eval (fuera de la matriz) | 0,2782 [0,255, 0,303] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| en | dev eval (fuera de la matriz) | 0,7976 [0,775, 0,818] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

No se han publicado resultados de MMLU, HumanEval ni otros benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; depende de si se despliega el adaptador LoRA sobre la base Qwen3.5-2B (debe cargarse la base) o los pesos completos del repo de 3,9 GB.
- GPU recomendadas: no especificadas por el autor. La base de 2B es de tamaño moderado, pero el repo no incluye requisitos de hardware.
- GPU de consumo: no confirmado; la escala de 2B suele ser viable en elementos como RTX 4090 con cuantización, pero no hay datos de la publicación que lo acrediten.
- Opciones de despliegue: la librería declarada es `transformers` y el repo es compatible con Inference Endpoints (`endpoints_compatible`). No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1` | no verificado (base 2B) | no disponible | 0,2782 (min) / 0,7976 (en), dev | MIT | Hugging Face |
| Qwen/Qwen3.5-2B (base) | 2B (según nombre) | no disponible | no disponible | no disponible en la información | Hugging Face |
| Alternativas de 2B: no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos comparativos fiables de otros modelos en la información proporcionada; la única referencia directa es la base Qwen/Qwen3.5-2B, cuyo rendimiento en este conjunto no está publicado en el repositorio.

## Limitaciones y advertencias

- Checkpoint de desarrollo (ejecución piloto o de prueba de humo): resultados extremadamente inestables, con intervalos de confianza Wilson que abarcan ~5 puntos porcentuales (0,255–0,303) en minangkabau.
- No se registran los datos de entrenamiento; no se puede auditar la composición ni el tamaño del conjunto.
- No se anotan hiperparámetros más allá de la configuración del adaptador (sin pasos, tasas de aprendizaje, épocas).
- Brecha lingüística muy marcada: 0,2782 en minangkabau frente a 0,7976 en inglés, aproximadamente la mitad del rendimiento. No se debe asumir capacidad multilingüe general.
- Riesgo de alucinación: sin evaluaciones de fidelidad pública; el scorer numeric_match_locale mide coincidencia numérica, no consistencia semántica ni confianza del modelo.
- Sin referencia de la base en la degradación medida: no se puede atribuir el delta al ajuste de preferencias.
- Licencia MIT: permite uso comercial, pero el modelo declara fines de investigación y su autor no ofrece garantías de calidad para producción.
- No se documentan riesgos de sesgo, pruebas de seguridad ni pares de preferencia dañinos que hayan pasado los datos.
- Tamaño de repo de 3,9 GB y pesos safetensors sin cuantizar: puede ser costoso en memoria para entornos de despliegue con límites.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-min-kto-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Conjunto de datos de evaluación (min): https://huggingface.co/datasets/sanggusti/gsm8k-min
- Conjunto de datos de evaluación (en): https://huggingface.co/datasets/sanggusti/gsm8k-en
- Papers, blogs, repositorios y demos adicionales: no disponibles en la información proporcionada
