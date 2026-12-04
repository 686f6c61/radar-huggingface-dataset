# SummarizationGenAI/balisum-mt5-small-lora

## Resumen

balisum-mt5-small-lora es un adaptador LoRA entrenado sobre el modelo base google/mt5-small para realizar resumen abstractivo de textos en balinés (código de idioma `ban`), con soporte secundario para indonesio (`id`). Lo desarrolla el grupo SummarizationGenAI en el marco de una investigación sobre resumen automático de textos en lengua balinesa que compara varios modelos (IndoBART, IndoGPT, mT5-Small, Gemma-2-9B-it, Qwen2.5-1.5B y Llama-3.2-1B). El repositorio contiene únicamente los pesos del adaptador PEFT, no el modelo completo: es necesario cargar google/mt5-small por separado.

El modelo resuelve un problema de nicho: la ausencia de herramientas de resumen automático para el balinés, una lengua con recursos digitales escasos. Se apoya en la arquitectura seq2seq encoder-decoder de tipo T5 multilingüe de mT5-Small, con unos 300 millones de parámetros en el modelo base, y se ajusta mediante LoRA con rango 16 sobre los módulos de atención y feed-forward. El adaptador es extremadamente ligero (el repositorio ocupa 0,0 GB según Hugging Face), lo que lo hace fácil de distribuir y desplegar.

La relevancia actual es doble: por un lado, demuestra que el ajuste fino parametrizado eficiente (PEFT) permite adaptar modelos multilingües pequeños a lenguas de bajos recursos con un coste de entrenamiento mínimo (unos 1230 segundos en Kaggle); por otro, publica un protocolo de evaluación riguroso con ROUGE, METEOR, BLEU, chrF++ y BERTScore sobre un conjunto de prueba de 29 documentos con tres referencias humanas cada uno. Los resultados, sin embargo, son modestos y quedan muy por debajo tanto de la línea base extractiva Lead-84 como del techo humano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Seq2Seq encoder-decoder estilo T5 (mT5), adaptador LoRA sobre el modelo base |
| Parametros totales | No disponible (el modelo base google/mt5-small ronda los 300 M; el adaptador LoRA es una fraccion adicional) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens de entrada (truncamiento head+tail durante el entrenamiento); generacion configurable, ejemplo con max_new_tokens=128 |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion dependeria del modelo base) |
| Idiomas soportados | Balines (`ban`) e indonesio (`id`) |
| Licencia | Apache-2.0 (heredada del modelo base) |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar google/mt5-small aparte |

## Arquitectura y entrenamiento

El adaptador se aplica sobre google/mt5-small, un transformer seq2seq multilingüe con encoder y decoder de tipo T5. El ajuste fino emplea LoRA con rango `r=16`, `lora_alpha=32`, dropout 0,05 y sin sesgos, aplicado a los módulos `q`, `k`, `v`, `o`, `wi_0`, `wi_1` y `wo`. La longitud máxima de entrada es de 2048 tokens y los textos más largos se truncan con la estrategia head+tail (conservando el principio y el final del documento). El mejor checkpoint fue el 264, con una pérdida de evaluación de 3,6442, y el entrenamiento completo duró aproximadamente 1230 segundos en la plataforma Kaggle. No se especifican en la información disponible el learning rate, el tamaño de lote, el número de épocas ni el optimizador.

Los datos provienen del BaliSummarization Dataset, compuesto por pares de documento y resumen abstractivo en balinés de tres géneros: folklore (176 documentos de entrenamiento), artículos de noticias (155) y discursos (8), con 339 documentos de entrenamiento, 49 de validación (con tres referencias cada uno) y 29 de prueba (también con tres referencias humanas). No hay solapamiento de documentos entre particiones. No se documenta en la información proporcionada el uso de RLHF, DPO ni ninguna innovación técnica adicional más allá del propio ajuste LoRA.

## Capacidades

- Generación de resúmenes abstractivos de textos en balinés, con capacidad secundaria en indonesio por herencia del modelo base multilingüe.
- Procesamiento de documentos largos de hasta 2048 tokens de entrada gracias al truncamiento head+tail durante el entrenamiento.
- Generación con búsqueda por haces (beam search), penalización de n-gramas repetidos y parada temprana, configurables en la llamada a `generate`.
- Manejo de tres géneros textuales distintos: folklore, noticias y discursos.
- No se documenta soporte de tool calling, function calling, agentes, razonamiento multi-paso, visión, audio ni modo de pensamiento.
- Capacidad multilingüe limitada a `ban` e `id` según la model card; el modelo base mT5 es más amplio, pero el adaptador no se ha evaluado en otras lenguas.

