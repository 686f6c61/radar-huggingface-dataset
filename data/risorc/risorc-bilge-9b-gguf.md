# risorc/risorc-Bilge-9B-GGUF

## Resumen

risorc-Bilge-9B-GGUF es una cuantización comunitaria no oficial del modelo base Bilge-9B, desarrollado por TÜBİTAK BİLGEM (el centro de investigación tecnológica del estado turco). El modelo original es un transformer denso de 9.031.693.312 parámetros (aproximadamente 9B) especializado en turco e inglés, distribuido como modelo base sin plantilla de chat: no conversa, sino que continúa texto. Esta versión GGUF la publica el usuario risorc para su uso con llama.cpp, con un rango de cuantizaciones que va desde F16 (16,01 bpw) hasta IQ1_S (2,01 bpw).

La relevancia de esta ficha es doble. Por un lado, Bilge-9B es uno de los pocos modelos abiertos de tamaño medio con entrenamiento explícito en turco, un idioma con escasa representación en el ecosistema open source. Por otro, esta cuantización incluye el tokenizer exacto del modelo original (regla `bilge`), que el llama.cpp estándar todavía no soporta: requiere aplicar un parche (PR ggml-org/llama.cpp#34397) o usar el repo alternativo `-stock` con tokenizer `llama-bpe`. Esa diferencia afecta al tratamiento de sufijos con apóstrofo en turco (`Ankara'da`, `Türkiye'nin`).

El repo ocupa 155,1 GB e incluye 27 archivos GGUF. La licencia es `bilge-community-1.0`, propia del proyecto Bilge, y el autor advierte explícitamente de que no está creado, probado ni respaldado por TÜBİTAK. No se dispone de información sobre arquitectura interna detallada, contexto o datos de entrenamiento más allá de lo indicado.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer denso (detalle interno no disponible) |
| Parámetros totales | 9.031.693.312 (9B) |
| Parámetros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | F16, Q8_0, Q6_K, Q5_K_M, Q5_K_S, Dyn-Q4_K, Q4_K_M, Q4_K_S, Q4_0, Dyn-Q3_K, IQ4_XS, Q3_K_L, Q3_K_M, IQ3_M, IQ3_S, Q3_K_S, IQ3_XS, Dyn-Q2_K, IQ3_XXS, Q2_K, Q2_K_S, IQ2_M, IQ2_S, IQ2_XS, IQ2_XXS, IQ1_M, IQ1_S |
| Idiomas soportados | turco (tr), inglés (en) |
| Licencia | bilge-community-1.0 (other) |
| Formato de pesos | GGUF (llama.cpp); pesos originales en safetensors |
| Tokenizer | regla `bilge` (idéntica al original); requiere parche en llama.cpp |
| Tamaño del repo | 155,1 GB (27 archivos) |

## Arquitectura y entrenamiento

La información disponible confirma que Bilge-9B-base es un transformer denso de 9B parámetros, pero no detalla el número de capas, dimensiones ocultas, mecanismo de atención ni innovaciones arquitectónicas. Tampoco se especifican los datos de entrenamiento: número de tokens, composición del corpus, ni si hubo fases de RLHF o DPO. El modelo se distribuye como base, sin plantilla de chat ni ajuste por instrucciones, lo que implica que su comportamiento natural es la continuación de texto.

La innovación técnica destacable de esta publicación no está en el modelo sino en el trabajo de cuantización: se ha preservado el tokenizer exacto del original mediante la regla `bilge`, que el llama.cpp upstream aún no implementa. El autor reporta una verificación de 27.157 líneas y 852.890 tokens (turco, inglés, código y casos límite como CRLF, emojis, marcas combinantes, tokens especiales y secuencias de dígitos) con 0 líneas discrepantes y 0 fallos de round-trip de detokenización frente al tokenizer original de Hugging Face. Las cuantizaciones incluyen variantes dinámicas (Dyn-Q4_K, Dyn-Q3_K, Dyn-Q2_K) e imatrix (etiqueta del repo).

## Capacidades

- Generación de texto y continuación de texto en turco e inglés (modelo base, sin modo chat).
- Capacidad de razonamiento y conocimiento general derivada del entrenamiento base; sin datos publicados de benchmarks que la cuantifiquen.
- Soporte de código y matemáticas: no confirmado explícitamente en la información disponible.
- Tool calling / function calling: no disponible (modelo base sin ajuste por instrucciones).
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad nativa.
- Capacidades multilingües limitadas a turco e inglés.
- Modo thinking, visión o audio: no disponible.
- Tokenización correcta de sufijos con apóstrofo en turco (`Ankara'da`, `Türkiye'nin`) cuando se usa el tokenizer `bilge` con el parche.

## Casos de uso

- Generación y continuación de texto en turco: el modelo puede completar artículos, informes o documentación en turco con una tokenización fiel al entrenamiento original, algo relevante para textos con sufijos y apóstrofos que los tokenizers BPE estándar segmentan de forma distinta.
- Investigación lingüística sobre turco: permite estudiar el comportamiento de un modelo entrenado explícitamente en turco frente a modelos multilingües, comparando tokenización y generación en corpus controlados.
- Fine-tuning posterior sobre tareas concretas: al ser un modelo base de 9B, sirve como punto de partida para ajuste supervisado o DPO en tareas de clasificación, extracción o generación en turco, con la ventaja de partir de un modelo con representación nativa del idioma.
- Despliegue en hardware de consumo: las cuantizaciones Q4_K_M (7,0 GB de VRAM mínima con offload completo) e IQ3_M (5,7 GB) permiten ejecutar el modelo en GPUs de 8-12 GB o en un Mac de 16 GB, habilitando prototipado local sin infraestructura cloud.
- Evaluación de calidad de cuantizaciones: el rango de 27 archivos desde F16 hasta IQ1_S permite medir la degradación de calidad por nivel de cuantización en un modelo de 9B, útil para decidir el punto de equilibrio tamaño/calidad en producción.
- Procesamiento de texto a gran escala en CPU: las variantes IQ2 e IQ1 (desde 3,8 GB de RAM mínima) permiten ejecutar el modelo en servidores sin GPU para tareas de generación de baja latencia crítica, aceptando la pérdida de calidad asociada.
- Integración en pipelines llama.cpp: con el parche aplicado, el modelo puede integrarse en herramientas basadas en llama.cpp que necesiten tokenización turca correcta, como sistemas de búsqueda semántica o generación aumentada por recuperación sobre corpus turcos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la información disponible. Los únicos datos de rendimiento son de velocidad de inferencia en RTX 5090 (32 GB, llama.cpp CUDA, todas las capas offloaded, un stream, `llama-bench -p 512 -n 128`), publicados solo para los siete archivos medidos en GPU inactiva:

| Archivo | Tamaño (GB) | bpw | VRAM mínima (offload completo) | RAM mínima (CPU) | Generación (tok/s) | Prompt (tok/s) |
|---|---:|---:|---:|---:|---:|---:|
| IQ2_XXS | 2,69 | 2,39 | 4,2 GB | 4,7 GB | 350 | 12.472 |
| IQ2_XS | 2,93 | 2,59 | 4,4 GB | 4,9 GB | 331 | 10.156 |
| IQ2_S | 3,10 | 2,74 | 4,6 GB | 5,1 GB | 324 | 10.147 |
| IQ1_S | 2,26 | 2,01 | 3,8 GB | 4,3 GB | 363 | 12.044 |
| IQ1_M | 2,42 | 2,15 | 3,9 GB | 4,4 GB | 336 | 9.362 |
| IQ2_M | 3,31 | 2,93 | 4,8 GB | 5,3 GB | 278 | 8.464 |
| Q2_K_S | 3,35 | 2,97 | 4,9 GB | 5,4 GB | 210 | 6.376 |

El resto de archivos figuran como `n/m` porque se midieron con la GPU compartida con otros procesos. Como referencia, el autor indica que la misma tarjeta sirve la build FP8 en vLLM a 139 tok/s por stream. En Mac mini M4 (16 GB, Metal, llama.cpp b13171 sin parchear, copia con tokenizer stock) no se publicaron cifras. La velocidad en CPU no se midió.

## Requisitos de hardware

- VRAM estimada para inferencia (offload completo): 19,6 GB para F16; 11,1 GB para Q8_0; 8,9 GB para Q6_K; 7,0 GB para Q4_K_M; 5,7 GB para IQ3_M; 4,2 GB para IQ2_XXS; 3,8 GB para IQ1_S.
- RAM mínima para inferencia en CPU: 20,1 GB para F16; 11,6 GB para Q8_0; 7,5 GB para Q4_K_M; 5,7 GB para IQ3_XXS; 4,3 GB para IQ1_S.
- GPU recomendadas: RTX 5090 (32 GB) para las cuantizaciones altas con offload completo; GPUs de 24 GB o más para Q8_0 y Q6_K; GPUs de 8-12 GB para Q4_K_M, Dyn-Q4_K y Q5_K_M; GPUs de 6 GB o Mac de 8 GB de RAM para Q3_K_M, Dyn-Q3_K e IQ3_M.
- Cabe en GPU de consumo: sí, desde Q4_K_M (7,0 GB) hacia abajo en tarjetas de 8 GB; las variantes IQ2 e IQ1 caben en 4-6 GB de VRAM.
- Opciones de despliegue: llama.cpp (requiere parche para el tokenizer `bilge` o usar el repo `-stock` con tokenizer `llama-bpe`); Ollama y LM Studio solo con la versión stock; vLLM para la build FP8 (139 tok/s por stream en RTX 5090).
- Latencia y throughput: en RTX 5090, 210-363 tok/s de generación y 6.376-12.472 tok/s de prompt para las variantes IQ2/IQ1 medidas; el resto de cuantizaciones sin datos fiables.

## Comparativa con modelos similares

No se dispone de datos de benchmarks del modelo ni de información sobre modelos comparables en la documentación proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable con alternativas de la misma categoría. Como referencia cualitativa, se trata de un modelo denso de 9B con foco en turco e inglés, licencia comunitaria propia y distribución exclusiva en GGUF a través de esta cuantización no oficial.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| risorc-Bilge-9B-GGUF | 9B | no disponible | bilge-community-1.0 | GGUF (llama.cpp, con parche) |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Es un modelo base: no mantiene conversaciones ni sigue instrucciones de forma nativa; no tiene plantilla de chat. Para uso conversacional requiere fine-tuning o prompting de continuación.
- La cuantización es no oficial y no está creada, probada ni respaldada por TÜBİTAK ni por TÜBİTAK BİLGEM; el autor lo advierte explícitamente.
- El tokenizer `bilge` no funciona en llama.cpp estándar, Ollama ni LM Studio hasta que se fusione el PR ggml-org/llama.cpp#34397; sin el parche hay que usar el repo `-stock`, que segmenta de forma distinta los sufijos con apóstrofo del turco.
- La licencia `bilge-community-1.0` es propia y distinta de las licencias open source habituales; es necesario revisar sus términos antes de cualquier uso comercial, ya que las restricciones concretas no se detallan en la información disponible.
- Riesgo de alucinación inherente a los modelos de lenguaje; no hay evaluaciones publicadas que lo cuantifiquen para este modelo.
- Sesgos conocidos: no documentados en la información disponible; al entrenarse principalmente en turco e inglés, el conocimiento de otras lenguas y culturas será limitado.
- Las cuantizaciones por debajo de Q3 (IQ2, IQ1) implican una pérdida clara de calidad según el propio autor; no se recomiendan para producción sensible a la precisión.
- El repo ocupa 155,1 GB; descargar el conjunto completo de 27 archivos requiere espacio de almacenamiento considerable.
- Los datos de velocidad publicados solo cubren siete archivos y una GPU concreta (RTX 5090); no hay mediciones en CPU ni en otras GPUs.
- Longitud de contexto no disponible: no se puede garantizar el comportamiento en contextos largos.

## Enlaces

- Repo Hugging Face: https://huggingface.co/risorc/risorc-Bilge-9B-GGUF
- Repo alternativo con tokenizer stock: https://huggingface.co/risorc/risorc-Bilge-9B-GGUF-stock
- Modelo base: https://huggingface.co/BILGEM-AI/Bilge-9B-base
- Licencia Bilge: https://bilge.gov.tr/license
- PR de llama.cpp para el tokenizer `bilge`: https://github.com/ggml-org/llama.cpp/pull/34397
- Sitio del cuantizador: https://risorc.com
- Repositorio llama.cpp: https://github.com/ggml-org/llama.cpp
