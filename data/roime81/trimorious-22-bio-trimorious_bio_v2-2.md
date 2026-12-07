# roime81/trimorious-22-bio-TRIMORIOUS_BIO_v2.2

## Resumen

TRIMORIOUS 2.2-BIO C2 es un modelo de lenguaje causal de tipo Mixture-of-Experts (MoE) disperso con 1.342.400.512 parametros totales y 889 millones de parametros activos por token, desarrollado por el usuario roime81. Esta orientado a dominios cientificos, concretamente biologia, genomica y medicina, e incorpora un pipeline de ajuste supervisado con cadenas de razonamiento (chain-of-thought) para derivaciones cientificas y matematicas. La version 2.2 supone una modernizacion arquitectonica respecto a iteraciones anteriores: atencion con consultas agrupadas (GQA), embeddings posicionales rotatorios (RoPE), redes de expertos con activacion SwiGLU y enrutamiento Top-2 sobre cuatro expertos por capa.

El modelo se distribuye bajo licencia Apache 2.0, con pesos en formato safetensors y un repositorio de 15,6 GB. Su ventana de contexto no esta documentada en la model card. El checkpoint publicado se describe explicitamente como una linea base MVP en fase de staging, con metricas iniciales de zero-shot que reflejan viabilidad estructural temprana y no convergencia plena, lo que condiciona cualquier evaluacion de produccion.

Por su tamano y su especializacion, el modelo es relevante como banco de pruebas para arquitecturas MoE de escala pequena aplicadas a dominios cientificos, no como sustituto de modelos generalistas de mayor escala. La combinacion de vocabulario cientifico unificado de 32.768 tokens y ajuste con enmascaramiento de perdida en respuestas del asistente sugiere un diseno orientado a asistentes tecnicos de dominio cerrado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal con Mixture-of-Experts disperso (Top-2 de 4 expertos por capa), GQA, RoPE, SwiGLU |
| Parametros totales | 1.342.400.512 (1,34B) |
| Parametros activos | 889M (enrutamiento Top-2) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (carga via transformers con trust_remote_code) |

Otros datos tecnicos declarados: 18 capas, atencion con 16 cabezas de consulta y 16 cabezas clave-valor, vocabulario de 32.768 tokens (BPE cientifico unificado).

## Arquitectura y entrenamiento

La arquitectura es un transformer causal con capas MoE: cada una de las 18 capas contiene cuatro redes de expertos con activacion SwiGLU y un enrutador que selecciona los dos expertos mas probables por token, lo que da lugar a 889M parametros activos sobre 1,34B totales. La atencion usa consultas agrupadas con 16 cabezas de consulta y 16 de clave-valor, y las posiciones se codifican mediante RoPE. El vocabulario de 32.768 tokens se describe como BPE cientifico unificado, pensado para secuencias de ADN, ARN y proteinas junto con texto cientifico general.

El entrenamiento se articula en tres fases declaradas. Primero, un preentrenamiento "omnidisciplinar" sobre un corpus intercalado de biologia y genomica (secuencias de ADN, ARN y proteomica), matematicas y optimizacion, y conocimiento general y literatura cientifica; no se especifica el numero de tokens. Segundo, un ajuste supervisado (SFT) con datasets cargados de razonamiento que integran rutas de chain-of-thought para derivaciones cientificas y matematicas, aplicando enmascaramiento de perdida para calcular la entropia cruzada unicamente sobre las respuestas del asistente. Tercero, registro de metricas en Weights & Biases: perdida de entropia cruzada, perdida auxiliar de balanceo de carga del enrutador, utilizacion y densidad de asignacion de expertos, y normas de gradiente. No se documenta RLHF ni DPO, ni innovaciones como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto causal en ingles con enfasis en contenido cientifico y biomedico.
- Razonamiento paso a paso mediante chain-of-thought entrenado por SFT para derivaciones cientificas y matematicas.
- Procesamiento de secuencias biologicas: ADN, ARN y proteomica, gracias al vocabulario BPE cientifico unificado.
- Razonamiento matematico multi-paso (evaluado de forma declarada en GSM8K).
- Respuesta a preguntas sobre literatura biomedica (evaluado en PubMedQA) y ciencia de nivel graduado (GPQA).
- Conversacion multi-turno con enmascaramiento de perdida en respuestas del asistente durante el SFT.
- Tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso orquestado: no disponible.
- Capacidades multilingues: no disponibles; solo se declara ingles.
- Vision, audio o modo thinking explicito: no disponibles.

## Casos de uso

