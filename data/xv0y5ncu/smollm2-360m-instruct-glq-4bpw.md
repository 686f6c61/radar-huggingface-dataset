# xv0y5ncu/SmolLM2-360M-Instruct-GLQ-4bpw

## Resumen

SmolLM2-360M-Instruct-GLQ-4bpw es una version cuantizada del modelo SmolLM2-360M-Instruct de Hugging Face TB, obtenida mediante GLQ (Golay-Leech Quantization), una tecnica de cuantizacion basada en redes reticulares E8 desarrollada en el repositorio cnygaard/glq. El modelo original es un transformer causal de 360 millones de parametros orientado a generacion de texto conversacional, y esta ficha publica en el Hub conserva la licencia Apache 2.0.

La publicacion es relevante porque documenta un resultado de compresion extrema en un modelo pequeno: con una tasa nominal de 4 bits por peso, la evaluacion de cinco tareas de lm-eval (arc_easy, hellaswag, piqa, winogrande, lambada_openai) da una media de 0,5548 frente a 0,5572 del modelo en bf16, es decir, un 99,6 % de la calidad original, frente a un 87,2 % de GPTQ W4 con grupo de 64. La contrapartida importante es que el autor advierte de que la tasa efectiva real es de aproximadamente 6,4 bpw, no 4 bpw, porque el relleno a potencia de dos del hidden_size (960 a 1024) se almacena como bits reales.

El modelo se ha marcado como reemplazado por una version posterior basada en trellis (3INST) con una tasa uniforme real de 4 bpw y menor perplexidad en wikitext-2. Esta ficha sirve, por tanto, como referencia para evaluar el estado intermedio de la tecnica GLQ en modelos pequenos de menos de 400 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal tipo Llama (modelo base SmolLM2-360M-Instruct), pesos cuantizados con GLQ sobre red reticular E8 |
| Parametros totales | 173.798.336 segun los metadatos de pesos del Hub (el modelo base se denomina comercialmente 360M) |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | GLQ 4 bpw nominal, con tasa efectiva de aproximadamente 6,4 bpw por el relleno a potencia de dos (hidden_size 960 a 1024) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers; tamano del repositorio 0,3 GB) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura del transformer causal de SmolLM2-360M-Instruct, un modelo de la familia Llama afinada para instrucciones y conversacion. Sobre esos pesos se aplica una cuantizacion post-entrenamiento GLQ (Golay-Leech Quantization), que codifica los pesos usando la red reticular E8 y un libro de codigos asociado, con transformada de Hadamard rapida (FHT) y relleno a potencia de dos en las dimensiones ocultas. El repositorio no documenta datos de entrenamiento propios: los datos de preentrenamiento, ajuste fino por instrucciones y posibles fases de RLHF o DPO corresponden al modelo base, y no se detallan en la informacion disponible.

La innovacion tecnica destacable es el propio esquema GLQ. En esta version concreta el autor indica que se antepone al uso de rotaciones de Hadamard en bloque (block-diagonal RHT), lo que explica que la tasa efectiva de almacenamiento sea superior a la nominal. Las versiones posteriores con trellis (3INST) corrigen ese sobrecoste y llegan a una tasa uniforme real de 4 bpw con 0,24 GiB cargados y una perplexidad de 13,09 en wikitext-2 frente a 12,73 en bf16 (+2,7 %); la version de 6 bpw trellis ocupa 0,31 GiB con una perplexidad dentro del +0,2 % respecto a bf16.

## Capacidades

- Generacion de texto auto-regresiva y conversacion multi-turno en modo instruct.
- Razonamiento basico y resolucion de tareas de sentido comun y comprension lectora acotadas al tamano de 360M parametros; la evaluacion del autor cubre arc_easy, hellaswag, piqa, winogrande y lambada_openai.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido con etiquetas think.
- Capacidades multilingues: no disponibles (no se declaran idiomas en el Hub ni en la model card).
- Compatible con endpoints de text-generation-inference y con el pipeline text-generation de transformers.

## Casos de uso

- Despliegue en CPU o GPU de muy baja capacidad para prototipos conversacionales: el modelo ocupa unos 0,3 GB en el Hub y puede ejecutarse en portatiles modernos con CPU, lo que permite validar flujos de chat antes de migrar a un modelo mayor.
- Generacion de texto embebida en aplicaciones de borde: con 173,8 millones de parametros segun el Hub, encaja en dispositivos con memoria muy limitada donde no cabe un modelo de 1-3B en cuantizacion de 4 bits.
- Evaluacion comparativa de tecnicas de cuantizacion: el modelo sirve como referencia reproducible para medir el coste de calidad de GLQ frente a GPTQ W4 (99,6 % frente a 87,2 % de la media de lm-eval) y frente al original en bf16.
- Investigacion sobre cuantizacion por redes reticulares: permite inspeccionar la integracion de GLQ con transformers (>= 5.0) y el paquete glq (>= 0.2.8) mediante el ejemplo de carga con `AutoModelForCausalLM` y `device_map="cuda"`.
- Completado corto y generacion de texto de apoyo en herramientas de analisis de datos o etiquetado asistido, donde la calidad de un 99,6 % respecto a bf16 en tareas de comprension es suficiente y la huella de memoria es el factor critico.
- Servicio ligero compatible con text-generation-inference para pruebas de integracion continua de pipelines de inferencia, usando `vllm serve` con el backend de cuantizacion glq para validar el ciclo completo de despliegue.

