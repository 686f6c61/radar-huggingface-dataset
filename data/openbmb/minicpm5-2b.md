# openbmb/MiniCPM5-2B

## Resumen

MiniCPM5-2B es un modelo de lenguaje denso de 2.000 millones de parametros desarrollado por OpenBMB (grupo de investigacion asociado a la Universidad de Tsinghua), segundo miembro de la familia MiniCPM5 tras MiniCPM5-1B. Se presenta como un transformer denso orientado a despliegue local, on-device y entornos con recursos limitados, con un recetario de entrenamiento escalado respecto al modelo de 1B.

El modelo destaca por su posicionamiento en la categoria de 2B: el autor lo describe como SOTA open source en su clase y competitivo con modelos de 4B en tareas de codigo, matematicas, comprension de contexto largo, uso de herramientas y tareas agenticas. Incorpora soporte explicito de long-context y tool-calling, dos capacidades poco habituales en modelos de este tamano.

Su relevancia actual radica en la combinacion de licencia Apache 2.0, pesos en safetensors compatibles con transformers y una ventana de contexto amplia, lo que lo hace atractivo para despliegues en edge, asistentes locales y pipelines de agentes con restricciones de memoria.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (familia llama, segun tags) |
| Parametros totales | 2B (denominacion del modelo; recuento exacto no disponible) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible (etiquetado como long-context) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (en) y chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

MiniCPM5-2B es un transformer denso de 2B parametros que reutiliza y escala el recetario de entrenamiento de MiniCPM5-1B. La model card lo describe como un "dense 2B Transformer" con arquitectura compatible con la familia llama (tag `llama`), lo que facilita su integracion en el ecosistema transformers y en motores de inferencia estandar.

El entrenamiento se apoya en un conjunto de datasets propios de OpenBMB: Ultra-FineWeb, UltraX-Preview y Ultra-FineWeb-L3 para datos web de preentrenamiento; UltraData-Math y UltraData-Code para dominios especializados; y UltraData-SFT-2605, UltraData-SFT-Agent-2609 y UltraData-RL-2609 para las fases de ajuste supervisado, agentes y refuerzo. La presencia de un dataset especifico de RL (UltraData-RL-2609) y otro de agentes (UltraData-SFT-Agent-2609) indica que el modelo fue optimizado explicitamente para tool calling y flujos multi-paso. No se dispone en la informacion proporcionada del numero exacto de tokens de entrenamiento, la composicion porcentual del dataset ni los detalles del algoritmo de RL empleado.

## Capacidades

- Generacion de texto conversacional en ingles y chino.
- Razonamiento en codigo y matematicas, con enfasis declarado en estas areas frente a modelos de tamano comparable.
- Comprension de contexto largo (etiqueta `long-context`), aunque la longitud exacta no esta publicada.
- Tool calling / function calling, respaldado por datasets especificos de agentes y RL.
- Razonamiento multi-paso y comportamiento agentico.
- Seguimiento de instrucciones (dimension evaluada en el radar de capacidades del autor).
- Conocimiento general.
- Despliegue orientado a on-device y edge AI.
- No se mencionan capacidades de vision, audio ni modo de razonamiento explicito con etiquetas think en la informacion disponible.

## Casos de uso

- Asistentes locales en dispositivos: con 2B parametros y pesos safetensors, el modelo puede ejecutarse en portatiles, moviles de gama alta o mini-PCs para asistentes conversacionales en ingles y chino sin depender de la nube.
- Agentes con tool calling en entornos con recursos limitados: su entrenamiento con UltraData-SFT-Agent-2609 y UltraData-RL-2609 lo hace adecuado para orquestar llamadas a APIs y funciones en pipelines agenticos que corren en hardware modesto.
- Generacion y revision de codigo en IDE locales: el enfasis declarado en code reasoning permite usarlo como copiloto offline en editores, con latencia baja al estar cuantizado en GPU de consumo.
- Analisis de documentos largos: la ventana de contexto extendida facilita resumir contratos, informes o historiales de conversacion sin trocear en exceso.
- Atencion al cliente automatizada bilingue (en/zh): conversaciones multi-turno con contexto largo y seguimiento de instrucciones para flujos de soporte.
- Procesamiento en el borde (edge AI) para IoT industrial o automocion: el tamano reducido permite inferencia en dispositivos con memoria restringida y requisitos de privacidad.
- Evaluacion comparativa y research: como baseline open source de 2B para experimentos de RL y agentes, gracias a la licencia Apache 2.0 y a los datasets publicados por OpenBMB.

