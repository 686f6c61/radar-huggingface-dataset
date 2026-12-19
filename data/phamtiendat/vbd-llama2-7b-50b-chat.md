# phamtiendat/vbd-llama2-7B-50b-chat

## Resumen

VBD-LLaMA2-7B-50b-Chat es un modelo de lenguaje conversacional en vietnamita desarrollado por VinBigData, construido mediante ajuste fino supervisado (SFT) sobre el checkpoint preentrenado VBD-LLaMA2-7B-50b, que a su vez parte de Meta LLaMA2-7B. El objetivo del proyecto es adaptar un modelo entrenado originalmente en ingles a un idioma de bajos recursos como el vietnamita, ampliando el vocabulario BPE con silabas vietnamitas y realizando preentrenamiento continuado auto-supervisado sobre 40.000 millones de tokens en vietnamita y 16.000 millones en ingles (unos 56.000 millones en total).

La version Chat se ha afinado con un conjunto interno de 2 millones de muestras conversacionales en vietnamita, lo que la convierte en una de las pocas alternativas abiertas especificamente orientadas a conversacion en vietnamita con pesos publicos. El modelo tiene 6.880.800.768 parametros y se distribuye en formato safetensors compatible con transformers y text-generation-inference.

Su relevancia radica en que demuestra una receta reproducible de adaptacion linguistica de bajo coste (extension de tokenizer + transferencia de espacio latente + preentrenamiento hibrido) aplicable a otros idiomas con poca representacion en los corpus de los LLM mayoritarios.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (LLaMA2-7B) con tokenizer BPE extendido para vietnamita |
| Parametros totales | 6.880.800.768 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (el modelo base LLaMA2-7B soporta 4096 tokens, no confirmado en la model card) |
| Tipos de cuantizacion | no disponible en la model card (los pesos safetensors se publican en fp16/bf16; cuantizaciones GGUF/AWQ no estan publicadas por el autor) |
| Idiomas soportados | vietnamita e ingles |
| Licencia | other (sujeta a los terminos de la licencia LLaMA-2 de Meta) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 13,8 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo parte de Meta LLaMA2-7B, un transformer decoder-only con 6.880.800.768 parametros. La innovacion del proyecto consiste en tres pasos: primero, reconstruir el tokenizer BPE preservando los tokens originales e incorporando silabas vietnamitas para mejorar la eficiencia de codificacion; segundo, transferir conocimiento entre espacios latentes mediante tareas de traduccion En-Vi y Vi-En, congelando el espacio latente original y ajustando el espacio anadido; y tercero, realizar preentrenamiento continuado auto-supervisado con una estrategia de entrenamiento hibrido sobre 40.000 millones de tokens en vietnamita y 16.000 millones en ingles (aproximadamente 50.000 millones en total en el snapshot publicado).

El checkpoint 50b corresponde al modelo preentrenado tras esos 40B+16B tokens. La version Chat anade un ajuste fino supervisado sobre un dataset interno de 2 millones de muestras conversacionales en vietnamita. No se especifica en la informacion disponible si se emplearon tecnicas de RLHF, DPO u otras formas de alineacion preferencial. El coste computacional estimado del preentrenamiento es de unas 16.000 horas GPU para el modelo de 7B (aproximadamente 84 dias en un nodo DGX con 8 A100 de 40 GB).

## Capacidades

- Generacion de texto conversacional en vietnamita e ingles.
- Razonamiento y respuesta a instrucciones en vietnamita, con capacidad de mantener el ingles como idioma secundario.
- Conversacion multi-turno gracias al ajuste SFT sobre 2 millones de muestras.
- Comprension de prompts en vietnamita con vocabulario ampliado especificamente para silabas de ese idioma.
- Capacidad de few-shot y zero-shot potenciada por la estrategia de entrenamiento hibrido descrita por el autor.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido en la informacion disponible.

## Casos de uso

