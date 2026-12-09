# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo3300-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo3300-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct. El adaptador se ha especializado en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta del usuario, un problema práctico habitual en pipelines de agentes. El entrenamiento combina una fase de supervised fine-tuning (SFT) de 8.400 actualizaciones con una fase posterior de Group Relative Policy Optimization (GRPO) de 3.300 actualizaciones sobre el dataset uygarkurt/xlam-tool-calling-mixed.

El modelo resuelve un caso de uso muy concreto: dotar a un modelo de 0,5 mil millones de parámetros de la capacidad de emitir llamadas a funciones con formato correcto y de rechazar educadamente peticiones cuando el catálogo de herramientas no cubre la necesidad. Es relevante porque demuestra que es posible especializar un modelo pequeño en una GPU de consumo en poco más de tres horas de entrenamiento, según reporta el autor, lo que abarata la experimentación con agentes ligeros y despliegues en el borde.

La arquitectura subyacente es la de Qwen2.5-0.5B-Instruct: un transformer decoder-only denso con 0,49 mil millones de parámetros y una ventana de contexto de 32.768 tokens. El adaptador no modifica la arquitectura, solo añade pesos LoRA entrenables, por lo que la inferencia se realiza sobre el modelo base original con el adaptador cargado. La licencia del adaptador no está declarada en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0,49 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | No disponible |
| Formato de pesos | Safetensors (adaptador LoRA PEFT) |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso con atención de múltiples cabezas, RoPE y normalización RMSNorm, preentrenado por Alibaba con 18 billones de tokens y ajustado con instrucciones. El adaptador LoRA añade matrices de bajo rango en las capas de atención y proyección, sin alterar la arquitectura del modelo base. El entrenamiento se realizó con la librería PEFT y el framework Post-Training Lab del autor.

El proceso de entrenamiento tuvo dos fases. La primera consistió en 8.400 actualizaciones de SFT sobre el dataset uygarkurt/xlam-tool-calling-mixed, que mezcla ejemplos de tool calling con casos de irrelevancia. La segunda continuó desde ese adaptador SFT con 3.300 actualizaciones de GRPO, una variante de optimización por preferencias que no requiere modelo crítico y que aquí se usa para reforzar la precisión de las llamadas y la abstención. Los tiempos reportados son de 1,3 horas para SFT y 1,8 horas para GRPO, en total 3,1 horas de bucle de entrenamiento, excluyendo carga de modelo y preparación de datos. El autor indica que el entrenamiento se realizó en una GPU de consumo, aunque no especifica el modelo exacto en la información disponible.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emite llamadas a funciones en formato JSON con nombre de función y argumentos, entrenado específicamente para ello.
- Abstención ante herramientas irrelevantes: cuando el catálogo ofrecido no cubre la consulta, el adaptador está entrenado para rechazar la llamada en lugar de forzar una función incorrecta.
- Razonamiento multi-paso limitado: el modelo base soporta cadenas cortas de razonamiento, pero su tamaño de 0,5B restringe la profundidad.
- Capacidades matemáticas básicas: el modelo base resuelve problemas aritméticos sencillos; el adaptador no las mejora sustancialmente (MATH-500 en torno al 18,8%).
- Capacidades multilingües muy limitadas: la model card declara solo inglés, aunque el modelo base Qwen2.5 tiene cierta cobertura multilingüe no garantizada tras el ajuste.
- No soporta visión, audio ni otras modalidades.
- No se documenta un modo de razonamiento extendido ni etiquetas think en la model card.

## Casos de uso

- Agentes de tool calling en producción ligera: el adaptador permite construir asistentes que deciden cuándo llamar a una API y cuándo responder directamente, con la ventaja de que el rechazo explícito evita llamadas erróneas cuando el catálogo no cubre la petición.
- Enrutamiento de consultas en sistemas RAG: dado un conjunto de herramientas de recuperación (búsqueda web, consulta a base de datos, calculadora), el modelo selecciona la adecuada o indica que ninguna aplica, reduciendo falsos positivos en pipelines de recuperación.
- Automatización de atención al cliente con catálogo cerrado de acciones: el modelo puede mapear la intención del usuario a funciones como "consultar pedido" o "abrir incidencia", y abstenerse cuando la petición queda fuera del catálogo, lo que facilita la derivación a un humano.
- Prototipado rápido en GPU de consumo: al ser un adaptador LoRA sobre un modelo de 0,5B, se puede cargar en una RTX 3060 o incluso en CPU con cuantización, lo que lo hace adecuado para pruebas de concepto de agentes antes de escalar a modelos mayores.
- Evaluación de pipelines de function calling: sirve como baseline barato para comparar estrategias de prompting, selección de herramientas y abstención en entornos de investigación.
- Despliegue en el borde o en dispositivos con recursos limitados: con cuantización a 4 bits, el modelo base ocupa menos de 1 GB, lo que permite ejecutarlo en entornos con poca memoria siempre que el adaptador se fusione o se cargue con PEFT.
- Generación de llamadas en asistentes de domótica o IoT: el modelo traduce instrucciones en lenguaje natural a comandos estructurados sobre un conjunto fijo de dispositivos, con abstención ante comandos no soportados.

