# Veenn/zelm-118m-id

## Resumen

ZeLM-118M-ID es un modelo de lenguaje causal en indonesio de 118,27 millones de parámetros desarrollado por el autor independiente Veenn, entrenado desde cero sobre TPU v5e-8 a través de un notebook gratuito de Kaggle. Se trata de un proyecto de preentrenamiento independiente orientado exclusivamente al indonesio, con una arquitectura transformer decoder personalizada de tipo "narrow-deep" (36 capas con hidden size de 512) que incorpora Grouped Query Attention, RoPE, RMSNorm y SwiGLU.

El modelo resuelve la escasez de modelos base ligeros y abiertos para indonesio, un idioma con menos recursos que el inglés o el chino en el ecosistema de modelos abiertos. Su relevancia actual es doble: por un lado, demuestra que es posible ejecutar un pipeline de preentrenamiento estructurado (sharding data-parallel, gradient accumulation, evaluación periódica en validación, checkpoints con estado completo del optimizador) con presupuesto cero; por otro, emplea el optimizador Muon combinado con AdamW, una elección poco habitual en modelos de este tamaño.

Es importante subrayar que el repositorio contiene checkpoints periódicos de preentrenamiento, no un modelo final. El entrenamiento está en curso y el checkpoint disponible corresponde al step 41.000 de un objetivo de 114.705 (aproximadamente el 36 %). El modelo no ha pasado por ajuste fino supervisado ni por alineación con preferencias humanas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder causal (ZeLM), 36 capas, GQA, RoPE, RMSNorm, SwiGLU |
| Parametros totales | 118,27 M |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | No disponible (el autor no publica variantes cuantizadas) |
| Idiomas soportados | Indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoints Flax/JAX (librería declarada: flax); no se indica conversión a safetensors ni GGUF |
| Hidden size (d_model) | 512 |
| Cabezas de atencion | 8 query / 2 key-value (GQA), dimension de cabeza 64 |
| Dimension FFN | 1.408 (SwiGLU) |
| Vocabulario | 32.768 tokens (tokenizer BPE HELIX v2) |
| Embeddings atados | Si |
| Precision de entrenamiento | bfloat16 en computo, parametros maestros en fp32 |
| Tamano del repositorio | 1,9 GB |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder causal con 36 capas y hidden size de 512, una relacion que el autor describe como "narrow-deep" frente a la alternativa "wide-shallow". La atencion usa Grouped Query Attention con 8 cabezas de consulta y 2 de clave-valor (dimension de cabeza 64), codificacion posicional RoPE con base 10.000, normalizacion RMSNorm con epsilon 1e-6 y FFN SwiGLU de dimension 1.408. Las 36 capas se ejecutan mediante `nn.scan`, de modo que se compilan en un unico grafo y se evita la explosion del tiempo de compilacion de JAX. El tokenizer es un BPE propio llamado HELIX v2, con un esquema de tokens especiales para turnos de conversacion, bloques de razonamiento, llamadas a herramientas, documentos, contexto, recuperacion, codigo y slots multimodales; estos tokens estan definidos en el vocabulario, pero el modelo no ha sido entrenado necesariamente para todas esas funciones.

El preentrenamiento se realizo sobre unos 2.400 millones de tokens objetivo de un corpus web en indonesio filtrado por calidad y combinado con fuentes enciclopedicas formales; la composicion exacta no se publica. Los datos se empaquetaron sin padding en un flujo continuo separado por un token separador (ID 22) y se cortaron en secuencias de 512 tokens, almacenadas como arrays uint16. La configuracion usa batch efectivo de 128 (micro-batch de 64, 8 por nucleo, con acumulacion de gradiente de 2 pasos), learning rate pico de 3e-4 con decaimiento coseno hasta el 3 %, 500 pasos de warmup, weight decay de 0,1, clipping de gradiente con max_norm 1,0 y coeficiente de z-loss de 1e-4. El optimizador es Muon para los parametros matriciales (atencion y FFN) y AdamW (beta1 0,9, beta2 0,95) para los no matriciales (embeddings, sesgos y normalizaciones). El entrenamiento corre en TPU v5e-8 con data-parallel puro mediante `jax.jit` y `Mesh`/`NamedSharding`, con parametros replicados en los 8 chips y throughput medido de aproximadamente 430.000 tokens por segundo tras el warmup de compilacion.

## Capacidades

- Generacion de texto autoregresiva en indonesio, limitada a continuaciones de hasta 512 tokens de contexto.
- Modelado de lenguaje base: no dispone de ajuste por instrucciones, por lo que no sigue ordenes de forma fiable sin un ajuste fino posterior.
- Tokenizacion eficiente de texto que mezcla codigo fuente, gracias a la inclusion de GitHub y StackOverflow en el corpus del tokenizer.
- Vocabulario con tokens especiales reservados para tool calling, agentes, razonamiento y multimodalidad, aunque sin garantia de que el modelo los haya aprendido a usar.
- Capacidades multilingues: exclusivamente indonesio; no se declara soporte de otros idiomas.
- No se declaran capacidades de vision, audio, modo de razonamiento explicito ni function calling funcional en el checkpoint actual.

## Casos de uso

