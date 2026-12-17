# sympo-paper/Llama-3.2-3B-Instruct-Alpaca-ROPO-noise0.2

## Resumen

Llama-3.2-3B-Instruct-Alpaca-ROPO-noise0.2 es un ajuste fino del modelo Llama-3.2-3B-Instruct de Meta, publicado por el grupo de investigacion sympo-paper como material reproducible del articulo "On Symmetric Losses for Policy Optimization with Noisy Preferences" (TMLR 2026). El modelo se entrena sobre datos de comparacion de Alpaca (GPT-4-LLM) en los que se han invertido aleatoriamente el 20% de las etiquetas de preferencia, con el objetivo de validar experimentalmente un metodo de optimizacion de politicas robusto frente a ruido en las etiquetas, denominado ROPO.

Se parte de un checkpoint intermedio (Llama-3.2-3B-Instruct-Alpaca-SFT) y se aplica una unica epoca de optimizacion ROPO con alpha = 14 y beta = 0,1, en precision bfloat16 y con una longitud maxima de 512 tokens. El resultado es un modelo conversacional de 3.212.749.824 parametros (aproximadamente 3,2 mil millones) con la plantilla de chat de Llama 3, destinado principalmente a investigacion sobre aprendizaje por preferencias con ruido, no a despliegue comercial general.

Su relevancia es metodologica: proporciona un punto de referencia publico para evaluar como se comportan los algoritmos de optimizacion de preferencias (DPO y variantes) cuando las etiquetas de entrenamiento contienen ruido, un escenario frecuente en la practica real de anotacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Llama 3.2) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (entrenado con max length 512 y max prompt length 256) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16; compatible con cuantizacion estandar de transformers/llama.cpp no verificada) |
| Idiomas soportados | No disponibles en los metadatos del Hub; el modelo base Llama 3.2 esta orientado a multilingue, pero no se documenta para este ajuste |
| Licencia | Llama 3.2 Community License |
| Formato de pesos | safetensors (repo de 6,4 GB) |

## Arquitectura y entrenamiento

La arquitectura corresponde a la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y tokenizador de Llama 3. No se introduce ninguna modificacion estructural; el ajuste es puramente de optimizacion de preferencias sobre un checkpoint SFT previo.

El entrenamiento parte de sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT y aplica ROPO (una variante de optimizacion de politicas con funcion de perdida simetrica) con alpha = 14 y beta = 0,1 durante 1 epoca, con tasa de aprendizaje 5e-6, 150 pasos de warmup, optimizador AdamW, tamano de lote 64, longitud maxima 512, longitud maxima de prompt 256, precision bfloat16 y semilla 0. Los datos son comparison_data_v2.json de GPT-4-LLM: respuestas de tres modelos a cada instruccion de Alpaca puntuadas por GPT-4, formando pares con la respuesta mejor y peor puntuadas (se descartan empates), con 2.000 prompts reservados como test. Sobre ese conjunto se invierte aleatoriamente el 20% de las etiquetas de preferencia (intercambio independiente de chosen y rejected con probabilidad 0,2, semilla 0). La innovacion destacable es precisamente el uso de perdidas simetricas para hacer frente a ese ruido de etiquetas.

## Capacidades

- Generacion de texto conversacional en formato chat de Llama 3 (la plantilla de chat se conserva en el tokenizador).
- Razonamiento basico y respuesta a instrucciones heredados del modelo base Llama 3.2 3B Instruct y del ajuste SFT previo.
- Generacion de codigo y matematicas a nivel de modelo de 3B, sin datos especificos publicados para este checkpoint.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada para este ajuste.
- Soporte de agentes y razonamiento multi-paso: no documentado en la informacion proporcionada.
- Capacidades multilingues: no documentadas para este ajuste; dependen del modelo base.
- Capacidad especial: modelo de investigacion para estudiar robustez de la optimizacion de preferencias frente a ruido de etiquetas; no se documenta modo thinking ni vision.

## Casos de uso

