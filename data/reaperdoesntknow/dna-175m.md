# reaperdoesntknow/DNA-175M

## Resumen
DNA-175M es un modelo de generacion de texto publicado en Hugging Face por el usuario reaperdoesntknow bajo la etiqueta de su proyecto Convergent Intelligence LLC. El identificador indica un tamano de 175 millones de parametros y la informacion de la ficha tecnica del Hub lo clasifica como un modelo de tipo `liquid-former`, una arquitectura que combina capas de atencion con mecanismos de estado liquido, segun la etiqueta presente en los metadatos.

La model card publicada es la plantilla generada automaticamente por Hugging Face y no contiene informacion sustantiva: no se documentan datos de entrenamiento, hiperparametros, evaluaciones ni usos previstos. La unica seccion con contenido propio es una descripcion del marco teorico "Discrepancy Calculus" del autor, que no aporta detalles verificables sobre arquitectura o rendimiento. El repositorio ocupa aproximadamente 0,7 GB, lo que es coherente con pesos en precision de 16 bits para un modelo de ~175M de parametros.

Su relevancia para desarrolladores es limitada y basada en el contexto: se trata de un experimento pequeno, con licencia no declarada y sin benchmarks, por lo que solo resulta interesante como objeto de estudio de arquitecturas liquid-former o como posible base para fine-tuning experimental, no como modelo de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | liquid-former (segun tag del Hub); detalles internos no disponibles |
| Parametros totales | ~175M (inferido del ID; no confirmado en la model card) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato transformers habitual; GGUF no documentado) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | pesos de transformers (safetensors presumible por el repositorio de 0,7 GB; no confirmado) |

## Arquitectura y entrenamiento
Los metadatos del Hub indican la etiqueta `liquid-former` y la libreria `transformers`, lo que sugiere una implementacion basada en transformers con alguna variante de atencion o capas de estado liquido. No obstante, la model card no especifica el numero de capas, dimensiones ocultas, cabeceras de atencion ni el esquema exacto del bloque liquid-former empleado.

No se dispone de informacion sobre el corpus de entrenamiento (tokens, composicion, filtrado), el regimen de entrenamiento (precision, optimizador, duracion), ni sobre el uso de RLHF, DPO o destilacion. La unica referencia metodologica es la descripcion del marco "Discrepancy Calculus" del autor, que menciona conceptos como discrepancia, conjuntos de salto y "ghost imprinting", pero sin datos cuantitativos que permitan validar su aplicacion a este modelo concreto. Tampoco se documenta el modelo base ni si hubo ajuste fino a partir de un preentrenamiento previo.

## Capacidades
- Generacion de texto autoregresiva, segun la pipeline `text-generation` declarada.
- Conversacion multiturno: la etiqueta `conversational` sugiere soporte para plantillas de chat, aunque no se documenta el formato de instrucciones.
- Capacidad multilingue: no documentada.
- Razonamiento, matematicas, generacion de codigo: no documentadas especificamente.
- Tool calling / function calling: no documentado.
- Modo "thinking": no disponible.
- Vision o audio: no compatible con la pipeline declarada.
- Compatibilidad con endpoints: si, segun la etiqueta `endpoints_compatible`.

## Casos de uso
- Experimentacion academica con arquitecturas liquid-former: el modelo permite estudiar el comportamiento de capas de estado liquido a escala de 175M de parametros, un tamano manejable para laboratorios con recursos limitados.
- Fine-tuning de bajo coste sobre dominios concretos: al pesar 0,7 GB el repositorio completo, un ajuste fino con LoRA puede ejecutarse en una unica GPU consumer de 16-24 GB.
- Pruebas de integracion en pipelines de transformers: util para validar flujos de carga, tokenizacion y generacion con la libreria estandar antes de migrar a un modelo mayor.
- Generacion de texto en entornos restringidos: el tamano compacto permite ejecucion en CPU o GPU de baja gama para tareas de generacion corta, siempre que la calidad se valide previamente.
- Base para destilacion experimental: puede servir como modelo estudiante en pipelines de destilacion propios, ya que su arquitectura permitiria analizar diferencias frente a transformers clasicos.
- Analisis del marco Discrepancy Calculus: util para reproducir los experimentos descritos en el documento del autor, si se dispone del codigo y los datos alli indicados.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye evaluaciones de MMLU, HumanEval, GSM8K ni ninguna otra metrica, y no hay comparaciones con modelos de tamano equivalente.

