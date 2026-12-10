# sangramrout/gpt-oss-20b-Halo-BandGap

## Resumen

gpt-oss-20b Halo BandGap es un ajuste fino del modelo gpt-oss-20b de OpenAI (en su versión BF16 publicada por Unsloth) especializado en la predicción de propiedades experimentales de materiales inorgánicos a partir de su fórmula química. Lo desarrolla sangramrout como entrada en la competición Halo, pista ft-gpt-oss, y se publica bajo licencia Apache 2.0. El modelo resuelve un problema concreto y bien delimitado: estimar el band gap experimental, la naturaleza metálica, la formación de vidrio metálico y la resistencia de aceros a partir únicamente de la composición, tareas clásicas de Matbench.

El ajuste se realizó mediante LoRA SFT (rango 16) sobre el modelo base, con posterior fusión a BF16. El resultado son 20.914.757.184 parámetros en formato safetensors, con un repositorio de 84,6 GB que incluye el modelo fundido, los adaptadores LoRA de dos épocas y el estado del entrenador. La relevancia actual reside en que demuestra que un modelo de lenguaje generalista de 20B puede superar sustancialmente a su versión sin entrenar en tareas de regresión científica, reduciendo el MAE de band gap de 0,784 eV a 0,262 eV en el conjunto de test de Matbench (split 0).

Es, sin embargo, un modelo de nicho y en estado de trabajo en curso (fechado en diciembre de 2026), pensado para evaluación experimental y no para producción general. No se han publicado datos sobre idiomas soportados ni sobre la composición del dataset de entrenamiento más allá de las referencias a Matbench y a bases de datos de band gaps calculados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (gpt_oss), ajuste fino con LoRA SFT fusionado a BF16 |
| Parametros totales | 20.914.757.184 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el modelo se publica en BF16; no se documentan GGUF ni otras cuantizaciones) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de gpt-oss-20b, un transformer decoder-only de OpenAI, en la variante BF16 publicada por Unsloth. Sobre esa base se aplicó un ajuste fino supervisado con LoRA de rango 16 (denominado Halo expert-LoRA), que posteriormente se fusionó con los pesos base para producir un checkpoint BF16 completo. El entrenamiento se realizó únicamente sobre el split 0 de Matbench, con un prompt que incluye la fórmula del compuesto, los band gaps calculados procedentes de Materials Project, Alexandria, SNUMAT y JARVIS (o "none found" si no hay datos) y los valores medidos de los 10 compuestos de entrenamiento más similares; el modelo debe responder con un único valor de 2 a 4 tokens.

El repositorio incluye dos épocas: `main` corresponde a la época 1 (checkpoint-663) y la rama `epoch2` a la época 2 (checkpoint-1326). También se publican los adaptadores LoRA (`epoch1/`, `epoch2/`) y una plantilla de chat multiturno propia de Halo (`chat_template.jinja`) con la que se entrenó y evaluó el modelo. No se documentan en la información disponible el número total de tokens de entrenamiento, la composición completa del dataset ni si hubo etapas de RLHF o DPO posteriores al SFT.

## Capacidades

- Predicción de band gap experimental de materiales inorgánicos a partir de la fórmula y de band gaps calculados de referencia.
- Clasificación de metalicidad (metal o no metal) de compuestos inorgánicos.
- Predicción de formación de vidrio metálico (metallic glass).
- Estimación de la resistencia a la fluencia de aceros (steel yield strength).
- Respuesta en formato corto y determinista (2-4 tokens), adecuada para integración en pipelines automatizados.
- Conserva las capacidades generales del modelo base: en la evaluación del autor, GSM8K pasa de 94,3 % a 94,0 % e IFEval de 79,8 % a 76,9 %, sin cambios significativos.
- Soporte de conversación multiturno mediante la plantilla de chat incluida.
- No se documentan capacidades de visión, audio, tool calling ni modo de razonamiento extendido en la información disponible.

## Casos de uso

- Cribado preliminar de materiales: dado un compuesto candidato, el modelo estima su band gap experimental combinando la fórmula con band gaps DFT de Materials Project, Alexandria, SNUMAT y JARVIS, lo que permite priorizar síntesis antes de caracterización costosa.
- Filtrado de candidatos para electrónica y fotovoltaica: la clasificación metal/no metal y la estimación de band gap permiten descartar rápidamente compuestos con gaps inadecuados para aplicaciones de semiconductor o absorbente solar.
- Búsqueda de vidrios metálicos: la predicción de formación de vidrio metálico (ROC AUC 0,939 en test) sirve para seleccionar aleaciones candidatas antes de ensayos de solidificación rápida.
- Diseño de aceros: la estimación de resistencia a la fluencia a partir de la composición permite explorar aleaciones, aunque el propio autor advierte que el conjunto de aceros es demasiado pequeño para mostrar un efecto claro.
- Enriquecimiento de bases de datos: el modelo puede generar valores estimados de band gap para compuestos sin medición experimental, marcándolos como predicciones y usando las bases DFT como contexto.
- Evaluación comparativa de pipelines científicos: sirve como referencia de hasta dónde llega un LLM de 20B ajustado con LoRA en tareas de regresión de Matbench, útil para investigar metodologías de ajuste en dominios científicos.
- Asistente de laboratorio con contexto de bases de datos: integrado en un flujo que consulte Materials Project y JARVIS, el modelo responde con un valor numérico listo para registrar en un cuaderno electrónico.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card (media de 3 ejecuciones, decodificación greedy, mismo prompt y plantilla para ambos modelos):

