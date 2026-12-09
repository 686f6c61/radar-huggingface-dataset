# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-grpo1980-lora

## Resumen

El modelo `uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-grpo1980-lora` es un adaptador LoRA publicado por Uygar Kurt que especializa el modelo base Qwen2.5-0.5B-Instruct en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. El adaptador se entrena en dos fases: primero 11.200 actualizaciones de supervisión fina (SFT) y después 1.980 actualizaciones de Group Relative Policy Optimization (GRPO), todo ello sobre el dataset `uygarkurt/xlam-tool-calling-mixed`. El resultado es un checkpoint que continúa un adaptador SFT previo del mismo autor, por lo que no es necesario cargar ambos.

La relevancia de este modelo no está en su tamaño, sino en el proceso: demuestra que es posible especializar un modelo de 0,5 mil millones de parámetros en una tarea concreta de agentes (function calling y abstención) en una GPU de consumo, con un coste de entrenamiento declarado de 2,9 horas. El autor lo enmarca en un artículo académico titulado "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU", lo que convierte al adaptador en una pieza de un estudio metodológico más que en un producto listo para producción.

El modelo hereda la arquitectura transformer decoder-only de Qwen2.5-0.5B-Instruct, con 0,49 mil millones de parámetros y 32.768 tokens de contexto. El adaptador en sí ocupa un repositorio de 0,0 GB (solo pesos LoRA), lo que lo hace extremadamente ligero de distribuir. Su licencia no está declarada en la información disponible, un punto crítico para cualquier uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-0.5B-Instruct) + adaptador LoRA |
| Parametros totales | 0,49 mil millones (modelo base); adaptador LoRA de rango bajo |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 32.768 tokens (heredada del modelo base) |
| Tipos de cuantizacion | No disponible en la informacion proporcionada; el adaptador se distribuye en safetensors (FP32/BF16 segun PEFT) |
| Idiomas soportados | Ingles (declarado en la model card) |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Libreria | PEFT |
| Modelo base | Qwen/Qwen2.5-0.5B-Instruct |
| Dataset de entrenamiento | uygarkurt/xlam-tool-calling-mixed |
| Descargas | 34 |
| Likes | 0 |

## Arquitectura y entrenamiento

El adaptador se monta sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,49 mil millones de parámetros con atención causal estándar, RoPE y 32.768 tokens de contexto. El entrenamiento se realiza con PEFT en dos etapas consecutivas. La primera etapa aplica 11.200 actualizaciones de SFT sobre el dataset mixto de tool calling, con un tiempo de entrenamiento declarado de 1,8 horas. La segunda etapa continúa ese adaptador SFT con 1.980 actualizaciones de GRPO, una variante de optimización por preferencias que no requiere un modelo de recompensa separado y que en este caso se emplea para reforzar la precisión de las llamadas a herramientas y la abstención ante herramientas irrelevantes. Esta segunda etapa consume 1,1 horas, para un total de 2,9 horas de bucle de entrenamiento (sin contar carga de modelo, preparación de datos ni evaluación externa).

La innovación técnica destacable no es arquitectónica sino metodológica: el autor documenta un pipeline de post-entrenamiento completo (SFT + GRPO) ejecutado en una GPU de consumo, con evaluación específica de function calling mediante subconjuntos de xLAM y BFCL-v3. El dataset `xlam-tool-calling-mixed` combina ejemplos de llamadas a funciones con ejemplos de abstención, lo que explica que el modelo entrenado reporte métricas separadas de relevancia e irrelevancia. No se especifica en la información disponible el número total de tokens de entrenamiento ni la composición exacta del dataset más allá de su nombre y propósito.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: genera llamadas a funciones en formato estructurado con nombre de función y argumentos.
- Abstención ante herramientas irrelevantes: capacidad entrenada explícitamente para no emitir una llamada cuando ninguna de las herramientas ofrecidas es pertinente.
- Razonamiento multi-paso limitado: el modelo base soporta conversaciones multi-turno, aunque su tamaño reduce la fiabilidad en cadenas largas de razonamiento.
- Capacidades matemáticas básicas (MATH-500 del 18,40 % en la evaluación del autor).
- Conocimiento general limitado (MMLU del 38,07 %), coherente con un modelo de 0,5 mil millones de parámetros.
- No se declara soporte de visión, audio ni modo thinking explícito.
- Multilingüismo: solo inglés declarado; no se garantiza calidad en otros idiomas.

## Casos de uso

- Enrutamiento de herramientas en agentes ligeros: el adaptador puede decidir qué función invocar en un pipeline de agentes con un catálogo cerrado de herramientas, gracias a su entrenamiento específico en exact tool-call accuracy (81,07 % en xLAM ETC). Es adecuado cuando el coste por inferencia debe ser mínimo y el catálogo de herramientas es estable.
- Filtro de abstención en asistentes: en un sistema donde el modelo recibe un conjunto de herramientas y debe decidir si responder o derivar a un humano, la métrica de irrelevancia (65,33 %) permite usar el adaptador como primera capa de descarte antes de un modelo mayor.
- Prototipado rápido de function calling en local: al ser un adaptador LoRA sobre un modelo de 0,5 B, se puede cargar en una GPU de consumo para validar esquemas de herramientas y prompts antes de escalar a un modelo mayor.
- Investigación en post-entrenamiento: sirve como referencia reproducible para estudiar el efecto de GRPO sobre SFT en tareas de tool calling con presupuesto de cómputo reducido, dado que el autor publica el pipeline y las métricas por checkpoint.
- Clasificación de intención con salida estructurada: el modelo puede mapear una consulta de usuario a una de las funciones disponibles en un backend, con la ventaja de que su formato de salida es parseable y su latencia es baja.
- Evaluación comparativa de adaptadores: útil como baseline pequeño en experimentos que comparen SFT frente a SFT+GRPO en tareas de agentes, ya que el autor publica ambos checkpoints y las métricas intermedias.
- Demo educativa de tool calling: por su tamaño reducido, se puede desplegar en notebooks o entornos con recursos limitados para ilustrar el ciclo completo de function calling sin infraestructura dedicada.