## Requisitos de hardware
- VRAM estimada para inferencia en fp16/bf16: aproximadamente 0,4-0,5 GB solo para pesos, mas cache de atencion y overhead de ejecucion; en la practica, menos de 2 GB totales.
- VRAM estimada en cuantizacion de 4 u 8 bits: no se documenta soporte de cuantizacion, aunque convertir a GGUF o ejecutar en 8 bits mediante bitsandbytes reduciria los pesos a unos 0,2-0,4 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para fp16; no se requiere A100, H100 ni RTX 4090.
- GPU consumer: cabe en practicamente toda GPU consumer reciente (GTX 1650, RTX 3060, RTX 4090) e incluso en CPU para generacion de baja latencia.
- Opciones de despliegue: `transformers` con PyTorch (uso previsto); no se documenta integracion con vLLM, llama.cpp, Ollama ni TGI, aunque llama.cpp podria soportar el modelo si la arquitectura liquid-former esta implementada en su libreria.
- Latencia y throughput estimados: no disponibles; sin benchmarks no es posible estimar tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DNA-175M | ~175M (inferido) | no disponible | no disponible | Hugging Face, sin benchmarks |
| GPT-2 (124M / 355M) | 124M / 355M | 1024 tokens | MIT (segun OpenAI) | Ampliamente disponible y evaluado |
| SmolLM-135M | 135M | 8192 tokens | Apache 2.0 | Hugging Face, con benchmarks publicados |
| Qwen2.5-0.5B | 494M | 32 768 tokens | Apache 2.0 | Hugging Face, con benchmarks publicados |

Los comparables de rango de tamano mas cercano (GPT-2 y SmolLM-135M) ofrecen licencias claras, documentacion completa y evaluaciones publicadas, ventajas que DNA-175M no presenta en su estado actual. La ausencia de licencia y de evaluaciones impide un uso comercial o una comparacion cuantitativa fiable.

## Limitaciones y advertencias
- La model card es una plantilla sin informacion sustantiva; no hay garantia sobre la arquitectura real ni sobre el proceso de entrenamiento.
- No se declara licencia, lo que en la practica supone un riesgo legal para cualquier uso comercial o redistribucion.
- No hay benchmarks publicados; el rendimiento y la calidad del texto generado no pueden evaluarse mas alla de pruebas manuales.
- Tampoco se documentan sesgos, riesgos de alucinacion ni dominios fuera de alcance; en un modelo de este tamano sin evaluacion, la alucinacion y la generacion incoherente son riesgos plausibles.
- La longitud de contexto es desconocida, por lo que no deberia asumirse capacidad para tareas de contexto largo.
- Los idiomas soportados no estan declarados; no es seguro asumir buen rendimiento en castellano.
- Las referencias a "Discrepancy Calculus" y "Ghost Imprinting" son descripciones teoricas del autor; no sustituyen a evaluaciones empiricas.
- El modelo se actualizo por ultima vez en diciembre de 2026, pero sin changelog no es posible saber que cambios se introdujeron.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DNA-175M
- Perfil del autor en Hugging Face: https://huggingface.co/reaperdoesntknow
- Documento del marco Discrepancy Calculus: https://huggingface.co/reaperdoesntknow/Discrepancy_Calculus (DOI: 10.57967/hf/8194)
- Documento asociado "Structure Over Scale": https://huggingface.co/reaperdoesntknow/Structure-Over-Scale (DOI: 10.57967/hf/8165)
- Documento asociado "Three Teachers to Dual Cognition": https://huggingface.co/reaperdoesntknow/DualMind_Methodolgy
- Paper referenciado en los metadatos del Hub (Lacoste et al., 2019): https://arxiv.org/abs/1910.09700
