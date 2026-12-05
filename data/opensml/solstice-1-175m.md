# OpenSML/Solstice-1-175M

## Resumen

Solstice-1-175M es un modelo de lenguaje conversacional en ingles de 174.202.432 parametros (redondeado a 175M), desarrollado desde cero por William Zebrowski bajo el sello OpenSML. Se trata de un transformer denso de 44 capas con atencion multi-query (9 cabezas de consulta, 3 de clave-valor), entrenado sobre 42.001.367.040 posiciones de token y afinado posteriormente en tres etapas de adaptadores para conversacion corta, comprension lectora y seguimiento de instrucciones. Su relevancia actual radica en que demuestra que es viable entrenar un modelo de este tamano integramente en hardware de consumo Apple Silicon: cinco equipos Mac con computo BF16 y pesos maestros en FP32.

El modelo se distribuye en formato MLX nativo con pesos fusionados en FP32 safetensors, lo que lo hace directamente ejecutable en Macs con chip de la serie M. Su ventana de contexto es de 2.048 tokens, incluyendo historial de conversacion y salida generada, una cifra modesta pero coherente con su categoria de "small language model". La licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

Se posiciona como una "research preview" mas que como un modelo de produccion: sus resultados en benchmarks de conocimiento (ARC, PIQA, HellaSwag) y de seguimiento de instrucciones (IFEval) estan por debajo de modelos del mismo orden de magnitud entrenados con presupuestos industriales, pero superan a su predecesor OpenSML-150M en todas las metricas publicadas. Es relevante para investigadores interesados en recetas de entrenamiento de bajo coste, en el ecosistema MLX y en la reproducibilidad de pipelines completos desde cero.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso decoder-only, 44 capas, ancho oculto 576, SwiGLU de 1.536 |
| Parametros totales | 174.202.432 (175M redondeado) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 2.048 tokens (historial + salida) |
| Tipos de cuantizacion | no disponible (release en FP32 safetensors; sin variantes GGUF/INT4 publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (FP32 fusionado), libreria MLX |
| Atencion | 9 cabezas de consulta, 3 cabezas KV, dimension de cabeza 64, RoPE base 10.000, normalizacion Q/K |
| Normalizacion | RMSNorm |
| Embeddings | atados (tied embeddings) |
| Tokenizer | BPE byte-level de 32.000 tokens (reutilizado de OpenSML) |
| Tokens de preentrenamiento | 42.001.367.040 posiciones procesadas |
| Tamano del repo | 0,7 GB |

## Arquitectura y entrenamiento

Solstice-1-175M es un transformer decoder-only denso con 44 capas y ancho oculto de 576, usando SwiGLU con dimension intermedia de 1.536. Emplea atencion multi-query con 9 cabezas de consulta y solo 3 de clave-valor (dimension de cabeza 64), lo que reduce el coste de memoria del KV cache. Incorpora RoPE con base 10.000, RMSNorm, normalizacion de Q y K, y embeddings atados entre entrada y salida. El tokenizer es un BPE byte-level de 32.000 tokens reutilizado del linaje OpenSML, aunque el autor aclara que el linaje de pesos es independiente de OpenSML-150M y OpenSML-JSONLite-175M.

El preentrenamiento parte de pesos aleatorios y se ejecuta sobre cinco workers Apple Silicon con computo BF16 y pesos maestros, gradientes y estado del optimizador en FP32. La longitud de secuencia es de 2.048 tokens y el batch acumulado produce 131.072 posiciones de token por actualizacion. Se usa AdamW con betas (0,9, 0,95), weight decay 0,1 y clipping de gradiente en 1. La mezcla de datos en los primeros 36.801B tokens es 70% FineWeb-Edu, 20% DCLM-Edu y 10% English FineWiki; en los 5.200B tokens restantes la composicion cambia a 56% FineWeb-Edu, 16% DCLM-Edu, 8% FineWiki, 15% Python (espejo publico de Stack-Edu) y 5% SQL. Tras el preentrenamiento se aplican tres etapas de fine-tuning con adaptadores para conversacion corta, comprension lectora (SQuAD v2, SciQ) e instrucciones (SmolTalk, SmolTalk-2). No se documenta en la informacion disponible el uso de RLHF o DPO.

## Capacidades

- Generacion de texto en ingles con modo conversacional multi-turno dentro de la ventana de 2.048 tokens.
- Seguimiento de instrucciones explicitas, evaluado con IFEval en sus cuatro variantes (strict/loose, prompt/instruction).
- Comprension lectora y respuesta a preguntas sobre pasajes, gracias al afinado con SQuAD v2 y SciQ.
- Generacion de codigo Python y consultas SQL, incorporadas en la fase final del preentrenamiento (15% y 5% de la mezcla).
- Razonamiento basico de sentido comun y conocimiento enciclopedico de nivel escolar, medido en ARC Easy/Challenge, PIQA y HellaSwag.
- Capacidad de parada natural de respuesta (99,48% en el panel de conversacion) y baja tasa de repeticion (1,56% de flags).
- No se documenta soporte de tool calling, function calling, agentes multi-paso, vision, audio ni modo de razonamiento extendido (thinking).

## Casos de uso

- Prototipado de asistentes conversacionales en ingles sobre Mac: el modelo se ejecuta de forma nativa con MLX en Apple Silicon y su ventana de 2.048 tokens cubre intercambios cortos de soporte o FAQ sin necesidad de infraestructura GPU dedicada.
- Investigacion en recetas de entrenamiento de bajo coste: el release incluye registros de entrenamiento, runner MLX, informe tecnico y datos de evaluacion, lo que permite reproducir o extender el pipeline desde cero en cinco Macs.
- Clasificacion y puntuacion por verosimilitud: al ser un modelo pequeno con scoring FP32 documentado, sirve para tareas de eleccion multiple y ranking de respuestas (ARC, HellaSwag) en entornos de investigacion.
- Generacion asistida de codigo Python y SQL en entornos educativos: el modelo ha visto corpus Stack-Edu de ambos lenguajes y puede completar fragmentos simples, aunque no debe usarse como generador de codigo de produccion sin revision.
- Respuesta a preguntas sobre documentos cortos: el afinado con SQuAD v2 y SciQ lo hace util para extraer respuestas de pasajes de hasta 2.048 tokens en aplicaciones de lectura comprensiva.
- Evaluacion comparativa de modelos pequenos: su publicacion de resultados en IFEval, ARC, PIQA y HellaSwag con protocolo detallado lo convierte en una linea base reproducible para investigacion en modelos de menos de 200M de parametros.
- Educacion e investigacion docente: al ser Apache-2.0 y ejecutable en hardware de consumo, puede desplegarse en aulas o laboratorios para demostrar el funcionamiento interno de un LLM sin coste de API.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes; en conocimiento, formato acc / acc_norm):

