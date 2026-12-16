# reaperdoesntknow/Shepherd-Alpha

## Resumen

Shepherd-Alpha es un modelo de generacion de texto de 1.720 millones de parametros desarrollado por Convergent Intelligence LLC (reaperdoesntknow en Hugging Face) como un fine-tuning de Qwen/Qwen3-1.7B. Su proposito declarado es el razonamiento tactico y el analisis de escenarios militares desde una doble perspectiva: el modelo genera de forma estructurada tanto razonamiento de ataque (como un adversario explotaria una situacion) como razonamiento de defensa (como contrarrestar, mitigar y sobrevivir). Se presenta como el primer modelo de razonamiento para defensa publicado en Hugging Face.

La relevancia tecnica del modelo no reside tanto en su tamano (1.7B, una escala pequena y economica) como en la metodologia de entrenamiento que introduce, denominada BiCell Depth Dispersal. Esta tecnica particiona las 28 capas del transformer en dos zonas (0-13 y 14-27) y las entrena de forma asimetrica con congelacion cruzada en tres fases, con el objetivo de separar la codificacion de representaciones del razonamiento especifico de tarea. El modelo se distribuye en formato safetensors bajo licencia Apache 2.0, con soporte de idioma unico (ingles) y una ventana de contexto heredada de la arquitectura Qwen3-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3), 28 capas, atencion completa en todas las capas |
| Parametros totales | 1.720.040.448 (~1.72B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de Qwen3-1.7B) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada (pesos en bfloat16) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer denso de 28 capas con atencion completa. Sobre esta base se aplica la metodologia BiCell Depth Dispersal, que divide la red en dos zonas: Zone Lo (capas 0-13) y Zone Hi (capas 14-27), con el punto de corte en la profundidad 14. El entrenamiento se organiza en tres fases con congelacion cruzada: en la fase 1 se congelan las capas superiores (14-27) y se entrenan las inferiores (0-13); en la fase 2 se congelan las inferiores y se entrenan las superiores; en la fase 3 se entrena todo el modelo de forma conjunta. Los tres pases hacia atras acumulan gradientes antes de un unico paso del optimizador, de modo que cada zona desarrolla su especializacion de forma independiente antes de la integracion final.

Los datos de entrenamiento provienen del dataset ZennyKenny/tactical-military-reasoning-v.1.0 (licencia MIT), compuesto por 150 escenarios tacticos con razonamiento chain-of-thought de ataque y defensa. El entrenamiento se realizo en NVIDIA A100, con 3 epocas, batch size de 2, learning rate de 2e-5 con AdamW y weight decay de 0.01, en precision bfloat16. La mascara de etiquetas aplica la perdida unicamente sobre los tokens del asistente (razonamiento), no sobre los prompts de escenario. El autor reporta un hallazgo clave: las capas inferiores producen de forma consistente una magnitud de gradiente aproximadamente 1.7 veces mayor que las superiores durante la adaptacion al dominio, lo que sugiere que en SFT especifico de dominio el cuello de botella esta en las capas de representacion y no en las de razonamiento.

## Capacidades

- Generacion de texto en ingles con razonamiento estructurado en dos perspectivas (ataque y defensa) ante escenarios tacticos.
- Razonamiento chain-of-thought orientado a analisis de situaciones, amenazas y contramedidas.
- Produccion de analisis dual: el modelo esta entrenado para razonar simultaneamente como atacante y como defensor.
- Soporte de conversacion multi-turno mediante plantilla de chat (apply_chat_template de transformers).
- Integracion con text-generation-inference y endpoints compatibles segun los metadatos del Hub.
- Capacidad de razonamiento heredada del modelo base Qwen3-1.7B, incluyendo su patron de generacion con etiquetas think (desactivables con enable_thinking=False).
- No se documentan capacidades de vision, audio, tool calling ni function calling en la informacion disponible.

## Casos de uso

