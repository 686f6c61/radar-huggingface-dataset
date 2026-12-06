# pranil00/ONIX-Luau-coder-v2-3B-base-32k-GGUF

## Resumen

ONIX-Luau-coder-v2-3B-base-32k-GGUF es una cuantización en formato GGUF (concretamente Q5_K_M) del modelo base Pinkstack/Luau-coder-v2-3B-base-32k, publicada por el usuario pranil00 bajo la etiqueta de la comunidad ONIX. El modelo original es un transformer de 2.827 millones de parámetros (aproximadamente 3B) especializado en la generación de código Luau, el lenguaje de scripting derivado de Lua que utiliza la plataforma Roblox. La cuantización reduce el peso de los pesos a 1,89 GB, lo que permite ejecutar el modelo en hardware de consumo.

La relevancia de esta ficha radica en que ofrece una vía práctica para desplegar un modelo de código específico de dominio en entornos locales con recursos limitados. El contexto declarado en el nombre del modelo base es de 32.000 tokens (32k), lo que resulta útil para tareas de autocompletado y análisis de ficheros de script extensos. La licencia Apache 2.0 facilita su uso comercial sin restricciones adicionales.

No obstante, la información pública disponible es muy escasa: la model card se limita a indicar el proceso de cuantización y los comandos de uso con Ollama y llama.cpp, sin detallar la composición del dataset de entrenamiento, los resultados de benchmarks ni las capacidades multilingües. Esta ficha refleja fielmente esa limitación y marca como "no disponible" todo aquello que no consta en la documentación proporcionada.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla la variante en la información disponible) |
| Parámetros totales | 2.827.257.856 (≈2,83B) |
| Parámetros activos | no disponible (no es un modelo MoE según los datos disponibles) |
| Longitud de contexto | 32.000 tokens (según el nombre del modelo base: 32k) |
| Tipos de cuantización | Q5_K_M (única cuantización publicada en este repo) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (pesos originales del modelo base presumiblemente en safetensors, no confirmado) |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna del modelo base más allá de tratarse de un transformer de aproximadamente 2,83B de parámetros. El nombre del modelo base (Luau-coder-v2-3B-base-32k) sugiere un entrenamiento orientado a código Luau con una ventana de contexto de 32k tokens, pero no se especifica el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de RLHF, DPO o ajuste supervisado. Tampoco consta si el modelo es base (sin ajuste instructivo) o si incorpora algún tipo de alineación; la etiqueta "base" en el nombre apunta a que se trata de un modelo sin fine-tuning instructivo, lo que implica que su uso previsto es la continuación de texto y el autocompletado más que el diálogo.

La innovación técnica documentada se limita al proceso de cuantización: la model card indica que los pesos GGUF fueron cuantizados en Apple Silicon con Metal y verificados mediante llama.cpp, con un tamaño final de 1,89 GB para el formato Q5_K_M. No se mencionan técnicas como decodificación especulativa, atención lineal ni arquitecturas híbridas.

## Capacidades

- Generación de texto y autocompletado de código, con especialización declarada en el lenguaje Luau (Roblox).
- Razonamiento sobre código y finalización de fragmentos en un contexto de hasta 32k tokens.
- No consta soporte explícito de tool calling ni function calling en la información disponible.
- No consta soporte de agentes ni de razonamiento multi-paso documentado.
- Capacidades multilingües: no disponibles (no se especifican idiomas).
- No consta modo thinking, visión ni audio.
- Al ser un modelo etiquetado como "base", no se garantiza un comportamiento conversacional alineado; la etiqueta "conversational" del repo no viene respaldada por detalles en la model card.

## Casos de uso