| Benchmark | Solstice-1-175M | OpenSML-150M |
|---|---|---|
| ARC Easy | 62,58 / 62,33 | 56,65 / 55,43 |
| ARC Challenge | 29,35 / 30,89 | 26,02 / 29,52 |
| PIQA | 66,49 / 66,21 | 64,53 / 64,09 |
| HellaSwag | 32,85 / 39,40 | 30,55 / 33,94 |

| IFEval (accuracy) | Solstice-1-175M | OpenSML-150M |
|---|---|---|
| Strict prompts | 17,93% | 15,16% |
| Strict instructions | 30,10% | 25,30% |
| Loose prompts | 19,22% | 15,71% |
| Loose instructions | 32,49% | 25,78% |

| Panel de conversacion | Solstice-1-175M |
|---|---|
| Precision en casos objetivos | 59,44% |
| Parada natural | 99,48% |
| Flags de repeticion | 1,56% |

En el test reservado de autoria propia, Solstice alcanza 51,9% frente a 20,0% tras SFT 1 y 25,9% tras SFT 2. En un panel reutilizado mas antiguo las puntuaciones son 53,84%, 52,13% y 54,55%, lo que indica que la ultima etapa no mejora todas las medidas. El autor advierte que las diferencias no han sido sometidas a test de significancia estadistica y que las implementaciones y formatos de chat difieren entre modelos.

## Requisitos de hardware

