# ruwwww/faruq-alignment-models

## Resumen

Faruq IndoLaw Alignment Models es una colección de adaptadores LoRA y checkpoints de ajuste supervisado (SFT) y QLoRA desarrollada por el usuario ruwwww, orientada al razonamiento jurídico penal de Indonesia a partir de sentencias de primera instancia de la Mahkamah Agung. El proyecto entrena modelos de escala ligera (1,5B y 3B) hasta escala grande (12B, 27B y 31B) para generar dos componentes de una sentencia: la fundamentación jurídica (ratio decidendi) y el fallo (dictum), respetando los hechos del juicio y el artículo 184 del KUHAP sobre prueba.

El repositorio se organiza como un proyecto paraguas con múltiples subcarpetas, una por arquitectura base, checkpoint por época y artefacto de evaluación. La versión más reciente, "Rosy Thesis SFT 16k" (octubre de 2026), entrena adaptadores LoRA BF16 con rango 16 y alfa 32 durante 5 épocas sobre 4.593 casos de entrenamiento y 510 de test, con una ventana de 16.384 tokens sin truncamiento. Los modelos base incluyen Qwen2.5-7B-Instruct, Qwen3.5-9B, Gemma 4 12B-it y Sahabat-AI Gemma2 9B.

Su relevancia radica en que demuestra que el ajuste de dominio con LoRA sobre modelos abiertos de 7B a 31B puede mejorar de forma sustancial la calidad de textos jurídicos estructurados en indonesio, con incrementos de ROUGE-L de hasta 0,36 puntos absolutos respecto al modelo base. Todo el código y las métricas son públicos bajo Apache 2.0, aunque el dataset Indo-Law no puede redistribuirse por restricciones de licencia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (adaptadores LoRA/QLoRA sobre modelos base Qwen2.5, Qwen3.5, Qwen3.8, Gemma 4 y Gemma 2) |
| Parametros totales | Variable según submodelo: 1,5B, 3B, 7B, 9B, 12B, 27B y 31B (adaptadores LoRA de rango 16, alfa 32) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 16.384 tokens en la variante SFT 16k (Sahabat-AI Gemma2 9B con YaRN 2x); el resto depende del modelo base |
| Tipos de cuantizacion | LoRA BF16 y QLoRA 4-bit NF4 (según submodelo) |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptadores LoRA y checkpoints) |

## Arquitectura y entrenamiento

Todos los submodelos son adaptadores LoRA o QLoRA aplicados sobre modelos base de la familia Qwen y Gemma. El entrenamiento se realizó con LLaMA-Factory mediante ajuste supervisado (SFT) sobre el corpus Indo-Law de sentencias penales de primera instancia. La variante "Rosy Thesis SFT 16k" usa LoRA BF16 con rango 16, alfa 32 y 5 épocas, con 4.593 casos de entrenamiento y 510 de test, sin truncamiento al ampliar el contexto a 16.384 tokens (en el caso de Sahabat-AI Gemma2 9B se aplicó YaRN 2x para extender el contexto).

La matriz de modelos incluye variantes con QLoRA 4-bit NF4 (Gemma 4 31B y Qwen 3.8 27B) y LoRA BF16 (Qwen 3.5 9B, Qwen 2.5 3B y Qwen 2.5 1.5B). Cada subcarpeta conserva checkpoints intermedios por época (epoch-1 a epoch-5), recetas YAML y ficheros de métricas. No se especifica en la información disponible el número total de tokens de entrenamiento ni si hubo fases de RLHF o DPO; el pipeline declarado es exclusivamente SFT y QLoRA.

## Capacidades

- Generación de texto jurídico estructurado en indonesio, con dos secciones diferenciadas: fundamentación jurídica (ratio decidendi) y fallo (dictum).
- Razonamiento jurídico sobre hechos del juicio, elementos del delito y valoración de pruebas conforme al artículo 184 del KUHAP.
- Producción de dictámenes completos: declaración de culpabilidad o inocencia, pena, abono de prisión preventiva, destino de las pruebas y costas procesales.
- Capacidad multilingüe limitada al indonesio según la model card (idioma declarado: id).
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Modo de razonamiento interno (CoT): mencionado en la variante Qwen 3.8 27B ("Internal CoT Reasoning"), sin detalle adicional.
- Capacidades de visión o audio: no disponibles.

