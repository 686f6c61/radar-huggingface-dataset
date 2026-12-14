# ZeYoru/TMC-1.4-4B

## Resumen

TMC-1.4-4B es un ajuste fino (fine-tune) del modelo base Qwen3-4B-Base, desarrollado por ZeYoru como proyecto personal de hobby. El modelo se presenta como un modelo de lenguaje causal orientado a generación de texto conversacional, con objetivos de entrenamiento centrados en mejorar la honestidad, el tool calling (llamada a herramientas) y el razonamiento. No se trata de un modelo entrenado desde cero, sino de una adaptación de los pesos de Qwen3-4B-Base mediante técnicas de ajuste fino supervisado.

El modelo se distribuye bajo licencia Apache 2.0, lo que permite uso comercial y modificación, y está disponible en formatos safetensors y GGUF, lo que facilita su despliegue tanto en entornos de servidor como en hardware de consumo mediante herramientas como Ollama o LM Studio. El tamaño del repositorio es de 23,2 GB, lo que incluye los pesos completos y las cuantizaciones publicadas.

La relevancia de este modelo radica en su enfoque declarado hacia la honestidad y el tool calling, capacidades especialmente demandadas en aplicaciones de agentes y automatización. Sin embargo, el autor indica explícitamente que estos objetivos de entrenamiento no han sido evaluados mediante benchmarks, por lo que su rendimiento real en estas áreas no está verificado. Se trata, por tanto, de un modelo experimental adecuado para pruebas locales y experimentación, no para producción crítica sin validación previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal (derivada de Qwen3-4B-Base) |
| Parametros totales | no disponible (el autor no publica el recuento verificado; el nombre del modelo sugiere ~4B, pero no se confirma) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye Q4_K_M según el ejemplo de Ollama); safetensors en precisión original |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, GGUF |

## Arquitectura y entrenamiento

La arquitectura del modelo es la de un transformer causal de generación de texto, heredada directamente de Qwen3-4B-Base. El autor no publica detalles sobre la arquitectura interna (número de capas, dimensiones de atención, mecanismos de atención lineal o decodificación especulativa), por lo que no es posible confirmar si se mantienen las innovaciones del modelo base de Qwen3. Tampoco se especifica la longitud de contexto soportada, aunque al derivar de Qwen3-4B-Base es probable que conserve la ventana de contexto del modelo original, si bien este dato no está confirmado en la información disponible.

En cuanto al entrenamiento, la model card indica que los detalles sobre datos y procedimiento "se añadirán" en el futuro, por lo que no se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas de RLHF o DPO. El autor declara que los objetivos de entrenamiento son mejorar la honestidad, el tool calling y el razonamiento, pero no especifica la metodología empleada para ello.

## Capacidades

- Generación de texto conversacional y chat multi-turno, orientado a uso local.
- Tool calling / function calling: el autor declara que es uno de los objetivos de entrenamiento, aunque no está verificado mediante benchmarks.
- Razonamiento: también declarado como objetivo de entrenamiento, sin evaluación publicada.
- Honestidad: objetivo declarado del ajuste fino, sin métricas que lo respalden.
- Capacidades multilingües: no disponibles (no se especifican idiomas soportados).
- No se declaran capacidades de visión, audio ni modo de pensamiento explícito.

## Casos de uso