## Casos de uso

- Resumen de noticias en balinés para medios digitales locales: el modelo puede condensar artículos periodísticos en balinés en un par de frases, aprovechando que el corpus de entrenamiento incluye 155 documentos de la categoría Article_News y una ventana de 2048 tokens.
- Digitalización y descripción de patrimonio oral: resumir relatos de folklore balinés (176 documentos en entrenamiento) para catálogos, archivos etnográficos o fichas de biblioteca, generando un resumen abstractivo a partir del texto completo.
- Preprocesado de corpus para investigadores de lenguas de bajos recursos: usar el adaptador como paso intermedio para generar resúmenes que alimenten índices de búsqueda o sistemas de recuperación sobre documentos balineses.
- Síntesis de discursos y actas: aunque el corpus de discursos es reducido (8 documentos), el modelo puede emplearse para condensar transcripciones de intervenciones públicas en balinés, con la cautela de que este género está infrarrepresentado.
- Prototipado rápido y experimentación académica: al ser un adaptador LoRA de tamaño mínimo sobre un modelo de ~300 M de parámetros, se puede cargar y ejecutar en CPU o en GPU de gama baja para comparar variantes de prompts e instrucciones sin coste de infraestructura elevado.
- Generación de resúmenes de referencia para anotación humana: servir como primer borrador que un anotador balinés revisa y corrige, acelerando la creación de nuevos pares documento-resumen en el dataset.
- Educación y preservación lingüística: producir resúmenes simplificados de textos balineses para materiales didácticos o aplicaciones de aprendizaje del idioma, siempre con revisión humana dada la calidad moderada del modelo.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (run Ardy; ROUGE como F1 máximo sobre tres referencias y promedio por documento; conjunto de prueba de 29 documentos con tres referencias). La columna "Baseline" corresponde al modelo base sin ajuste fino en el mismo escenario.

| Configuracion | ROUGE-1 | ROUGE-2 | ROUGE-L | METEOR | BLEU | chrF++ | BERTScore |
|---|---|---|---|---|---|---|---|
| Finetune, escenario A | 0,1846 | 0,0826 | 0,1637 | 0,1153 | 0,0517 | 0,1606 | 0,8216 |
| Finetune, escenario B | 0,1759 | 0,0755 | 0,1575 | 0,1191 | 0,0550 | 0,1646 | 0,8185 |
| Finetune, escenario C | 0,1376 | 0,0499 | 0,1291 | 0,0665 | 0,0194 | 0,1230 | 0,8110 |
| Finetune, escenario D | 0,0900 | 0,0315 | 0,0854 | 0,0489 | 0,0093 | 0,0889 | 0,8030 |
| Baseline, escenario A | 0,0436 | 0,0043 | 0,0420 | 0,0144 | 0,0000 | 0,0193 | 0,6571 |
| Baseline, escenario B | 0,0455 | 0,0131 | 0,0444 | 0,0164 | 0,0004 | 0,0285 | 0,6541 |
| Baseline, escenario C | 0,0352 | 0,0119 | 0,0323 | 0,0145 | 0,0000 | 0,0237 | 0,5755 |
| Referencia: Lead-84 | 0,3934 | 0,2082 | 0,3019 | 0,3452 | 0,2222 | 0,4227 | 0,8604 |
| Techo humano | 0,5525 | 0,3327 | 0,4623 | 0,4786 | 0,3586 | 0,5763 | 0,8947 |

Escenarios de prompt: A = solo texto fuente sin instrucción; B = instrucción de resumen seguida del texto (formato usado también en entrenamiento); C = one-shot con un ejemplo; D = few-shot con tres ejemplos. El baseline del escenario D se declara no válido (salidas idénticas entre documentos) y no se reporta. Los metadatos YAML usan el escenario A, que obtiene el ROUGE-L más alto entre los runs con ajuste fino.

## Requisitos de hardware