## Casos de uso

- Asistencia a jueces y secretarios judiciales: el modelo genera borradores de fundamentación jurídica y fallo a partir de la acusación y los hechos del juicio, reduciendo el tiempo de redacción inicial en sentencias de primera instancia.
- Revisión de consistencia procesal: dado un expediente, el modelo comprueba que la fundamentación cubre los elementos del delito y que el fallo es coherente con la valoración de pruebas conforme al artículo 184 del KUHAP.
- Formación jurídica: los adaptadores permiten generar ejemplos comentados de ratio decidendi y dictum para estudiantes de derecho indonesio, con estructura fija y vocabulario técnico.
- Extracción estructurada de sentencias: el modelo puede rellenar plantillas con los campos clave (delito, pena, pruebas, costas) a partir de texto libre, facilitando la construcción de bases de datos jurisprudenciales.
- Análisis comparativo de jurisprudencia: con 16.384 tokens de contexto en la variante SFT 16k, el modelo puede procesar expedientes extensos y comparar argumentaciones entre casos similares.
- Investigación académica en NLP jurídico: los adaptadores LoRA públicos permiten reproducir los experimentos de ajuste de dominio y comparar el efecto del tamaño del modelo base (1,5B a 31B) en la calidad del texto generado.
- Despliegue en entornos con recursos limitados: las variantes de 1,5B y 3B permiten ejecutar el modelo en GPUs de consumo para tareas de borrador o clasificación, mientras que las de 12B a 31B se reservan para entornos con A100.

## Benchmarks y rendimiento

Evaluación sobre 510 casos de test (ROUGE F1 frente a la sentencia original, T=0,7, top-p 0,95, longitud de respuesta sin límite). Formato: zero-shot (modelo base sin adaptador) → SFT 16k.

| Modelo | ROUGE-1 | ROUGE-2 | ROUGE-L | ROUGE-L [AMAR] | Formato completo |
|---|---|---|---|---|---|
| Qwen2.5-7B-Instruct | 0,259 → 0,665 | 0,118 → 0,498 | 0,137 → 0,500 | 0,141 → 0,742 | 74,3% → 95,7% |
| Qwen3.5-9B | 0,465 → 0,689 | 0,190 → 0,512 | 0,188 → 0,512 | 0,237 → 0,773 | 94,9% → 99,6% |
| Gemma 4 12B-it | 0,367 → 0,642 | 0,206 → 0,461 | 0,203 → 0,463 | 0,470 → 0,734 | 100,0% → 95,7% |
| Sahabat-AI Gemma2 9B | 0,312 → 0,698 | 0,180 → 0,530 | 0,185 → 0,530 | 0,269 → 0,778 | 93,9% → 99,0% |

Evaluación sobre 52 casos de test (benchmark sft_v2):

| Modelo | Método | Épocas | Train loss | Eval loss | Resultado |
|---|---|---|---|---|---|
| Gemma 4 31B It | QLoRA 4-bit NF4 | 5 | 0,6541 | 0,6427 (mejor 0,6361) | 100% fundamentación, 94,2% fallo |
| Qwen 3.8 27B | QLoRA 4-bit NF4 | 5 | 0,7156 | 0,6246 | Evaluado (CoT interno) |
| Gemma 4 12B It | QLoRA 4-bit NF4 | 5 | 0,7632 | 0,6980 (mejor 0,6965) | 98,1% fundamentación, 92,3% fallo |
| Qwen 3.5 9B | LoRA BF16 | 5 | 0,6865 | 0,6288 | Checkpoints listos |
| Qwen 2.5 3B | LoRA BF16 | 5 | 0,5478 | 0,5752 | Baseline 3B |
| Qwen 2.5 1.5B | LoRA BF16 | 5 | 0,5520 | 0,5520 | Baseline 1,5B |