- Analisis de escenarios tacticos simulados: el modelo recibe una descripcion de situacion (por ejemplo, un peloton mecanizado en terreno urbano con enjambre de drones) y devuelve un analisis estructurado de como un adversario explotaria la situacion y como defenderla. Es adecuado por su entrenamiento especifico en razonamiento dual y su coste de inferencia bajo (1.7B).
- Formacion y simulacion en entornos academicos o de wargaming: permite generar narrativas de ataque y defensa para ejercicios de entrenamiento, con la ventaja de ejecutarse en hardware modesto y sin dependencias de API externas.
- Generacion de material de estudio sobre doctrina defensiva: el modelo puede producir analisis de contramedidas y mitigaciones a partir de escenarios descritos, util como borrador para documentacion de doctrina o cursos.
- Evaluacion de la metodologia BiCell Depth Dispersal: investigadores interesados en tecnicas de SFT con congelacion por zonas pueden reproducir el pipeline y comparar el comportamiento de las capas inferiores y superiores, dado que el modelo y el dataset estan publicados.
- Prototipado de asistentes de analisis de riesgo en dominios donde se requiere razonar desde multiples perspectivas (por ejemplo, analisis de seguridad fisica de instalaciones), aprovechando el patron de razonamiento dual.
- Base para fine-tuning posterior en dominios adyacentes: al ser un checkpoint pequeno bajo Apache 2.0, sirve como punto de partida para adaptaciones especificas con datasets propios, con requisitos de VRAM reducidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: en bfloat16, aproximadamente 3.5-4 GB solo para pesos (el repo ocupa 3.5 GB), mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria los 2 GB y en 4 bits alrededor de 1-1.5 GB (estimaciones basadas en el tamano de parametros, no publicadas por el autor).
- GPU recomendadas: el entrenamiento se realizo en NVIDIA A100; para inferencia basta una GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) o incluso GPUs con 6-8 GB en cuantizacion.
- Cabe en GPU consumer: si, con holgura en tarjetas de 8 GB o superiores en bfloat16 y en tarjetas de 4-6 GB con cuantizacion.
- Opciones de despliegue: transformers (metodo documentado en la model card), text-generation-inference y endpoints compatibles segun los metadatos del Hub; llama.cpp, Ollama y vLLM no estan confirmados en la informacion disponible, aunque al ser un Qwen3 estandar en safetensors son compatibles en principio con las herramientas que soportan esa arquitectura.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shepherd-Alpha | 1.72B | No disponible (heredado de Qwen3-1.7B) | Razonamiento tactico dual (ataque/defensa), SFT con BiCell Depth Dispersal | Apache 2.0 | Hugging Face |
| Qwen/Qwen3-1.7B (modelo base) | 1.72B | No disponible en la informacion | Modelo generalista multilingue con modo de razonamiento | Apache 2.0 | Hugging Face |
| Modelos generalistas de ~1.5-2B (por ejemplo, variantes Llama o Gemma de ese rango) | ~1.5-2B | Variable segun modelo | Proposito general | Variable (a menudo licencias con restricciones) | Hugging Face |

La comparativa directa con alternativas especializadas en razonamiento tactico no esta disponible, ya que el autor lo presenta como el primer modelo de su categoria en Hugging Face. Frente al modelo base Qwen3-1.7B, Shepherd-Alpha anade el formato de analisis dual y el dominio tactico, a costa de un dataset de entrenamiento muy reducido (150 escenarios) y de un posible conflicto con el patron de razonamiento nativo del base.

## Limitaciones y advertencias

- Es una version alpha de investigacion, no un sistema de produccion; el autor lo indica explicitamente.
- El conjunto de entrenamiento es muy pequeno (150 escenarios), lo que proporciona formato y anclaje de dominio pero profundidad tactica limitada.
- El patron de generacion con etiquetas think del modelo base Qwen3 puede imponerse sobre el formato de salida estructurado; se recomienda usar enable_thinking=False para una salida mas limpia.
- Riesgo de alucinacion: al ser un modelo de 1.7B con SFT sobre un dataset reducido, la generacion de detalles tacticos, cifras o procedimientos puede ser inventada; requiere supervision humana en cualquier uso real.
- Sesgos conocidos: no documentados en la informacion disponible; al entrenarse solo en ingles y en un dominio concreto, el sesgo de dominio y de idioma es evidente.
- Limitacion de idioma: solo ingles; no se garantiza calidad en castellano ni en otros idiomas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo se presenta como analisis y razonamiento, no como sistema de armas; el autor declara que no controla, apunta ni acciona nada.
- Caveat para produccion: no se han publicado benchmarks, evaluaciones de seguridad ni pruebas de robustez; cualquier despliegue en un contexto sensible debe acompanarse de evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Shepherd-Alpha
- Dataset de entrenamiento: https://huggingface.co/datasets/ZennyKenny/tactical-military-reasoning-v.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Sitio del desarrollador (Convergent Intelligence LLC): https://convergentintel.com
- Paper relacionado "Structure Over Scale": https://doi.org/10.57967/hf/5165
- Paper relacionado "DualMind Methodology": https://doi.org/10.57967/hf/5184
- Paper relacionado "Discrepancy Calculus": https://doi.org/10.57967/hf/5194
