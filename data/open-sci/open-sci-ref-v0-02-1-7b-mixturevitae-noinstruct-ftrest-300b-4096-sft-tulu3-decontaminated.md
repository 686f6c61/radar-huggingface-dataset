# open-sci/open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-4096-SFT-Tulu3-decontaminated

## Resumen

open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-4096-SFT-Tulu3-decontaminated es un ajuste fino supervisado (SFT) del modelo base open-sci/open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-4096, un transformer de 1.714 millones de parametros entrenado sobre aproximadamente 300B tokens con la mezcla de datos MixtureVitae. El desarrollador es la organizacion open-sci, que mantiene una familia de modelos de referencia ("ref") orientados a la investigacion reproducible en IA abierta.

El modelo base se entreno sin el subconjunto de instrucciones y razonamiento, y posteriormente se le anadieron de nuevo los fragmentos de texto formateado. Sobre esa base, este checkpoint aplica SFT con el dataset ali-elganzory/tulu-3-sft-mixture-decontaminated (936.509 conversaciones) siguiendo la receta de alignment-handbook mediante TRL. El resultado es un modelo conversacional de 1.7B parametros con ventana de contexto de 4.096 tokens, pensado como referencia para experimentos de ajuste alineado en entornos academicos y de investigacion.

Es relevante ahora porque forma parte de un esfuerzo por ofrecer recetas de entrenamiento abiertas y reproducibles a escala pequena, donde el coste computacional permite replicar el pipeline completo. El nombre del modelo documenta explicitamente cada decision de entrenamiento (base, tamano, tokens, contexto, dataset, decontaminacion), lo que facilita la trazabilidad experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (familia open-sci-ref, con custom_code) |
| Parametros totales | 1.714.377.728 (aprox. 1,7B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4.096 tokens (longitud maxima de entrenamiento) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; cuantizacion comunitaria via GGUF no confirmada) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Libreria | transformers |
| Modelo base | open-sci/open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-4096 |
| Dataset de SFT | ali-elganzory/tulu-3-sft-mixture-decontaminated |
| Tamano del repo | 3,4 GB |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 1,7B parametros perteneciente a la familia open-sci-ref v0.02. El checkpoint base se entreno sobre aproximadamente 300B tokens con la mezcla MixtureVitae, en su variante "noinstruct" (sin el subconjunto de instrucciones y razonamiento) y con los fragmentos de texto formateado reincorporados ("ftrest"). Requiere codigo personalizado (custom_code) para cargarse en transformers.

El ajuste fino SFT se realizo con TRL 0.27.1 y transformers 4.57.6, siguiendo el script scripts/sft.py de alignment-handbook. Se usaron 936.509 conversaciones del dataset tulu-3-sft-mixture-decontaminated, 2 epocas, learning rate de 5e-6 con decaimiento lineal y 3% de warmup, longitud maxima de 4.096 tokens, batch efectivo de 128, semilla 42 y perdida sobre la secuencia completa. Se empleo la plantilla de chat del modelo base con los tokens especiales de sistema, usuario y asistente. El entrenamiento corrio en 32 GH200 distribuidas en 8 nodos de JUPITER con DeepSpeed ZeRO-3 y atencion sdpa (sin flash-attn para aarch64), completando 14.634 pasos en 6,5 horas. La perdida por paso siguio de cerca la del modelo original: 1,305 frente a 1,311 en los primeros 500 pasos y 1,031 frente a 1,034 en los ultimos 1.000.

## Capacidades

