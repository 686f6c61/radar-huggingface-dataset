# Nikity/lille-130m-instruct

## Resumen

Lille 130M Instruct es la variante ajustada por instrucciones del modelo base Lille 130M, desarrollado por el usuario Nikity como parte de una pila de aprendizaje profundo completamente abierta. Se trata de un transformer decoder de 127,17 millones de parametros (denominado comercialmente como 130M) pensado para tareas de generacion de texto y conversacion en ingles, con un enfoque declarado en eficiencia y trazabilidad del entrenamiento.

El modelo base fue preentrenado sobre 4.270 millones de tokens del dataset FineWeb-Edu, con un paso de postprocesado para retener unicamente contenido de alta calidad. La version instruct se obtiene mediante fine-tuning sobre el Kyoto-Corpus, un dataset propio del autor, y esta disenada para seguir comandos, mantener conversaciones y ejecutar tareas guiadas por instrucciones.

Su relevancia actual radica en dos factores: por un lado, su tamano reducido lo hace ejecutable en hardware muy modesto, incluso en CPU o GPUs de gama baja; por otro, el autor publica junto al modelo el tokenizador, el dataset y el optimizador empleados, lo que permite reproducir el pipeline completo. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder con Grouped-Query Attention (GQA), RoPE y RMSNorm |
| Parametros totales | 127.236.768 (127,17 M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye f16), safetensors, ONNX |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF, ONNX |

## Arquitectura y entrenamiento

Lille 130M Instruct emplea una arquitectura transformer decoder moderna con tres decisiones tecnicas destacables: Grouped-Query Attention (GQA) para reducir el coste de memoria del KV cache, codificacion posicional rotatoria (RoPE) y normalizacion RMSNorm en lugar de LayerNorm. Esta combinacion es habitual en modelos recientes de mayor tamano y aporta eficiencia en inferencia para un modelo de su escala.

El preentrenamiento del modelo base se realizo sobre 4.270 millones de tokens extraidos de FineWeb-Edu, con un filtrado posterior para conservar solo el contenido de mayor calidad. El fine-tuning de instrucciones se llevo a cabo sobre el Kyoto-Corpus, un dataset publicado por el propio autor. El modelo utiliza un tokenizador propio, tambien disponible publicamente, y un optimizador disenado para eficiencia de memoria. No se especifica en la informacion disponible si se aplicaron tecnicas de RLHF o DPO durante el ajuste.

## Capacidades

- Generacion de texto en ingles con capacidad de completar y continuar secuencias.
- Seguimiento de instrucciones y conversacion multi-turno basica, gracias al fine-tuning sobre Kyoto-Corpus.
- Ejecucion de tareas guiadas por comandos simples en ingles.
- Soporte de inferencia en multiples backends: Hugging Face Transformers, ONNX y llama.cpp mediante GGUF.
- Compatibilidad con endpoints (tag `endpoints_compatible` en Hugging Face).
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Prototipado rapido de asistentes conversacionales en local: al ser un modelo de 127 M de parametros, puede ejecutarse en un portatil sin GPU dedicada, lo que permite iterar sobre prompts y flujos conversacionales sin coste de API.
- Educacion y docencia sobre LLM: sirve como ejemplo didactico completo, ya que el autor publica tokenizador, dataset y optimizador, permitiendo estudiar el pipeline de entrenamiento de principio a fin.
- Pruebas de integracion en pipelines de CI/CD: su reducido tamano y los formatos ONNX y GGUF facilitan incluirlo en tests automatizados de sistemas que consumen modelos de lenguaje sin requerir infraestructura pesada.
- Generacion de texto de bajo coste en dispositivos perifericos: puede desplegarse en entornos con recursos limitados (Raspberry Pi, contenedores pequenos) para tareas de completado o resumen muy acotadas.
- Filtrado y clasificacion ligera de texto en ingles: mediante prompting se puede emplear para etiquetar o categorizar contenido en lotes, aprovechando su bajo coste de inferencia.
- Base para experimentos de fine-tuning: al estar bajo Apache 2.0 y ser pequeno, es un punto de partida accesible para investigar tecnicas de ajuste (LoRA, QLoRA) sin grandes presupuestos de computo.
- Demos interactivas en navegador: la variante ONNX permite ejecutar el modelo en el cliente mediante WebAssembly o WebGPU en aplicaciones web ligeras.

## Benchmarks y rendimiento

Resultados declarados por el autor en la model card (evaluacion zero-shot con su framework `simple-eval`, no verificados de forma independiente):

