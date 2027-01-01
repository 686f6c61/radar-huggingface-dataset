# SLM-Records/legeriergeek__trime-3.00

## Resumen
Trime-3.00 es un modelo de lenguaje de 99,6 millones de parametros entrenado desde cero por un agente autonomo de IA (Nexus Auto sobre OpenCode) bajo la produccion de legeriergeek, y publicado en el Hub bajo el identificador SLM-Records/legeriergeek__trime-3.00. Su proposito explicito no es competir en calidad con modelos frontera, sino documentar el suelo de coste de un preentrenamiento completo y reproducible: 3,2 mil millones de tokens por 3,00 USD, es decir, aproximadamente un dolar por cada mil millones de tokens.

La arquitectura es un transformer tipo LLaMA de 16 capas, dimension 640, 10 cabezas de 64 dimensiones, vocabulario BPE de 32.768 tokens y longitud maxima de secuencia de 2048. Emplea pre-RMSNorm, RoPE, ausencia de sesgos, QK-RMSNorm, MLP con activacion ReLU al cuadrado, embeddings de entrada y salida atados y soft-capping de logits con tanh a 30. El entrenamiento se realizo en una unica RTX 3080 de 20 GB alquilada a 0,127 USD/hora durante unas 19 horas.

Su relevancia actual es metodologica: todos los componentes arquitectonicos y de datos se toman de practicas publicadas (SmolLM2, modded-nanogpt, Gemma 2, Muon) y la unica variable manipulada es el coste. La model card advierte de que el modelo ha sido superado por trime-3.00-v2.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo LLaMA (pre-RMSNorm, RoPE, sin sesgos, QK-RMSNorm, MLP ReLU^2, softcap tanh a 30, embeddings atados) |
| Parametros totales | 99.637.888 (78,7 M sin contar embeddings) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (entrenamiento en curriculum: 90% de pasos a 1024, 10% final a 2048) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada |
| Idiomas soportados | Ingles (segun los tags de la model card); no se detallan otros idiomas |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

Otras especificaciones: 16 capas, dimension de modelo 640, 10 cabezas de atencion de 64 dimensiones, vocabulario BPE de 32.768 tokens, 3,2 mil millones de tokens de entrenamiento (unos 32 tokens por parametro, aproximadamente 1,6 veces la relacion Chinchilla), 12.207 pasos de optimizador con un batch de 262.144 tokens por paso, entrenamiento en bf16 con torch.compile. Tamano del repositorio en el Hub: 0,4 GB.

## Arquitectura y entrenamiento
El backbone sigue la linea LLaMA: normalizacion RMS previa a cada bloque, embeddings rotatorios posicionales (RoPE) y capas lineales sin terminos de sesgo. Sobre esa base incorpora piezas habituales de la linea modded-nanogpt: QK-RMSNorm (normalizacion RMS por cabeza sobre queries y claves antes de RoPE, al estilo de ViT-22B y Chameleon), MLP con activacion ReLU al cuadrado de dimension 4x con dos multiplicaciones de matrices, proyecciones residuales de salida inicializadas a cero y soft-capping de logits con tanh a 30 para estabilidad en fp16. Los embeddings de entrada y salida estan atados, lo que libera unos 21 millones de parametros de presupuesto para invertir en profundidad.

El entrenamiento usa dos optimizadores: Muon (momento 0,95 con Nesterov, 5 iteraciones de Newton-Schulz, learning rate 0,03) sobre todas las matrices ocultas y AdamW (beta 0,9/0,95, learning rate 1,5e-3) sobre embeddings y normalizaciones. El schedule es WSD: 250 pasos de calentamiento, fase estable larga y decaimiento lineal hasta 0,1x en el ultimo 10% de pasos. El pico de memoria fue de 9,7 GB tras implementar una perdida por chunks para la cabeza atada, sin gradient checkpointing.

La mezcla de datos replica la receta de SmolLM2 (arXiv:2502.02737) con ponderaciones 72/15/8/5: FineWeb-Edu (sample-10BT) al 72%, Cosmopedia-v2 al 15%, OpenWebMath al 8% y code-search-net en Python al 5%. No se menciona RLHF, DPO ni ajuste por instrucciones en la informacion disponible; el modelo es un preentrenamiento base. Las aportaciones originales son de ingenieria: un flujo de datos reanudable y determinista a nivel de byte, DDP que preserva el flujo de datos de una sola GPU y un protocolo de transferencia de checkpoints por chunks resistente a proxies que cortan SSH.

