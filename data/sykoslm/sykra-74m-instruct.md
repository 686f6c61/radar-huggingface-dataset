# SykoSLM/Sykra-74M-Instruct

## Resumen

Sykra-74M-Instruct es un modelo de lenguaje causal compacto de 74,1 millones de parametros desarrollado por SykoSLM, especializado en generacion de historias condicionada por instrucciones estructuradas. Se distribuye a traves de Hugging Face con la libreria transformers y requiere el paquete `sykra` para cargar la clase `SykraForCausalLM`. El modelo esta pensado para un unico caso de uso muy acotado: convertir campos de prompt (`Features`, `Words`, `Summary`) en un relato coherente en ingles.

La arquitectura es de tipo causal LM con embeddings de palabras ligados (tied word embeddings), sin informacion publica sobre mecanismos de atencion especificos, longitud de contexto o precision de entrenamiento. Ha sido ajustado mediante SFT sobre 50.000 ejemplos con una unica epoca y un learning rate de 3e-5, tras un preentrenamiento de dos epocas sobre 514.004 ejemplos totales.

Su relevancia actual es limitada pero concreta: demuestra que modelos por debajo de 100 millones de parametros pueden seguir instrucciones estructuradas para tareas generativas creativas en un portatil o en una GPU de consumo, lo que resulta util como linea base de investigacion en SFT y como componente ligero en pipelines de generacion de contenido.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal LM (Sykra) con embeddings de palabras ligados |
| Parametros totales | 74.082.368 (~74,1 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos safetensors; admite cuantizacion estandar via transformers/GGUF si se convierte) |
| Idiomas soportados | ingles (en) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 0,3 GB |
| Tokenizer | compatible con el de GPT-2 (`AutoTokenizer.from_pretrained("gpt2")`) |
| Tarea | generacion de texto condicionada (story-generation) |
| Libreria | transformers (clase `SykraForCausalLM`, paquete `sykra`) |

## Arquitectura y entrenamiento

Sykra-74M-Instruct sigue una arquitectura de transformer causal autoregresivo con embeddings de palabras ligados, una eleccion tipica en modelos pequenos que reduce el numero de parametros sin penalizar gravemente la calidad. El tokenizer es el de GPT-2, lo que sugiere un vocabulario BPE de aproximadamente 50.257 tokens. No se han publicado detalles sobre numero de capas, dimensiones ocultas, mecanismo de atencion (estandar o alguna variante eficiente), ni sobre la longitud de contexto utilizada durante el entrenamiento.

El entrenamiento se divide en dos fases. La fase de preentrenamiento se ejecuto en una Nvidia L4 (24 GB) con 257.002 ejemplos por epoca, dos epocas (514.004 ejemplos totales), batch efectivo de 32, learning rate de 3e-4 y 500 pasos de warmup. La fase de SFT (instruction-tuning) utilizo 50.000 ejemplos durante una epoca, batch efectivo de 32, learning rate de 3e-5 y 50 pasos de warmup. No se menciona el uso de RLHF, DPO ni tecnicas de alineacion adicionales, ni el numero total de tokens procesados ni la composicion del corpus de preentrenamiento.

## Capacidades

- Generacion de historias condicionada por prompts estructurados con los campos `Features`, `Words` y `Summary` en formato separado por saltos de linea.
- Seguimiento de instrucciones basicas mediante SFT.
- Generacion de texto en ingles.
- Capacidad de incorporar palabras clave solicitadas en el relato (con advertencia expresa del autor sobre deriva ocasional).
- Generacion autoregresiva con control de decodificacion (temperatura, top-p, penalizacion por repeticion).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, matemáticas avanzadas, vision, audio u otros idiomas.
- No se documenta modo de razonamiento explicito ni etiquetas think.

## Casos de uso

