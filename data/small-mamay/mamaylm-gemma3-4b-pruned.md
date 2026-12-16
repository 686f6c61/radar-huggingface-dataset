# small-mamay/mamaylm-gemma3-4b-pruned

## Resumen

MamayLM 4B · Structured Pruning es un checkpoint experimental derivado de INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0, un modelo de 4.000 millones de parametros basado en la arquitectura Gemma 3 y especializado en ucraniano. Lo ha desarrollado Zero Cycles para el curso de IA de la Ukrainian Catholic University, dentro del proyecto small-LLM, que compara metodos de compresion para generacion de texto en ucraniano.

El modelo aplica poda estructural: elimina tres bloques decodificadores y dos cabezas de atencion de consulta (query) por cada bloque superviviente, conservando las cabezas clave/valor (key/value) originales y almacenando el mapeo entre las cabezas query supervivientes y las key/value. El resultado reduce el tamano del checkpoint de 8.600 MB a 7.871 MB (en MB decimales), pero con perdidas muy severas en los benchmarks publicados.

Es relevante como caso de estudio metodologico sobre compresion de LLM en una lengua de recursos medios como el ucraniano, no como un modelo listo para produccion: la evaluacion del propio autor muestra caidas drasticas en MMLU-ukr y en seguimiento de instrucciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only basado en Gemma 3, con poda estructural (3 bloques decodificadores eliminados y 2 cabezas query por bloque) y atencion GQA con mapeo query-to-KV |
| Parametros totales | 3.935.667.242 (metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el ejemplo usa bfloat16) |
| Idiomas soportados | ucraniano (uk) |
| Licencia | Gemma Terms of Use |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El checkpoint parte de MamayLM-Gemma-3-4B-IT-v1.0, un fine-tuning instructivo de Gemma 3 4B para ucraniano. Sobre esa base se aplica una poda estructurada: se retiran tres bloques decodificadores completos y dos cabezas de atencion query en cada bloque que sobrevive. Las cabezas key/value originales se mantienen intactas y el checkpoint guarda un mapeo explicito de cabezas query supervivientes a cabezas key/value, lo que permite reconstruir las proyecciones de atencion mas estrechas mediante la clase `PrunableGemma3` del proyecto small-LLM.

La seleccion de candidatos a poda se guia por ROUGE-L sobre el corpus ucraniano XL-Sum. No se ha realizado un reentrenamiento posterior a la poda segun la informacion disponible: el checkpoint es el resultado directo del recorte estructural. No hay datos publicados sobre tokens de entrenamiento, composicion del dataset ni uso de RLHF/DPO en esta ficha.

## Capacidades

- Generacion de texto en ucraniano (capacidad principal declarada).
- Resumen de articulos, evaluado sobre XL-Sum en ucraniano.
- Respuesta a preguntas de opcion multiple (evaluado con MMLU-ukr en modo 5-shot).
- Seguimiento de instrucciones (evaluado con IFEval-ukr en modo prompt strict).
- Conversacion con plantilla de chat (`apply_chat_template`), segun el ejemplo de la model card.
- No se documentan capacidades de tool calling, agentes, vision, audio ni modo de razonamiento extendido para este checkpoint.

## Casos de uso

- Comparacion de metodos de compresion: el proposito declarado es servir como punto de referencia en el proyecto small-LLM para medir el impacto de la poda estructural frente a otras tecnicas (cuantizacion, destilacion) sobre un modelo de 4B en ucraniano.
- Investigacion academica en cursos de IA: el checkpoint se uso en el curso de IA de la Ukrainian Catholic University como material practico para estudiar el compromiso entre tamano del modelo y calidad.
- Experimentos de reduccion de huella en memoria: con 7.871 MB en bfloat16 frente a 8.600 MB del original, permite probar tecnicas de despliegue en entornos con VRAM limitada, aunque la perdida de calidad lo desaconseja fuera de laboratorio.
- Analisis de degradacion por capas: al eliminar bloques y cabezas concretos, sirve para estudiar que componentes de Gemma 3 son mas criticos para tareas de razonamiento (MMLU) frente a tareas generativas (resumen).
- Prototipado de pipelines de evaluacion en ucraniano: su integracion con transformers y text-generation-inference permite montar harness de evaluacion (XL-Sum, MMLU-ukr, IFEval-ukr) sin depender de modelos propietarios.
- Docencia sobre atencion GQA: el mapeo explicito query-to-KV y la clase `PrunableGemma3` son un ejemplo didactico de como modificar group-query attention de forma consistente.

## Benchmarks y rendimiento

Resultados publicados por el autor (500 articulos de XL-Sum, 2.000 preguntas MMLU y 509 prompts de IFEval; huella en MB decimales):