## Benchmarks y rendimiento

Resultados de lm-eval con cinco tareas (arc_easy, hellaswag, piqa, winogrande, lambada_openai), segun la model card:

| Metodo | Media (avg) | % de bf16 |
|---|---|---|
| bf16 | 0,5572 | 100 % |
| GLQ 4bpw (esta version) | 0,5548 | 99,6 % |
| GPTQ W4 (g64) | 0,4855 | 87,2 % |

El autor senala que esta comparativa se realizo con una tasa efectiva de unos 6,4 bpw, por lo que la cifra no es directamente comparable con una cuantizacion uniforme de 4 bpw. Para la version trellis de 4 bpw se cita una perplexidad de wikitext-2 de 13,09 frente a 12,73 en bf16 (+2,7 %).

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,3 GB; en inferencia con `device_map="cuda"` y `dtype="float16"` los pesos ocupan del orden de 0,24-0,3 GB, mas activaciones y cache KV (esta ultima no cuantificada), lo que situa el consumo total muy por debajo de 1 GB para contextos cortos.
- GPU recomendadas: cualquier GPU NVIDIA con al menos 1 GB de VRAM; cabe holgadamente en RTX 4090, RTX 3090, A100 y H100, donde quedaria infrautilizada.
- Consumer GPU: si, cabe en practicamente cualquier GPU de consumo moderna, e incluso en iGPU y CPU, con una tasa de ocupacion minima.
- Opciones de despliegue: transformers >= 5.0 con `glq >= 0.2.8` y el import `glq.hf_integration`; vLLM con `--quantization glq` (el paquete se instala con `pip install 'glq[vllm]'`); compatible con endpoints de text-generation-inference segun los tags del Hub.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Calidad declarada | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SmolLM2-360M-Instruct (bf16) | 360M denominados (173,8M pesos en el Hub) | no disponible | 0,5572 en lm-eval 5-tareas | Apache 2.0 | Hub de HuggingFaceTB |
| GLQ 4bpw (esta version) | 173,8M pesos | no disponible | 0,5548 (99,6 % de bf16) a ~6,4 bpw efectivos | Apache 2.0 | Hub, 0,3 GB, 46 descargas |
| GLQ trellis-3inst-4bpw | no disponible | no disponible | PPL wikitext-2 13,09 (+2,7 % vs bf16), 4 bpw reales | Apache 2.0 | Hub, 0,24 GiB, recomendado por el autor |
| GLQ trellis-3inst-6bpw | no disponible | no disponible | PPL wikitext-2 dentro del +0,2 % vs bf16 | Apache 2.0 | Hub, 0,31 GiB |
| GPTQ W4 (g64) sobre la misma base | 173,8M pesos | no disponible | 0,4855 (87,2 % de bf16) | Apache 2.0 | no disponible |

## Limitaciones y advertencias

- La model card marca explicitamente este build como reemplazado por `xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw`; para nuevas integraciones se recomienda la version trellis.
- La tasa efectiva es de aproximadamente 6,4 bpw, no los 4 bpw del nombre, por lo que el ahorro de memoria es menor del anunciado; el propio autor senala que incluso la variante trellis de 6 bpw ocupa menos bits efectivos que este build.
- Es una cuantizacion post-entrenamiento sin datos de recalibracion documentados; los sesgos del modelo base SmolLM2-360M-Instruct se heredan integramente.
- Riesgo de alucinacion: no disponible en la model card; con 173,8 millones de parametros en metadatos y el nombre comercial de 360M, la fiabilidad factual es limitada por tamano.
- No se declaran idiomas soportados ni longitud de contexto en la informacion disponible; no se puede verificar el soporte multilingue.
- Requiere dependencias estrictas: transformers >= 5.0, torch >= 2.0 y glq >= 0.2.8; la carga no funciona con versiones anteriores de transformers sin el paquete glq.
- Licencia Apache 2.0, que permite uso comercial y modificacion con atribucion; no hay restricciones adicionales documentadas en la ficha.
- Con apenas 46 descargas y 0 likes, la reproducibilidad externa de la cuantizacion es baja; la evaluacion procede unicamente del autor.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-4bpw
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Version recomendada (trellis-3inst-4bpw): https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-4bpw
- Version trellis-3inst-6bpw: https://huggingface.co/xv0y5ncu/SmolLM2-360M-Instruct-GLQ-trellis-3inst-6bpw
- Repositorio GLQ: https://github.com/cnygaard/glq