| Benchmark | Metrica | Valor |
|---|---|---|
| MMLU | Accuracy | 22,76 |
| ARC (Challenge) | Accuracy | 15,05 |
| ARC (Easy) | Accuracy | 21,40 |
| GSM8K | Accuracy | 7,73 |
| MATH (Level 5) | Accuracy | 1,91 |
| GPQA | Accuracy | 12,73 |
| IFEVAL | Accuracy | 9,01 |
| TruthfulQA | Accuracy | 9,06 |
| MT-Bench | Accuracy | 8,20 |

Los valores de MMLU, GSM8K, MATH y GPQA son coherentes con un modelo de 127 M de parametros entrenado sobre 4.270 millones de tokens: quedan muy por debajo de modelos de varios miles de millones de parametros. El dato de MT-Bench (8,20) debe interpretarse con cautela, ya que la metrica habitual de MT-Bench es una puntuacion de 0 a 10 otorgada por un juez, no una accuracy, y no se detalla la metodologia exacta.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en f16 (unos 260 MB para los pesos mas overhead), y del orden de 150-200 MB en cuantizaciones GGUF de 4 bits.
- GPU recomendadas: cualquier GPU con al menos 1 GB de VRAM es suficiente; tambien funciona en CPU. No requiere A100 ni H100.
- Cabe en cualquier GPU de consumo, incluidas GTX 1050, RTX 3050, RTX 4090, e incluso en iGPU y en CPU pura.
- Opciones de despliegue: Hugging Face Transformers, llama.cpp, LM Studio (via GGUF), ONNX Runtime, y el SDK propio `simpleai-sdk` del autor.
- Latencia y throughput: no se publican cifras oficiales; por el tamano del modelo se espera inferencia en tiempo real o superior en hardware moderno, pero no hay datos medidos disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Idiomas | Notas |
|---|---|---|---|---|---|
| Lille 130M Instruct | 127 M | no disponible | Apache 2.0 | en | Fine-tuning sobre Kyoto-Corpus; stack completo abierto |
| SmolLM2 (135M) | ~135 M | no disponible en la informacion | Apache 2.0 | en (principalmente) | Referenciado por el autor en las evaluaciones; ecosistema Hugging Face amplio |
| Qwen2.5-0.5B Instruct | ~500 M | no disponible en la informacion | Apache 2.0 | multilingue | Mayor tamano y capacidades multilingues, a costa de mas recursos |

La comparacion con SmolLM2 es la mas directa por escala; el autor incluye ARC-C y ARC-E de SmolLM2 evaluados con su propio framework, lo que sugiere una comparacion intencionada, aunque los resultados numericos concretos de esa comparacion no se detallan en la informacion disponible.

## Limitaciones y advertencias

- Modelo unicamente en ingles: no se declara soporte de otros idiomas, por lo que su uso en castellano producira resultados pobres.
- Riesgo elevado de alucinacion: con 127 M de parametros y 4.270 millones de tokens de entrenamiento, su conocimiento factual es muy limitado; los resultados en TruthfulQA (9,06) y MMLU (22,76) reflejan esta carencia.
- Capacidad de razonamiento y matematicas muy limitada: GSM8K 7,73 y MATH nivel 5 1,91 indican que no es adecuado para tareas cuantitativas.
- Seguimiento de instrucciones debil: IFEVAL de 9,01 sugiere dificultades para cumplir instrucciones complejas o con multiples restricciones.
- Longitud de contexto no documentada: no se especifica la ventana maxima, lo que complica planificar casos de uso con entradas largas.
- Benchmarks no verificados: todos los resultados son declarados por el autor y marcados como `verified: false`; deben tomarse como orientativos.
- Sin datos sobre sesgos: la model card no documenta evaluaciones de sesgo, toxicidad ni seguridad.
- Licencia Apache 2.0: permite uso comercial sin restricciones adicionales, pero conviene revisar las condiciones de los datos de entrenamiento (FineWeb-Edu y Kyoto-Corpus) si se redistribuye el modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Nikity/lille-130m-instruct
- Modelo base: https://huggingface.co/Nikity/lille-130m-base
- Dataset Kyoto-Corpus: https://huggingface.co/datasets/Nikity/Kyoto-Corpus
- Dataset FineWeb-Edu: https://huggingface.co/datasets/HuggingFaceFW/fineweb-edu
- Framework de evaluacion simple-eval: https://github.com/Nikityyy/simple-eval
- Open LLM Leaderboard: https://huggingface.co/spaces/open-llm-leaderboard/open_llm_leaderboard
- LM Studio: https://lmstudio.ai/
