# SLM-Records/IvmeLabs__Ivme-Conversate-v3-Base

## Resumen

İvme-Conversate-v3-Base es un modelo de lenguaje decoder-only de 24,79 millones de parametros entrenado desde cero por IvmeLabs y distribuido en el Hub a traves de la cuenta SLM-Records. Forma parte de la serie İvme, una familia de modelos deliberadamente diminutos disenados para rendir por encima de su tamano. Se trata de un modelo base (sin ajuste por instrucciones) orientado a generacion de texto en ingles, con una ventana de contexto de 1024 tokens y licencia Apache 2.0.

La version v3 introduce cambios estructurales respecto a v2: una arquitectura mas profunda y estrecha (16 capas y dimension oculta de 320, frente a 10 capas y 384), dos modificaciones a nivel de atencion (QK-Norm y XSA, Exclusive Self Attention) y un tokenizador BPE personalizado con atomicidad de digitos (16.000 tokens de vocabulario). El entrenamiento se realizo con mezclas de datos publicas como FineWeb-Edu, DCLM-Baseline, SmolLM Corpus, FineWiki, FineMath y SimpleStories.

Su relevancia actual reside en servir como banco de pruebas abierto para experimentos de arquitectura de bajo coste: las modificaciones aplicadas y los resultados de benchmarks (mejora de 3,4 puntos en BLiMP y de la perplejidad en WikiText-2) son verificables y reproducibles por cualquiera con una GPU de consumo, lo que lo hace util para investigacion en modelos pequenos y para despliegues en entornos con recursos muy limitados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (sin MoE, sin recurrencia), con QK-Norm + XSA (Exclusive Self Attention) |
| Parametros totales | 24.787.520 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizables a 8/4 bits con herramientas estandar) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers, con custom_code) |

Detalles adicionales: 16 capas, dimension oculta de 320, FFN SwiGLU con dimension ~853, 8 cabezas de atencion completas (sin GQA, head_dim 40), RoPE con theta=10.000, normalizacion RMSNorm pre-norm, embeddings de entrada y salida atados, sin sesgos. Vocabulario de 16.000 tokens.

## Arquitectura y entrenamiento

El modelo emplea una arquitectura transformer densa decoder-only con atencion completa y sin recurrencia ni bucles. La principale innovacion estructural de v3 es la combinacion de QK-Norm (RMSNorm por cabeza aplicada a queries y claves antes de la rotacion RoPE y del producto escalar, para estabilidad de entrenamiento y mayor learning rate efectivo) y XSA (Exclusive Self Attention, arXiv:2603.09078). XSA elimina la componente autoredundante de la atencion restando de la salida y_i la proyeccion sobre el vector value propio v_i, sin anadir parametros y con coste computacional despreciable. Se eligio especificamente por su efecto sobre la coherencia y la dependencia de contexto a larga distancia en modelos pequenos.

El entrenamiento se realizo desde cero con Muon como optimizador y una mezcla de datos que incluye FineWeb-Edu, DCLM-Baseline 1.0, SmolLM Corpus, FineWiki, FineMath y SimpleStories. Respecto a v2, se redujo drasticamente el peso de Cosmopedia (de un 27% a un 5,6%) para priorizar texto web natural, y se reequilibrio el presupuesto de parametros: la tabla de embeddings pasa del 25,8% al 20,7% del total, invirtiendo esa diferencia en profundidad (16 capas en lugar de 10). El tokenizador BPE personalizado con digitos atomicos busca mejorar la representacion de operaciones aritmeticas. No se indican en la informacion disponible detalles sobre RLHF, DPO ni otra fase de alineacion posterior, coherente con que se trate de un modelo base.

## Capacidades

- Generacion de texto en ingles (continuacion, completado y redaccion).
- Razonamiento basico y coherencia multi-frase, reforzados por el aumento de profundidad y por XSA.
- Aritmetica basica mejorada en la representacion gracias al tokenizador con digitos atomicos (los resultados de ArithMark sugieren mejora de representacion, no necesariamente de razonamiento).
- Conocimiento factual limitado, propio de un modelo de 24,79M de parametros.
- Soporte multilingue: solo ingles.
- No se documenta soporte de tool calling, function calling ni agentes.
- No incluye modo pensamiento (thinking), vision, audio ni otras modalidades.
- Compatible con el pipeline de text-generation y con endpoints de Hugging Face.

## Casos de uso

- Investigacion de arquitectura de transformers pequenos: el modelo permite reproducir y validar modificaciones concretas (QK-Norm, XSA, relacion profundidad/ancho, tokenizador) con coste reducido en una GPU de consumo.
- Ensenanza y formacion tecnica: sirve para demostrar el impacto de decisiones de diseno (profundidad frente a anchura, mezcla de datos) en benchmarks como BLiMP o WikiText-2 dentro de un curso o taller.
- Despliegue en entornos con recursos minimos: con 24,79M de parametros y pesos de ~0,1 GB, es viable en dispositivos de borde, microcontroladores avanzados o Raspberry Pi para tareas de completado de texto y filtrado simple en ingles.
- Experimentos de cuantizacion y destilacion: como modelo base pequeno y abierto, es un objetivo manejable para probar tecnicas de cuantizacion, pruning o destilacion de modelos mayores.
- Generacion de texto corto de dominio restringido: dado su contexto de 1024 tokens, puede usarse para completar plantillas, resumenes breves o autocompletado en tareas muy acotadas en ingles.
- Benchmark de infraestructura de inferencia: permite medir latencia, throughput y calidad bajo distintas configuraciones (vLLM, llama.cpp, Ollama) con un coste computacional bajo, útil para calibrar pipelines de despliegue.
- Base para fine-tuning experimental: al ser un modelo base con licencia Apache 2.0, puede ajustarse para tareas especificas en ingles donde no se requiera conocimiento amplio ni contexto largo.

