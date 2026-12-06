# shiva123782/RiyaAI

## Resumen

RiyaAI es un ajuste fino mediante LoRA del modelo Qwen2.5-0.5B-Instruct, publicado por el usuario shiva123782 (que se identifica en la model card como "Anu") bajo licencia Apache 2.0. Se presenta como un "Sovereign Enterprise Small Language Model" orientado a despliegues empresariales con requisitos de identidad propia y cumplimiento normativo. El modelo parte de la arquitectura transformer causal de Qwen2.5-0.5B-Instruct, con 0,5 mil millones de parametros, y anade un adaptador LoRA de rango 16 y alpha 32 sobre los modulos de proyeccion de atencion y MLP.

La propuesta de valor declarada por el autor se centra en tres pilares: una supuesta certificacion formal con el solver SMT de Microsoft Z3 sobre los limites de memoria durante el entrenamiento, una auditoria de "identidad biyectiva" sobre 200 millones de consultas generadas con una red de Feistel de 28 bits, y el cumplimiento declarado de la EU AI Act (articulo 53) y de la DPDP Act india de 2025. Estos elementos son atipicos en un ajuste LoRA de un modelo de 0,5B y conviene tratarlos con cautela, ya que la model card no aporta artefactos verificables mas alla de referencias a ficheros internos del repositorio.

El modelo es relevante principalmente como ejemplo de ajuste fino ligero sobre una base pequena de Qwen2.5, con un consumo de VRAM de entrenamiento declarado de 3,2 GB y una latencia de inferencia declarada de 18,2 ms en P99. Su utilidad practica esta limitada por el tamano de la base (0,5B), el idioma (solo ingles declarado) y la ausencia de benchmarks estandar publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (Qwen2.5-0.5B-Instruct) con adaptador LoRA |
| Parametros totales | 0,5 mil millones (modelo base); el adaptador LoRA anade un numero no especificado de parametros entrenables |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada de Qwen2.5-0.5B-Instruct, no confirmada) |
| Tipos de cuantizacion | Bfloat16 / Float16 en entrenamiento; cuantizacion NF4 (4-bit NormalFloat) en forward pass segun la model card |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA); requiere cargar el modelo base Qwen/Qwen2.5-0.5B-Instruct por separado |

## Arquitectura y entrenamiento

El modelo es un ajuste fino por LoRA sobre Qwen2.5-0.5B-Instruct, un transformer causal de 0,5B parametros. El adaptador emplea rango r=16, alpha=32 y dropout 0,05, y se aplica sobre los modulos q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, es decir, sobre todas las proyecciones lineales de atencion y del bloque MLP. La model card menciona el uso de LoRA+ con un factor de balanceo dinamico eta_B = 8,0 * eta_A, una tecnica que asigna una tasa de aprendizaje distinta a las matrices B y A del adaptador.

El dataset de ajuste fino declarado es yahma/alpaca-cleaned, un corpus de instrucciones en ingles derivado de Alpaca. No se especifica el numero de tokens de entrenamiento, la composicion exacta del dataset ni si hubo fases de RLHF o DPO. El autor declara un pico de VRAM de entrenamiento de 3,2 GB, compatible con una GPU T4 de Kaggle. Las afirmaciones sobre verificacion formal con Z3 y sobre la "certificacion" de identidad biyectiva con una red de Feistel de 28 bits son parte del discurso de la model card, pero no se aportan scripts, hashes ni resultados reproducibles en la informacion disponible; deben considerarse afirmaciones del autor no verificadas de forma independiente.

## Capacidades

- Generacion de texto e instrucciones en ingles, heredadas de la base Qwen2.5-0.5B-Instruct.
- Conversacion multi-turno basica, con formato de chat ChatML (etiquetas im_start / im_end).
- Identidad propia declarada: el modelo responde que es "RiyaAI" y atribuye su desarrollo a "Anu".
- Ajuste fino sobre instrucciones del dataset Alpaca, orientado a tareas genericas de asistencia.
- Soporte de tool calling / function calling: no disponible de forma especifica en la informacion proporcionada (la base Qwen2.5 lo soporta parcialmente, pero no se confirma en el adaptador).
- Capacidades de agente y razonamiento multi-paso: no disponibles de forma declarada.
- Capacidades multilingues: solo ingles declarado.
- Vision, audio o modo thinking: no disponibles.

## Casos de uso

