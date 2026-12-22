# reaperdoesntknow/Shepherd-Alpha

## Resumen

Shepherd-Alpha es un modelo de razonamiento táctico en inglés, ajustado mediante SFT sobre el modelo base Qwen/Qwen3-1.7B (1.720.040.448 parámetros, 28 capas transformer con atención completa). Lo desarrolla Convergent Intelligence LLC: Research Division, y se distribuye bajo licencia Apache 2.0 en Hugging Face. Su propósito es generar análisis estructurados de doble perspectiva —razonamiento de ataque y razonamiento de defensa— ante un escenario táctico dado.

El ajuste se realizó con una metodología propia denominada BiCell Depth Dispersal, que particiona las 28 capas en dos zonas (capas 0-13 y 14-27) y las entrena de forma asimétrica antes de una fase final de integración conjunta. El conjunto de datos empleado es ZennyKenny/tactical-military-reasoning-v.1.0, con 150 escenarios tácticos de doble perspectiva y cadenas de razonamiento (licencia MIT).

Es relevante por dos motivos: es un ejemplo poco común de ajuste de dominio muy específico sobre un modelo pequeño de 1,7B parámetros, y documenta un hallazgo empírico concreto sobre el ajuste fino por dominio (las capas inferiores de representación, y no las superiores de razonamiento, son el cuello de botella durante la adaptación). Se trata de un checkpoint de investigación en fase alpha, no de un sistema listo para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen3, 28 capas, atención completa) |
| Parametros totales | 1.720.040.448 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-1.7B, un transformer decoder-only de 28 capas con atención completa. El ajuste fino se realizó con BiCell Depth Dispersal, un procedimiento en tres fases: (1) se congelan las capas superiores (14-27) y se entrenan las inferiores (0-13); (2) se congelan las inferiores y se entrenan las superiores; (3) se entrenan todas las capas conjuntamente. Las tres pasadas hacia atrás acumulan gradientes antes de un único paso de optimizador, de modo que cada zona de profundidad desarrolla especialización de forma independiente antes de la integración final.

Los hiperparámetros documentados son: 3 épocas, batch size 2, learning rate 2e-5 con AdamW y weight decay 0,01, precisión bfloat16 y hardware NVIDIA A100. El enmascaramiento de etiquetas aplica la pérdida únicamente sobre los tokens del asistente (razonamiento), no sobre los prompts de escenario. El conjunto de datos consta de 150 escenarios tácticos con razonamiento de ataque y defensa en cadena de pensamiento. El autor reporta un hallazgo durante el entrenamiento: las capas inferiores producen de forma consistente una magnitud de gradiente aproximadamente 1,7 veces mayor que las superiores durante la adaptación de dominio, lo que sugiere que en SFT por dominio el cuello de botella son las capas de representación y no las de razonamiento.

## Capacidades

- Generación de texto en inglés con formato estructurado de análisis de doble perspectiva (ataque y defensa).
- Razonamiento táctico y análisis de escenarios militares o de seguridad física: amenazas, mitigación, supervivencia.
- Razonamiento multi-paso en cadena de pensamiento (chain-of-thought) dentro de la respuesta del asistente.
- Capacidad heredada del modelo base Qwen3-1.7B para generación de texto general, código y matemáticas, aunque no se documenta evaluación específica tras el ajuste.
- Soporte de plantilla de chat mediante `apply_chat_template` con roles user/assistant.
- Modo de pensamiento heredado de Qwen3: la model card advierte que el patrón de generación con etiquetas think del modelo base puede sobrescribir el formato estructurado y recomienda `enable_thinking=False` para obtener salidas más limpias.
- No se documenta soporte de tool calling, function calling, visión, audio ni capacidades de agente.

## Casos de uso

