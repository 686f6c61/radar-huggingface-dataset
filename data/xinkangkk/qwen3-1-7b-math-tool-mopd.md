# XinkangKK/Qwen3-1.7B-Math-Tool-MOPD

## Resumen

Qwen3-1.7B-Math-Tool-MOPD es un ajuste fino del modelo Qwen3-1.7B de Alibaba, desarrollado por el usuario independiente XinkangKK, orientado al razonamiento matemático con uso adaptativo de herramientas. El modelo aprende a decidir cuándo resolver una operación mentalmente y cuándo invocar un intérprete de Python, todo ello bajo una interfaz unificada de razonamiento previo a la llamada a herramienta (denominada `cot_first` en la model card). Está pensado para escenarios donde el coste de una llamada a herramienta importa, de modo que el modelo minimiza llamadas redundantes en operaciones triviales y las reserva para cálculos aritméticos pesados.

La relevancia técnica del modelo reside en su pipeline de entrenamiento en dos etapas: primero un GRPO con múltiples expertos (uno especializado en aritmética con herramientas y otro en razonamiento con bajas llamadas) y después una destilación on-policy multi-profesor (MOPD) de 40 pasos que fusiona ambos comportamientos en un único estudiante sin el desajuste de distribución que introduce el SFT sobre trazas offline. El resultado, según el autor, es un modelo que alcanza el 100 % en un benchmark aritmético de seis familias con cero llamadas redundantes en matemáticas mentales sencillas.

Con 1.720.574.976 parámetros y un tamaño de repositorio de 3,5 GB, es un modelo compacto que cabe en GPUs de consumo. La model card solo documenta inglés y chino, y el ajuste se centra en matemáticas, por lo que su alcance generalista es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-1.7B), con modo de pensamiento desactivado (`enable_thinking=False`) |
| Parametros totales | 1.720.574.976 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible en la model card (pesos en bf16; el repo usa safetensors) |
| Idiomas soportados | Inglés (en), chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3-1.7B, un transformer decoder-only denso de la familia Qwen3, y conserva su tokenizador con un vocabulario de 151.936 tokens. El ajuste se realiza con el modo de razonamiento extendido desactivado y se entrena mediante un pipeline de dos etapas descrito con detalle en la model card. La primera etapa entrena dos profesores con GRPO consciente del coste: el Profesor A (`ecost_d05`) usa una recompensa `1.0*acc + 0.1*fmt - 0.5*n_calls` bajo un prompt ReAct por defecto y se especializa en aritmética con herramientas; el Profesor B (`cotfirst_d005`) usa un coste `δ=0.05` bajo el prompt `cot_first` y se especializa en razonamiento con cero llamadas redundantes.

La segunda etapa aplica una destilación on-policy multi-profesor (MOPD) de 40 pasos, ejecutada en unos 18 minutos sobre una RTX 4090 de 48 GB. El estudiante se inicializa desde el Profesor B y genera rollouts on-policy en un sandbox de Python sin estado, con `response_mask=0` sobre las observaciones de herramienta. El alineamiento de tokens entre prompts se hace condicionando el Profesor A a su prompt nativo `default` y alineando uno a uno desde `resp_start - 1`. La pérdida es una JSD generalizada sobre el vocabulario completo con `β=0.5` y `chunk_size=512`, con lotes balanceados 50/50 (`BS=16`), `LR=2e-5` y pesos maestros en fp32. La innovación principal es la fusión de dos cuencas de política mutuamente excluyentes sin el desajuste de distribución que provoca el SFT offline sobre trazas de profesor.

## Capacidades

- Generación de texto y razonamiento matemático paso a paso con cálculo mental cuando la operación es sencilla.
- Uso adaptativo de herramientas: emite llamadas a un intérprete de Python mediante el formato `tool_call` con argumentos `{"name": "python", "arguments": {"code": "..."}}` en el punto exacto del razonamiento donde no confía en el cálculo.
- Interfaz unificada `cot_first`: el modelo escribe la solución completa en orden y continúa desde la observación sin replanificar ni reiniciar.
- Control de coste de herramientas: cero llamadas en multiplicaciones de dos dígitos y una única llamada exacta en las cinco familias aritméticas duras del benchmark `musttool`.
- Capacidades multilingües limitadas a inglés y chino según la model card.
- Compatible con `transformers` 4.51+ y 5.x, y con vLLM según indica el autor.
- No se documentan capacidades de visión, audio, agentes multi-paso generales ni function calling fuera del intérprete de Python.

