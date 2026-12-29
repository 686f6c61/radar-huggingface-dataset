# tahadhiab/ara-reason-qwen3-1.7b-grpo

## Resumen
ara-reason-qwen3-1.7b-grpo es un ajuste fino del modelo Qwen3-1.7B de Unsloth orientado al razonamiento matematico en arabe. Lo desarrolla Taha Mohammed Mohammed Saleh Dhiab (usuario tahadhiab) y se entrena mediante Group Relative Policy Optimization (GRPO) sobre el dataset IFM/Arabic-gsm8k_verified, con 7.473 ejemplos de entrenamiento y 1.306 de test, verificando ausencia de fuga entre conjuntos mediante SHA-256.

El modelo resuelve un problema concreto: los modelos multilingues pequenos tienden a razonar en ingles aunque se les pregunte en arabe. Esta ficha documenta dos releases con un compromiso explicito entre precision matematica y pureza linguistica: v1.0.0 (solo GRPO) alcanza 53,06 % de exactitud con solo 0,94 % de pureza en arabe, mientras que v1.1.0 (SFT + GRPO con condicionamiento de idioma) logra 98,61 % de pureza en arabe y 98,85 % de cumplimiento de formato, a cambio de caer a 38,97 % de exactitud.

Es relevante ahora porque demuestra que un modelo de 1.700 millones de parametros cuantizado a Q4_K_M puede ejecutarse completamente offline en CPUs de consumo y dispositivos Android con aproximadamente 1,11 GB de RAM, lo que abre el razonamiento matematico en arabe a entornos sin GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3) con adaptador LoRA PEFT sobre unsloth/Qwen3-1.7B |
| Parametros totales | No disponible (el recuento de parametros de la model card aparece sin verificar; el modelo base es Qwen3-1.7B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF Q4_K_M y Q8_0; pesos PEFT en safetensors |
| Idiomas soportados | Arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT y pesos fusionados) y GGUF |

## Arquitectura y entrenamiento
El modelo parte de unsloth/Qwen3-1.7B, un transformer decoder-only de la familia Qwen3, y se ajusta con PEFT/LoRA. El entrenamiento emplea Group Relative Policy Optimization (GRPO), una tecnica de aprendizaje por refuerzo que compara respuestas dentro de un grupo para optimizar la recompensa sin necesidad de un modelo critico separado. El dataset de entrenamiento es IFM/Arabic-gsm8k_verified, con 7.473 ejemplos de entrenamiento y 1.306 de test, y el autor verifica mediante SHA-256 que no existe fuga entre train y test (0 % de solapamiento).

Hay dos variantes publicadas. La v1.0.0 aplica solo GRPO y maximiza la precision matematica (53,06 %), pero el razonamiento intermedio se genera mayoritariamente en ingles (70,29 % de fuga de ingles en las etiquetas think). La v1.1.0, que es la que reside en la rama main, anade una fase de SFT y un GRPO condicionado por idioma: obliga a mantener el arabe en la cadena de pensamiento, con lo que la pureza linguistica sube del 0,94 % al 98,61 % y el cumplimiento del formato `<think>...</think><answer>...</answer>` pasa del 19,91 % al 98,85 %. El precio es una perdida de 14,09 puntos porcentuales de exactitud matematica. La longitud media de las etiquetas think se reduce de 637,0 a 199,4 caracteres.

## Capacidades
- Generacion de texto conversacional en arabe con cadena de razonamiento explicita delimitada por etiquetas think y una etiqueta answer para la respuesta final.
- Razonamiento matematico de nivel GSM8K en arabe: problemas verbales de aritmetica con solucion paso a paso.
- Cumplimiento de formato estructurado: 98,85 % de adherencia a la plantilla think/answer en el conjunto de test.
- Coherencia linguistica: 98,61 % de pureza en arabe dentro de las etiquetas think y solo 0,92 % de fuga de ingles.
- Generacion de bajo coste para despliegue local: versiones GGUF Q4_K_M y Q8_0 listas para llama.cpp y Ollama, con un Modelfile incluido.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo thinking adicional distinto del formato think/answer.