- Generacion de texto conversacional multi-turno con plantilla de chat (tokens de sistema, usuario y asistente).
- Razonamiento basico y respuesta a instrucciones, adquiridos mediante el SFT sobre la mezcla Tulu 3.
- Generacion de codigo y matematicas a nivel basico, segun la composicion del dataset Tulu 3 (no verificado con benchmarks).
- Soporte de tool calling / function calling: no disponible de forma explicita en la informacion.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no disponibles (idiomas no especificados).
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en alineacion y SFT: sirve como punto de referencia reproducible para comparar recetas de ajuste fino supervisado a escala 1.7B, dado que el modelo documenta hiperparametros, hardware y curvas de perdida.
- Experimentacion academica con recursos limitados: sus 1,7B parametros permiten ejecutar inferencia y ajustes adicionales en una unica GPU de gama alta, facilitando la replicacion de estudios.
- Generacion de texto conversacional en prototipos: con su plantilla de chat y contexto de 4.096 tokens puede sostener dialogos multi-turno en demos y entornos de prueba.
- Evaluacion de contaminacion de datasets: al estar entrenado sobre una version "decontaminated" de Tulu 3, resulta util para estudiar el impacto de la descontaminacion en el rendimiento.
- Base para ajustes especificos de dominio: al ser un modelo pequeno y abierto, se puede reajustar con datos propios para tareas concretas de clasificacion, extraccion o resumen.
- Estudio de eficiencia de entrenamiento: la comparacion de su curva de perdida con la del modelo original permite analizar la sensibilidad a cambios de hardware y frameworks (GH200, ZeRO-3, sdpa).
- Docencia y formacion: su tamano y su receta completamente documentada lo hacen adecuado para explicar pipelines de SFT en cursos de IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 3,4 GB solo para pesos, mas memoria para activaciones y cache KV; en la practica unos 5-7 GB.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 1,7 GB de pesos; en 4 bits, alrededor de 0,9 GB (cuantizacion no confirmada oficialmente).
- GPU recomendadas: cualquier GPU con 8 GB o mas de VRAM para fp16; A100, H100 o GH200 para entrenamiento y evaluacion a mayor escala.
- Cabe en GPU de consumo: si, en tarjetas como RTX 3060 12 GB, RTX 4060 Ti 16 GB, RTX 4070, RTX 4080 y RTX 4090.
- Opciones de despliegue: transformers (requiere custom_code), potencialmente vLLM y TGI si soportan la arquitectura; llama.cpp/Ollama solo si existe una conversion GGUF (no confirmada).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| open-sci-ref-v0.02-1.7b SFT Tulu3 (este) | 1,7B | 4.096 | no disponible | SFT sobre Tulu 3 decontaminado, receta reproducible |
| open-sci/open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-4096 | 1,7B | 4.096 | no disponible | Modelo base sin SFT |
| ali-elganzory/open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-300B-4096-SFT-Tulu3-decontaminated | 1,7B | 4.096 | no disponible | Version previa que este modelo reemplaza |

No se dispone de datos de benchmarks que permitan comparar el rendimiento relativo con estas alternativas.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con el autor antes de usarlo en produccion.
- Idiomas no especificados: el soporte multilingue es incierto y probablemente limitado al ingles, dado el origen del dataset Tulu 3.
- Riesgo de alucinacion: como todo modelo de lenguaje de 1,7B, puede generar contenido factualmente incorrecto, especialmente en tareas de conocimiento especializado.
- Ventana de contexto limitada a 4.096 tokens, insuficiente para documentos largos o conversaciones extensas.
- Requiere codigo personalizado (custom_code) para cargarse, lo que puede complicar el despliegue en frameworks estandar.
- Modelo de investigacion con 0 descargas y 0 likes en el momento de la ficha: no ha sido validado por la comunidad.
- Sesgos: no documentados, pero heredables de los datos de preentrenamiento (MixtureVitae) y del dataset Tulu 3.
- Sin benchmarks publicados: no hay evidencia cuantitativa de su calidad frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/open-sci/open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-4096-SFT-Tulu3-decontaminated
- Modelo base: https://huggingface.co/open-sci/open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-ftrest-300B-4096
- Modelo al que reemplaza: https://huggingface.co/ali-elganzory/open-sci-ref-v0.02-1.7b-mixturevitae-noinstruct-300B-4096-SFT-Tulu3-decontaminated
- Dataset de SFT: https://huggingface.co/datasets/ali-elganzory/tulu-3-sft-mixture-decontaminated
- No se han encontrado papers, blogs, repositorios o demos adicionales en la busqueda web.
