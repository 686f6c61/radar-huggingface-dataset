# OSMIA1/OPO-IA-SmolSwarm-9B

## Resumen

OPO-IA-SmolSwarm-9B es un reupload del modelo HuggingFaceSwarms/SmolSwarm-9B, un modelo de lenguaje de 9.409.813.744 parámetros derivado de Qwen/Qwen3.5-9B y publicado por el usuario OSMIA1 en el Hub de Hugging Face. El modelo está entrenado para colaborar como companero dentro de enjambres multiagente: varios agentes reciben un mismo problema y trabajan en paralelo sobre un tablón de mensajes compartido, publicando planes, resultados parciales y verificando el trabajo de los demás mediante código, sin orquestador central.

La relevancia práctica del modelo reside en la eficiencia en tokens: en el benchmark AoPS-400, cuatro agentes SmolSwarm-9B alcanzan un 76,0 % (Team@4) frente al 67,7 % de cuatro agentes base, superando además a un agente único con el mismo presupuesto total de tokens (65,0 %) y con una latencia de camino crítico aproximadamente 2,5 veces menor. Las ganancias se mantienen en enjambres de 8 y 16 agentes pese a que el entrenamiento se hizo con equipos de cuatro.

El modelo conserva la arquitectura híbrida de Qwen3.5-9B, que intercala atención lineal Gated DeltaNet con atención completa con puertas en proporción 3:1, e incluye el codificador de visión original. Se publica con licencia Apache-2.0 y formato de pesos safetensors, con una ventana de contexto de 32.768 tokens en la configuración del propio checkpoint.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Qwen3.5 (Gated DeltaNet + atención completa con puertas, ratio 3:1) con codificador de visión |
| Parámetros totales | 9.409.813.744 |
| Parámetros activos | No disponible (no es un modelo MoE) |
| Longitud de contexto | 32.768 tokens en config.json (no se documenta un valor distinto en la model card) |
| Tipos de cuantización | No disponible (no se enumeran en la model card; el checkpoint se distribuye en safetensors bfloat16) |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y conserva su arquitectura híbrida: alterna capas de atención lineal Gated DeltaNet con capas de atención completa con puertas en una proporción 3:1, e incluye el codificador de visión original del modelo base. El pipeline declarado en el Hub es text-generation, aunque la librería empleada es transformers con AutoModelForImageTextToText, coherente con la presencia del codificador visual. El modelo se entrenó y evaluó con el modo de razonamiento desactivado (enable_thinking=False), y el autor recomienda mantenerlo así; la plantilla de chat incluida es una variante que preserva el prefijo de los turnos anteriores, de modo que una trayectoria multi-turno larga reutiliza la caché KV entre turnos.

El entrenamiento se basó en auto-destilación: Qwen3.5-9B base se ejecutó en equipos de cuatro agentes sobre 4.703 problemas de matemáticas de competición, y se conservaron los 4.119 transcripciones en las que el equipo acertó la respuesta y los agentes colaboraron efectivamente. Esos datos suman 102,4 millones de tokens, de los cuales 52,6 millones son tokens con pérdida de asistente. No se empleó un profesor más potente ni demostraciones humanas. Los agentes se comunican en un tablón asíncrono mediante las acciones `post`, `read` y `wait`, y operan en un entorno aislado con shell e intérprete de Python. La receta completa (generación de datos, filtrado, entrenamiento y evaluación) está publicada.

## Capacidades

- Generación de texto conversacional en inglés y razonamiento matemático de nivel de competición (el entrenamiento usó problemas de matemáticas competitivas).
- Colaboración multiagente sin orquestador: enjambres que comparten tablón de mensajes con operaciones `post`, `read` y `wait`.
- Uso de herramientas externas (tool calling): shell e intérprete de Python dentro de un entorno aislado, con verificación de resultados mediante código.
- Razonamiento en varios pasos con revisión cruzada entre agentes; cada agente debe cambiar su respuesta solo cuando otro señale un error concreto.
- Reutilización de caché KV entre turnos gracias a la plantilla de chat con preservación de prefijo.
- Capacidad multimodal heredada del modelo base (entrada imagen-texto), aunque el pipeline declarado en el Hub es text-generation y el entrenamiento se centró en matemáticas.

## Casos de uso

- Resolución de problemas matemáticos de competición en enjambre: lanzar 4 instancias en paralelo sobre un tablón compartido permite obtener un 76,0 % de acierto en AoPS-400 frente al 67,7 % de un equipo base, con menor consumo de tokens que el modelo original.
- Sistemas de pregunta-respuesta con verificación mediante código: el modelo usa el intérprete de Python como herramienta para comprobar cálculos intermedios antes de fijar la respuesta final, lo que reduce errores aritméticos en pipelines de razonamiento numérico.
- Evaluación de configuraciones multiagente en investigación: dado que la receta completa (datos, filtrado, entrenamiento y evaluación) es pública, sirve como referencia reproducible para estudiar escalado de enjambres (4, 8 y 16 agentes) y consumo de tokens por tarea.
- Pipelines agenticos con tolerancia a fallos individuales: al no existir orquestador y conservar cada agente su propia respuesta, un agente que falla o se detiene no bloquea necesariamente al resto del enjambre, lo que resulta útil en tareas cuyo coste de reintento es alto.
- Generación asistida de soluciones paso a paso: el modelo fue ajustado sobre transcripciones de razonamiento con planes y resultados parciales, adecuado para producir explicaciones intermedias verificables en problemas STEM de competición.
- Despliegue en producción mediante vLLM con soporte de herramientas: el autor indica servir con vLLM habilitando tool calling para que los agentes invoquen el tablón y el intérprete; también se puede usar Transformers v5 con AutoModelForImageTextToText.