- El adaptador LoRA en sí ocupa una fracción mínima de disco (repositorio de 0,0 GB según Hugging Face); el grueso del peso está en el modelo base google/mt5-small (~300 M de parámetros).
- VRAM estimada para inferencia: en fp32, el modelo base ronda 1,2 GB de pesos más memoria de activaciones; en fp16 o bf16 se reduce a aproximadamente 0,6 GB, holgadamente dentro de cualquier GPU consumer.
- Cabe en GPU consumer de gama baja y media (RTX 3060, RTX 4060, GTX 1660, etc.) e incluso puede ejecutarse en CPU con latencia aceptable para documentos individuales.
- GPU recomendadas para producción de mayor volumen: T4, L4, A10G o A100 para lotes grandes; para una sola petición no se necesita hardware de datacenter.
- Opciones de despliegue: transformers + peft (ruta oficial documentada), y previsiblemente vLLM o TGI tras fusionar el adaptador con el modelo base (no documentado explícitamente en la model card). llama.cpp y Ollama no están documentados para este adaptador.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| balisum-mt5-small-lora | Base ~300 M + adaptador LoRA | 2048 tokens | Seq2Seq + LoRA, resumen en balines | Apache-2.0 | Hugging Face (adaptador) |
| google/mt5-small (base) | ~300 M | 512-2048 tokens segun configuracion | Seq2Seq multilingue sin ajuste | Apache-2.0 | Hugging Face |
| IndoBART | No disponible en la informacion | No disponible | Seq2Seq para indonesio | No disponible | Mencionado en la investigacion, no comparado en la tabla de resultados |
| Gemma-2-9B-it | 9 000 M | No disponible | Decoder-only instruct | Gemma license | Hugging Face |
| Qwen2.5-1.5B | 1 500 M | No disponible | Decoder-only | Apache-2.0 | Hugging Face |
| Llama-3.2-1B | 1 000 M | No disponible | Decoder-only | Llama license | Hugging Face |

La model card menciona que la investigación compara IndoBART, IndoGPT, mT5-Small, Gemma-2-9B-it, Qwen2.5-1.5B y Llama-3.2-1B, pero no publica en la información disponible los resultados de esos modelos en la misma tabla, por lo que no es posible una comparación numérica directa. El único punto de referencia cuantitativo es Lead-84 (línea base extractiva) y el techo humano, ambos muy superiores al adaptador.

## Limitaciones y advertencias

- Calidad modesta: el mejor ROUGE-1 (0,1846) queda muy por debajo de Lead-84 (0,3934) y del techo humano (0,5525), lo que indica que un resumen extractivo simple supera al modelo en este conjunto de prueba.
- Conjunto de evaluación muy pequeño: solo 29 documentos de prueba, lo que limita la significación estadística de los resultados.
- Sensibilidad al formato del prompt: el rendimiento cae de forma acusada entre escenarios (ROUGE-L de 0,1637 en A a 0,0854 en D), por lo que el formato de entrada debe replicar el usado en entrenamiento (escenario B).
- Riesgo de alucinación y de repetición: el protocolo de evaluación descarta runs con salidas idénticas entre documentos o con exceso de copia del ejemplo del prompt, lo que sugiere que estos fallos son frecuentes en modelos de este tamaño.
- Cobertura de idiomas limitada a balinés e indonesio; no se ha evaluado en otras lenguas pese a la naturaleza multilingüe del modelo base.
- Género infrarrepresentado: solo 8 documentos de discursos en entrenamiento, por lo que el rendimiento en ese género es probablemente peor que en folklore o noticias.
- El repositorio contiene solo el adaptador; es obligatorio cargar google/mt5-small y la librería peft, lo que añade pasos de integración frente a un modelo completo.
- La licencia del dataset no está especificada en la model card (campo vacío), lo que puede afectar al uso comercial de los datos subyacentes aunque el modelo sea Apache-2.0.
- No se documentan learning rate, batch size, épocas ni GPU de entrenamiento, lo que dificulta la reproducibilidad exacta del ajuste.
- Para producción se recomienda revisión humana: el modelo es adecuado como borrador o herramienta de apoyo, no como generador autónomo de resúmenes finales.

## Enlaces

- Hugging Face: https://huggingface.co/SummarizationGenAI/balisum-mt5-small-lora
- Modelo base: https://huggingface.co/google/mt5-small
- Librería PEFT: https://github.com/huggingface/peft
- No se han encontrado en la información disponible enlaces a papers, blogs, repositorios de código o demos adicionales del proyecto.