- Autocompletado de scripts Luau en editores: el modelo puede integrarse en un plugin de editor o en un servidor local para sugerir líneas y bloques de código Luau mientras el desarrollador escribe, aprovechando su especialización de dominio y su contexto de 32k tokens para considerar ficheros completos.
- Asistencia a desarrolladores de Roblox: dado su enfoque en Luau, puede emplearse para generar plantillas de scripts de comportamiento de objetos, lógica de eventos y funciones de manipulación de la API de Roblox, reduciendo el tiempo de escritura de código repetitivo.
- Refactorización y explicación de código existente: con 32k tokens de contexto, el modelo puede recibir un módulo Luau completo y generar una versión reescrita o comentarios explicativos, útil en tareas de mantenimiento de proyectos de Roblox.
- Generación de pruebas unitarias para scripts Luau: el modelo puede producir casos de prueba a partir de funciones existentes, lo que ayuda a equipos pequeños sin infraestructura de testing madura.
- Despliegue local en estaciones de trabajo sin GPU dedicada: al ocupar 1,89 GB en Q5_K_M, puede ejecutarse en CPU mediante llama.cpp u Ollama en portátiles convencionales, lo que permite prototipar asistentes de código sin depender de servicios en la nube.
- Educación y formación en Luau: el modelo puede servir como generador de ejemplos y ejercicios de código para cursos o tutoriales sobre scripting en Roblox, siempre con revisión humana dada la ausencia de benchmarks publicados.
- Integración en pipelines de CI para revisión de estilo: puede emplearse para generar sugerencias de corrección sobre diffs de código Luau, aunque la falta de datos de rendimiento exige validación previa en el entorno concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2,0-2,5 GB con la cuantización Q5_K_M (pesos de 1,89 GB más overhead de contexto y caché KV); el contexto de 32k incrementa el consumo de memoria de la caché KV de forma proporcional.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM para contexto corto; para contexto completo de 32k se recomienda 8 GB o más. Modelos como RTX 3060, RTX 4060, RTX 4090, A100 o H100 pueden ejecutarlo sin problema, aunque el modelo es lo suficientemente pequeño como para no requerir GPU de datacenter.
- Cabe en GPU de consumo: sí, en cualquier GPU con 4 GB o más de VRAM; también puede ejecutarse íntegramente en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (comando indicado en la model card), y presumiblemente cualquier runtime compatible con GGUF; no consta soporte verificado de vLLM o TGI para este formato.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 2,83B en Q5_K_M, se espera una velocidad de generación alta en GPU de consumo y moderada en CPU, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| ONIX-Luau-coder-v2-3B-base-32k-GGUF (este) | ≈2,83B | 32k | Apache 2.0 | GGUF Q5_K_M | Especializado en Luau, sin benchmarks publicados |
| Modelo base Pinkstack/Luau-coder-v2-3B-base-32k | ≈2,83B | 32k | Apache 2.0 (según este repo) | no confirmado | Origen de la cuantización; sin datos de rendimiento en la información disponible |
| Alternativas genéricas de código de ~3B (p. ej. family de modelos coder de 3B) | ≈3B | variable | variable | safetensors/GGUF | No se dispone de datos comparativos verificados en la información proporcionada |

No se dispone de información suficiente para establecer una comparativa cuantitativa con alternativas de la misma categoría; los datos de benchmarks del modelo base no constan en la documentación consultada.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al no especificarse la composición del dataset de entrenamiento, no es posible evaluar sesgos de dominio, idioma o estilo de código.
- Riesgo de alucinación: presente como en cualquier modelo generativo; al ser un modelo "base" sin alineación instructiva documentada, puede producir código sintácticamente plausible pero incorrecto, especialmente en APIs de Roblox que no haya visto durante el entrenamiento.
- Limitaciones de contexto o idioma: el contexto de 32k consta solo en el nombre del modelo base; no se ha verificado su comportamiento efectivo en esa longitud. Los idiomas soportados no están documentados.
- Restricciones de licencia: Apache 2.0 permite uso comercial, modificación y redistribución con atribución; conviene conservar el aviso de licencia y verificar la licencia del modelo base original.
- Caveats para producción: el repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validación por parte de la comunidad; la model card no aporta benchmarks, evaluación de calidad ni detalles del proceso de cuantización más allá de la verificación de conversión de tensores. Se recomienda validar el modelo en el caso de uso concreto antes de desplegarlo.
- La etiqueta "conversational" del repo no está respaldada por una model card que describa formato de chat o plantilla de prompt; su uso como asistente conversacional no está garantizado.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pranil00/ONIX-Luau-coder-v2-3B-base-32k-GGUF
- Modelo base: https://huggingface.co/Pinkstack/Luau-coder-v2-3B-base-32k
- llama.cpp (runtime de inferencia GGUF): https://github.com/ggerganov/llama.cpp
- Ollama (runtime de inferencia): https://ollama.com