| Tarea | Modelo sin entrenar | Este modelo |
|---|---|---|
| Matbench expt_gap test (split 0), MAE en eV (menor es mejor) | 0,784 | 0,262 |
| Matbench expt_is_metal test, ROC AUC (mayor es mejor) | 0,948 | 0,993 |
| Matbench glass test, ROC AUC (mayor es mejor) | 0,827 | 0,939 |
| Matbench steels test, MAE en MPa (menor es mejor, 63 aceros) | 115,0 | 114,9 |
| 451 compuestos de literatura reservados, MAE de band gap en eV | 1,887 | 0,611 |
| GSM8K (capacidad general) | 94,3 % | 94,0 % |
| IFEval (capacidad general) | 79,8 % | 76,9 % |

No se han publicado resultados de benchmarks en la información disponible más allá de los anteriores.

## Requisitos de hardware

- El modelo se publica en BF16 con 20.914.757.184 parámetros, lo que implica aproximadamente 42 GB de pesos en memoria; el repositorio completo ocupa 84,6 GB por incluir adaptadores y estados del entrenador.
- Para inferencia en BF16 se recomienda una GPU con al menos 48 GB de VRAM (A100 80 GB, H100 80 GB, L40S 48 GB) o reparto en varias GPU.
- No se documentan cuantizaciones GGUF ni versiones de menor precisión, por lo que no se puede confirmar que quepa en GPU de consumo (RTX 4090 de 24 GB) sin cuantización adicional no publicada.
- Opciones de despliegue: transformers (librería declarada), y por compatibilidad con el ecosistema gpt-oss cabría esperar soporte en vLLM y TGI, aunque no se confirma en la información disponible. No se documenta soporte para llama.cpp u Ollama.
- No se publican datos de latencia ni throughput. Dado que la respuesta típica es de 2 a 4 tokens, la latencia vendrá dominada por el preprocesado del prompt (fórmula más band gaps calculados más 10 compuestos similares) y no por la generación.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| gpt-oss-20b Halo BandGap | 20,9 B | no disponible | LLM ajustado para propiedades de materiales | Apache 2.0 | Hugging Face |
| gpt-oss-20b (base de OpenAI) | 20,9 B | no disponible | LLM generalista | Apache 2.0 | Hugging Face |
| Modelos especializados de Matbench (p. ej. CGCNN, Roost) | del orden de millones | no aplica | GNN sobre estructura cristalina | variable | repositorios académicos |

La comparación directa con modelos de Matbench no es posible en igualdad de condiciones: el propio autor advierte que su evaluación no es comparable con la leaderboard formula-only de Matbench, ya que su prompt incorpora band gaps DFT calculados y valores de literatura, mientras que esa leaderboard usa únicamente la fórmula. No se dispone de datos de otros LLM ajustados para esta misma tarea en la información proporcionada.

## Limitaciones y advertencias

- El modelo está entrenado únicamente sobre el split 0 de Matbench, lo que limita la generalización a otras particiones o a compuestos fuera de la distribución de entrenamiento.
- La evaluación no es comparable con la leaderboard formula-only de Matbench porque el prompt incluye band gaps calculados de cuatro bases de datos y valores medidos de compuestos similares; el rendimiento depende críticamente de la disponibilidad de esos datos de contexto.
- La tarea de aceros no muestra mejora (115,0 frente a 114,9 MPa de MAE) por el tamaño reducido del conjunto; no debe usarse para decisiones de ingeniería en aceros.
- Es un trabajo en curso (fechado en diciembre de 2026), sin validación externa ni publicación revisada por pares.
- Riesgo de alucinación inherente a un LLM: puede devolver un valor numérico plausible pero incorrecto, especialmente si los band gaps calculados de contexto son escasos o inconsistentes entre bases de datos.
- No se documentan sesgos conocidos ni el comportamiento multilingüe; la plantilla de chat está orientada a la tarea y no a conversación general.
- Aunque la licencia es Apache 2.0 y permite uso comercial, la ausencia de benchmarks independientes y el estado de trabajo en curso desaconsejan su uso en producción sin validación propia.
- No se documentan cuantizaciones, por lo que el despliegue en hardware limitado requiere trabajo adicional de conversión.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sangramrout/gpt-oss-20b-Halo-BandGap
- Repositorio de Halo: https://github.com/whitecircle/halo
- Modelo base (Unsloth gpt-oss-20b BF16): https://huggingface.co/unsloth/gpt-oss-20b-BF16
- Matbench: https://matbench.materialsproject.org/
- Materials Project: https://materialsproject.org/
- JARVIS: https://jarvis.nist.gov/
- Alexandria: no disponible
- SNUMAT: no disponible