- Atencion al cliente en vietnamita: el modelo puede gestionar conversaciones multi-turno en vietnamita gracias al ajuste SFT sobre 2 millones de muestras, siendo adecuado para sectores locales como banca, telecomunicaciones o comercio electronico donde el ingles no es viable.
- Asistentes virtuales para administracion publica en Vietnam: la ampliacion del tokenizer con silabas vietnamitas reduce el coste por token y mejora la fidelidad de respuestas en tramites y consultas administrativas.
- Traduccion y parafraseo En-Vi y Vi-En: el entrenamiento incluyo tareas explicitas de traduccion entre ambos idiomas durante la transferencia de espacio latente, lo que lo hace util en pipelines de localizacion.
- Generacion de contenido editorial en vietnamita: redaccion de articulos, resumenes y publicaciones para medios locales, aprovechando el vocabulario extendido.
- Educacion y tutoria en vietnamita: explicaciones de conceptos, resolucion de dudas academicas y generacion de ejercicios para plataformas educativas locales.
- Investigacion sobre adaptacion linguistica de LLM: sirve como punto de partida reproducible para experimentos de extension de tokenizer y preentrenamiento continuado en otros idiomas de bajos recursos.
- Chatbots de soporte tecnico en ingles y vietnamita: al conservar capacidad en ingles, puede desplegarse en entornos bilingues sin necesidad de dos modelos separados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: aproximadamente 14 GB para los pesos, mas overhead de activaciones y cache KV, lo que situa el requisito practico entre 16 y 18 GB.
- GPU recomendadas: A100 40/80 GB, H100, L40S, o GPUs consumer de gama alta con al menos 16-24 GB (RTX 4090, RTX 3090).
- Cabe en GPU consumer con cuantizacion de 8 bits (unos 7-8 GB) o 4 bits (unos 4-5 GB), aunque el autor no publica pesos cuantizados oficiales.
- Opciones de despliegue: transformers, text-generation-inference (el modelo es endpoints_compatible), vLLM, llama.cpp y Ollama mediante conversion a GGUF no oficial.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.
- El repositorio ocupa 13,8 GB, por lo que se recomienda descarga en formato safetensors y conversion local a cuantizaciones inferiores si el hardware es limitado.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VBD-LLaMA2-7B-50b-Chat | 6.880.800.768 | no disponible (base LLaMA2: 4096) | vietnamita, ingles | other (LLaMA-2) | Hugging Face, safetensors |
| Meta LLaMA2-7B-Chat | 6.738.415.616 | 4096 | principalmente ingles | LLaMA-2 | Hugging Face, safetensors |
| VinBigData VBD-LLaMA2-7B-50b (base) | 6.880.800.768 | no disponible | vietnamita, ingles | other (LLaMA-2) | Hugging Face, safetensors |
| Otros modelos vietnamitas abiertos de 7B (p. ej. PhoGPT, Vistral) | ~7B | variable | vietnamita | variable | Hugging Face |

La comparativa con modelos vietnamitas especificos no puede completarse con datos verificados en la informacion disponible; los datos de PhoGPT o Vistral no se han proporcionado en esta ficha.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explicitamente por el autor, pero al derivar de LLaMA2-7B hereda los sesgos del modelo base y los del corpus vietnamita utilizado.
- Riesgo de alucinacion: el autor advierte que, pese a los esfuerzos por minimizar contenido enganoso o danino, el modelo presenta riesgos inherentes y recomienda su uso en entornos estrechamente supervisados.
- Limitaciones de contexto o idioma: el modelo esta orientado a vietnamita e ingles; su rendimiento en otros idiomas no esta garantizado. La longitud de contexto efectiva no se detalla en la model card.
- Restricciones de licencia: el uso de los pesos implica aceptar los terminos de la licencia LLaMA-2 de Meta, que incluye restricciones para uso comercial y requiere cumplimiento de la politica de uso aceptable.
- Caveat importante para produccion: el autor recomienda explicitamente realizar pruebas adicionales, red teaming y procedimientos de alineacion antes de desplegar el modelo, y declara que no se hace responsable de reclamaciones o danos derivados de su uso.
- El modelo no es un producto de VinBigData (ViGPT/ViViChat) y no debe confundirse con ellos.
- No se han publicado pesos cuantizados oficiales ni resultados de benchmarks que permitan validar su rendimiento frente a alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/phamtiendat/vbd-llama2-7B-50b-chat
- Modelo base LLaMA2-7B de Meta: https://huggingface.co/meta-llama/Llama-2-7b-hf
- Licencia LLaMA-2 de Meta: https://ai.meta.com/llama/license/
- Repositorio del proyecto VBD-LLaMA (no disponible en la informacion proporcionada)