## Benchmarks y rendimiento

La model card no incluye una tabla numerica de benchmarks en la informacion proporcionada; solo presenta un radar de capacidades normalizado por dimension (Code Reasoning, Math Reasoning, Instruction Following, General Knowledge, Long Context, Tool Use, entre otras) que compara MiniCPM5-2B con modelos de la clase 4B. No se han publicado resultados numericos de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el tamano del repo (5,0 GB) sugiere pesos en precision alta (probablemente bf16/fp16) y, por tanto, un requisito de VRAM en torno a 4-6 GB en fp16 y bastante menos con cuantizacion de 4 bits.
- GPU recomendadas: no especificadas por el autor. Por tamano, es compatible con GPU de consumo como RTX 3060, RTX 4070 o RTX 4090, y con aceleradores de datacenter (A100, H100) para despliegues de mayor throughput.
- Cabe en GPU de consumo: si, previsiblemente en cualquier GPU con 6 GB o mas de VRAM en fp16 y en GPUs de 4 GB con cuantizacion.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag `text-generation-inference`), endpoints compatibles y despliegue en Amazon SageMaker (tag `deploy:sagemaker`). No se mencionan llama.cpp, Ollama ni vLLM en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| MiniCPM5-2B | 2B (denso) | No disponible (long-context) | Apache 2.0 | Hugging Face, transformers, TGI, SageMaker | SOTA declarado en clase 2B; competitivo con 4B |
| MiniCPM5-1B | 1B (denso) | No disponible | Apache 2.0 | Hugging Face | Version anterior de la misma familia |
| Modelos de 4B comparados en el radar | ~4B | No disponible | No disponible | No disponible | El autor los usa como referencia cualitativa sin nombrarlos |

No se dispone de datos numericos de benchmarks ni de especificaciones detalladas de los modelos de 4B usados como referencia en el radar del autor.

## Limitaciones y advertencias

- Idiomas: solo se declaran ingles y chino; el rendimiento en castellano u otros idiomas no esta garantizado.
- Riesgo de alucinacion: inherente a modelos de 2B; el conocimiento general es una de las dimensiones mas debiles del radar publicado.
- Longitud de contexto: aunque se etiqueta como long-context, no se publica la cifra exacta, lo que dificulta planificar despliegues con ventanas muy largas.
- Sesgos: no se documentan sesgos conocidos en la informacion proporcionada; al entrenarse con datos web (Ultra-FineWeb) es previsible que herede sesgos de esas fuentes.
- Licencia Apache 2.0: permisiva para uso comercial, pero conviene revisar las condiciones de los datasets subyacentes si se redistribuye el modelo.
- Caveat de produccion: el recuento de parametros no esta verificado y el tamano del repo (5,0 GB) es mayor de lo esperable para 2B en bf16, por lo que conviene comprobar los ficheros de pesos antes de dimensionar infraestructura.
- No se mencionan capacidades multimodales ni modo de razonamiento explicito; no asumir su disponibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/openbmb/MiniCPM5-2B
- Model card en chino: https://huggingface.co/openbmb/MiniCPM5-2B/blob/main/README-cn.md
- MiniCPM5-1B: https://huggingface.co/openbmb/MiniCPM5-1B
- MiniCPM Tech Report (arXiv 2506.07900): https://arxiv.org/pdf/2506.07900
- Repositorio GitHub: https://github.com/OpenBMB/MiniCPM
- Documentacion MiniCPM Wiki: https://openbmb.cn/docs/
- UltraData: https://ultradata.openbmb.cn/
- Demo online: https://huggingface.co/spaces/openbmb/MiniCPM5-2B-Demo