## Capacidades
- Generacion de texto en ingles: continuacion de texto y respuestas cortas sobre conocimiento general (la model card cita como ejemplo que conoce la capital de Francia).
- Razonamiento basico y matematicas elementales: incluidos en la mezcla de datos via OpenWebMath (8%).
- Generacion de codigo en Python a nivel basico: la mezcla incluye un 5% de code-search-net.
- Ventana de contexto de 2048 tokens para tareas de continuacion y resumen de fragmentos cortos.
- Capacidades multilingues: no disponibles; el modelo esta entrenado y etiquetado para ingles.
- Tool calling, function calling, uso de agentes y razonamiento multi-paso: no disponibles, no se documentan en la model card.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso
- Demostracion educativa de preentrenamiento reproducible: el modelo sirve para ilustrar el ciclo completo de entrenamiento desde cero (tokenizador, mezcla de datos, schedule, checkpoints) con un coste de 3 USD y en una sola GPU de consumo, util en cursos y talleres.
- Base para experimentos de ajuste fino (SFT/LoRA): con 99,6 M de parametros y pesos safetensors en transformers, es viable hacer fine-tuning en una unica GPU consumer para tareas acotadas de dominio (clasificacion, generacion de texto tecnico corto).
- Banco de pruebas de pipelines de inferencia: por su tamano, permite validar despliegues con vLLM, llama.cpp u Ollama y medir latencias y throughput en hardware modesto antes de escalar a modelos mayores.
- Estudio de la relacion tokens-por-parametro: al haberse entrenado con 32 tokens por parametro (1,6x Chinchilla), es un punto de datos util para investigaciones sobre leyes de escalado en regimen de presupuesto minimo.
- Referencia para auditoria de costes de entrenamiento: util para equipos que quieran estimar el suelo economico de un run de preentrenamiento con hiperparametros canonicos, replicando la factura documentada.
- Generacion de texto de baja criticidad en entornos locales: prototipado de completados y pruebas de interfaz sin conexion a API, siempre con revision humana por la tasa esperada de errores factuales.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo aporta metricas de entrenamiento (3,2 B tokens, 12.207 pasos, 42,9 mil tokens/s, 9,7 GB de pico de memoria, 0 divergencias y 0 OOM) y no reporta MMLU, HumanEval, GSM8K ni evaluaciones comparativas.

## Requisitos de hardware
- Inferencia en bf16/fp16: unos 0,2 GB de pesos (99,6 M de parametros a 2 bytes), con un pico de memoria adicional por el estado de la cache KV a 2048 tokens; cabe con holgura en cualquier GPU consumer.
- Cuantizacion: no se documentan cuantizaciones oficiales, pero al tratarse de un modelo de menos de 100 M de parametros un GGUF en 4 bits ocuparia del orden de 50-60 MB.
- GPU recomendadas: cualquier GPU con 2 GB o mas de VRAM es suficiente para inferencia; el entrenamiento original se ejecuto en una RTX 3080 de 20 GB con 9,7 GB de pico.
- Cabe en GPU consumer: si, practicamente todas (RTX 3060 en adelante y tambien GPUs integradas o CPU).
- Opciones de despliegue: compatible con transformers (library_name: transformers) y con formatos derivables a GGUF para llama.cpp u Ollama; vLLM y TGI son tecnicamente posibles, aunque la model card no documenta configuraciones concretas.
- Latencia y throughput: durante el entrenamiento se midieron 42,9 mil tokens por segundo en una RTX 3080 con batch de 262.144 tokens por paso en bf16; no hay cifras publicadas de latencia de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tokens de entrenamiento | Licencia | Notas |
|---|---|---|---|---|---|
| trime-3.00 | 99,6 M (78,7 M sin embeddings) | 2048 | 3,2 B | Apache 2.0 | Coste de entrenamiento documentado: 3 USD; superado por trime-3.00-v2 |
| SmolLM2-135M | 135 M | no detallado en la informacion disponible | 2 T (segun la model card de trime) | Apache 2.0 (segun el ecosistema SmolLM) | Entrenado en 64xH100; su mezcla de datos es la base de trime-3.00 |
| trime-3.00-v2 | no disponible | no disponible | no disponible | no disponible | Sucesor indicado por el autor como reemplazo recomendado |

La comparacion cuantitativa de calidad no es posible porque no hay benchmarks publicados en la informacion disponible. La diferencia sustantiva frente a SmolLM2-135M es de escala de calculo: trime-3.00 uso aproximadamente el 0,16% del presupuesto de computo de aquel, segun la propia model card.

## Limitaciones y advertencias
- Modelo superado: la model card avisa explicitamente de que trime-3.00-v2 lo reemplaza; para uso nuevo deberia evaluarse el sucesor.
- Alucinacion: con 99,6 M de parametros y 3,2 B tokens de entrenamiento, la fiabilidad factual es muy baja; el propio autor bromea con que sus afirmaciones sobre la Luna son gramaticales pero incorrectas. Requiere revision humana en cualquier uso real.
- Ancho de banda de conocimiento minimo: entrenado con 1,6 veces la relacion Chinchilla y sobre una mezcla de datos no muy amplia, no tiene capacidad de mantener conversacion multi-turno ni de seguir instrucciones complejas.
- Idioma: solo ingles documentado; no se garantiza ningun otro idioma.
- Contexto: 2048 tokens como maximo, con la mayor parte del entrenamiento a 1024; el rendimiento puede degradarse cerca del limite.
- Ausencia de ajuste por instrucciones: no se documenta RLHF, DPO ni SFT; en principio es un modelo base de continuacion de texto, no un asistente.
- Restricciones de licencia: Apache 2.0 permite uso comercial con las obligaciones habituales de atribucion y conservacion de la licencia; conviene revisar tambien los terminos de los datasets subyacentes (FineWeb-Edu, Cosmopedia-v2, OpenWebMath, code-search-net) para usos derivados.
- Discrepancia de identificador: el modelo aparece en el Hub bajo el prefijo SLM-Records/legeriergeek__trime-3.00 sin descargas ni likes en la fecha de consulta, mientras que la model card enlaza rutas sin prefijo; hay que verificar el identificador exacto antes de automatizar cargas.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/SLM-Records/legeriergeek__trime-3.00
- Sucesor mencionado por el autor: https://huggingface.co/legeriergeek/trime-3.00-v2
- Paper citado (receta de datos de SmolLM2): https://arxiv.org/abs/2502.02737
- Perfil del autor en Hugging Face: https://huggingface.co/legeriergeek
- Agente autonomo Nexus Auto (Fireworks AI): https://fireworks.ai
- OpenCode: https://opencode.ai