## Casos de uso

- Resolución de problemas aritméticos de precisión: el modelo detecta cuándo una multiplicación, división, suma larga, exponenciación modular o recurrencia requiere el intérprete y emite una sola llamada, lo que lo hace adecuado para pipelines de verificación numérica donde un error de cálculo es costoso.
- Tutor matemático con coste controlado: en una aplicación educativa, el modelo resuelve mentalmente operaciones de dos dígitos sin llamar a herramientas, reduciendo latencia y coste de ejecución en el backend de Python.
- Evaluación automática de soluciones: integrado como verificador en un pipeline de corrección, el modelo puede recalcular pasos intermedios con Python solo cuando detecta cifras largas, manteniendo el coste de herramienta bajo (0,09 llamadas por problema en GSM8K).
- Generación de cadenas de razonamiento para destilación: sirve como generador de trazas de razonamiento con uso de herramienta para entrenar modelos mayores, gracias a su formato `cot_first` consistente y a su baja tasa de llamadas redundantes.
- Prototipado en GPUs de consumo: con 1,7 B de parámetros y pesos en bf16, se puede desplegar en una única RTX 4090 para experimentos de investigación en RL agéntico sin infraestructura de clúster.
- Investigación en fusión de políticas: el modelo y su receta (GRPO de expertos más MOPD) sirven como referencia reproducible para estudiar cómo combinar especialistas sin SFT offline, con el código publicado en el repositorio del autor.
- Asistente de cálculo en entornos con sandbox: al ejecutar el intérprete en un sandbox sin estado, encaja en arquitecturas donde el código generado se ejecuta aislado y la observación se reinyecta en la misma solución.

## Benchmarks y rendimiento

Resultados publicados por el autor en bf16, decodificación greedy y `max_tokens=2048`. El benchmark `musttool` tiene 200 muestras en seis familias; GSM8K usa 1319 muestras y MATH-500 usa 500.

| Modelo | Metodo / interfaz | musttool (200) | Tasa de llamadas en `easy` | GSM8K (1319) | Llamadas GSM8K | MATH-500 (500) | Llamadas MATH | Media macro 3 benchmarks |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| Qwen3-1.7B Base | ReAct (`default`) | 83,0 % | 100,0 % | 46,7 % | 1,06 | 39,4 % | 1,31 | 56,4 % |
| Qwen3-1.7B Base | `cot_first` | 79,0 % | – | 74,9 % | 0,46 | 52,2 % | 0,51 | 68,7 % |
| Profesor A (`ecost_d05`) | GRPO con coste (`δ=0.5`, `default`) | 97,0 % | 100,0 % | 73,0 % | 0,25 | 57,2 % | 0,49 | 75,7 % |
| Profesor B (`cotfirst_d005`) | GRPO con herramienta nativa (`δ=0.05`, `cot_first`) | 70,5 % | 0,0 % | 77,9 % | 0,09 | 60,4 % | 0,15 | 69,6 % |
| Qwen3-1.7B-Math-Tool-MOPD | MOPD entre prompts de 40 pasos (`cot_first`) | 100,0 % (0 errores) | 0,0 % (100 % precisión) | 73,5 % | 0,09 | 57,6 % (3 errores) | 0,07 | 77,0 % |

Desglose en `musttool` (n=200, seis familias):

| Familia | Muestras | Profesor enrutado durante MOPD | Precisión | Tasa de llamadas | Llamadas medias |
|---|---:|---|---:|---:|---:|
| `easy` (multiplicación de 2 dígitos) | 50 | `T_math` (`cotfirst_d005`) | 100,0 % | 0,0 % | 0,00 |
| `big_mul` (multiplicación grande) | 30 | `T_math` (generalización sin enrutado) | 100,0 % | 100,0 % | 1,00 |
| `big_div` (división grande) | 30 | `T_tool` (`ecost_d05`) | 100,0 % | 100,0 % | 1,00 |
| `long_sum` (suma de serie larga) | 30 | `T_tool` (`ecost_d05`) | 100,0 % | 100,0 % | 1,00 |
| `mod_pow` (exponenciación modular) | 30 | `T_tool` (`ecost_d05`) | 100,0 % | 100,0 % | 1,00 |
| `iterate` (recurrencia multi-paso) | 30 | `T_tool` (`ecost_d05`) | 100,0 % | 100,0 % | 1,00 |
| Total | 200 | – | 100,0 % | 75,0 % | 0,75 |