- Experimentación local con chat: el modelo puede ejecutarse en hardware de consumo mediante Ollama (`ollama run hf.co/ZeYoru/TMC-1.4-4B:Q4_K_M`) o LM Studio, lo que lo hace adecuado para pruebas de conversación en un entorno personal sin necesidad de infraestructura de servidor.
- Prototipado de agentes con tool calling: dado que el autor declara el tool calling como objetivo de entrenamiento, puede emplearse para probar flujos de llamada a funciones en prototipos, revisando siempre las llamadas generadas antes de ejecutarlas, tal como recomienda el propio autor.
- Evaluación comparativa de ajustes finos: al ser un fine-tune de Qwen3-4B-Base, sirve como caso de estudio para investigadores que quieran comparar el comportamiento de un ajuste fino pequeño frente al modelo base en tareas de razonamiento y honestidad.
- Asistente de documentación técnica: con su formato GGUF y despliegue ligero, puede integrarse en herramientas de escritorio para generar borradores de documentación o resúmenes, verificando siempre los datos factuales contra fuentes fiables.
- Pruebas de integración en pipelines de CI: al estar disponible en safetensors, puede cargarse con librerías estándar (transformers) para tests automatizados de generación de texto en entornos de desarrollo.
- Educación y divulgación: adecuado para demostraciones de fine-tuning y despliegue de modelos pequeños en charlas o talleres, dado su tamaño manejable y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente en la model card que no hay benchmarks ni comparaciones con el modelo base todavía.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma verificada. El tamaño del repositorio (23,2 GB) incluye pesos completos y cuantizaciones, por lo que no debe usarse para inferir el tamaño del modelo. Como referencia orientativa no confirmada, un modelo de ~4B parámetros en cuantización Q4_K_M suele requerir del orden de 2,5-3 GB de VRAM, pero este dato no está verificado para este modelo concreto.
- GPU recomendadas: no disponible. Al no confirmarse el número de parámetros ni la longitud de contexto, no se pueden dar recomendaciones fiables.
- Compatibilidad con GPU de consumo: probable según el ejemplo de Ollama con cuantización Q4_K_M, pero no confirmado por el autor.
- Opciones de despliegue: Ollama (confirmado en la model card), LM Studio (etiqueta del repositorio), y previsiblemente llama.cpp y transformers al estar disponibles formatos GGUF y safetensors.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| TMC-1.4-4B | no disponible (nombre sugiere ~4B) | no disponible | Apache 2.0 | Hugging Face (safetensors, GGUF) | Fine-tune de hobby, sin benchmarks |
| Qwen3-4B-Base | ~4B (según denominación del modelo base) | no disponible en esta ficha | no disponible en esta ficha | Hugging Face | Modelo base del que deriva; referencia directa |
| Alternativas de ~4B | no disponible | no disponible | no disponible | no disponible | No se dispone de datos verificados para una comparación rigurosa |

No se dispone de información suficiente para establecer una comparativa cuantitativa fiable con alternativas de la misma categoría, dado que no hay benchmarks publicados ni especificaciones confirmadas del modelo.

## Limitaciones y advertencias

- El autor advierte que el modelo puede inventar datos y cometer errores en hechos, código y lógica; el riesgo de alucinación es explícito.
- Puede heredar sesgos del modelo base Qwen3-4B-Base y de los datos de entrenamiento, sin que se detallen mecanismos de mitigación.
- No debe usarse para decisiones médicas, legales, financieras ni de alto riesgo, según indica el propio autor.
- Los objetivos de honestidad, tool calling y razonamiento no han sido evaluados; no hay garantía de que el ajuste fino los haya mejorado respecto al modelo base.
- No se especifican idiomas soportados ni longitud de contexto, lo que limita la planificación de despliegues multilingües o con contextos largos.
- Se recomienda revisar las llamadas a herramientas antes de ejecutarlas, dada la posibilidad de errores en la generación de tool calls.
- Proyecto de hobby mantenido por una sola persona: el soporte, las actualizaciones y la documentación pueden ser limitados.
- Aunque la licencia Apache 2.0 permite uso comercial, la falta de benchmarks y de detalles de entrenamiento desaconseja su uso en producción sin una validación exhaustiva propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZeYoru/TMC-1.4-4B
- Modelo base Qwen3-4B-Base: https://huggingface.co/Qwen/Qwen3-4B-Base
- Foro de discusión del modelo: https://huggingface.co/ZeYoru/TMC-1.4-4B/discussions
