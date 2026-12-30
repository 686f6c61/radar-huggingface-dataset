# noahdeangelis/Pluto-2-Chat-0.3B-GGUF

## Resumen

Pluto 2.0 es un modelo de lenguaje causal compacto de aproximadamente 303 millones de parametros, desarrollado por Opellect (Noah De Angelis). Esta disenado principalmente para inferencia en el borde (edge inference): ordenadores de sobremesa, portatiles y dispositivos con recursos limitados, cubriendo asistencia general en ingles, generacion de codigo Python y tareas matematicas basicas.

Se trata de la primera iteracion "mayor" de la serie Pluto y, a diferencia de Pluto 1, incorpora capacidades conversacionales e instrucciones, lo que le permite mantener turnos de conversacion, explicar conceptos y responder preguntas en lenguaje natural. El modelo se entreno desde cero sobre aproximadamente 12.000 millones de tokens combinando FineWeb-Edu, StarCoder Python y FineMath 4+, seguido de un ajuste supervisado (SFT) para habilitar el dialogo.

El repositorio publicado en Hugging Face es la variante cuantizada en formato GGUF denominada Pluto-2-Chat-0.3B-GGUF, con un tamano de repositorio de 0,6 GB y licencia Apache 2.0, lo que facilita su despliegue local sin dependencias de GPU dedicadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (causal language model), detalles internos no disponibles |
| Parametros totales | 303.350.784 (aproximadamente 0,3B) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | GGUF (variantes concretas no disponibles) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF; repositorio asociado a transformers |

## Arquitectura y entrenamiento

Pluto 2.0 es un modelo de lenguaje causal de arquitectura transformer (no se detallan numero de capas, dimensiones ocultas ni mecanismo de atencion en la informacion disponible). Se entreno desde cero sobre aproximadamente 12.000 millones de tokens con la siguiente composicion: FineWeb-Edu (9B, 75%), StarCoder Python (2,4B, 20%) y FineMath 4+ (600M, 5%). Tras el preentrenamiento, recibio un ajuste supervisado (SFT) para desarrollar capacidades conversacionales y de seguimiento de instrucciones.

No se documentan en la informacion disponible tecnicas especificas como RLHF, DPO, decodificacion especulativa o attention lineal. La evaluacion oficial se realizo con EleutherAI LM Evaluation Harness usando prompts simples (plain prompts).

## Capacidades

- Generacion de texto en ingles y comprension de lenguaje natural.
- Generacion de codigo, con enfasis en Python (los datos de entrenamiento incluyen 2,4B tokens de StarCoder Python).
- Tareas matematicas basicas (FineMath 4+ como fuente de entrenamiento).
- Seguimiento de instrucciones y modo conversacional multi-turno (introducido en Pluto 2.0 respecto a Pluto 1).
- Respuesta a preguntas en lenguaje natural y explicacion de conceptos.
- No se documenta soporte de tool calling / function calling.
- No se documenta soporte de agentes, vision, audio ni modos de razonamiento extendido (etiquetas think).
- Capacidades multilingues limitadas al ingles segun los metadatos.

## Casos de uso

- Asistencia conversacional local en escritorio o portatil: el modelo puede mantener conversaciones de varios turnos dentro de su ventana de 2.048 tokens, siendo adecuado para asistentes personales ligeros donde prima la privacidad y el coste energetico sobre la calidad maxima.
- Generacion y completado de fragmentos de codigo Python en editores integrados: sus 2,4B tokens de StarCoder Python le permiten sugerir lineas o funciones simples, util como autocompletado de baja latencia en entornos sin GPU dedicada.
- Explicacion de conceptos para aprendizaje: al estar entrenado sobre FineWeb-Edu y tener capacidades SFT, es util para resumir o explicar definiciones breves en aplicaciones educativas de bajo coste.
- Prototipado rapido de chatbots: su tamano de 0,6 GB en GGUF permite levantar demos en CPU en cualquier maquina, ideal para validar pipelines antes de escalar a modelos mayores.
- Filtrado o etiquetado ligero de texto en pipelines de datos: su bajo coste por token permite clasificar, resumir o reescribir pequenos lotes en entornos de investigacion.
- Evaluacion comparativa de tecnicas de cuantizacion y despliegue: por su tamano reducido, sirve como banco de pruebas para medir latencias y throughput en conjuntos de cuantizacion GGUF y motores como llama.cpp o Ollama.
- Tareas basicas de aritmetica o resolucion de problemas sencillos en aplicaciones locales, aunque con fiabilidad limitada (ver benchmarks y limitaciones).

## Benchmarks y rendimiento

Evaluacion publicada por el autor con EleutherAI LM Evaluation Harness (plain prompts):

