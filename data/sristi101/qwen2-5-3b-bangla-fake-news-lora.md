# sristi101/qwen2.5-3b-bangla-fake-news-lora

## Resumen

El modelo `sristi101/qwen2.5-3b-bangla-fake-news-lora` es un adaptador LoRA (QLoRA) entrenado sobre el modelo base Qwen2.5-3B-Instruct para una tarea concreta de clasificacion binaria: detectar si una noticia escrita en bengali (bangla) es real o falsa. Lo desarrolla el usuario sristi101, vinculado a la University of Science and Technology Chittagong (USTC), y se publica como adaptador PEFT independiente, no como modelo completo. El repositorio ocupa practicamente 0 GB porque solo contiene los pesos del adaptador (unos 14,76 MB en 144 tensores LoRA), no los pesos del modelo base.

La relevancia de esta ficha es acotada y muy especifica: no es un modelo de proposito general, sino un clasificador de noticias falsas para bengali construido sobre un LLM causal de 3.089 millones de parametros. El adaptador modifica solo el 0,1193 % de los parametros (3.686.400 entrenables) y reutiliza la ventana de contexto nativa de Qwen2.5, aunque en la practica el autor trunca cada noticia a los primeros 350 tokens. El modelo se distribuye bajo licencia qwen-research heredada del modelo base, lo que condiciona su uso comercial.

El interes practico esta en su bajo coste de entrenamiento (una sola GPU Tesla T4 con cuantizacion 4-bit NF4) y en que ofrece una linea base reproducible para verificacion de desinformacion en bengali, un idioma con menos recursos que el ingles. No obstante, sus metricas se miden sobre solo 200 muestras y con decodificacion greedy de 4 tokens, por lo que debe tratarse como una prueba academica mas que como un sistema listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal decoder-only (Qwen2.5) con adaptador LoRA sobre atencion (`q_proj`, `v_proj`) |
| Parametros totales | 3.089.625.088 (modelo base) |
| Parametros activos | no aplica (no es MoE); 3.686.400 parametros entrenables en el adaptador (0,1193 %) |
| Longitud de contexto | No declarada en la model card; en la practica se truncan las noticias a 350 tokens y `max_length` de entrenamiento es 512 |
| Tipos de cuantizacion | Entrenamiento en 4-bit NF4 (bitsandbytes) con `bnb_4bit_compute_dtype=torch.float16`; el adaptador se puede cargar sobre el base en fp16 o cuantizado |
| Idiomas soportados | Bengali/bangla (`bn`) para la tarea; ingles (`en`) para el prompt de instruccion |
| Licencia | `qwen-research` (heredada de Qwen2.5-3B-Instruct; etiquetada como `other`) |
| Formato de pesos | `safetensors` (adaptador PEFT, `adapter_model.safetensors`) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-3B-Instruct, un transformer causal decoder-only de 3.089 millones de parametros. La configuracion LoRA usa r=16, alpha=32, dropout 0,05, `bias=none` y `task_type=CAUSAL_LM`, con modulos objetivo limitados a `q_proj` y `v_proj`. El entrenamiento se realizo con `SFTTrainer` de la libreria `trl` sobre una unica GPU NVIDIA Tesla T4, con cuantizacion 4-bit NF4, 3 epocas, batch efectivo de 8 (batch 2 x acumulacion 4), learning rate 2e-4, `max_length` 512, precision fp16, gradient checkpointing activado y guardado por epoca. No se menciona RLHF ni DPO; es un ajuste supervisado (SFT) puro sobre pares prompt-respuesta.

Los datos provienen del dataset `bangla_fake_news_final.csv` (Kaggle), compilado a partir de BanglaFakeNews2025 (Mendeley Data), con 4.000 articulos etiquetados (2.000 reales y 2.000 falsos) bajo licencia CC BY 4.0. Para este entrenamiento se aplico un split estratificado 90/10 con `random_state=42`, resultando en 3.600 muestras de entrenamiento y 400 de test. Cada articulo se trunca a sus primeros 350 tokens (`add_special_tokens=False`) antes de insertarse en la plantilla de prompt, y la respuesta objetivo tras `### Answer:\n` es exactamente `Real News` o `Fake News`. No hay innovaciones tecnicas destacables mas alla del uso estandar de QLoRA para una tarea de clasificacion reformulada como generacion.

## Capacidades

- Clasificacion binaria de noticias en bengali: devuelve `Real News` o `Fake News` a partir de un texto de noticia.
- Generacion de texto condicionada a una plantilla de instruccion concreta (`### Instruction:` / `### News:` / `### Answer:`).
- Comprension de bengali como idioma principal de la entrada; el prompt de instruccion esta en ingles.
- Reformulacion de una tarea de clasificacion como generacion causal, lo que permite integrarla en pipelines de `transformers`/`peft` sin cabezal de clasificacion adicional.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo thinking en la informacion disponible.
- No se documentan capacidades multilingues mas alla de bengali e ingles de instruccion.

## Casos de uso

