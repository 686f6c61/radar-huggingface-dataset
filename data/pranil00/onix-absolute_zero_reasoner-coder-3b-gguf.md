# pranil00/ONIX-Absolute_Zero_Reasoner-Coder-3b-GGUF

## Resumen

ONIX-Absolute_Zero_Reasoner-Coder-3b-GGUF es una cuantización en formato GGUF (concretamente Q5_K_M) del modelo andrewzh/Absolute_Zero_Reasoner-Coder-3b, publicada por el usuario pranil00 bajo la etiqueta de la comunidad ONIX. El modelo base es un transformer de 3.085.938.688 parámetros (aproximadamente 3,09 mil millones) orientado a razonamiento y generación de código, y esta versión cuantizada reduce el peso a 2,07 GB para facilitar su ejecución en hardware de consumo.

La relevancia de esta ficha radica en que permite ejecutar un modelo de razonamiento y código de 3B en equipos modestos mediante llama.cpp u Ollama, sin necesidad de GPUs de datacenter. El repositorio tiene un tamaño total de 2,2 GB y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en pipelines locales.

No obstante, la información publicada por el autor es muy limitada: no se detallan idiomas soportados, composición del dataset de entrenamiento, resultados de benchmarks ni detalles de arquitectura más allá del tamaño. Esta ficha refleja exclusivamente los datos disponibles y marca explícitamente como "no disponible" todo aquello que la model card no cubre.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (detalle no disponible) |
| Parametros totales | 3.085.938.688 (~3,09 B) |
| Parametros activos | no disponible (no es MoE según la información disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (GGUF); otras cuantizaciones no disponibles en este repo |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q5_K_M, 2,07 GB); el modelo base en safetensors |

## Arquitectura y entrenamiento

El modelo base es un transformer de aproximadamente 3,09 mil millones de parámetros, según el recuento real de safetensors. La model card del repositorio cuantizado no especifica la arquitectura interna (número de capas, dimensión oculta, tipo de atención) ni si emplea técnicas como atención lineal, decodificación especulativa o mezcla de expertos. Tampoco se documenta el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO.

La única innovación técnica documentada en este repositorio es el proceso de cuantización: el autor indica que los pesos GGUF se generaron mediante conversión verificada de tensores con llama.cpp sobre Apple Silicon Metal, con un resultado de 2,07 GB en formato Q5_K_M. El nombre del modelo base ("Reasoner-Coder") sugiere un entrenamiento orientado a razonamiento y código, pero no se aportan detalles sobre el corpus utilizado ni sobre el proceso de ajuste.

## Capacidades

- Generación de texto conversacional (pipeline text-generation, tag conversational).
- Razonamiento de varios pasos y resolución de problemas, según sugiere el nombre del modelo base (no verificado con benchmarks).
- Generación de código, coherente con la denominación "Coder" del modelo base.
- Compatibilidad con endpoints (tag endpoints_compatible), lo que permite su despliegue en infraestructuras compatibles con la API de Hugging Face.
- Ejecución local mediante llama.cpp y Ollama.
- Soporte de tool calling / function calling: no disponible.
- Capacidades multimodales (visión, audio): no disponible.
- Modo thinking explícito: no disponible en la información proporcionada.
- Cobertura multilingüe: no disponible.

## Casos de uso

- Asistente de código en local: el modelo puede integrarse en editores o terminales mediante llama.cpp para autocompletar y explicar fragmentos de código, aprovechando su tamaño de 3B y su formato Q5_K_M de 2,07 GB, que cabe en memoria de equipos de consumo.
- Prototipado de razonamiento en portátiles: al ejecutarse con Ollama en Apple Silicon o en GPUs modestas, permite experimentar con cadenas de razonamiento sin depender de servicios en la nube.
- Automatización de tareas de scripting: generación de scripts de shell, Python o SQL en entornos con requisitos de privacidad, donde los datos no pueden salir de la máquina.
- Educación y aprendizaje: uso como modelo de referencia para estudiar cuantización GGUF y despliegue local de modelos de razonamiento.
- Backend de agentes ligeros: con el tag endpoints_compatible, puede conectarse a frameworks de agentes que consuman la API de Hugging Face, aunque la ausencia de datos sobre tool calling limita su fiabilidad en este escenario.
- Pruebas de integración en CI/CD: validación de pipelines de generación de código en entornos aislados con recursos limitados, gracias a su reducido peso y licencia permisiva.
- Evaluación comparativa de cuantizaciones: útil para medir la degradación de calidad de Q5_K_M frente a los pesos originales en tareas de código y razonamiento.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,5-3 GB en Q5_K_M (pesos de 2,07 GB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090 y GPUs de datacenter como A100 o H100 pueden ejecutarlo con holgura, aunque el modelo está claramente orientado a hardware de consumo.
- Cabe en GPU de consumo: sí, en la mayoría de tarjetas con 4 GB o más; también en Apple Silicon mediante Metal.
- Opciones de despliegue: llama.cpp (llama-cli), Ollama, y cualquier runtime compatible con GGUF; vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que requerirían el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-Absolute_Zero_Reasoner-Coder-3b-GGUF | ~3,09 B | no disponible | Apache 2.0 | GGUF Q5_K_M | Cuantización comunitaria, sin benchmarks publicados |
| Qwen2.5-Coder-3B | ~3,09 B | 32.768 tokens | Apache 2.0 | safetensors, GGUF | Benchmarks públicos de código, amplia adopción |
| Llama-3.2-3B-Instruct | ~3,21 B | 131.072 tokens | Llama 3.2 Community License | safetensors, GGUF | Contexto largo, licencia con restricciones |
| Phi-3.5-mini-instruct | ~3,82 B | 131.072 tokens | MIT | safetensors, GGUF | Orientado a razonamiento, benchmarks publicados |

La comparativa se basa en características públicas de modelos de tamaño similar; no se dispone de datos de rendimiento del modelo ONIX para confrontar directamente.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no es posible evaluar su calidad frente a alternativas con datos verificables.
- La model card no documenta sesgos conocidos, pero al no detallarse el dataset de entrenamiento no puede descartarse la presencia de sesgos de género, idioma o cultura.
- Riesgo de alucinación inherente a los modelos de 3B, especialmente en tareas de razonamiento complejo o código de producción.
- Longitud de contexto desconocida: limita su uso en conversaciones multi-turno largas o análisis de repositorios completos.
- Idiomas soportados no documentados: no se garantiza un rendimiento adecuado en castellano.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de validación por parte de la comunidad.
- La cuantización Q5_K_M puede degradar ligeramente la calidad respecto a los pesos originales en tareas de razonamiento.
- Licencia Apache 2.0 permisiva para uso comercial, pero conviene verificar la licencia del modelo base y de los datos de entrenamiento originales, no documentados aquí.
- El autor de la cuantización es un usuario individual (pranil00), no el equipo original del modelo base; la trazabilidad del proceso de conversión depende de su verificación declarada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Absolute_Zero_Reasoner-Coder-3b-GGUF
- Modelo base: https://huggingface.co/andrewzh/Absolute_Zero_Reasoner-Coder-3b
- llama.cpp: https://github.com/ggerganov/llama.cpp
- Ollama: https://ollama.com
- Papers, blogs o demos adicionales: no disponibles en la información proporcionada.
