# reaperdoesntknow/TopologicalQwen

## Resumen

TopologicalQwen es un modelo de lenguaje de 1,7B parámetros efectivos (~2,03B totales) desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) y publicado bajo licencia Apache 2.0. Se trata de un ajuste fino por destilación de conocimiento sobre Qwen3-1.7B, entrenado mediante una metodología propia denominada Topological Knowledge Distillation (TKD), que descompone la transferencia de conocimiento del profesor Qwen3-30B-A3B-Thinking-2507 en tres canales: destilación suave (KL estándar), correcciones de salto en fronteras conceptuales y correcciones de deriva.

El modelo está especializado en razonamiento científico con formato DualMind, una estructura de tres bloques (`<explore>`, `<examine>`, `<response>`) en la que el modelo primero deriva, luego se autocritica y finalmente sintetiza una respuesta limpia. El entrenamiento se realizó sobre unos 1.599 ejemplos de cadena de pensamiento de física (ecuaciones diferenciales, mecánica teórica, electromagnetismo y relatividad general).

Es relevante ahora porque propone una alternativa a la destilación clásica para modelos de borde (edge): obtener capacidades de razonamiento de un profesor MoE de 30B en un estudiante denso de 1,7B con ventana de contexto de 40.960 tokens, manteniendo un coste de inferencia muy bajo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | ~2,03B (1.7B efectivos según la model card) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | No disponible (entrenamiento en FP32/BF16; inferencia BF16/FP16 según la card) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (repo de 4,1 GB) |

Datos arquitectónicos adicionales de la model card: hidden size 2048, 28 capas, 16 cabezas de atención Q y 8 KV (GQA), dimensión intermedia 6144, vocabulario de 151.936 tokens. Precisión de entrenamiento FP32, inferencia BF16/FP16.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso basado en Qwen3-1.7B, con atención por grupos (GQA) y una ventana de contexto de 40.960 tokens. La innovación principal no está en la arquitectura sino en el procedimiento de destilación: Topological Knowledge Distillation (TKD), que trata la distribución de salida del profesor sobre un flujo concatenado de tokens como una función de variación acotada y la descompone en tres componentes: componente absolutamente continua (destilación KL estándar), componente de saltos (correcciones explícitas en discontinuidades de la distribución del profesor, detectadas con umbral de 3σ y amplificación de 1,25×) y componente de deriva (corrección de deriva gradual, análoga a la parte singular-continua de Cantor).

El pipeline TKD consta de cuatro fases: caché de logits del profesor (una sola pasada con compresión top-64), pasada de topología DISC (operador de discrepancia vectorizado que mapea la variedad de conocimiento), ventaneado adaptativo guiado por topología (ventanas de 512 tokens cortadas en posiciones de baja discrepancia, solapamiento 32-128) y destilación continua con currículo en cuatro fases (30% más fácil primero). El estudiante es Disctil-Qwen3-1.7B (Qwen3-1.7B refinado por DISC y sin censura) y el profesor es Qwen3-30B-A3B-Thinking-2507.

Los datos de entrenamiento son ~1.599 muestras de cadena de pensamiento de física: 636 de ecuaciones diferenciales, 307 de mecánica teórica, 580 de electromagnetismo y 76 de relatividad general, reformateadas al esquema DualMind. Hiperparámetros clave: batch efectivo 32 (2 × 16 de acumulación), LR coseno de 5e-6 a 5e-7, 30 pasos de warmup, weight decay 1e-3, gradiente clip 1.0, temperatura 2.0, alpha de KD objetivo 0.45 (rampa desde 0 a partir del 15% del entrenamiento hasta el 45%), peso de prueba de 2.25× a 1.1×, precisión BF16 con autocast. No se menciona RLHF ni DPO.

## Capacidades

- Generación de texto con razonamiento estructurado en tres bloques: derivación (`<explore>`), autocrítica adversarial (`<examine>`) y respuesta final sintetizada (`<response>`).
- Razonamiento matemático y científico, especialmente en física: ecuaciones diferenciales, mecánica teórica, electromagnetismo y relatividad general.
- Capacidad de autocorrección implícita: el bloque de examen critica la derivación antes de producir la respuesta.
- Ventana de contexto larga de 40.960 tokens, adecuada para derivaciones extensas y documentos técnicos.
- Compatibilidad con el pipeline `text-generation` de Hugging Face y con TGI / endpoints compatibles (tags `text-generation-inference` y `endpoints_compatible`).
- Soporte multilingüe: no disponible en la información proporcionada.
- Tool calling / function calling: no disponible.
- Capacidades de agente y razonamiento multi-paso: parcialmente, mediante el bucle cognitivo DualMind, aunque no se documenta soporte explícito de agentes.
- Visión y audio: no disponibles.