- Generacion automatica de cuentos infantiles a partir de una ficha breve: el modelo transforma campos como `Words: cat, forest, brave` y un resumen argumental en un relato completo de hasta 300 tokens, adecuado para aplicaciones educativas o de entretenimiento con presupuesto de computo minimo.
- Prototipado rapido de motores narrativos: por su tamano de 74M parametros, puede ejecutarse en local para experimentar con prompts estructurados y ajustar luego un modelo mayor solo si la calidad no es suficiente.
- Linea base de investigacion en SFT: sirve como referencia en estudios sobre instruction tuning en modelos de menos de 100M, dado que el autor documenta la configuracion exacta de preentrenamiento y SFT.
- Generacion de borradores narrativos en herramientas de escritura asistida ligeras: el modelo produce un primer borrador de historia a partir de un resumen, que luego se revisa manualmente.
- Generacion de datos sinteticos de historias para entrenar o evaluar otros modelos: con prompts variados y muestreo estocastico (temperatura 0,6, top-p 0,9) se producen multiples variantes por prompt.
- Aplicaciones de bajo consumo en GPU de consumo o CPU: al ocupar menos de 0,3 GB en safetensors, puede integrarse en notebooks, Raspberry Pi u otros entornos con memoria limitada.
- Filtrado y seleccion de prompts creativos: dado un conjunto de `Summary` candidatos, el modelo puede generar la historia asociada para comparar utilidad de cada prompt en un pipeline de curacion de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en safetensors ocupan aproximadamente 0,3 GB, por lo que el modelo cabe en cualquier GPU con 1–2 GB de VRAM en fp32/fp16 sin cuantizacion adicional; con cuantizacion a int8/int4 el consumo seria inferior a 0,2 GB (estimacion, no documentada por el autor).
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4070, RTX 4090) y GPUs de datacenter (A100, H100, L4); el autor indica que el entrenamiento se realizo en una Nvidia L4 de 24 GB.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU discreta con al menos 2 GB de VRAM, e incluso en CPU con tiempos de generacion aceptables para 300 tokens.
- Opciones de despliegue: transformers con el paquete `sykra` (metodo oficial documentado); conversiones a GGUF/llama.cpp, Ollama o vLLM no estan documentadas por el autor, aunque serian tecnicamente factibles al ser un transformer estandar con tokenizer GPT-2.
- Latencia y throughput estimados: no disponibles en la informacion facilitada.
- Entorno de ejecucion del ejemplo oficial: PyTorch con `torch.no_grad()`, `do_sample=True`, `temperature=0.6`, `top_p=0.9`, `repetition_penalty=1.1`, `max_new_tokens=300`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Observaciones |
|---|---|---|---|---|---|
| Sykra-74M-Instruct | 74,1 M | no disponible | no disponible | ingles | Especializado en story generation con SFT sobre 50.000 ejemplos; requiere paquete `sykra` |
| GPT-2 (small/medium) | 124 M / 355 M | 1024 tokens (small) | MIT (OpenAI GPT-2) | ingles | Modelo generalista de referencia; no tiene SFT especifico para story generation estructurada |
| DistilGPT-2 | 82 M | 1024 tokens | MIT (OpenAI GPT-2) | ingles | Version destilada de GPT-2; generalista, sin ajuste instructivo documentado |
| TinyStories-small (aprox.) | ~18 M | no disponible | no disponible en la ficha | ingles | Entrenado para historias simples; comparativa orientativa, datos no verificados en esta ficha |

No se dispone de datos de benchmarks de Sykra-74M-Instruct que permitan una comparacion cuantitativa fiable frente a estos modelos; la comparacion se limita a aspectos estructurales y de licencia.

## Limitaciones y advertencias

- La licencia no esta indicada en la model card ni en los metadatos del Hub, por lo que el uso comercial debe considerarse no autorizado hasta confirmar condiciones con el autor.
- Modelo unicamente en ingles; no se ha entrenado ni evaluado en castellano ni otros idiomas.
- Al ser un modelo de 74M parametros, el autor advierte que puede derivar de las palabras clave solicitadas y caer en patrones narrativos comunes.
- Riesgo de alucinacion en coherencia argumental y consistencia de personajes no documentado explicitamente, pero esperable en un modelo de este tamano y sin alineacion adicional documentada.
- Requiere respetar el formato exacto de prompt (lineas `Features:`, `Words:`, `Summary:` seguidas de `Story:`); formatos alternativos degradan la adherencia.
- No hay documentacion sobre longitud de contexto, por lo que prompts y generaciones largas pueden truncarse o degradarse.
- No se documenta contenido de entrenamiento ni procesos de filtrado, por lo que pueden aparecer sesgos y contenidos no deseados heredados del corpus.
- Dependencia de un paquete externo (`sykra`) para cargar `SykraForCausalLM`; no garantiza compatibilidad con versiones futuras de transformers ni con herramientas estandar como vLLM o llama.cpp sin conversion previa.
- No apto para tareas que requieran tool calling, razonamiento multi-paso o conocimiento factual actualizado.
- Al haber sido publicado recientemente (descargas y likes en 0 en el momento de la consulta), no existen evaluaciones independientes de terceros.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SykoSLM/Sykra-74M-Instruct
- Paquete `sykra` (requerido para la carga del modelo, instalable via `pip install -U sykra`): no disponible URL directa en la informacion proporcionada
- Paper: no disponible
- Blog o demos: no disponible
- Repositorio de codigo: no disponible