- Análisis de escenarios tácticos de entrenamiento: se introduce un escenario descrito en texto y el modelo devuelve razonamiento de ataque y de defensa en cadena de pensamiento, útil como material de estudio o generación de ejercicios para instructores.
- Evaluación de vulnerabilidades en entornos físicos simulados: el modelo anticipa cómo un adversario explotaría una configuración dada, lo que permite a analistas revisar puntos ciegos antes de desplegar procedimientos de seguridad.
- Generación de datos sintéticos para ajuste posterior: las salidas de doble perspectiva pueden servir como semillas para construir datasets de razonamiento táctico más amplios, dado que el propio autor indica que la próxima versión incorporará datasets aumentados con razonamiento generado por varios modelos.
- Investigación sobre metodologías de SFT: el checkpoint y su descripción detallada de BiCell Depth Dispersal permiten reproducir o comparar el efecto de la congelación asimétrica de capas frente a SFT estándar en modelos pequeños.
- Redacción de planes de contingencia en seguridad corporativa o protección de infraestructuras críticas: con una ventana de contexto no disponible en la documentación, el modelo puede procesar descripciones de instalaciones y proponer contramedidas estructuradas, siempre con revisión humana.
- Educación y divulgación en defensa: por su tamaño de 1,7B parámetros y licencia Apache 2.0, puede ejecutarse en hardware modesto para demostraciones de razonamiento dual en aulas o talleres.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye métricas cuantitativas de evaluación (MMLU, HumanEval, GSM8K ni similares) ni comparaciones numéricas con otros modelos.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; con 1.720.040.448 parámetros, en bfloat16 (2 bytes por parámetro) el peso ocupa aproximadamente 3,4 GB, más la caché KV y overhead de activaciones. El tamaño del repositorio es de 3,5 GB.
- GPU recomendadas: el entrenamiento se realizó en NVIDIA A100 según la model card. Para inferencia no se especifican GPU concretas.
- Cabe en GPU de consumo: por el tamaño de pesos (~3,5 GB en bfloat16), es compatible con GPU de consumo con al menos 6-8 GB de VRAM (por ejemplo, RTX 3060, RTX 4060, RTX 4070, RTX 4090), aunque esto es una estimación basada en el recuento de parámetros y no un dato publicado por el autor.
- Opciones de despliegue: la model card muestra uso con `transformers` (`AutoModelForCausalLM` y `AutoTokenizer`). El Hub incluye los tags `text-generation-inference` y `endpoints_compatible`, lo que indica compatibilidad con TGI y con los endpoints gestionados de Hugging Face. No se documentan instrucciones para vLLM, llama.cpp, Ollama ni cuantizaciones GGUF.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shepherd-Alpha | 1,72B | no disponible | Razonamiento táctico de doble perspectiva (SFT sobre Qwen3-1.7B) | Apache 2.0 | Hugging Face (reaperdoesntknow/Shepherd-Alpha) |
| Qwen/Qwen3-1.7B | 1,72B | no disponible | Modelo base generalista multilingüe con modo de pensamiento | Apache 2.0 | Hugging Face (Qwen) |
| Alternativas de razonamiento táctico de dominio | no disponible | no disponible | no disponible | no disponible | no disponible |

El único comparable directo identificable en la información disponible es su modelo base Qwen3-1.7B, del que hereda arquitectura y tamaño pero no el ajuste de dominio. No se han identificado en la información proporcionada otros modelos de razonamiento táctico o de defensa de tamaño similar para comparar.

## Limitaciones y advertencias

- Lanzamiento alpha: es un checkpoint de investigación, no un sistema de producción.
- Conjunto de entrenamiento pequeño: 150 escenarios proporcionan formato y anclaje de dominio, pero profundidad táctica limitada. El autor anuncia versiones futuras con datasets aumentados y razonamiento generado por varios modelos.
- Modo de pensamiento del modelo base: el patrón de generación con etiquetas think de Qwen3 puede sobrescribir el formato estructurado de salida; se recomienda `enable_thinking=False` en la configuración de generación.
- No es un sistema de armas: según la model card, el modelo realiza análisis y razonamiento; no controla, apunta ni acciona nada.
- Idioma: solo inglés; no hay soporte documentado de castellano ni de otros idiomas.
- Longitud de contexto: no disponible en la documentación proporcionada.
- Riesgo de alucinación: no se documenta evaluación específica; en un modelo de 1,7B ajustado con 150 ejemplos, la fidelidad factual en escenarios fuera de la distribución de entrenamiento no está verificada.
- Sesgos conocidos: no se documentan sesgos específicos en la información disponible.
- Restricciones de licencia: Apache 2.0 permite uso comercial con atribución y sin garantías; el dataset de entrenamiento es MIT. No obstante, el dominio de aplicación (defensa) puede estar sujeto a normativa adicional ajena a la licencia del modelo.
- Caveat para producción: la combinación de tamaño reducido, dataset limitado y estado alpha desaconseja su uso autónomo en decisiones de seguridad sin supervisión humana.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Shepherd-Alpha
- Dataset de entrenamiento: https://huggingface.co/datasets/ZennyKenny/tactical-military-reasoning-v.1.0
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B
- Sitio del desarrollador: https://convergentintel.com
- Paper relacionado "Structure Over Scale": https://doi.org/10.57967/hf/5165
- Paper relacionado "DualMind Methodology": https://doi.org/10.57967/hf/5184
- Paper relacionado "Discrepancy Calculus": https://doi.org/10.57967/hf/5194
