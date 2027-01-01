# SLM-Records/veyra-ai__Veyra2-Blueberry-5M-Base

## Resumen

Veyra2-Blueberry-5M-Base es un modelo de lenguaje causal de 5 millones de parametros (4.984.192 exactamente) desarrollado por SLM-Records dentro de la familia Veyra. Se trata de un modelo base entrenado desde cero sobre aproximadamente 30.000 millones de tokens, disenado como banco de pruebas para investigacion en modelos de lenguaje pequenos, preentrenamiento continuado y benchmarking de arquitecturas compactas.

La arquitectura sigue el patron de Qwen3ForCausalLM: transformer causal con 5 capas, atencion por consultas agrupadas (GQA) con 4 cabezas de atencion y 2 cabezas KV, normalizacion RMSNorm, activacion SwiGLU y codificacion posicional RoPE. El contexto de entrenamiento fue de 2048 tokens y el vocabulario de 8192 tokens. Es relevante porque permite experimentar con tecnicas de escalado, destilacion o preentrenamiento continuado en un regimen de computo muy reducido, sin depender de modelos propietarios ni de pesos preentrenados externos.

El modelo se distribuye en formato safetensors y ONNX bajo licencia Apache 2.0, con tan solo 0,1 GB de repositorio, lo que facilita su despliegue en entornos de investigacion y su integracion en pipelines de transformers y text-generation-inference.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer causal) |
| Parametros totales | 4.984.192 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 2048 tokens (contexto de entrenamiento) |
| Tipos de cuantizacion | No disponible (pesos safetensors en bfloat16/float16, ONNX) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, ONNX |

Detalles arquitectonicos adicionales declarados por el autor: 5 capas, tamano oculto 256, 4 cabezas de atencion, 2 cabezas KV, dimension de cabeza 64, tamano intermedio 768, vocabulario de 8192 tokens, activacion SwiGLU/SiLU, normalizacion RMSNorm, atencion GQA, codificacion posicional RoPE y pesos de entrada y cabeza LM compartidos (weight tying).

## Arquitectura y entrenamiento

El modelo implementa un transformer causal denso con 5 capas y 4.984.192 parametros, configurado como Qwen3ForCausalLM. Usa atencion por consultas agrupadas (GQA) con 4 cabezas de consulta y 2 cabezas clave-valor, dimension de cabeza de 64, RMSNorm para normalizacion y SwiGLU como activacion. La codificacion posicional es RoPE y los embeddings de entrada comparten pesos con la cabeza de lenguaje. El vocabulario es reducido (8192 tokens) con tokens especiales propios: `<|eos|>` (0), `<|bos|>` (1), `<|im_start|>` (2), `<|im_end|>` (3) y `<|pad|>` (4).

El preentrenamiento cubrio aproximadamente 30.000 millones de tokens repartidos en 120 shards, con un tamano de lote de 2,097 millones de tokens por paso, secuencia de 2048 tokens y un total de 14.305 pasos. La mezcla de datos fue: fineweb-edu (40 %), finephrase (20 %), dclm-baseline (20 %) y finemath-4plus (20 %). El optimizador empleado fue Muon y la precision de entrenamiento bfloat16. La perdida final de entrenamiento fue 2,95. No se aplicaron tecnicas de instruccion, RLHF ni DPO: es un modelo estrictamente base.

## Capacidades

- Generacion de texto autoregresiva sobre prompts en ingles.
- Modelado de lenguaje y continuacion de texto con ventana de hasta 2048 tokens.
- Capacidad basica de razonamiento y respuesta a preguntas de opcion multiple, evaluada en tareas como SciQ, PIQA, ARC, HellaSwag, Winogrande, OpenBookQA y BoolQ.
- Aritmetica elemental en tareas de tipo ArithMark-3.0, con rendimiento moderado (36,4 % de exactitud).
- No incluye soporte de tool calling ni function calling.
- No dispone de modo de razonamiento interno ni etiquetas think.
- No tiene capacidades multimodales (visión, audio) declaradas.
- Capacidad multilingue limitada al ingles, unico idioma declarado.
- No esta ajustado a instrucciones, por lo que no funciona como asistente conversacional.

## Casos de uso

- Investigacion sobre modelos de lenguaje pequenos: sirve como punto de partida reproducible (30B tokens, 5M parametros, arquitectura Qwen3) para estudiar leyes de escalado, curvas de perdida y tecnicas de optimizacion como Muon en regimenes de computo minimo.
- Preentrenamiento continuado: al ser un modelo base con licencia Apache 2.0, puede continuarse su entrenamiento sobre dominios especificos (codigo, textos medicos, corpus cientificos) y medir el efecto de nuevos datos sobre benchmarks de opcion multiple.
- Benchmarking de infraestructura: por su tamano (0,1 GB) y soporte de ONNX y safetensors, es util para validar pipelines de inferencia (text-generation-inference, transformers) antes de escalar a modelos mayores.
- Experimentos de destilacion y compresion: puede actuar como modelo alumno en destilacion desde modelos mayores o como modelo profesor en destilacion hacia arquitecturas aun mas pequenas.
- Evaluacion de tecnicas de cuantizacion y formatos de pesos: permite comparar latencia y exactitud entre safetensors en float16, ONNX y cuantizaciones enteras en un entorno de juguete controlado.
- Aprendizaje e investigacion academica: util para cursos y talleres donde se necesita entrenar o afinar un LM real sin grandes recursos de GPU, dado que la inferencia es viable en CPU y en GPU de consumo.