- Investigacion en preentrenamiento de bajo presupuesto: sirve como referencia reproducible de un pipeline completo (sharding, gradient accumulation, checkpoints con estado del optimizador) ejecutado en TPU gratuita de Kaggle, util para quienes disenan experimentos similares.
- Punto de partida para ajuste fino en indonesio: al ser un checkpoint base con licencia Apache 2.0, puede continuarse el preentrenamiento o aplicarse SFT/DPO para tareas concretas como clasificacion de texto, resumen o extraccion de entidades.
- Generacion de texto asistida en indonesio: continuacion de parrafos, redaccion de borradores o completado de plantillas en aplicaciones donde el contexto quepa en 512 tokens y no se requiera alta fidelidad factual.
- Modelado de lenguaje para evaluacion academica: util como linea base pequena y abierta en benchmarks de perplejidad en indonesio, comparando arquitecturas u optimizadores (por ejemplo, Muon frente a AdamW).
- Prototipado de tokenizers para corpus mixtos texto-codigo: el tokenizer HELIX v2 y su esquema de tokens especiales pueden reutilizarse o estudiarse en proyectos que necesiten manejar conversaciones, documentos y codigo en un mismo vocabulario.
- Experimentos de destilacion o generacion de datos sinteticos en indonesio: un modelo de 118 M puede actuar como generador barato de candidatos para filtrado posterior por un modelo mayor, siempre con revision humana.
- Docencia y divulgacion: por su tamano reducido y su documentacion detallada de hiperparametros, es adecuado para explicar el ciclo completo de entrenamiento de un LLM desde cero.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor esta vacio y la model card no incluye metricas de evaluacion (perplejidad, MMLU, HumanEval ni similares). Solo se reporta un throughput de entrenamiento de aproximadamente 430.000 tokens por segundo en TPU v5e-8.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16/bf16: en torno a 0,25 GB solo para pesos (118 M de parametros), mas overhead de activaciones y cache KV; en la practica cabe holgadamente en cualquier GPU consumer.
- En cuantizacion de 8 bits o 4 bits el modelo ocuparia del orden de 120-60 MB de pesos, aunque el autor no publica artefactos cuantizados y habria que generarlos.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de memoria es suficiente; RTX 3060, RTX 4060, RTX 4090, A100 y H100 funcionan sin problema. El cuello de botella no es la memoria sino el soporte de la pila Flax/JAX.
- Cabe en GPU consumer y en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: al estar en Flax/JAX, la via natural es JAX con `jax.jit`; para ecosistemas PyTorch habria que convertir los pesos (no se proporciona script de conversion). No hay artefactos GGUF, por lo que llama.cpp u Ollama requeririan una conversion y cuantizacion propias. vLLM y TGI no soportan este checkpoint de forma nativa.
- Latencia y throughput de inferencia: no disponibles. El contexto maximo de 512 tokens limita el coste por peticion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Estado |
|---|---|---|---|---|---|
| ZeLM-118M-ID | 118,27 M | 512 | Indonesio | Apache 2.0 | Checkpoint de preentrenamiento (36 % del objetivo) |
| Modelos base multilingues de ~100-150 M (familia tipo GPT-2 small / distilBERT) | ~100-150 M | 512-1.024 | Multilingue o ingles | Variable segun modelo | Modelos finales publicados |
| Modelos indonesios abiertos de mayor tamano (familia tipo IndoBERT / IndoGPT) | Cientos de millones a miles de millones | 512-2.048 | Indonesio | Variable | Modelos finales ajustados |

La comparacion cuantitativa de rendimiento no es posible porque ZeLM-118M-ID no publica benchmarks y es un checkpoint intermedio. Frente a los modelos base multilingues de tamano similar, su ventaja es la especializacion en indonesio y la licencia permisiva; su desventaja es que no ha completado el preentrenamiento ni dispone de ajuste por instrucciones ni de artefactos de inferencia estandar.

## Limitaciones y advertencias

- El checkpoint es un snapshot intermedio de preentrenamiento (step 41.000 de 114.705, aproximadamente el 36 %); no debe usarse como referencia de la calidad final del modelo.
- No ha recibido ajuste supervisado ni alineacion con preferencias humanas: no sigue instrucciones de forma fiable y puede producir texto incoherente o repetitivo.
- Riesgo alto de alucinacion y de afirmaciones factualmente incorrectas, propio de un modelo base de este tamano y de un corpus web filtrado.
- Contexto maximo de 512 tokens, insuficiente para tareas que requieran documentos largos o conversaciones multi-turno extensas.
- Cobertura exclusiva del indonesio; no se declara ni se evalua el comportamiento en otros idiomas.
- Sesgos potenciales heredados del corpus web en indonesio, cuya composicion y filtros no se detallan; no se documenta ninguna evaluacion de sesgo.
- Aunque la licencia Apache 2.0 permite uso comercial, la ausencia de benchmarks y de un modelo final desaconseja su uso en produccion sin una evaluacion propia y un ajuste fino previo.
- Los tokens especiales del tokenizer (tool calling, razonamiento, multimodalidad) estan definidos pero no necesariamente entrenados; asumir que el modelo los maneja seria un error.
- La libreria declarada es Flax/JAX, lo que limita la integracion directa con el ecosistema PyTorch y con servidores de inferencia como vLLM o TGI.
- No se publican scripts de conversion a safetensors ni a GGUF, ni artefactos cuantizados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Veenn/zelm-118m-id
- Licencia Apache 2.0: https://huggingface.co/Veenn/zelm-118m-id/blob/main/LICENSE
- Plataforma de entrenamiento (Kaggle): https://kaggle.com
- No se han encontrado en la busqueda web papers, blogs, repositorios ni demos adicionales asociados al modelo.