Nota del autor: los valores de loss entre modelos no son comparables directamente porque los tokenizadores difieren. En la variante Gemma 4 31B, la longitud media de salida es de 1.691,4 tokens por sentencia y el throughput en A100-SXM4-40GB es de aproximadamente 18,2 tokens por segundo con cuantización 4-bit.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 1 GB para 1,5B en 4-bit, 2 GB para 3B en 4-bit, 5-6 GB para 7B-9B en 4-bit, 8-10 GB para 12B en 4-bit y 18-20 GB para 27B-31B en 4-bit. En BF16 las necesidades se duplican aproximadamente.
- GPU recomendadas: A100-SXM4-40GB para las variantes de 27B y 31B (throughput medido de ~18,2 tokens/s en 4-bit); H100 o A100 de 80 GB para BF16 en modelos grandes; RTX 4090 o RTX 3090 para modelos de 7B a 12B en 4-bit.
- Compatibilidad con GPU de consumo: las variantes de 1,5B, 3B y 7B-9B en 4-bit caben en GPUs de consumo de 8-12 GB; las de 12B en 4-bit caben en GPUs de 16 GB; las de 27B y 31B requieren GPUs de 24 GB o más en 4-bit.
- Opciones de despliegue: los adaptadores LoRA son compatibles con los servidores de inferencia de los modelos base (vLLM, TGI, llama.cpp, Ollama, LLaMA-Factory para carga directa). La model card no detalla configuraciones específicas de despliegue.
- Latencia y throughput: ~18,2 tokens/s en A100-SXM4-40GB para Gemma 4 31B en 4-bit con batch. No se proporcionan datos de latencia para el resto de variantes.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de ajuste jurídico en indonesio en la documentación proporcionada. La comparativa interna del propio repositorio (variantes de 1,5B a 31B) es la única referencia disponible y se muestra en la sección de benchmarks.

## Limitaciones y advertencias

- Sesgos conocidos: el modelo se entrena exclusivamente con sentencias de primera instancia de la Mahkamah Agung, por lo que puede reproducir sesgos presentes en la jurisprudencia original y no cubre otras jurisdicciones o niveles procesales.
- Riesgo de alucinación: al ser un modelo generativo de texto jurídico, puede inventar referencias normativas, hechos o pruebas no presentes en el expediente; se recomienda supervisión humana en cualquier uso profesional.
- Limitaciones de idioma: la model card declara únicamente indonesio; el rendimiento en otros idiomas no está garantizado ni documentado.
- Restricciones de licencia: el código y los adaptadores son Apache 2.0, pero el dataset Indo-Law no puede redistribuirse por restricciones de licencia, lo que limita la reproducibilidad completa de los experimentos.
- Caveats para producción: algunas variantes (Gemma 4 12B-it) muestran una caída en el porcentaje de formato completo tras el ajuste (de 100,0% a 95,7%), lo que indica que el SFT puede degradar la adherencia estructural en ciertos casos. Los valores de loss no son comparables entre modelos por diferencias de tokenizador.
- El repositorio no publica los textos de los casos ni las respuestas de los modelos, solo las métricas, por lo que la auditoría externa de las salidas es limitada.

## Enlaces

- Hugging Face: https://huggingface.co/ruwwww/faruq-alignment-models
- Repositorio de código e investigación: https://github.com/ADDI-LAW/faruq-project
- Subcarpeta de evaluaciones Rosy Thesis SFT 16k: https://huggingface.co/ruwwww/faruq-alignment-models/tree/main/evaluations/rosy-thesis-sft-16k
- Subcarpeta del modelo Rosy Thesis Qwen2.5-7B: https://huggingface.co/ruwwww/faruq-alignment-models/tree/main/models/rosy-thesis-sft-16k-qwen25_7b
- Subcarpeta del modelo Rosy Thesis Qwen3.5-9B: https://huggingface.co/ruwwww/faruq-alignment-models/tree/main/models/rosy-thesis-sft-16k-qwen35_9b
- Subcarpeta del modelo Rosy Thesis Gemma 4 12B: https://huggingface.co/ruwwww/faruq-alignment-models/tree/main/models/rosy-thesis-sft-16k-gemma4_12b
- Subcarpeta del modelo Rosy Thesis Sahabat-AI 9B: https://huggingface.co/ruwwww/faruq-alignment-models/tree/main/models/rosy-thesis-sft-16k-sahabatai_9b