## Casos de uso

- Tutoría de física a nivel universitario: el modelo puede generar derivaciones paso a paso con su bloque `<explore>` y autocriticarlas en `<examine>`, lo que permite mostrar al estudiante no solo la solución sino también el proceso de verificación. Es adecuado porque el entrenamiento se realizó específicamente sobre cadenas de pensamiento de física.
- Generación de soluciones verificadas en entornos educativos: el bloque `<response>` ofrece una respuesta limpia y sintetizada tras la autocrítica, útil para producir material didáctico con menor riesgo de errores de razonamiento.
- Asistente de resolución de problemas matemáticos en aplicaciones de borde: con 1,7B parámetros efectivos y cuantización BF16/FP16, puede desplegarse en GPU de consumo o en dispositivos con recursos limitados, manteniendo un razonamiento estructurado.
- Prototipado de pipelines de destilación de conocimiento: investigadores que quieran reproducir o extender el método TKD pueden usar este modelo como referencia y comparar su comportamiento DualMind con destilación KL clásica.
- Análisis de documentos técnicos largos: la ventana de 40.960 tokens permite procesar artículos científicos o manuales completos y producir resúmenes razonados con estructura de derivación y verificación.
- Evaluación de metodologías de destilación topológica: el modelo sirve como caso de estudio para medir si las correcciones de salto y deriva mejoran la calidad de generación frente a la destilación estándar en modelos pequeños.
- Integración en servicios de generación de texto compatibles con TGI: los tags `text-generation-inference` y `endpoints_compatible` facilitan el despliegue en infraestructura de inferencia estándar de Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: ~4,1 GB en BF16/FP16 para los pesos (2,03B parámetros × 2 bytes), más overhead de activaciones y KV cache; en cuantización de 8 bits bajaría a ~2 GB y en 4 bits a ~1 GB (estimación, no confirmada en la card).
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para BF16; A100, H100 o L40S para despliegues de mayor throughput.
- Cabe en GPU de consumo: sí, previsiblemente en RTX 3060 12 GB, RTX 4070, RTX 4090 y similares en BF16; en GPUs de 8 GB requeriría cuantización.
- Opciones de despliegue: transformers (soporte nativo), text-generation-inference (tag explícito), endpoints compatibles de Hugging Face; no se documenta soporte de llama.cpp, Ollama ni vLLM en la información disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| TopologicalQwen | ~2,03B (1,7B efectivos) | 40.960 | Apache 2.0 | Destilado de Qwen3-30B-A3B con TKD y formato DualMind |
| Qwen3-1.7B (base) | ~1,7B | No disponible en esta ficha | Apache 2.0 | Modelo base de la cadena de destilación; sin especialización en física ni DualMind |
| Disctil-Qwen3-1.7B | ~1,7B | No disponible en esta ficha | No disponible | Estudiante previo a la destilación TKD; refinado por DISC y sin censura |
| Qwen3-30B-A3B-Thinking-2507 | ~30B (MoE) | No disponible en esta ficha | No disponible | Profesor utilizado para la destilación; mucho mayor coste de inferencia |

La comparativa se limita a los modelos de la propia cadena de destilación documentada en la model card; no se dispone de datos de benchmarks para comparar rendimiento con alternativas externas.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no se documenta evaluación específica; el modelo está entrenado sobre un corpus reducido (~1.599 muestras) de física, por lo que fuera de ese dominio el riesgo de alucinación puede ser elevado.
- Limitaciones de contexto o idioma: la ventana es de 40.960 tokens, pero no se especifican idiomas soportados; el entrenamiento se realizó sobre datos en inglés (los nombres de los datasets están en inglés) y no hay confirmación de calidad en castellano.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero conviene verificar las licencias de los modelos base de la cadena (Qwen3-1.7B y el profesor Qwen3-30B-A3B-Thinking-2507) y de los datasets de física utilizados.
- Caveats para producción: el modelo requiere prompts con el formato DualMind y la apertura explícita de `<explore>` para funcionar según lo entrenado; sin ese formato el comportamiento puede degradarse. La model card no reporta benchmarks ni evaluación independiente, y el método TKD (correcciones de salto y deriva) no cuenta con validación externa publicada más allá del DOI del autor. El tamaño del repo (4,1 GB) sugiere pesos en FP32 o BF16; verificar la precisión real antes de desplegar.
- El modelo es un ajuste fino de un estudiante previamente "sin censura" (uncensored), lo que puede implicar menor alineación de seguridad que el Qwen3 base.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Modelo base: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Distilled-30B-A3B-SFT
- Estudiante previo: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Metodología (DOI): https://doi.org/10.57967/hf/8165