## Benchmarks y rendimiento

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Adaptador SFT inicial | SFT 8.400 | 37,91% | 18,00% | 29,21% | 71,49% | 86,88% | 46,24% | 55,56% | 88,59% | 1,3 |
| SFT + GRPO (este adaptador) | GRPO 3.300 | 37,96% | 18,80% | 29,94% | 79,49% | 96,90% | 56,23% | 83,33% | 66,31% | 3,1 |

Las métricas xLAM ETC (exact tool-call accuracy) y xLAM FNA (function-name accuracy) se calculan sobre un holdout de solo llamadas con 2.287 ejemplos evaluados y 700 omitidos, no sobre el split de test del dataset mixto. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa precisión estricta a nivel de prompt. Todas las cifras son porcentajes y provienen de la model card del autor.

El patrón de resultados es claro: GRPO mejora la precisión de las llamadas (ETC +8 puntos, FNA +10 puntos, BFCL +10 puntos, Relevance +27,8 puntos) pero degrada la abstención ante irrelevancia (Irrelevance cae de 88,59% a 66,31%), lo que indica un compromiso entre llamar correctamente y rechazar cuando no procede.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: aproximadamente 1 GB para el modelo base más el adaptador, más overhead de activaciones y KV cache; en la práctica, 2-3 GB con contexto moderado.
- VRAM estimada con cuantización a 4 bits (GGUF o bitsandbytes): menos de 1 GB para los pesos, 1,5-2 GB en total con contexto de 4K-8K.
- GPU recomendadas: cualquier GPU consumer con 4 GB o más (RTX 3050, RTX 3060, RTX 4060, RTX 4090) es suficiente; también funciona en Apple Silicon y en CPU con llama.cpp u Ollama si se fusiona el adaptador.
- Cabe holgadamente en GPU de consumo, incluso en iGPU con memoria unificada.
- Opciones de despliegue: transformers + PEFT para cargar el adaptador, vLLM con soporte LoRA, TGI, llama.cpp u Ollama tras fusionar el adaptador en el modelo base con `merge_and_unload`.
- Latencia y throughput estimados: no disponibles en la información proporcionada; por el tamaño del modelo, se espera un throughput alto en GPU consumer, pero no hay cifras publicadas.
- Para reentrenar el adaptador, el autor reporta 3,1 horas de bucle de entrenamiento en una GPU de consumo, sin especificar el modelo exacto.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0,49B | 32.768 | Sí, especializado con SFT + GRPO | No disponible | Hugging Face |
| Qwen2.5-0.5B-Instruct (base) | 0,49B | 32.768 | Parcial, sin especialización | Apache 2.0 (modelo base) | Hugging Face, Ollama |
| Qwen2.5-1.5B-Instruct | 1,54B | 32.768 | Parcial | Apache 2.0 | Hugging Face, Ollama |
| SmolLM2-1.7B-Instruct | 1,7B | 8.192 | Limitado | Apache 2.0 | Hugging Face |

No se dispone de benchmarks comparativos directos entre este adaptador y las alternativas en la información proporcionada; las cifras de la tabla de benchmarks son específicas de este estudio y no son directamente comparables con las publicadas por otros modelos.

## Limitaciones y advertencias

- El modelo base es de 0,5B parámetros, por lo que su capacidad de razonamiento general es limitada: MMLU en torno al 38% y MATH-500 en torno al 19% en la evaluación del autor.
- El ajuste se ha realizado solo en inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- La abstención ante herramientas irrelevantes empeora tras GRPO (66,31% frente a 88,59% del adaptador SFT), por lo que en producción puede forzar llamadas cuando no procede.
- Riesgo de alucinación en argumentos de funciones y en nombres de herramientas fuera del catálogo de entrenamiento; el adaptador está especializado en el dataset xlam-tool-calling-mixed y puede generalizar mal a esquemas muy distintos.
- La licencia del adaptador no está declarada, lo que impide confirmar si se permite uso comercial; el modelo base Qwen2.5-0.5B-Instruct es Apache 2.0, pero el adaptador añade una capa de incertidumbre legal.
- El repositorio tiene 0,0 GB reportados y 33 descargas, lo que sugiere poca validación comunitaria; conviene verificar la integridad de los pesos antes de usarlos en producción.
- Los benchmarks del autor usan scripts propios y agregados específicos del estudio, no evaluaciones estándar independientes; los números no son directamente comparables con los de otras model cards.
- No se documentan sesgos específicos del adaptador; los sesgos del modelo base Qwen2.5-0.5B-Instruct se heredan y no han sido mitigados en este ajuste.
- El adaptador requiere cargar el modelo base Qwen/Qwen2.5-0.5B-Instruct; no es un modelo autónomo y no debe usarse sin él.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-grpo3300-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-lora
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
