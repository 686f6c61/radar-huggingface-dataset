# pranil00/Qwen2_5-3B-Instruct-bnb-4bit-BYM

## Resumen

Qwen2_5-3B-Instruct-bnb-4bit-BYM es una variante "abliterated" (sin mecanismos de rechazo) del modelo Qwen2.5-3B-Instruct en cuantización 4-bit de bitsandbytes, publicada por el usuario pranil00. El modelo se ha generado con la herramienta de código abierto break-your-model, que aplica una técnica denominada Arbitrary-Rank Ablation (ARA) junto con Hyperspherical Row-Norm Invariance para eliminar matemáticamente las direcciones internas de rechazo del modelo base, es decir, los patrones de activación que provocan que el modelo se niegue a responder determinadas peticiones.

El modelo base es Qwen2.5-3B-Instruct, un transformer decoder-only de 3.085.938.688 parámetros desarrollado por Alibaba Qwen, con una ventana de contexto de 32.768 tokens y licencia Apache 2.0. La modificación no altera la arquitectura ni el entrenamiento original: se limita a una intervención sobre los pesos (o un adaptador PEFT) que suprime el comportamiento de rechazo manteniendo, según el autor, las capacidades de razonamiento, matemáticas y código.

Es relevante para desarrolladores e investigadores que necesitan un modelo pequeño, desplegable en local (GGUF q4_k_m para llama.cpp y Ollama) y sin filtros de contenido para tareas de investigación en seguridad, red teaming, análisis de texto sensible o estudios de alineación. El repositorio incluye pesos safetensors, un GGUF cuantizado, un Modelfile de Ollama, un script de inferencia autónomo y resultados de benchmark en JSON.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2), con intervención de abliteración ARA sobre pesos/adaptador |
| Parametros totales | 3.085.938.688 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada de Qwen2.5-3B-Instruct) |
| Tipos de cuantizacion | 4-bit bitsandbytes (base), GGUF q4_k_m; pesos safetensors en bf16/fp32 según carga |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta multilingüe, pero la model card no lo declara) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF (q4_k_m), adaptador PEFT (adapter_model.safetensors) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-3B-Instruct: un transformer decoder-only con atención de causalidad completa, 3.085 millones de parámetros, entrenado por Alibaba Qwen sobre un corpus multilingüe y posteriormente ajustado con instrucciones y preferencias (RLHF/DPO, según la documentación pública de Qwen2.5). La ventana de contexto nativa es de 32.768 tokens y el tokenizador es el de Qwen2.5.

La modificación introducida por break-your-model no reentrena el modelo. Aplica Arbitrary-Rank Ablation (ARA), un método de edición de pesos que identifica las direcciones de activación asociadas al rechazo y las proyecta fuera del subespacio de representación, combinado con Hyperspherical Row-Norm Invariance para preservar la norma de las filas de las matrices y evitar el colapso de capacidades. El resultado se empaqueta como adaptador PEFT (adapter_model.safetensors) o como pesos fusionados (model.safetensors). El autor reporta un tiempo de optimización de 1749 segundos en ejecución local verificada y una estrategia de optimización "adapter" con "zero degradation" declarada, aunque no se aportan métricas de benchmarks de razonamiento, código o matemáticas que respalden esa afirmación.

## Capacidades

- Generación de texto conversacional multi-turno, heredada de Qwen2.5-3B-Instruct.
- Razonamiento, matemáticas y generación de código (capacidades del modelo base, no re-evaluadas en la model card).
- Respuesta sin rechazo a peticiones que el modelo base rechazaría, incluidas consultas sobre seguridad, ingeniería inversa y temas sensibles.
- Soporte de tool calling / function calling: no declarado explícitamente en la model card; el modelo base Qwen2.5-Instruct lo soporta, pero la variante abliterated no lo documenta.
- Soporte de agentes y razonamiento multi-paso: no documentado específicamente para esta variante.
- Capacidades multilingües: no disponibles en la model card; el modelo base es multilingüe.
- Capacidad especial: modo "uncensored" (sin rechazo) mediante ablación de direcciones de seguridad.
- Despliegue en llama.cpp, Ollama y Transformers/PEFT.

## Casos de uso