- VRAM estimada: al tratarse de 175M de parametros en FP32, los pesos ocupan aproximadamente 0,7 GB; en BF16 o FP16 bajan a unos 0,35 GB. El KV cache para 2.048 tokens con 3 cabezas KV y dimension 64 es minimo (del orden de decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 1-2 GB de memoria libre puede alojar el modelo en FP16; no requiere A100 ni H100. En el ecosistema Apple, cualquier chip M1 o superior con 8 GB unificados es suficiente.
- Cabe holgadamente en GPU de consumo: RTX 3060, RTX 4060, RTX 4090, asi como en Macs con Apple Silicon.
- Opciones de despliegue: el release oficial es MLX nativo (libreria `mlx`), con runner incluido en el repositorio. No se publican pesos GGUF, por lo que llama.cpp y Ollama no son compatibles de forma directa sin conversion previa. vLLM y TGI no soportan MLX de forma nativa; seria necesario convertir los pesos a safetensors estandar de PyTorch.
- Latencia y throughput: no se han publicado mediciones de latencia o tokens por segundo en la informacion disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Solstice-1-175M | 174,2M | 2.048 | Apache-2.0 | MLX safetensors FP32 | Entrenado desde cero en 5 Macs; IFEval strict prompts 17,93% |
| OpenSML-150M | ~150M | no disponible | no disponible | no disponible | Predecesor directo del mismo autor; peor en todas las metricas publicadas |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 | Apache-2.0 | safetensors, GGUF | Referencia de la categoria; su corpus (smollm-corpus) alimenta parte del entrenamiento de Solstice, pero no se dispone de comparacion directa en la informacion |
| Qwen2.5-0.5B | 494M | 32.768 | Apache-2.0 | safetensors, GGUF | Categoria superior en tamano y contexto; no comparable directamente por escala |

La comparacion directa solo esta documentada frente a OpenSML-150M. Para el resto de alternativas no se han publicado resultados cruzados en la informacion disponible.

## Limitaciones y advertencias

- Modelo unicamente en ingles: no soporta castellano ni otros idiomas de forma fiable.
- Ventana de contexto de solo 2.048 tokens, insuficiente para documentos largos, conversaciones extensas o tareas de recuperacion sobre corpus grandes.
- Rendimiento bajo en conocimiento factual y sentido comun (HellaSwag acc 32,85; ARC Challenge acc 29,35), muy por debajo de modelos de mayor escala; riesgo alto de alucinacion en preguntas factuales.
- IFEval strict prompts de 17,93%: el seguimiento de instrucciones es limitado y poco fiable en produccion.
- Riesgo de repeticion y bucles: el 1,56% de flags de repeticion en el panel incluye dos bucles claros, segun el propio autor.
- Sesgos conocidos: no se documentan evaluaciones de sesgo, toxicidad o seguridad en la informacion disponible; al entrenarse sobre corpus web (FineWeb-Edu, DCLM-Edu, FineWiki) es probable que herede sesgos de esas fuentes.
- Licencia Apache-2.0 permite uso comercial, pero el autor lo etiqueta como "research preview" y no ofrece garantias de robustez para produccion.
- El formato MLX limita el despliegue a Apple Silicon salvo conversion manual a PyTorch/safetensors estandar.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido.
- El modelo se publico originalmente como `OpenSML/Solstice-1`; los identificadores historicos pueden aparecer en referencias externas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenSML/Solstice-1-175M
- Codigo fuente: https://github.com/williamzebrowskI/Solstice-1-175M
- Guia de ejecucion (RUN_GUIDE.md): incluida en el repositorio fuente
- Informe tecnico (docs/TECHNICAL_REPORT.md): incluido en el repositorio fuente
- Evaluacion (docs/EVALUATION.md): incluida en el repositorio fuente
- Datos (docs/DATA.md): incluido en el repositorio fuente
- Modelo predecesor OpenSML-150M: https://huggingface.co/OpenSML/OpenSML-150M
- Corpus SmolLM: https://huggingface.co/datasets/HuggingFaceTB/smollm-corpus
- DCLM-Edu: https://huggingface.co/datasets/HuggingFaceTB/dclm-edu
- FineWiki: https://huggingface.co/datasets/HuggingFaceFW/finewiki
- SmolTalk: https://huggingface.co/datasets/HuggingFaceTB/smoltalk
- SQuAD v2: https://huggingface.co/datasets/rajpurkar/squad_v2
- SciQ: https://huggingface.co/datasets/allenai/sciq