## Casos de uso
- Tutoria de matematicas offline en centros educativos sin conexion: el modelo resuelve problemas de aritmetica verbal en arabe mostrando el razonamiento paso a paso, y la cuantizacion Q4_K_M permite ejecutarlo en portatiles o equipos de aula sin GPU con unos 1,11 GB de RAM.
- Aplicaciones Android de apoyo al estudio: el artefacto Q4_K_M esta pensado para moviles, de modo que una app de ejercicios matematicos puede generar explicaciones en arabe localmente, sin enviar consultas a la nube.
- Evaluacion de tecnicas de RL para modelos pequenos: la comparativa publicada entre v0.2.0, v1.0.0 y v1.1.0 sirve como referencia reproducible de como afecta GRPO con condicionamiento de idioma a la pureza linguistica frente a la exactitud, con manifiestos de evaluacion incluidos en el repositorio.
- Despliegue en borde con OTA: el repositorio edge-modelops-registry del autor permite distribuir actualizaciones de modelo a dispositivos remotos, y este checkpoint resulta apropiado por su tamano reducido y licencia Apache 2.0.
- Generacion de contenido educativo en arabe: redaccion de enunciados y resoluciones de problemas aritmeticos en arabe estandar con formato consistente, aprovechando la tasa de cumplimiento de formato del 98,85 %.
- Prototipado rapido de asistentes en arabe con Ollama: el Modelfile incluido permite levantar un endpoint local conversacional en minutos, adecuado para demos y validaciones de producto.
- Investigacion sobre sesgos linguisticos en modelos multilingues: los datos de pureza y fuga de ingles en las etiquetas think permiten estudiar el fenomeno del cambio de idioma en el razonamiento interno de modelos pequenos.

## Benchmarks y rendimiento

Resultados declarados por el autor (no verificados de forma independiente). Evaluacion sobre `IFM/Arabic-gsm8k_verified`, split test, N = 1306:

| Metrica | Baseline (v0.2.0) | GRPO-Only (v1.0.0) | SFT + Arabic-GRPO (v1.1.0) | Delta v1.1 vs v0.2 |
|---|---|---|---|---|
| Exactitud (IC 95 %) | 37,83 % [35,07 %, 40,51 %] | 53,06 % [50,54 %, 55,59 %] | 38,97 % [36,22 %, 41,65 %] | +1,15 pp |
| Cumplimiento de formato | 19,91 % | 70,29 % | 98,85 % | +78,94 pp |
| Pureza en arabe (etiquetas think) | 0,19 % | 0,94 % | 98,61 % | +98,42 pp |
| Fuga de ingles (etiquetas think) | 19,91 % | 70,29 % | 0,92 % | -18,99 pp |
| Fuga de CJK (etiquetas think) | 0,00 % | 0,00 % | 0,08 % | +0,08 pp |
| Longitud media de etiquetas think (caracteres) | 231,5 | 637,0 | 199,4 | -32,1 |

En la comparativa por pares entre baseline y v1.1.0, la puntuacion media de consistencia en arabe pasa de 0,0007 a 0,3941.

El model-index del repositorio registra para la version actual una unica metrica: exactitud de 38,97 % en la tarea de razonamiento matematico en arabe. No se han publicado resultados en MMLU, HumanEval ni otros benchmarks generales en la informacion disponible.

## Requisitos de hardware
- VRAM estimada: no disponible como dato oficial. Para referencia orientativa, un modelo de aproximadamente 1,7 mil millones de parametros en Q4_K_M ocupa cerca de 1 GB de pesos; el autor indica que esta cuantizacion funciona en unos 1,11 GB de RAM.
- CPU y dispositivos de borde: el autor documenta ejecucion completamente offline en CPUs de consumo y dispositivos Android usando `ara-reason-qwen3-1.7b-grpo-Q4_K_M.gguf`.
- GPU: no se especifican GPU concretas recomendadas. Con un tamano de pesos de este orden, cabe en GPU de consumo como RTX 3060, RTX 4060 o RTX 4090 usando los GGUF o los pesos safetensors, aunque el repositorio no aporta mediciones.
- Opciones de despliegue: llama.cpp y Ollama (Modelfile incluido) para los GGUF; vLLM, TGI o transformers con adaptador PEFT para los pesos safetensors, aunque el soporte no esta documentado en la model card.
- Latencia y throughput: no disponibles. El repositorio indica que la cuantizacion Q8_0 es la opcion de alta precision de 8 bits y que Q4_K_M es la recomendada para CPU, borde y Android.
- Espacio en disco: el repo ocupa 12,8 GB, porque incluye pesos fusionados, adaptador, dos cuantizaciones GGUF y artefactos de evaluacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento matematico en arabe | Licencia |
|---|---|---|---|---|
| ara-reason-qwen3-1.7b-grpo v1.1.0 | ~1,7B (base Qwen3-1.7B) | No disponible | 38,97 % (GSM8K arabe, test) | Apache 2.0 |
| ara-reason-qwen3-1.7b-grpo v1.0.0 | ~1,7B (base Qwen3-1.7B) | No disponible | 53,06 % (GSM8K arabe, test) | Apache 2.0 |
| Baseline Qwen3-1.7B (v0.2.0) | ~1,7B | No disponible | 37,83 % (GSM8K arabe, test) | Apache 2.0 (verificar en el modelo base) |