## Benchmarks y rendimiento

Los datos provienen de la model card del autor. Las puntuaciones son porcentajes y corresponden a dos checkpoints: el adaptador SFT inicial y el adaptador SFT+GRPO actual.

| Checkpoint | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT 11.200 (inicial) | 38,36 % | 16,20 % | 27,36 % | 79,49 % | 96,81 % | 54,28 % | 83,33 % | 72,91 % |
| SFT + GRPO 1.980 (este adaptador) | 38,07 % | 18,40 % | 28,47 % | 81,07 % | 97,73 % | 57,25 % | 83,33 % | 65,33 % |

Notas del autor: xLAM ETC es exact tool-call accuracy; xLAM FNA es function-name accuracy. Las puntuaciones xLAM usan el holdout de solo llamadas, con 2.287 ejemplos evaluados y 700 omitidos. BFCL Single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno. IFEval usa precisión estricta a nivel de prompt. Las evaluaciones xLAM se realizaron con scripts propios del Post-Training Lab. No se proporcionan comparaciones con otros modelos en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,49 B en BF16 ocupa aproximadamente 1 GB de pesos; en cuantización de 8 bits, alrededor de 0,5 GB; en 4 bits, alrededor de 0,3 GB. El adaptador LoRA añade una cantidad marginal (decenas de MB).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM es suficiente para el modelo base en BF16 con contexto moderado. Una RTX 3060, RTX 4060 o RTX 4090 lo ejecutan sin problema. Para entrenamiento con el pipeline descrito, el autor indica que se usó una GPU de consumo, sin especificar el modelo exacto en la información disponible.
- Cabe en GPU de consumo: sí, en prácticamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con PEFT para cargar el adaptador; llama.cpp y Ollama requieren convertir el adaptador a GGUF (no se proporciona conversión en el repositorio); vLLM y TGI son compatibles con el modelo base, aunque la carga de adaptadores LoRA en vLLM requiere configuración adicional.
- Latencia y throughput estimados: no disponibles en la información proporcionada. Por el tamaño del modelo, se espera una latencia muy baja en GPU consumer, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA) | 0,49 B | 32.768 | Especializado (SFT + GRPO) | No disponible | Hugging Face, 34 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,49 B | 32.768 | Generico, sin especializacion | Apache 2.0 (segun el modelo base de Qwen) | Hugging Face, ampliamente disponible |
| Qwen2.5-1.5B-Instruct | 1,5 B | 32.768 | Generico | Apache 2.0 | Hugging Face |
| SmolLM2-1.7B-Instruct | 1,7 B | 8.192 | Generico | Apache 2.0 | Hugging Face |

La comparación con el modelo base es la más directa: el adaptador mejora la precisión de llamadas (xLAM ETC de 79,49 % a 81,07 % respecto al SFT inicial, y presumiblemente más frente al base sin ajustar, aunque no se publica esa cifra) a costa de una ligera caída en la métrica de irrelevancia (72,91 % a 65,33 %). Frente a Qwen2.5-1.5B-Instruct o SmolLM2-1.7B-Instruct, este adaptador ofrece menor capacidad general pero una especialización explícita en tool calling y abstención que los modelos genéricos no tienen. No se dispone de comparaciones de rendimiento con esos modelos en la información proporcionada.

## Limitaciones y advertencias

- Licencia no declarada: no se especifica la licencia del adaptador ni del modelo base en la información disponible, lo que impide confirmar si el uso comercial está permitido. Es un bloqueo para producción.
- Solo inglés: la model card declara únicamente inglés; el rendimiento en castellano u otros idiomas no está garantizado y probablemente sea deficiente.
- Riesgo de alucinación: con MMLU del 38,07 % y MATH-500 del 18,40 %, el modelo tiene conocimiento factual y matemático limitado; puede inventar argumentos o nombres de funciones fuera del catálogo.
- Caída en abstención: la métrica de irrelevancia baja de 72,91 % a 65,33 % tras GRPO, es decir, el modelo tiende más a emitir una llamada cuando no debería. Es un compromiso explícito del entrenamiento.
- Contexto efectivo limitado: aunque hereda 32.768 tokens, la calidad en contextos largos con un modelo de 0,5 B no está validada y no se reportan pruebas de aguja en pajar.
- Métricas de evaluación específicas del estudio: las puntuaciones xLAM y BFCL son agregados propios del autor, no comparables directamente con las cifras oficiales de los benchmarks.
- Repositorio con 0,0 GB y 34 descargas: la adopción es mínima, no hay evidencia de uso en producción ni informes de terceros.
- Dependencia del modelo base: el adaptador no funciona de forma autónoma; requiere cargar Qwen2.5-0.5B-Instruct, cuyas limitaciones generales hereda.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad en la información disponible.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-grpo1980-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft11200-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Articulo citado: https://doi.org/10.21203/rs.3.rs-11540864/v1