- Verificacion academica de desinformacion en bengali: el adaptador sirve como linea base reproducible para investigacion sobre deteccion de noticias falsas, dado que el dataset de origen (BanglaFakeNews2025) es publico y citable.
- Prefiltrado en una redaccion periodistica: se puede usar para marcar articulos candidatos a revision humana antes de publicacion, siempre que un editor confirme la etiqueta; su recall de 0,89 sobre la clase falsa lo hace util como primera pasada, no como decision final.
- Monitorizacion de medios sociales en bengali: integrado en un pipeline que extraiga texto de publicaciones y lo envie al modelo con truncado a 350 tokens, permite clasificar volumen alto de contenido a bajo coste gracias a que el adaptador pesa 14,76 MB y puede cargarse sobre un base cuantizado en 4-bit.
- Investigacion comparativa de tecnicas QLoRA: al documentar hiperparametros completos (r=16, alpha=32, 3 epocas, T4), sirve como referencia reproducible para estudiar el efecto de LoRA en tareas de clasificacion sobre LLMs pequenos.
- Docencia y talleres: su huella de memoria reducida (base 3B en 4-bit mas adaptador) permite desplegarlo en entornos educativos con una sola GPU consumer o incluso en cuadernos alojados, para ensenar fine-tuning con PEFT.
- Auditoria de datasets de noticias: se puede emplear para detectar posibles fugas o etiquetas erroneas en corpus bengali, comparando la prediccion del modelo con la etiqueta original y revisando las discrepancias.
- Prototipado de APIs de moderacion en bengali: envuelto en un servicio con `transformers` y decodificacion greedy de 4 tokens, ofrece latencia baja por peticion, adecuado para pruebas de concepto antes de invertir en un modelo mayor.

## Benchmarks y rendimiento

Evaluacion sobre 200 muestras del split de test retenido, con decodificacion greedy (`max_new_tokens=4`, `do_sample=False`):

| Clase | Precision | Recall | F1-Score | Soporte |
|---|---|---|---|---|
| Real News (0) | 0,89 | 0,88 | 0,88 | 98 |
| Fake News (1) | 0,88 | 0,89 | 0,89 | 102 |
| Macro avg | 0,89 | 0,88 | 0,88 | 200 |
| Weighted avg | 0,89 | 0,89 | 0,88 | 200 |

Precision global (accuracy): 89,0 % (0,89). No se han publicado resultados comparativos con otros modelos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base Qwen2.5-3B en 4-bit NF4 ocupa aproximadamente 2-2,5 GB de pesos; en fp16 ronda los 6-6,5 GB. El adaptador anade unos 14,76 MB, despreciable frente al base.
- GPU recomendadas: el autor entreno en una NVIDIA Tesla T4 (16 GB), suficiente tambien para inferencia en 4-bit. Para fp16 se recomienda una GPU con al menos 8-10 GB (RTX 3060 Ti, RTX 4060 Ti, RTX 4070) o superiores (A100, H100) si se busca throughput alto.
- Cabe en GPU consumer: si, en 4-bit cabe en tarjetas de 6-8 GB (RTX 3060, RTX 4060); en fp16 requiere al menos 8 GB.
- Opciones de despliegue: `transformers` + `peft` (metodo documentado por el autor), `bitsandbytes` para cuantizacion 4-bit; tambien es compatible con vLLM y TGI una vez fusionado el adaptador en el modelo base, y con llama.cpp/Ollama si se convierte a GGUF (no documentado por el autor).
- Latencia y throughput: no disponibles en la informacion proporcionada. La decodificacion se limita a 4 tokens nuevos, lo que mantiene el coste por peticion bajo en comparacion con generacion libre.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sristi101/qwen2.5-3b-bangla-fake-news-lora | 3,089 B (base) + 3,69 M adaptador | No declarada; truncado a 350 tokens | Clasificacion binaria de noticias en bengali | qwen-research | Hugging Face (57 descargas) |
| Qwen/Qwen2.5-3B-Instruct (base) | 3,089 B | 32.768 tokens (nativo de Qwen2.5) | Generacion general, instrucciones | qwen-research | Hugging Face |
| Modelos de clasificacion bengali especializados (p. ej. BanglaBERT) | No disponible en la informacion proporcionada | No disponible | Clasificacion de texto en bengali | No disponible | No disponible |

No se dispone de datos de benchmarks de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion cuantitativa de rendimiento.

## Limitaciones y advertencias

- Ventana efectiva limitada: las noticias se truncan a los primeros 350 tokens tanto en entrenamiento como en inferencia, de modo que cualquier indicio de falsedad situado al final de un articulo largo no se tiene en cuenta.
- Evaluacion reducida: las metricas provienen de solo 200 muestras del split de test, con decodificacion greedy de 4 tokens; la varianza estadistica es alta y no hay validacion cruzada reportada.
- Uso previsto academico: el autor indica explicitamente que el modelo esta pensado para investigacion y benchmarking, y que sus predicciones no deben emplearse para moderacion automatizada de contenido sin verificacion humana.
- Riesgo de alucinacion y etiquetas fuera de distribucion: al ser un modelo generativo, puede producir respuestas distintas de `Real News` o `Fake News` ante entradas atipicas; el codigo de ejemplo no valida la salida.
- Sesgos del dataset: el corpus de origen tiene 2.000 reales y 2.000 falsos de una unica fuente (BanglaFakeNews2025), lo que puede introducir sesgos de dominio, estilo periodistico o tematica no representados en la poblacion real de noticias.
- Restricciones de licencia: la licencia `qwen-research` heredada del modelo base condiciona el uso comercial; es necesario revisar los terminos de Qwen2.5-3B-Instruct antes de cualquier despliegue productivo.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma; requiere descargar Qwen2.5-3B-Instruct, lo que anula la ventaja de tamano del repositorio del adaptador en terminos de almacenamiento total.
- Idioma: solo se documenta bengali como idioma de la tarea e ingles para el prompt; no hay evidencia de robustez en otras lenguas o en bengali con code-switching.

## Enlaces

- Repositorio Hugging Face del adaptador: https://huggingface.co/sristi101/qwen2.5-3b-bangla-fake-news-lora
- Modelo base Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct/blob/main/LICENSE
- Dataset de entrenamiento (Kaggle): https://www.kaggle.com/datasets/saidurahrarsristi/bangla-fake-news-final
- Dataset de origen BanglaFakeNews2025 (Mendeley Data): https://data.mendeley.com/datasets/c6hf7g5f3t/3