- Investigacion sobre optimizacion de preferencias con ruido: el modelo sirve como checkpoint de referencia para reproducir los experimentos del articulo SymPO y comparar ROPO con DPO u otras variantes bajo un 20% de etiquetas invertidas.
- Evaluacion de robustez de algoritmos de RLHF/DPO: permite medir la degradacion de calidad de respuesta cuando el conjunto de preferencias contiene ruido, usando el split de test de 2.000 prompts retenidos.
- Ajuste fino academico de bajo coste: con 3,2 mil millones de parametros y pesos en bfloat16, es viable reentrenar o continuar el ajuste en una unica GPU de gama alta para experimentos docentes o de laboratorio.
- Generacion de texto conversacional en entornos de investigacion: puede usarse con transformers y la plantilla de chat de Llama 3 para producir respuestas a instrucciones en tareas de evaluacion cualitativa.
- Banco de pruebas para tecnicas de cuantizacion y despliegue: al ser un modelo de 3B con pesos safetensors, sirve para validar pipelines de inferencia (transformers, TGI, endpoints compatibles) antes de escalar a modelos mayores.
- Estudio de sesgos y alucinacion en modelos pequenos ajustados con datos sinteticos: el origen GPT-4 de las anotaciones de Alpaca permite analizar como se propagan los sesgos del anotador al modelo final.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 6,4 GB en bfloat16 (coincide con el tamano del repo); en cuantizacion de 8 bits rondaria 3,5-4 GB y en 4 bits unos 2-2,5 GB, aunque estos valores no estan verificados en la informacion proporcionada.
- GPU recomendadas: una GPU con al menos 8 GB de VRAM para bfloat16 (por ejemplo RTX 3070/4060 Ti o superiores); A100, H100 o L40S para experimentos de ajuste fino o lotes grandes.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en bfloat16 y en tarjetas de 4-6 GB con cuantizacion de 4 bits.
- Opciones de despliegue: transformers (documentado en la model card), text-generation-inference y endpoints compatibles (segun los tags del Hub); llama.cpp u Ollama no estan documentados para este checkpoint.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-Instruct-Alpaca-ROPO-noise0.2 | 3,21B | No disponible | Sin benchmarks publicados | Llama 3.2 Community License | Hugging Face (sympo-paper) |
| meta-llama/Llama-3.2-3B-Instruct | 3,21B | 128K tokens (modelo base) | Benchmarks publicados por Meta | Llama 3.2 Community License | Hugging Face (meta-llama) |
| sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT | 3,21B | No disponible | Sin benchmarks publicados | Llama 3.2 Community License | Hugging Face (sympo-paper) |

La comparativa se limita a los modelos citados en la informacion proporcionada; no se dispone de datos de rendimiento para establecer diferencias cuantitativas entre ellos.

## Limitaciones y advertencias

- El modelo se entrena deliberadamente con un 20% de etiquetas de preferencia invertidas; su calidad conversacional puede ser inferior a la del modelo base Llama-3.2-3B-Instruct y no esta cuantificada con benchmarks.
- Riesgo de alucinacion inherente a un modelo de 3B ajustado sobre datos sinteticos generados por GPT-4; no se han publicado evaluaciones de fidelidad.
- Longitud de contexto: el entrenamiento usa max length 512 y max prompt length 256; no se documenta la ventana efectiva resultante, por lo que no se recomienda para tareas que requieran contexto largo.
- Idiomas: no se documenta el soporte multilingue de este ajuste concreto; el comportamiento fuera del ingles no esta verificado.
- Licencia: Llama 3.2 Community License, con la Acceptable Use Policy de Llama 3.2; el uso comercial esta sujeto a las condiciones de dicha licencia.
- Es un artefacto de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay evidencia de uso en produccion ni mantenimiento continuado.
- No se dispone de informacion sobre tool calling, agentes ni cuantizaciones verificadas para este checkpoint.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-ROPO-noise0.2
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Checkpoint SFT de partida: https://huggingface.co/sympo-paper/Llama-3.2-3B-Instruct-Alpaca-SFT
- Articulo (OpenReview, TMLR 2026): https://openreview.net/forum?id=cBWGLmSeao
- Codigo: https://github.com/nissymori/SymPO
- Datos Alpaca comparison (GPT-4-LLM): https://github.com/Instruction-Tuning-with-GPT-4/GPT-4-LLM