## Benchmarks y rendimiento

Resultados declarados por el autor mediante lm-evaluation-harness local (salvo indicacion contraria). Valores no verificados de forma independiente.

| Tarea / Dataset | Metrica | Valor |
|---|---|---|
| SciQ | Accuracy | 67,6 |
| SciQ | Normalized Accuracy | 59,5 |
| PIQA | Normalized Accuracy | 54,62 |
| ARC-Easy | Normalized Accuracy | 33,46 |
| ARC-Challenge | Normalized Accuracy | 21,67 |
| HellaSwag | Normalized Accuracy | 27,62 |
| Winogrande | Accuracy | 51,62 |
| OpenBookQA | Accuracy | 13,8 |
| OpenBookQA | Normalized Accuracy | 25,6 |
| BoolQ | Accuracy | 45,41 |
| ArithMark-3.0 | Accuracy | 36,4 |

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de ~5M parametros, el modelo ocupa aproximadamente 10 MB en float16 y 20 MB en float32, mas la cache KV (5 capas, 2 cabezas KV, dimension 64, contexto 2048), lo que mantiene el uso total por debajo de 100 MB.
- GPU recomendadas: cualquier GPU moderna es sobrada; de hecho, el modelo puede ejecutarse con comodidad en CPU. Para entrenamiento o preentrenamiento continuado con lotes grandes se recomienda una GPU con al menos 16 GB (RTX 4090, A100, H100) para aprovechar el throughput.
- Cabe en cualquier GPU de consumo (GTX 1060, RTX 3060, RTX 4090) e incluso en CPU con latencias aceptables para experimentos.
- Opciones de despliegue: transformers, text-generation-inference (la model card indica endpoints_compatible), ONNX Runtime y, presumiblemente, llama.cpp/Ollama si se convierte a GGUF, aunque no esta distribuido oficialmente en ese formato.
- Latencia y throughput: no se han publicado datos de latencia ni throughput en la informacion disponible.

## Comparativa con modelos similares

No se han publicado comparativas oficiales con otros modelos en la informacion proporcionada. Como orientacion estructural, se trata de un modelo del rango 5M de parametros, una categoria en la que existen pocas alternativas abiertas y entrenadas desde cero con transparencia total de datos (30B tokens, mezcla declarada). Su licencia Apache 2.0 y su formato ONNX/safetensors lo posicionan mejor que modelos de tamano similar con licencias restrictivas, si bien no hay datos públicos que permitan situarlo frente a otros SLM de 5 a 20M de parametros.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Veyra2-Blueberry-5M-Base | 4,98 M | 2048 | Apache 2.0 | Hugging Face (safetensors, ONNX) |
| Alternativas de ~5M | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- No esta ajustado a instrucciones ni con RLHF; no debe esperarse un comportamiento de asistente conversacional.
- Riesgo alto de alucinacion: la model card advierte explicitamente sobre la invencion de nombres, citas, especies, referencias y afirmaciones tecnicas.
- Generacion abierta inestable: puede producir texto repetitivo o derivar fuera del tema.
- Ventana de contexto limitada a 2048 tokens, insuficiente para conversaciones largas o documentos extensos.
- Unico idioma declarado: ingles; no se garantiza calidad en castellano ni en otros idiomas.
- No es seguro para uso factual ni de alto riesgo sin validacion adicional; los resultados de benchmarks son bajos en tareas de razonamiento (ARC-Challenge 21,67 %, OpenBookQA 13,8 % de exactitud).
- Los datos de benchmarks estan declarados por el autor y no verificados de forma independiente (verified: false en la mayoria de entradas).
- Aunque la licencia Apache 2.0 permite uso comercial en terminos legales, el modelo no esta pensado para aplicaciones de produccion orientadas al usuario final.

## Enlaces

- Hugging Face: https://huggingface.co/SLM-Records/veyra-ai__Veyra2-Blueberry-5M-Base
- Modelo referenciado en el codigo de ejemplo (model_id): veyra-ai/Veyra2-Blueberry-5M-Base
- Datasets de entrenamiento:
  - https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
  - https://huggingface.co/datasets/HuggingFaceFW/finephrase
  - https://huggingface.co/datasets/mlfoundations/dclm-baseline-1.0
  - https://huggingface.co/datasets/HuggingFaceTB/finemath
- Banner del modelo: https://cdn-uploads.huggingface.co/production/uploads/6857f2cfae68b377f17aff8c/MfZTOclKIpOM1RbUlnfcr.jpeg
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
