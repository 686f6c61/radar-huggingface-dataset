# SLM-Records/SLM-Archive__LowOnMind-8M

## Resumen

LowOnMind-8M es un modelo de lenguaje pequeno (SLM) de 8.060.256 parametros, de arquitectura transformer decoder-only, entrenado desde cero sobre el dataset FineWeb-Edu. Lo publica el usuario de Hugging Face DedeProGames y lo archiva el repositorio SLM-Records dentro de la coleccion SLM-Archive. Su proposito no es funcionar como asistente, sino servir como artefacto de investigacion a escala "nano" para observar y reproducir el proceso completo de preentrenamiento de un transformer desde su inicializacion.

Se entrenaron 199.753.728 tokens en 381 pasos, con un presupuesto de 524.288 tokens por paso, completado en 29,3 minutos de tiempo de reloj. El modelo final alcanca una perdida de 3,8884, es decir, una perplejidad de 48,8, sobre el dataset de entrenamiento. Con solo 288 de dimension oculta, 9 capas y un vocabulario BPE de 2.048 tokens entrenado sobre el propio corpus, es una pieza didactica mas parecida a un experimento de laboratorio que a un modelo utilizable en produccion.

Es relevante ahora por dos razones: demuestra que el flujo completo de preentrenamiento es accesible en minutos con herramientas amigables como el Space NanoDex Trainer, y permite estudiar fenomenos como el aprendizaje de colocaciones, la morfologia y la sintaxis minima en regimenes de parametros extremadamente bajos. El contexto maximo es de 512 tokens y el unico idioma soportado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo Llama: MLP SiLU, RMSNorm, embeddings posicionales rotatorios (RoPE), atencion con query grouping (GQA), embeddings atados, sin sesgos |
| Parametros totales | 8.060.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (no se listan variantes cuantizadas; al ser safetensors, admite conversiones a GGUF o cuantizacion bajo demanda) |
| Idiomas soportados | ingles (`en`) |
| Licencia | ODC-BY (Open Data Commons Attribution License) |
| Formato de pesos | safetensors (libreria `transformers`) |

Datos adicionales de arquitectura publicados en la model card: tamano oculto 288, 9 capas, 9 cabezas de atencion con 3 cabezas KV, dimension FFN de 704 y vocabulario de 2.048 tokens BPE entrenado sobre FineWeb-Edu.

## Arquitectura y entrenamiento

LowOnMind-8M es un `LlamaForCausalLM` estandar reducido en anchura y profundidad hasta encajar en un presupuesto de 8 millones de parametros. Incorpora las elecciones convencionales del transformer moderno: MLP con activacion SiLU, normalizacion RMSNorm, RoPE, atencion con query grouping para reducir la memoria de las capas KV, embeddings de entrada y salida compartidos (weight tying) y ausencia total de terminos de sesgo. La relacion de compresion GQA implica 9 cabezas de consulta que comparten 3 cabezas KV, una proporcion (3 cabezas por grupo) que reduce el coste de inferencia aun cuando el modelo es miniatura.

El entrenamiento se realizo sobre `HuggingFaceFW/fineweb-edu`, un corpus de contenido educativo filtrado en ingles, con un total de 199.753.728 tokens vistos en 381 pasos (524.288 tokens por paso). Se uso AdamW con momentos (0,9; 0,95), weight decay 0,1 y clipping de gradiente 1,0, junto con un schedule de learning rate de warmup del 2 % seguido de decaimiento coseno hasta el 10 % del pico, fijado en 1e-03. La perdida final registrada es 3,8884 (perplejidad 48,8) y el tiempo total de entrenamiento fue de 29,3 minutos. El proceso se ejecuto con el NanoDex Trainer, un Space de Hugging Science pensado para preentrenar modelos pequenos de forma reproducible. No se reportan estadios de RLHF, DPO ni SFT; es un modelo base puro.

## Capacidades

- Generacion de texto autoregresiva en ingles, limitada a un contexto de 512 tokens.
- Aprendizaje de colocaciones comunes, formas de palabra y sintaxis elemental, segun reconoce el propio autor.
- Continua generacion condicionada por prefijo, con muestreo (`do_sample=True`, `temperature=0.8`, `top_k=50` en el ejemplo oficial).
- Integracion directa con `transformers` via `AutoModelForCausalLM` y `AutoTokenizer`.
- Compatibilidad con text-generation-inference y endpoints de Hugging Face segun los tags del repositorio.
- No dispone de tool calling, function calling, modo thinking, agentes, vision, audio, razonamiento matemathics verificado ni capacidades multilingues: el unico idioma entrenado es el ingles.
- No es un asistente conversacional: no hay alineamiento instructivo ni datos de instrucciones.

## Casos de uso

