# sanggusti/dev-gsm8k-jv-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1

## Resumen

`sanggusti/dev-gsm8k-jv-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1` es un checkpoint de investigación derivado de `Qwen/Qwen3.5-2B` mediante ajuste fino con preferencias (preference tuning) sobre el benchmark GSM8K en javanés (`jv`). Lo publica el usuario `sanggusti` como parte de un estudio sobre ajuste fino con preferencias en lenguas de bajos recursos ("native-preference-tuning study", configuración `s01a_language_medium`). El método empleado es DiscOpop, que combina DPO con una pérdida SFT adicional sobre la respuesta elegida (chosen) en cada par de preferencias.

El modelo se distribuye como adaptador LoRA (r=16, alpha=32, dropout=0,05) aplicado sobre el modelo base Qwen3.5-2B, con pesos en formato safetensors y licencia MIT. El repositorio ocupa 3,9 GB, lo que sugiere que incluye tanto el adaptador como artefactos adicionales o el propio modelo base en el árbol de ficheros. Su relevancia es metodológica: documenta un experimento reproducible de ajuste con preferencias para razonamiento matemático en javanés, una lengua con escasa cobertura en los modelos actuales.

Se trata explícitamente de un checkpoint de desarrollo (pilot/smoke run), no de un modelo listo para producción. La model card no registra los datos de entrenamiento ni los hiperparámetros completos más allá de la configuración del adaptador, y no ofrece referencia del modelo base en las evaluaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia Qwen3.5, tipo `qwen3_5_text`); el adaptador LoRA se aplica sobre las proyecciones de atención y MLP del modelo base |
| Parametros totales | No disponible (el recuento de parámetros del repositorio no está verificado; el modelo base es Qwen/Qwen3.5-2B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se indica safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | Javanés (`jv`) como idioma de entrenamiento; evaluación también en inglés (`en`). El modelo base Qwen3.5-2B es multilingüe, pero la ficha no detalla cobertura |
| Licencia | MIT |
| Formato de pesos | safetensors (adaptador LoRA sobre Qwen/Qwen3.5-2B) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-2B`, un transformer de la familia Qwen3.5 con módulos de atención y MLP estándar. Sobre él se entrena un adaptador LoRA con rango 16, alpha 32 y dropout 0,05, aplicado a doce módulos: `q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`, `out_proj`, `in_proj_qkv`, `in_proj_z`, `in_proj_a` e `in_proj_b`. La presencia de módulos `in_proj_*` indica que el modelo base incorpora componentes de tipo SSM o híbridos en su arquitectura, aunque la ficha no detalla su configuración.

El entrenamiento emplea el método DiscOpop, que combina la pérdida de DPO (Direct Preference Optimization) con una pérdida de SFT sobre la respuesta elegida de cada par de preferencias. El conjunto de datos de entrenamiento no está registrado en el repositorio para esta ejecución, y los hiperparámetros más allá de la configuración del adaptador tampoco se documentan. La evaluación se realiza con el scorer `numeric_match_locale` (coincidencia numérica con normalización local) sobre GSM8K en javanés e inglés, con intervalos de confianza de Wilson al 95 %.

## Capacidades

- Generación de texto en javanés e inglés, orientada a la resolución de problemas matemáticos de nivel escolar (GSM8K).
- Razonamiento aritmético de varios pasos, evaluado con coincidencia numérica de la respuesta final.
- Ajuste con preferencias (DPO + SFT sobre chosen) que, en principio, alinea las respuestas hacia formatos y soluciones preferidas.
- Soporte multilingüe heredado del modelo base Qwen3.5-2B, aunque no se documenta su alcance.
- No se documentan capacidades de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido (etiquetas think) en la información disponible.
- No se documenta soporte de cuantización ni formatos de despliegue alternativos.

## Casos de uso

- Investigación en ajuste fino con preferencias para lenguas de bajos recursos: el checkpoint sirve como punto de partida reproducible para comparar DPO puro frente a DiscOpop (DPO + SFT sobre chosen) en javanés, con métricas de coincidencia numérica ya definidas.
- Evaluación de razonamiento matemático multilingüe: permite medir la brecha entre javanés (0,2244 de precisión) e inglés (0,7817) sobre el mismo benchmark GSM8K y analizar el efecto del ajuste con preferencias en cada idioma.
- Desarrollo de tutores matemáticos en javanés: el modelo puede generar soluciones paso a paso a problemas aritméticos escolares, aunque su precisión actual (22,44 %) lo hace adecuado solo para prototipos y validación de pipelines.
- Generación de datos sintéticos de preferencias: al estar ajustado con DPO, puede usarse para producir pares de respuestas candidatas que alimenten estudios posteriores de alineamiento en javanés.
- Reproducción de experimentos: la model card enlaza la configuración de serie (`configs/series/s01a_language_medium.yaml`), los pines de datos (`data/dataset_revisions.json`) y el registro de experimentos (`docs/experiments.md`), lo que facilita replicar el entrenamiento en un entorno de investigación.
- Pruebas de integración con `transformers`: al ser un adaptador LoRA en safetensors sobre un modelo base estándar, se puede cargar con la librería `transformers` y el pipeline `text-generation` para validar flujos de carga y evaluación en CI.

## Benchmarks y rendimiento

| Eval | Condicion | Precision | n | Base | Delta | Datos de evaluacion |
|---|---|---|---|---|---|---|
| jv | dev eval (fuera de la matriz) | 0,2244 [0,203; 0,248] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |
| en | dev eval (fuera de la matriz) | 0,7817 [0,759; 0,803] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |

Los intervalos son de Wilson al 95 %. El scorer empleado es `numeric_match_locale` y la configuración de decodificación no está registrada. No hay referencia del modelo base disponible ("No base reference available (dev evals outside the matrix)"), por lo que no se puede calcular la mejora atribuible al ajuste. No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma directa. El modelo base es Qwen/Qwen3.5-2B; como referencia orientativa, un modelo de 2B parámetros en FP16 requiere aproximadamente 4-5 GB de VRAM, y en cuantización de 4 bits alrededor de 1,5-2 GB, pero estos valores no están confirmados en la ficha.
- GPU recomendadas: no disponibles en la información proporcionada. Por el tamaño del modelo base, cabría esperar ejecución en GPU de consumo (por ejemplo, RTX 3060/4060/4090) y en aceleradores de datacenter (A100, H100), pero no hay datos confirmados.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de 2B del modelo base, aunque no se documenta.
- Opciones de despliegue: `transformers` con el pipeline `text-generation` (única librería declarada). No se documentan soportes para vLLM, llama.cpp, Ollama ni TGI, ni formatos GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento GSM8K | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sanggusti/dev-gsm8k-jv-dpo-discopop-...-qwen35-2b-pref-r1 | No disponible (base 2B) | No disponible | jv 0,2244; en 0,7817 (numeric_match_locale, n=1319) | MIT | Hugging Face (68 descargas) |
| Qwen/Qwen3.5-2B (modelo base) | 2B (aprox.) | No disponible | No disponible en esta ficha | No disponible en esta ficha | Hugging Face |
| Alternativas de ajuste con preferencias en lenguas de bajos recursos | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos suficientes en la información proporcionada para establecer una comparativa cuantitativa con modelos alternativos de la misma categoría. La única referencia directa es el propio modelo base Qwen/Qwen3.5-2B, para el que no se aportan resultados de evaluación en esta ficha.

## Limitaciones y advertencias

- Checkpoint de desarrollo (pilot/smoke run): la model card advierte explícitamente de que es un dev checkpoint y que los hiperparámetros más allá de la configuración del adaptador no están registrados.
- Datos de entrenamiento no registrados: no se documenta el conjunto de datos, su composición ni su volumen, lo que impide auditar sesgos o cobertura.
- Precisión baja en javanés: 0,2244 sobre GSM8K-jv frente a 0,7817 en inglés, una brecha de más de 55 puntos porcentuales que refleja la escasa cobertura del idioma.
- Sin referencia del modelo base: no se puede medir cuánto aporta el ajuste con preferencias frente al modelo sin ajustar.
- Riesgo de alucinación: como modelo de razonamiento matemático de 2B, puede producir pasos intermedios plausibles pero incorrectos; la métrica de coincidencia numérica no captura la calidad del razonamiento.
- Restricciones de licencia: MIT permite uso comercial, pero el modelo base Qwen/Qwen3.5-2B tiene su propia licencia que debe verificarse por separado antes de desplegar.
- No apto para producción: la combinación de precisión del 22,44 % en javanés, la ausencia de datos de entrenamiento y el carácter de checkpoint de desarrollo desaconsejan su uso en sistemas reales sin una evaluación adicional.
- Idiomas: solo se documenta javanés como idioma de entrenamiento y evaluación en inglés; el resto de idiomas del modelo base no está verificado.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/dev-gsm8k-jv-dpo-discopop-lr5e6-e3-s01a-qwen35-2b-pref-r1
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de evaluación GSM8K-jv: https://huggingface.co/datasets/sanggusti/gsm8k-jv (revisión `2b92d78b`)
- Dataset de evaluación GSM8K-en: https://huggingface.co/datasets/sanggusti/gsm8k-en (revisión `7b1298ef`)
- Repositorio de configuración y registro de experimentos: no disponible como URL; la model card referencia `configs/series/s01a_language_medium.yaml`, `data/dataset_revisions.json`, `logs/<series>/<benchmark>/<lang>/<condition>/` y `docs/experiments.md` (sección 3) dentro del espacio del autor en Hugging Face.