## Benchmarks y rendimiento

Resultados publicados por el autor (lm-evaluation-harness y ArithMark 3.0):

| Benchmark | v2 | v3 |
|---|---|---|
| WikiText-2 (byte perplexity) ↓ | 2.2250 | 2.1362 |
| BLiMP (macro-average) ↑ | 75,09% | 78,49% |
| ARC-Easy (acc) ↑ | 43,56% | 43,60% |
| ARC-Easy (acc_norm) ↑ | 39,98% | 39,02% |
| ARC-Challenge (acc_norm) ↑ | — | 24,06% |
| HellaSwag (acc_norm) ↑ | — | 28,82% |
| PIQA (acc_norm) ↑ | — | 57,78% |
| ArithMark-3 (acc_norm) ↑ | — | 34,70% |

Desglose en paradigmas BLiMP destacados:

| Paradigma | Precision |
|---|---|
| blimp_principle_A_case_1 | 100,00% |
| blimp_anaphor_number_agreement | 99,30% |
| blimp_determiner_noun_agreement_1 | 98,40% |
| blimp_sentential_negation_npi_licensor_present | 97,60% |
| blimp_anaphor_gender_agreement | 95,70% |

Paradigmas mas debiles (dependencias largas y restricciones de isla):

| Paradigma | Precision |
|---|---|
| blimp_wh_vs_that_with_gap_long_distance | 37,90% |
| blimp_left_branch_island_echo_question | 26,20% |
| blimp_sentential_subject_island | 41,50% |
| blimp_coordinate_structure_constraint_complex_left_branch | 42,10% |
| blimp_principle_A_reconstruction | 35,40% |

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (FP16/BF16): aproximadamente 50 MB de pesos mas overhead de activaciones y KV cache (contexto de 1024 tokens, 8 cabezas, head_dim 40); cabe holgadamente en cualquier GPU.
- En cuantizacion de 8 bits o 4 bits, el modelo ocupa decenas de MB, apto para CPU, movil o dispositivos de borde.
- GPU recomendadas: no requiere GPU dedicada; funciona en cualquier RTX, A100, H100 o incluso en CPU. Para pruebas de throughput se puede usar cualquier GPU de consumo (p. ej. RTX 4090) sin cuello de botella.
- Cabe en GPU de consumo sin problemas, y tambien en Raspberry Pi o entornos CPU.
- Opciones de despliegue: transformers (custom_code), llama.cpp (si se convierte a GGUF), Ollama, vLLM y TGI, siempre que se respete la implementacion de XSA y QK-Norm.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. Por el tamano, se espera latencia muy baja en GPU y moderada en CPU.

## Comparativa con modelos similares

No se dispone de datos de modelos comparables en la informacion proporcionada. Como referencia de categoria (modelos decoder-only de 20-50M de parametros, solo ingles, licencia abierta), podrian considerarse alternativas como TinyStories, GPT-2 small o modelos de la familia SmolLM, pero no se aportan cifras concretas de comparacion en esta ficha.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| İvme-Conversate-v3-Base | 24,79M | 1024 | Apache 2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: entrenado con corpus web (FineWeb-Edu, DCLM, SmolLM, FineWiki, FineMath, SimpleStories), por lo que puede heredar sesgos de esos datos; no se documenta analisis de sesgos.
- Riesgo de alucinacion: alto en conocimiento factual; los benchmarks muestran un conocimiento limitado (ARC-Easy ~43%, HellaSwag ~29%), propio de su tamano.
- Limitaciones de contexto e idioma: ventana de 1024 tokens e ingles unicamente. No apto para conversaciones largas ni para otros idiomas.
- Rendimiento en aritmetica: el tokenizador con digitos atomicos mejora la representacion, pero el modelo no resuelve razonamiento aritmetico complejo (ArithMark-3 34,70%, por encima del suelo aleatorio del 25% pero lejos de un uso fiable).
- Es un modelo base, no ajustado por instrucciones: no sigue ordenes de forma fiable y no esta alineado; requiere fine-tuning o prompting especifico para tareas concretas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de conservar avisos de licencia y atribucion. No se documentan restricciones adicionales.
- Caveats para produccion: no usar como fuente autoritativa de conocimiento, no usar en tareas criticas sin validacion humana y asumir que el rendimiento caera fuera del ingles o con prompts largos.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/IvmeLabs__Ivme-Conversate-v3-Base
- Paper XSA (Exclusive Self Attention): https://arxiv.org/abs/2603.09078
- lm-evaluation-harness: https://github.com/EleutherAI/lm-evaluation-harness
- ArithMark 3.0: https://huggingface.co/datasets/AxiomicLabs/Arithmark-3.0
- Datasets: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu, https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0, https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus, https://huggingface.co/datasets/HuggingFaceFW/finewiki, https://huggingface.co/datasets/HuggingFaceTB/finemath, https://huggingface.co/datasets/SimpleStories/SimpleStories