No se dispone de datos de otros modelos comparables en la informacion proporcionada, ni cifras de contexto para ninguno de los tres puntos de comparacion.

## Limitaciones y advertencias
- Compromiso precision-pureza: la version publicada en main (v1.1.0) prioriza el idioma y renuncia a 14,09 puntos de exactitud frente a v1.0.0. Si la prioridad es la precision matematica y el idioma del razonamiento intermedio es secundario, hay que descargar el checkpoint de v1.0.0 fijado por commit.
- Alcance linguistico reducido: el modelo esta etiquetado solo para arabe. Aunque el constructor Qwen3 soporta otros idiomas, el ajuste se ha realizado sobre un corpus aritmetico arabe y no hay evidencia de que conserve calidad general fuera de ese dominio.
- Dominio matematico limitado: la evaluacion cubre GSM8K en arabe, problemas verbales de aritmetica; no hay resultados publicados de matematicas superiores, codigo u otras tareas de razonamiento.
- Riesgo de alucinacion: no se proporcionan tasas de alucinacion ni evaluaciones de calibracion. Un modelo de 1,7B con 38,97 % de exactitud fallara con frecuencia en problemas no vistos.
- Resultados no verificados: el model-index marca la metrica de exactitud con `verified: false`; todas las cifras provienen del autor.
- Ruido global en la cuantizacion: la fuga CJK en etiquetas think aumenta del 0,00 % al 0,08 % en v1.1.0, un efecto residual de la politica de RL.
- Licencia: Apache 2.0 permite uso comercial y modificacion, pero conviene revisar la licencia y los terminos del modelo base Qwen3-1.7B, que no figuran en la model card aportada.
- Parametros sin verificar: la plataforma avisa de que el recuento de parametros de la model card no esta verificado y no debe usarse para inferir tamano de pesos ni VRAM.
- No se documentan politicas de seguridad, filtros de contenido ni mitigaciones de sesgo; su uso en produccion requerira evaluaciones propias.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo
- Checkpoint v1.0.0 (GRPO-Only): https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo/tree/b72672247691018ebf8be8e9a6460687ff4f8952
- Checkpoint v1.1.0 (SFT + Language-Gated GRPO): https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo/tree/d315a2b774c4cda23f0d8c0568464d4c8fc48a43
- GGUF Q4_K_M v1.0.0: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo/resolve/b72672247691018ebf8be8e9a6460687ff4f8952/ara-reason-qwen3-1.7b-grpo-Q4_K_M.gguf
- GGUF Q8_0 v1.0.0: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo/resolve/b72672247691018ebf8be8e9a6460687ff4f8952/ara-reason-qwen3-1.7b-grpo-Q8_0.gguf
- GGUF Q4_K_M v1.1.0: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo/resolve/d315a2b774c4cda23f0d8c0568464d4c8fc48a43/ara-reason-qwen3-1.7b-grpo-Q4_K_M.gguf
- GGUF Q8_0 v1.1.0: https://huggingface.co/tahadhiab/ara-reason-qwen3-1.7b-grpo/resolve/d315a2b774c4cda23f0d8c0568464d4c8fc48a43/ara-reason-qwen3-1.7b-grpo-Q8_0.gguf
- Demo interactiva (Space): https://huggingface.co/spaces/tahadhiab/ara-reason-qwen3-1.7b-demo
- Repositorio GitHub: https://github.com/tahadeab-ai/ara-reason-grpo
- Registro OTA para borde: https://github.com/tahadeab-ai/edge-modelops-registry
- Modelo base: https://huggingface.co/unsloth/Qwen3-1.7B
- Dataset de entrenamiento: https://huggingface.co/datasets/IFM/Arabic-gsm8k_verified
- Autor en GitHub: https://github.com/tahadeab-ai
- Autor en LinkedIn: https://www.linkedin.com/in/taha-dhiab
- Autor en Kaggle: https://www.kaggle.com/tahadhiab