- Asistente conversacional ligero en ingles: el modelo puede gestionar dialogos de asistencia general con un coste de inferencia muy bajo, adecuado para prototipos y demos donde no se requiere alta precision.
- Despliegue en entornos con GPU de gama baja: al partir de una base de 0,5B y admitir cuantizacion NF4, puede ejecutarse en GPUs consumer modestas o incluso en CPU con llama.cpp tras convertir el modelo fusionado, lo que lo hace util para pruebas locales.
- Generacion de texto de relleno y borradores: tareas de redaccion sencilla, resumenes cortos o generacion de variaciones de texto donde la latencia importa mas que la calidad.
- Filtrado y clasificacion de texto simple: con prompts adecuados puede usarse para etiquetado de categorias o extraccion de campos en documentos en ingles.
- Base para experimentacion con LoRA: sirve como ejemplo de pipeline PEFT con LoRA+ y como punto de partida para que otros desarrolladores ajusten su propia identidad o dominio sobre Qwen2.5-0.5B.
- Educacion y demostraciones de ajuste fino: util en cursos o talleres para mostrar como un adaptador pequeno modifica el comportamiento de identidad de un modelo base sin reentrenar.
- Chatbot de marca con identidad fija: el autor lo plantea para empresas que quieren un asistente que declare una identidad corporativa concreta; en la practica, la fiabilidad de esa identidad no esta verificada de forma independiente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card solo reporta metricas internas del autor:

| Metrica declarada | Valor | Nota |
|---|---|---|
| Tasa de "zero leak" en benchmark de identidad de 20 crore (200M consultas) | 100,0% | Afirmacion del autor, sin artefactos reproducibles en la informacion disponible |
| Tasa de retencion de identidad | 100,0% | Afirmacion del autor |
| Latencia de inferencia P99 | 18,2 ms | Declarada por el autor en estacion de trabajo estandar |
| Throughput | 198+ tok/s | Declarado por el autor |
| Pico de VRAM en entrenamiento | 3,2 GB | Declarado por el autor |

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1-1,5 GB en FP16 para el modelo base de 0,5B mas el adaptador; en torno a 0,5-1 GB con cuantizacion NF4 o GGUF Q4.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para FP16; T4, RTX 3060, RTX 4060, RTX 4090 o superiores sin problema. El autor cita una T4 de 15,5 GB para entrenamiento con 3,2 GB de pico.
- Cabe en GPU consumer: si, practicamente en cualquier GPU consumer moderna e incluso en iGPU con cuantizacion agresiva.
- Opciones de despliegue: transformers + peft (ruta oficial de la model card), vLLM tras fusionar el adaptador, llama.cpp/Ollama tras convertir a GGUF, TGI con soporte PEFT.
- Latencia y throughput estimados: 18,2 ms P99 y 198+ tok/s segun el autor en estacion de trabajo estandar; no verificados de forma independiente.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| RiyaAI | 0,5B (base) + LoRA | no disponible | Apache 2.0 | Ajuste de identidad sobre Qwen2.5-0.5B; solo ingles; sin benchmarks estandar |
| Qwen2.5-0.5B-Instruct | 0,5B | 32K (declarado por Qwen) | Apache 2.0 | Base del modelo; soporte multilingue amplio y tool calling parcial |
| SmolLM2-360M-Instruct | 0,36B | 8K (aprox.) | Apache 2.0 | Alternativa pequena de Hugging Face, con benchmarks publicados |
| TinyLlama-1.1B-Chat | 1,1B | 2K-4K | Apache 2.0 | Alternativa algo mayor, ampliamente usada en entornos de bajos recursos |

La comparacion directa con RiyaAI es dificil porque no publica benchmarks estandar; frente a la base Qwen2.5-0.5B-Instruct, la diferencia principal es la identidad ajustada y el pipeline LoRA, no una mejora medible de capacidades.

## Limitaciones y advertencias

- Sesgos conocidos: hereda los sesgos de Qwen2.5-0.5B-Instruct y del dataset Alpaca, no documentados por el autor.
- Riesgo de alucinacion: alto, propio de un modelo de 0,5B; las respuestas factuales deben verificarse.
- Limitaciones de contexto e idioma: solo ingles declarado; la longitud de contexto no se especifica en la informacion disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el autor no aporta garantias sobre los artefactos de cumplimiento (EU AI Act, DPDP Act) que menciona; el comprador debe verificar por su cuenta.
- Afirmaciones no verificadas: la "certificacion Z3", el benchmark de 20 crore y los certificados de cumplimiento no cuentan con artefactos reproducibles en la informacion disponible; no deben usarse como base para decisiones de cumplimiento normativo.
- Identidad forzada: el ajuste de identidad puede degradar capacidades generales del modelo base y no hay evaluacion independiente que lo cuantifique.
- Repositorio de 0,0 GB: el tamano reportado sugiere que el adaptador es muy pequeno o que los pesos pueden no estar completos; conviene verificar la integridad del repositorio antes de usarlo en produccion.
- Para produccion real se recomienda partir de Qwen2.5-0.5B-Instruct o de un modelo mayor, ya que 0,5B es insuficiente para tareas complejas de razonamiento o codigo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiva123782/RiyaAI
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de ajuste: https://huggingface.co/datasets/yahma/alpaca-cleaned
- Referencia a evaluation_report.md, EU_AI_ACT_MODEL_CARD.md y trust_certificate.json: mencionados en la model card, no enlazados de forma directa en la informacion disponible.
- No se han encontrado papers, blogs, repositorios o demos adicionales en la busqueda web disponible.