## Benchmarks y rendimiento

| Benchmark | Configuración | Resultado | Referencia |
|---|---|---|---|
| AoPS-400 | Team@4 (4 agentes) | 76,0 % | 67,7 % con 4 agentes Qwen3.5-9B base |
| AoPS-400 | Un agente con el mismo presupuesto de tokens | 65,0 % | SmolSwarm-9B supera esta referencia |
| SmallMath-600 (no visto en entrenamiento) | Equipo | 85,2 % | 80,5 % con equipo base |
| Latencia de camino crítico (derivada) | Team@4 | ~2,5× más rápida que un agente único | Comparación con el agente único del mismo presupuesto de tokens |
| Eficiencia de tokens en barrido de tamaños de enjambre | 4 agentes SmolSwarm vs 16 agentes base | Precisión similar en AoPS con 4,7× menos tokens de salida | Figura del barrido de tamaños de enjambre de la model card |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia de tamaño, el repositorio del modelo ocupa 18,8 GB y el checkpoint se distribuye en safetensors bfloat16 con 9.409.813.744 parámetros.
- GPU recomendadas: no disponible de forma explícita en la model card; el ejemplo de uso indica cargar el modelo en CUDA con dtype bfloat16.
- Cabe en GPU de consumidor: no disponible como afirmación del autor; no se especifican modelos concretos (RTX 3090, RTX 4090, etc.) en la información facilitada.
- Opciones de despliegue: Transformers v5 (AutoModelForImageTextToText) y vLLM con tool calling habilitado, según la model card. No se mencionan llama.cpp, Ollama ni TGI.
- Latencia y throughput: no se publican cifras absolutas; solo una latencia de camino crítico derivada aproximadamente 2,5 veces menor para Team@4 frente a un agente único con el mismo presupuesto de tokens. Para reproducción de resultados, el autor indica usar los valores por defecto de generation_config.json (temperature 1,0, top-p 1,0, top-k 40).

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OPO-IA-SmolSwarm-9B | 9,41 B | 32.768 tokens | AoPS-400 Team@4: 76,0 %; SmallMath-600: 85,2 % | Apache-2.0 | Hugging Face (OSMIA1/OPO-IA-SmolSwarm-9B) |
| HuggingFaceSwarms/SmolSwarm-9B | 9 B | No disponible | Igual rendimiento (es el modelo original del reupload) | No disponible en esta ficha | Hugging Face |
| Qwen/Qwen3.5-9B (base) | 9 B | No disponible | AoPS-400 con 4 agentes: 67,7 %; SmallMath-600: 80,5 % | No disponible en esta ficha | Hugging Face |

No se dispone de datos de otros modelos de 9B o de modelos orientados a enjambres multiagente en la información proporcionada para ampliar la comparativa.

## Limitaciones y advertencias

- Es un reupload de HuggingFaceSwarms/SmolSwarm-9B realizado por el usuario OSMIA1; no proviene del equipo autor original y tiene 69 descargas y 0 likes en el momento de la consulta, lo que reduce la confianza en la trazabilidad de la práctica.
- El autor recomienda evaluar y usar el modelo con el modo de razonamiento desactivado (enable_thinking=False); activarlo puede degradar el comportamiento entrenado.
- El modelo está entrenado y ajustado únicamente en inglés (en) y sobre problemas de matemáticas de competición del dataset FineSwarms-Math; su rendimiento fuera de ese dominio no se ha documentado.
- No hay datos publicados sobre sesgos ni sobre tasas de alucinación para este modelo.
- El checkpoint requiere una versión reciente de Transformers v5 y la clase AutoModelForImageTextToText; no se documenta soporte con otras librerías ni formatos cuantizados.
- La licencia Apache-2.0 declara de forma genérica el uso comercial, pero la información disponible no incluye datos sobre restricciones adicionales heredadas del modelo base Qwen3.5-9B; conviene verificar la licencia del modelo base antes de producción.
- El entrenamiento se hizo con equipos de cuatro agentes; aunque las ganancias se mantienen en 8 y 16 agentes en AoPS, el comportamiento fuera de esos tamaños de enjambre no está documentado.
- No se han publicado requisitos de hardware concretos, prestaciones de inferencia absolutas ni guías de despliegue más allá de Transformers y vLLM.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OSMIA1/OPO-IA-SmolSwarm-9B
- Modelo original: https://huggingface.co/HuggingFaceSwarms/SmolSwarm-9B
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Blog de SmolSwarm: https://huggingface.co/blog/smolswarm
- Código (smol-swarm): https://github.com/huggingface/smol-swarm
- Repositorio Legion: https://github.com/huggingface/legion
- Repositorio pi-swarm: https://github.com/huggingface/pi-swarm
- Dataset FineSwarms-Math: https://huggingface.co/datasets/HuggingFaceSwarms/FineSwarms-Math