- Reproduccion didactica de un preentrenamiento completo: usar el flujo del NanoDex Trainer para ejecutar de principio a fin un entrenamiento desde cero en menos de una hora, util para docencia universitaria o cursos de fundamentos de aprendizaje profundo.
- Estudio de leyes de escalado en regimen nano: entrenar variantes de anchura y profundidad manteniendo fijo el presupuesto de tokens para comparar perdida y perplejidad frente a los 199,7 M tokens de esta referencia.
- Investigacion sobre emergencia de sintaxis minima: analizar hasta que punto un modelo de 8 M parametros produce concordancias, articulas o estructura oracional con un vocabulario de 2.048 tokens.
- Test de tuberias de inferencia: validar rapidamente integraciones con `transformers`, text-generation-inference o endpoints antes de llevar el pipeline a un modelo de mayor escala, gracias a su huella de memoria insignificante.
- Anclaje y ablation de tokenizadores: servir como linea base para comparar vocabularios BPE de distinto tamano entrenados sobre el mismo subconjunto de FineWeb-Edu.
- Educacion sobre la diferencia entre modelo base y modelo instruido: mostrar empiricamente que un preentrenamiento sin SFT ni RLHF no produce un asistente fiable, incluso si la perdida desciende correctamente.
- Experimentos de aritmetica de transformer: inspeccionar pesos, atencion y embeddings atados con herramientas como `circuitvis` o scripts propios para analizar como se organiza el conocimiento en un modelo diminuto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica reportada por el autor es la perdida final de entrenamiento (3,8884) y su perplejidad equivalente (48,8) sobre FineWeb-Edu. No hay cifras de MMLU, HellaSwag, ARC, HumanEval, GSM8K ni evaluaciones cotejadas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp32, ~32 MB de pesos): por debajo de 1 GB contando buffers intermedios y tokenizador; cabe en cualquier CPU, incluso en Raspberry Pi y moviles modernos.
- VRAM estimada en fp16/bf16 (~16 MB de pesos): practicamente despreciable, del orden de 100-200 MB incluyendo runtime de PyTorch.
- GPU recomendadas: no hay recomendacion especifica; funciona en cualquier GPU, desde iGPU hasta A100/H100. Para entrenar hace mas sentido una RTX 3060 o superior por velocidad de iteracion, aunque con presupuesto de tokens inferior a 200 M el coste es minimo incluso en CPU.
- Cabe en cualquier GPU consumer (RTX 4090, RTX 3060, GTX 1650, incluso GPU integradas) y en microcontroladores con las cuantizaciones adecuadas (aunque no se distribuyen).
- Opciones de despliegue: `transformers` (oficial), text-generation-inference, endpoints de Hugging Face y cualquier stack que cargue safetensors con `LlamaForCausalLM`. No hay GGUF publicado, pero la conversion a llama.cpp u Ollama es directa por la similitud estructural con Llama.
- Latencia y throughput estimados: no reportados por el autor; por escala, la generacion de 60 tokens recomendada en el ejemplo tarda del orden de milisegundos en GPU y decenas de milisegundos en CPU, sin datos oficiales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| LowOnMind-8M | 8,06 M | 512 | ingles | ODC-BY | publicado, 0 descargas, 0 likes |
| Modelos de la coleccion NanoDex / nanogpt | 1-20 M | variable (128-1024) | ingles | diversas (MIT, Apache, ODC-BY) | activos en Hugging Face y Spaces |
| SmolLM-135M (Hugging Face) | 135 M | 2048 | ingles | Apache 2.0 | publicado y evaluado |
| TinyStories-8M (referencia literaria) | ~8 M | 512 | ingles | MIT/CC | publicados por varios autores |

No hay datos de benchmarks comparativos en la informacion proporcionada que permitan cotejar LowOnMind-8M frente a estas alternativas mas alla del presupuesto de parametros y contexto. A efectos practicos, LowOnMind-8M compite en la liga de transformers nanometricos tipo nanoGPT o TinyStories, no con modelos de 100 M o superiores como SmolLM-135M. La licencia ODC-BY es mas permisiva en uso comercial que las habituales en nano-transformers con condiciones academicas, pero exige atribucion.

## Limitaciones y advertencias

- Sesgos: al entrenarse sobre un subconjunto de FineWeb-Edu en ingles y con una unica pasada de 199,7 M tokens (muy pocas epocas), puede reflejar los sesgos de ese corpus educativo, aunque su capacidad para expresarlos es practicamente nula por escala.
- Alucinacion: alta probabilidad de contenido no factual. El propio autor advierte que la salida "no es factual"; el modelo no es un asistente y no debe usarse para responder consultas reales.
- Contexto e idioma: ventana de 512 tokens y entrenamiento exclusivo en ingles; no hay cobertura multilingue, no procesa castellano ni codigo de forma fiable.
- Licencia: ODC-BY permite uso comercial y redistribucion con atribucion; no obstante, el modelo carece de valor productivo y cualquier uso en produccion requeriria un proceso de alineamiento y evaluacion adicional.
- Caveats de produccion: perdida final 3,8884 y perplejidad 48,8 son cifras plausibles para un modelo de este tamano pero no equivalentes a calidad conversacional; no existe ningun tipo de guardrail de seguridad, filtro de toxicidad ni entrenamiento instructivo.
- Metadatos: la model card cita `DedeProGames/LowOnMind-8M` como ruta de carga, mientras el repositorio here es `SLM-Records/SLM-Archive__LowOnMind-8M`; los ejemplos de codigo pueden requerir ajustar el identificador.
- No se reportan analisis de convergencia detallados, curvas de aprendizaje ni comparaciones con baselines; no hay garantia de que el modelo este realmente convergido tras 381 pasos.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/SLM-Records/SLM-Archive__LowOnMind-8M
- Ruta original citada en la model card: https://huggingface.co/DedeProGames/LowOnMind-8M
- Perfil del autor/archivador original: https://huggingface.co/DedeProGames
- Dataset de entrenamiento (FineWeb-Edu): https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Herramienta de entrenamiento (NanoDex Trainer Space): https://huggingface.co/spaces/hugging-science/nanodex-trainer
- Espacio de Hugging Science (referencia del ecosistema NanoDex, no especifica del modelo): https://huggingface.co/hugging-science