- Asistente de literatura biomedica: el modelo puede responder preguntas sobre articulos y conceptos medicos apoyandose en su preentrenamiento sobre literatura cientifica y su ajuste con PubMedQA, adecuado para entornos de investigacion donde se requiera un primer borrador de respuesta trazable.
- Analisis de secuencias genomicas: con un vocabulario BPE que cubre ADN, ARN y proteomica, puede emplearse para tareas de anotacion, resumen o generacion de hipotesis sobre fragmentos de secuencia en pipelines bioinformaticos.
- Tutor de razonamiento matematico y cientifico: su entrenamiento en chain-of-thought permite generar derivaciones paso a paso, util en herramientas educativas de nivel universitario que necesiten explicar el proceso y no solo el resultado.
- Generacion de documentacion tecnica de laboratorio: redaccion de protocolos, resumenes de experimentos y notas tecnicas en ingles, aprovechando el sesgo cientifico del corpus de preentrenamiento.
- Prototipado de asistentes de dominio cerrado: al ser un MoE de 1,34B con 889M activos, sirve como base para experimentar con enrutamiento de expertos y ajuste fino en nichos cientificos antes de escalar a modelos mayores.
- Extraccion de conocimiento estructurado de textos cientificos: generacion de resumenes y respuestas a preguntas sobre pasajes de literatura, integrable en pipelines de recuperacion aumentada (RAG) sobre repositorios biomedicos.
- Investigacion sobre arquitecturas MoE eficientes: su huella de 15,6 GB en safetensors y su configuracion Top-2 lo hacen util como objeto de estudio de balanceo de carga y utilizacion de expertos, con metricas ya instrumentadas en W&B.

## Benchmarks y rendimiento

No se han publicado resultados numericos de benchmarks en la informacion disponible. La model card menciona que el modelo se ha integrado en un marco de evaluacion con PubMedQA, GPQA y GSM8K, pero no incluye cifras y advierte que el checkpoint es una linea base MVP en staging cuyas metricas iniciales de zero-shot reflejan viabilidad estructural temprana, no convergencia.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32): aproximadamente 5,4 GB solo para pesos, mas activaciones y cache KV; en bf16/fp16, unos 2,7 GB para pesos.
- Cuantizacion: no se publican pesos GGUF ni cuantizados; habria que generarlos a partir de los safetensors. Una cuantizacion a 8 bits rondaria 1,4 GB y a 4 bits unos 0,7 GB de pesos.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas (RTX 3060, 4060, 4070, 4090) deberia poder cargar el modelo en bf16; para produccion con concurrencia, A100 o H100 aportan margen para lotes mayores.
- Cabe en GPU consumer: si, en principio en todas las RTX con 8 GB o mas en bf16, aunque la longitud de contexto no documentada impide estimar con precision el consumo de cache KV.
- Opciones de despliegue: transformers con `trust_remote_code=True` es la via documentada; vLLM, llama.cpp, Ollama y TGI no estan confirmados porque el modelo requiere codigo remoto y su arquitectura MoE personalizada puede no estar soportada por esos motores sin adaptacion.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros totales / activos | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TRIMORIOUS 2.2-BIO | 1,34B / 889M (MoE Top-2) | no disponible | Apache 2.0 | Hugging Face, safetensors | Especializado en biologia y ciencia, solo ingles, checkpoint MVP |
| OLMoE-1B-7B | 6,9B / 1,3B (MoE) | 4.096 tokens | Apache 2.0 | Hugging Face, safetensors y GGUF | Generalista, multilingue, con benchmarks publicados |
| TinyLlama-1.1B | 1,1B denso | 2.048 tokens | Apache 2.0 | Hugging Face, amplio ecosistema | Generalista, sin especializacion cientifica |
| Qwen2.5-1.5B | 1,5B denso | 32.768 tokens | Apache 2.0 | Hugging Face, GGUF, vLLM, Ollama | Generalista, multilingue, contexto largo |

La comparacion es orientativa: TRIMORIOUS 2.2-BIO no publica benchmarks ni contexto, y su checkpoint declarado como staging limita la comparacion de rendimiento con alternativas consolidadas.

## Limitaciones y advertencias

- Checkpoint en fase MVP/staging: la propia model card advierte que las metricas reflejan viabilidad estructural temprana, no convergencia; no es apto para produccion sin validacion propia.
- Solo ingles: no se declara soporte de castellano ni de otros idiomas, lo que limita su uso en entornos hispanohablantes sin ajuste adicional.
- Longitud de contexto no documentada: no se puede planificar el uso en tareas de contexto largo ni estimar el consumo de cache KV.
- Riesgo de alucinacion: al ser un modelo de 1,34B con entrenamiento cientifico, puede generar referencias, cifras o secuencias plausibles pero incorrectas, especialmente en dominios biomedicos donde el error tiene consecuencias.
- Sesgos: no se documentan evaluaciones de sesgo, toxicidad ni robustez; el corpus de preentrenamiento no se describe en composicion ni proporciones.
- Requiere `trust_remote_code=True`: implica ejecutar codigo del autor del repositorio, lo que anade riesgo de seguridad en despliegues.
- Sin soporte confirmado en motores de inferencia estandar (vLLM, llama.cpp, Ollama, TGI) debido a la arquitectura MoE personalizada.
- Licencia Apache 2.0: permite uso comercial, pero la ausencia de benchmarks y de garantias de calidad traslada toda la responsabilidad de validacion al integrador.
- Sin datos de tool calling ni de orquestacion de agentes: no debe asumirse compatibilidad con frameworks de agentes sin pruebas previas.

## Enlaces

- Hugging Face: https://huggingface.co/roime81/trimorious-22-bio-TRIMORIOUS_BIO_v2.2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la informacion disponible.
