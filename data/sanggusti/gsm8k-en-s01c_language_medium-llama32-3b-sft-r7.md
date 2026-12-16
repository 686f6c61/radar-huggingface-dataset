# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r7

## Resumen

`sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r7` es un checkpoint de ajuste fino supervisado (SFT) mediante LoRA sobre el modelo base `meta-llama/Llama-3.2-3B-Instruct`. Lo publica el usuario `sanggusti` como parte de un estudio de investigación sobre ajuste por preferencias nativo (denominado "native-preference-tuning"), en concreto la configuración `s01c_language_medium` con semilla 77. El objetivo del ajuste es mejorar el rendimiento en razonamiento aritmético de varios pasos evaluado con el conjunto de datos GSM8K.

El modelo se ha entrenado con el dataset `sanggusti/gsm8k-en-rft` (914 filas, revisión fijada) durante 3 épocas, con LoRA de rango 16 sobre todos los módulos lineales. La evaluación principal reportada por el autor es una precisión de 0,7612 (intervalo de confianza de Wilson al 95 %: [0,737, 0,783]) sobre 1319 ejemplos del conjunto `gsm8k-en`, con decodificación greedy (temperatura 0,0) y un máximo de 2048 tokens generados.

Es relevante como artefacto de investigación reproducible: documenta hiperparámetros, revisiones exactas de datasets y resultados de evaluación multilingüe (inglés, indonesio, javanés, minangkabau y sundanés) con el mismo modelo, lo que permite estudiar la transferencia cross-lingüe de un ajuste realizado únicamente en inglés. No obstante, se trata de un checkpoint de investigación, no de un modelo listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2, derivado de `meta-llama/Llama-3.2-3B-Instruct`) |
| Parametros totales | No disponible de forma verificada (el recuento de parámetros del repo no está verificado; el nombre del checkpoint indica 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la información proporcionada (heredada del modelo base Llama 3.2 3B Instruct) |
| Tipos de cuantizacion | No disponible en la información proporcionada (los pesos se distribuyen en safetensors; no se documentan cuantizaciones) |
| Idiomas soportados | Inglés declarado en la model card (`language: [en]`); el ajuste se realizó solo en inglés, aunque se evalúa en indonesio, javanés, minangkabau y sundanés |
| Licencia | MIT (según la model card), sujeta además a la licencia del modelo base Llama 3.2 |
| Formato de pesos | safetensors (librería `transformers`); tamaño del repo 6,5 GB |

## Arquitectura y entrenamiento

El checkpoint parte de `meta-llama/Llama-3.2-3B-Instruct`, un transformer decoder-only de la familia Llama 3.2. Sobre él se aplicó un ajuste fino supervisado con LoRA (rango 16, alpha 32, dropout 0,05) sobre todos los módulos lineales (`q_proj`, `k_proj`, `v_proj`, `o_proj`, `gate_proj`, `up_proj`, `down_proj`). El entrenamiento usó el dataset `sanggusti/gsm8k-en-rft` (914 filas, revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`), con `batch_size` 4, `learning_rate` 2e-4, scheduler coseno con 0,5 ciclos, `warmup_ratio` 0,03, `max_grad_norm` 1,0, `weight_decay` 0,0 y 3 épocas. Se activó `train_on_inputs=True`.

El método se etiqueta como "RFT-SFT (LoRA)" dentro de un estudio de "native-preference-tuning" con configuración `s01c_language_medium`. La model card no detalla la composición completa del dataset ni si hubo etapas adicionales de RLHF o DPO más allá del SFT con LoRA. Tampoco se documentan innovaciones técnicas específicas (decodificación especulativa, atención lineal, etc.) más allá del propio procedimiento de ajuste LoRA.

## Capacidades

- Generación de texto y razonamiento aritmético de varios pasos, orientado específicamente a problemas tipo GSM8K.
- Resolución de problemas matemáticos de nivel escolar en inglés (precisión reportada de 0,7612 sobre 1319 ejemplos).
- Capacidad multilingüe limitada y no entrenada explícitamente: el autor evalúa el mismo checkpoint en indonesio (0,5936), javanés (0,2274), minangkabau (0,2517) y sundanés (0,2411), con caídas acusadas respecto al inglés.
- Hereda las capacidades conversacionales e instructivas del modelo base Llama 3.2 3B Instruct (seguimiento de instrucciones, generación de código básico, etc.), aunque no se documentan evaluaciones específicas de esas capacidades en este checkpoint.
- Soporte de tool calling y function calling: no documentado en la información proporcionada (depende del modelo base, no verificado aquí).
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente; el ajuste se centra en razonamiento aritmético de un solo turno.
- Modo "thinking" o etiquetas think: no documentado.
- Capacidades de visión o audio: no disponibles (el modelo base Llama 3.2 3B Instruct es solo texto).

## Casos de uso

- Investigación reproducible sobre ajuste LoRA en dominios matemáticos: el checkpoint incluye hiperparámetros, revisiones de datasets y resultados de evaluación con intervalos de Wilson, lo que permite replicar o comparar experimentos de SFT sobre Llama 3.2 3B.
- Estudio de transferencia cross-lingüe: al evaluar el mismo modelo ajustado solo en inglés sobre indonesio, javanés, minangkabau y sundanés, sirve para analizar cuánto conocimiento matemático transfiere un ajuste monolingüe a lenguas de bajos recursos.
- Evaluación de métodos de preferencia/RFT frente a SFT estándar: el checkpoint es un punto de comparación dentro de la serie `s01c_language_medium`, útil para medir el efecto del método de ajuste sobre GSM8K.
- Prototipado de asistentes matemáticos en inglés para entornos de investigación: con 0,76 de precisión en GSM8K, puede usarse como baseline en pipelines de evaluación de razonamiento aritmético antes de escalar a modelos mayores.
- Generación de datos sintéticos de razonamiento matemático: el modelo puede producir cadenas de razonamiento para problemas escolares que luego se filtran y validan, siempre con supervisión humana por el riesgo de alucinación.
- Docencia y demostraciones sobre fine-tuning con LoRA: el tamaño de 3B y el formato safetensors estándar facilitan su carga en `transformers` para talleres y cursos sobre ajuste eficiente de parámetros.
- Análisis de sesgos lingüísticos en modelos ajustados: la brecha entre inglés (0,76) y javanés (0,23) lo convierte en un caso de estudio para medir degradación multilingüe tras un ajuste monolingüe.

## Benchmarks y rendimiento

Resultados reportados por el autor con el scorer `numeric_match_locale`, decodificación a temperatura 0,0, máximo 2048 tokens e intervalos de confianza de Wilson al 95 %:

| Eval | Condición | Precisión | n | Base | Delta | Datos de evaluación |
|---|---|---|---|---|---|---|
| en | native, contrast base | 0,7612 [0,737, 0,783] | 1319 | ? | ? | `sanggusti/gsm8k-en@7b1298ef` |
| id | English anchor, contrast base | 0,5936 [0,567, 0,620] | 1319 | ? | ? | `sanggusti/gsm8k-id@4123fdb5` |
| jv | English anchor, contrast base | 0,2274 [0,206, 0,251] | 1319 | ? | ? | `sanggusti/gsm8k-jv@2b92d78b` |
| min | English anchor, contrast base | 0,2517 [0,229, 0,276] | 1319 | ? | ? | `sanggusti/gsm8k-min@d468efb6` |
| su | English anchor, contrast base | 0,2411 [0,219, 0,265] | 1319 | ? | ? | `sanggusti/gsm8k-su@f1708e79` |

Las columnas "Base" y "Delta" aparecen como "?" en la model card, por lo que no se dispone de la referencia del modelo base ni de la mejora calculada. No se han publicado resultados de otros benchmarks (MMLU, HumanEval, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El recuento de parámetros del repositorio no está verificado y no se debe inferir el tamaño de los pesos a partir de él; el nombre del checkpoint indica 3B, pero no hay confirmación oficial en la información proporcionada.
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no confirmada en la información proporcionada.
- Opciones de despliegue: el modelo se distribuye en safetensors y librería `transformers`, por lo que es desplegable con `transformers` y, en principio, con servidores compatibles (vLLM, TGI); no se documentan recetas de llama.cpp, Ollama ni GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparativas con otros modelos de la misma categoría ni datos del modelo base para calcular deltas.

## Limitaciones y advertencias

- Artefacto de investigación: la propia model card lo etiqueta como "research artifact" y remite a informes de estudio para el alcance, sin garantías de uso en producción.
- Sesgo lingüístico severo: el ajuste se realizó solo en inglés y el rendimiento cae a 0,2274 en javanés, 0,2411 en sundanés, 0,2517 en minangkabau y 0,5936 en indonesio frente a 0,7612 en inglés.
- Riesgo de alucinación en razonamiento matemático: con ~24 % de fallos en inglés sobre GSM8K, las cadenas de razonamiento pueden contener pasos incorrectos aunque la respuesta final parezca plausible; no se debe confiar en la salida sin verificación.
- Licencia: la model card declara MIT, pero al derivar de `meta-llama/Llama-3.2-3B-Instruct` está sujeta también a la licencia de Llama 3.2, que impone restricciones adicionales para uso comercial y requiere revisar los términos del modelo base.
- Idiomas: la model card solo declara inglés; el soporte multilingüe observado en la evaluación no implica calidad utilizable en esas lenguas.
- Datos incompletos: no se documentan la longitud de contexto efectiva, los tipos de cuantización soportados, el número de parámetros verificado ni los deltas frente al modelo base.
- Tamaño del repositorio de 6,5 GB: conviene verificar el contenido real del repo antes de asumir el formato de los pesos.
- Entrenamiento con `train_on_inputs=True`: puede influir en el comportamiento del modelo frente a prompts que no sigan el formato del dataset de ajuste.
- Reproducibilidad: el checkpoint está asociado a una semilla concreta (77) y a una configuración de serie; los resultados pueden variar con otras semillas o revisiones de datos.

## Enlaces

- Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r7
- Dataset de entrenamiento: https://huggingface.co/datasets/sanggusti/gsm8k-en-rft (revisión `5c8d0bac27dd53837dab067dc344a30ebf727b77`)
- Datasets de evaluación citados en la model card:
  - `sanggusti/gsm8k-en@7b1298ef`
  - `sanggusti/gsm8k-id@4123fdb5`
  - `sanggusti/gsm8k-jv@2b92d78b`
  - `sanggusti/gsm8k-min@d468efb6`
  - `sanggusti/gsm8k-su@f1708e79`
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- No se han encontrado en la información proporcionada enlaces a papers, blogs, repositorios de código ni demos adicionales.