| Checkpoint | Huella (MB) | XL-Sum ROUGE-L | MMLU-ukr exact (5-shot) | IFEval-ukr prompt strict |
|---|---:|---:|---:|---:|
| MamayLM 4B original | 8.600 | 0,1068 | 53,35 % | 50,88 % |
| Este checkpoint podado | 7.871 | 0,0724 | 2,10 % | 15,13 % |

La reduccion de huella es de aproximadamente un 8,5 %, mientras que MMLU-ukr cae de 53,35 % a 2,10 % y el seguimiento estricto de instrucciones baja de 50,88 % a 15,13 %. El propio autor senala "perdidas sustanciales" en precision exacta de MMLU y en seguimiento estricto de instrucciones.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: alrededor de 8 GB solo para pesos (3.935.667.242 parametros a 2 bytes), mas overhead de activaciones y cache KV; en la practica, 10-12 GB para generar con comodidad.
- GPU recomendadas: cualquier GPU con al menos 12-16 GB de VRAM (RTX 4090, RTX 4080, A10, L4). En A100/H100 sobra capacidad pero no aporta ventaja para un modelo de 4B.
- Cabe en GPU de consumo: si, en RTX 3090/4090 (24 GB) y previsiblemente en RTX 4070 Ti Super (16 GB); no cabe en GPUs de 8 GB sin cuantizacion, y no se han publicado pesos cuantizados para este checkpoint.
- Opciones de despliegue: el ejemplo oficial usa transformers con PyTorch y Accelerate, cargando la clase `PrunableGemma3` y registrando el mapeo GQA con `register_mapped_gqa()`. El tag `text-generation-inference` y `endpoints_compatible` sugiere compatibilidad con TGI, aunque la necesidad de la clase personalizada puede complicar el despliegue estandar. No hay GGUF ni soporte documentado en llama.cpp u Ollama.
- Latencia y throughput: no disponibles.
- Nota de despliegue: el ejemplo desactiva la cache (`generation_config.cache_implementation = None`), lo que penaliza la velocidad en generaciones largas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-ukr (5-shot) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MamayLM 4B original (INSAIT-Institute) | ~4B | no disponible | 53,35 % | Gemma Terms of Use | Hugging Face |
| Este checkpoint podado | 3,94B | no disponible | 2,10 % | Gemma Terms of Use | Hugging Face |
| Gemma 3 4B IT (Google) | ~4B | no disponible | no disponible | Gemma Terms of Use | Hugging Face |

La comparativa directa mas informativa es con su modelo base: el checkpoint podado conserva la licencia Gemma y la familia arquitectonica, pero pierde casi todo el rendimiento de razonamiento del original. No se dispone de datos de benchmarks de otros modelos ucranianos en la informacion proporcionada.

## Limitaciones y advertencias

- Degradacion severa: MMLU-ukr exact cae a 2,10 % y IFEval-ukr strict a 15,13 %, lo que lo hace inadecuado para tareas de razonamiento o seguimiento fiable de instrucciones.
- Sin reentrenamiento tras la poda: el checkpoint no ha pasado por una fase de recuperacion, por lo que las proyecciones recortadas no estan adaptadas.
- Requiere codigo personalizado: no carga con `AutoModelForCausalLM` estandar; necesita `PrunableGemma3` y `register_mapped_gqa()` del repositorio small-LLM, lo que complica su integracion en pipelines de produccion.
- Cobertura linguistica limitada: solo ucraniano; no hay evaluacion multilingue.
- Licencia Gemma: el uso comercial esta sujeto a los Gemma Terms of Use, con obligaciones de uso aceptable que deben revisarse antes de cualquier despliegue.
- Riesgo de alucinacion: no se han publicado mediciones especificas, pero la caida en MMLU y en seguimiento de instrucciones sugiere una fiabilidad baja en respuestas factuales.
- Longitud de contexto no documentada: no se puede asumir la ventana de Gemma 3 sin verificarla en el modelo base.
- Uso previsto por el autor: exclusivamente experimental y para comparacion de metodos de compresion.

## Enlaces

- Hugging Face: https://huggingface.co/small-mamay/mamaylm-gemma3-4b-pruned
- Modelo base: https://huggingface.co/INSAIT-Institute/MamayLM-Gemma-3-4B-IT-v1.0
- Repositorio small-LLM: https://github.com/luftboud/small-LLM
- Notebook del experimento de poda: https://github.com/luftboud/small-LLM/blob/HEAD/notebooks/11-pruning.ipynb
- Resultados completos de evaluacion: https://github.com/luftboud/small-LLM/blob/HEAD/results/evaluation/metrics.csv
- Protocolo de evaluacion: https://github.com/luftboud/small-LLM/blob/HEAD/docs/evaluation.md
- Gemma Terms of Use: https://ai.google.dev/gemma/terms