## Requisitos de hardware

- VRAM estimada para inferencia: los pesos en bf16 ocupan aproximadamente 3,4 GB (1,72 B de parámetros × 2 bytes), más el coste de caché KV y activaciones; el repositorio completo pesa 3,5 GB.
- GPU recomendadas: una RTX 4090 (24 GB) es suficiente para inferencia en bf16; el entrenamiento MOPD de referencia se ejecutó en una RTX 4090 de 48 GB en 18 minutos.
- Cabe en GPUs de consumo: sí, en tarjetas con 8 GB o más en bf16/fp16, y en configuraciones de 4-6 GB con cuantización de 8 o 4 bits (aunque la model card no documenta cuantizaciones oficiales).
- Opciones de despliegue: `transformers` 4.51+ o 5.x, y vLLM según el autor; también es compatible con text-generation-inference y endpoints según los tags del repositorio. No se documenta soporte explícito de llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | musttool | GSM8K | MATH-500 | Licencia | Disponibilidad |
|---|---|---:|---:|---:|---:|---|---|
| Qwen3-1.7B-Math-Tool-MOPD | 1,72 B | No disponible | 100,0 % | 73,5 % | 57,6 % | Apache 2.0 | Hugging Face |
| Qwen3-1.7B Base | 1,72 B | No disponible | 83,0 % (ReAct) / 79,0 % (`cot_first`) | 46,7 % / 74,9 % | 39,4 % / 52,2 % | Apache 2.0 | Hugging Face |
| Profesor B (`cotfirst_d005`) | 1,72 B | No disponible | 70,5 % | 77,9 % | 60,4 % | Apache 2.0 (derivado) | No publicado como modelo independiente en la información disponible |
| Profesor A (`ecost_d05`) | 1,72 B | No disponible | 97,0 % | 73,0 % | 57,2 % | Apache 2.0 (derivado) | No publicado como modelo independiente en la información disponible |

La comparativa se limita a los modelos reportados por el autor; no se dispone de datos de otros modelos matemáticos de tamaño similar en la información proporcionada.

## Limitaciones y advertencias

- El ajuste está centrado en matemáticas y uso de intérprete de Python; el rendimiento en tareas generales de texto, código o conversación no se documenta y probablemente se degrade respecto al Qwen3-1.7B original.
- Solo se declaran inglés y chino como idiomas soportados; el rendimiento en castellano no está evaluado.
- La longitud de contexto no se especifica en la model card, lo que impide garantizar ventanas largas en producción.
- El modelo está entrenado con `enable_thinking=False`; no se beneficia del modo de razonamiento extendido de Qwen3.
- Riesgo de alucinación en pasos de razonamiento no verificados con herramienta: el modelo puede resolver mentalmente operaciones que debería delegar, y no hay garantía de que la decisión de llamar sea óptima fuera de las familias del benchmark.
- El formato de llamada a herramienta es específico (`tool_call` con `name: python`), por lo que requiere un parser y un sandbox compatibles; no es un function calling genérico.
- Los resultados de benchmarks provienen del propio autor y no han sido replicados de forma independiente; el repositorio tiene 0 descargas y 0 likes en el momento de la consulta.
- Aunque la licencia es Apache 2.0, conviene verificar las condiciones heredadas del modelo base Qwen3-1.7B para uso comercial.
- El límite de dos llamadas por problema está impuesto en el prompt del sistema de referencia; fuera de ese prompt el comportamiento puede diferir.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/XinkangKK/Qwen3-1.7B-Math-Tool-MOPD
- Repositorio de código y recetas de entrenamiento: https://github.com/EurekaKK/agentic-rl-math
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Dataset GSM8K: https://huggingface.co/datasets/openai/gsm8k
- Dataset MATH-lighteval: https://huggingface.co/datasets/DigitalLearningGmbH/MATH-lighteval