| Benchmark | Shots | Metrica | Resultado |
|---|---:|---|---:|
| ARC-Challenge | 0 | Accuracy | 26,88% ± 1,30% |
| ARC-Challenge | 0 | Accuracy (norm) | 29,18% ± 1,33% |
| ARC-Easy | 0 | Accuracy | 52,27% ± 1,02% |
| ARC-Easy | 0 | Accuracy (norm) | 49,54% ± 1,03% |
| BoolQ | 0 | Accuracy | 52,57% ± 0,87% |
| GSM8K | 5 | Exact match (flexible) | 2,96% ± 0,47% |
| GSM8K | 5 | Exact match (strict) | 1,74% ± 0,36% |
| HellaSwag | 0 | Accuracy | 32,16% ± 0,47% |
| HellaSwag | 0 | Accuracy (norm) | 37,11% ± 0,48% |
| PIQA | 0 | Accuracy | 61,92% ± 1,13% |
| PIQA | 0 | Accuracy (norm) | 61,64% ± 1,13% |
| WinoGrande | 0 | Accuracy | 51,54% ± 1,40% |
| HumanEval | 0 | Pass@1 | 2,44% ± 1,21% |
| MBPP | 3 | Pass@1 | 1,20% ± 0,49% |

Los resultados son coherentes con un modelo de 0,3B entrenado sobre 12B de tokens: rendimiento cercano a azar en tareas de razonamiento (ARC-Challenge, GSM8K, HumanEval) y valores moderados en BoolQ y PIQA. La incertidumbre indicada son errores estandar.

## Requisitos de hardware

- VRAM estimada para inferencia: el tamano del repositorio en GGUF es de 0,6 GB; con pesos en precision completa de 303M parametros serian aproximadamente 1,2 GB en FP16 o alrededor de 0,3-0,6 GB segun cuantizacion (Q4, Q8). Cabe en memoria de cualquier equipo moderno.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU con llama.cpp o Ollama. En GPU, cualquier tarjeta consumer con 2-4 GB de VRAM (por ejemplo, GTX 1650, RTX 3060) es mas que suficiente; modelos como A100 o H100 no aportan valor practico.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer actual y tambien en CPU.
- Opciones de despliegue: llama.cpp, Ollama y motores compatibles con GGUF; tambien transformers con pipeline de text-generation. vLLM o TGI son tecnicamente posibles pero desproporcionados para este tamano.
- Latencia y throughput estimados: no disponibles. El autor indica que esta disenado para generacion rapida en el borde, pero no publica cifras medidas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Pluto 2.0 Chat 0.3B | 0,3B | 2.048 | Apache 2.0 | Enfocado en edge, ingles, Python y mates; resultados de benchmark muy bajos |
| Qwen2.5-0.5B-Instruct | 0,5B | 32.768 | Apache 2.0 | Mayor tamano y contexto; en la practica rinde muy por encima de un 0,3B |
| SmolLM2-360M-Instruct | 0,36B | 8.192 | Apache 2.0 | Alternativa directa de la misma clase, con mas contexto y entrenamiento amplio |
| TinyLlama-1.1B-Chat | 1,1B | 2.048 | Apache 2.0 | Mas grande, pero con contexto identico; mejor calidad general |

Nota: los datos de comparativa provienen de conocimiento general de modelos similares; no se dispone de cifras de benchmark propias de Pluto 2.0 frente a estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Riesgo de alucinacion alto: un modelo de 303M con 12B tokens de entrenamiento tiene conocimiento limitado y genera contenido incorrecto con facilidad, especialmente en hechos, matematicas y codigo.
- Benchmarks muy bajos: HumanEval Pass@1 de 2,44%, MBPP 1,20% y GSM8K 1,74-2,96% indican que no es fiable para generacion de codigo funcional ni resolucion de problemas matematicos.
- Contexto reducido: 2.048 tokens limitan conversaciones largas, tareas de codigo extensas y resumen de documentos.
- Solo ingles: los metadatos y la model card declaran unicamente el idioma ingles; el uso en castellano no esta soportado.
- Licencia Apache 2.0: permite uso comercial, pero el rendimiento podria no justificar produccion sin validacion adicional.
- Sin documentacion de tool calling, agentes ni modo de razonamiento: cualquier pipeline que dependa de esas funcionalidades debe descartar este modelo.
- El repositorio publicado es cuantizado (GGUF); las variantes concretas de cuantizacion no estan listadas en la model card, conviene revisar los archivos del repo antes de desplegar.
- Sesgos no documentados: no hay informacion sobre evaluacion de sesgos, toxicidad ni alineacion mas alla del SFT.
- Uso recomendado por el autor: asistencia general, generacion de codigo Python y tareas matematicas basicas en entornos de recursos limitados; no se recomienda para tareas criticas.

## Enlaces

- Hugging Face: https://huggingface.co/noahdeangelis/Pluto-2-Chat-0.3B-GGUF
- Opellect (pagina de IA de Pluto): https://opellect.com/ai/pluto
- EleutherAI LM Evaluation Harness (herramienta de evaluacion citada): https://github.com/EleutherAI/lm-evaluation-harness