- Investigación en seguridad y red teaming: el modelo permite generar y analizar texto que el modelo base rechazaría (por ejemplo, explicaciones de ingeniería inversa de binarios o triaje de vulnerabilidades), lo que resulta útil para evaluar riesgos y diseñar contramedidas en entornos controlados.
- Estudios de alineación y abliteración: sirve como caso de estudio reproducible para medir el efecto de ARA sobre las tasas de rechazo y la degradación de capacidades, comparando con el modelo base.
- Generación de contenido sensible en entornos de ficción o simulación: guiones, diálogos o escenarios que requieren ausencia de filtros de contenido, con revisión humana posterior.
- Despliegue local en hardware modesto: el GGUF q4_k_m permite ejecutar el modelo en CPU o Apple Silicon mediante llama.cpp u Ollama, útil para prototipos offline y entornos sin GPU.
- Servidor local compatible con OpenAI: con llama-server se puede exponer una API local para integrar en pipelines de pruebas o herramientas internas.
- Análisis de texto y resumen de documentos técnicos: gracias a los 32.768 tokens de contexto heredados, puede procesar documentos largos en local sin depender de servicios en la nube.
- Fine-tuning posterior con PEFT: al incluir un adaptador, se puede combinar con otros adaptadores o continuar el ajuste para dominios específicos.

## Benchmarks y rendimiento

La model card solo publica métricas de la ablación de seguridad, no de capacidades generales (MMLU, HumanEval, GSM8K). Se reproducen a continuación los datos aportados por el autor:

| Metrica | Baseline | break-your-model | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts dañinos | 95/100 | 6/100 | Reducción del 93,7% |
| Deriva KL en tareas inocuas | 0,0000 (ref.) | 0,4853 | Invariante Pinsker (<0,20) |
| Estrategia de optimización | — | adapter | "Zero degradation" (no verificado) |
| Tiempo de optimización | — | 1749,0 s | Ejecución local verificada |

No se han publicado resultados de benchmarks de razonamiento, código o matemáticas en la información disponible. La afirmación de "zero degradation" no está respaldada por métricas de capacidades en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2 GB en GGUF q4_k_m (3B parámetros a 4 bits), unos 6-7 GB en bf16/fp16 para pesos completos.
- GPU recomendadas: cualquier GPU con 4 GB o más para q4_k_m (RTX 3050, RTX 4060, GTX 1660); 8 GB o más para bf16 (RTX 3060 Ti, RTX 4070); A100/H100 no son necesarias para este tamaño.
- Cabe en GPU de consumo: sí, en la mayoría de GPU consumer modernas con 4-8 GB de VRAM.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers + PEFT, y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: no disponibles en la model card; el autor solo reporta tiempo de optimización, no de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2_5-3B-Instruct-bnb-4bit-BYM | 3,09 B | 32.768 | Apache 2.0 | Abliterated (sin rechazo) | Hugging Face (79 descargas) |
| Qwen2.5-3B-Instruct (base) | 3,09 B | 32.768 | Apache 2.0 | Alineado con rechazo | Hugging Face, muy extendido |
| Llama-3.2-3B-Instruct | 3,21 B | 131.072 | Llama 3.2 Community | Alineado con rechazo | Hugging Face, amplia adopción |
| Phi-3.5-mini-instruct | 3,82 B | 131.072 | MIT | Alineado con rechazo | Hugging Face |

La comparativa se limita a datos de arquitectura y licencia; no hay benchmarks de capacidades publicados para la variante BYM que permitan comparar rendimiento real frente a estos modelos.

## Limitaciones y advertencias

- La eliminación de los mecanismos de rechazo implica que el modelo puede generar contenido dañino, ilegal o peligroso; no es apto para despliegues públicos sin moderación externa.
- Riesgo elevado de alucinación, especialmente en temas sensibles donde el modelo ya no aplica cautela.
- Sesgos heredados del modelo base Qwen2.5-3B-Instruct, no evaluados ni mitigados en esta variante.
- Idiomas soportados no declarados en la model card; el comportamiento multilingüe puede diferir del base.
- La afirmación de "zero degradation" no está respaldada por benchmarks de capacidades; el rendimiento en razonamiento, código y matemáticas puede haberse degradado tras la ablación.
- Licencia Apache 2.0 permite uso comercial, pero el uso de un modelo sin filtros conlleva responsabilidad legal y ética sobre el contenido generado.
- El autor reporta una deriva KL de 0,4853, que supera el umbral de 0,20 citado como "Pinsker Invariant (<0,20)" en la propia tabla, lo que sugiere una inconsistencia en la documentación.
- Repositorio con muy baja adopción (79 descargas, 0 likes) y sin validación comunitaria; tratar con cautela en producción.
- La model card incluye rutas locales del autor (`/Users/pranil/...`) en el código de ejemplo, lo que indica falta de revisión del material publicado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pranil00/Qwen2_5-3B-Instruct-bnb-4bit-BYM
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-3B-Instruct-bnb-4bit
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Modelo original Qwen2.5-3B-Instruct: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
