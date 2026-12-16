# Twyx-22/NitroForge-9B

## Resumen

NitroForge-9B es un modelo de lenguaje especializado en descompilación y recompilación de código de Nintendo DS usando el compilador Metrowerks CodeWarrior (mwccarm). Lo desarrolla el usuario Twyx-22 como un ajuste fino mediante QLoRA sobre el modelo base Ornith-1.5-9B (MIT), una arquitectura densa de 9.000 millones de parámetros derivada de Qwen3.5. El modelo reconstruye C/C++ compilable a partir de ensamblador ARM/Thumb, con el objetivo de aproximarse al binario de referencia.

Su relevancia radica en que aborda una tarea muy específica y técnicamente costosa dentro de la ingeniería inversa y la investigación de interoperabilidad: traducir funciones de ensamblador de plataformas ARM946E a código C que compile con las herramientas originales de la época. Conserva las capacidades nativas de tool calling y razonamiento del modelo base, aunque el autor advierte de que estas capacidades están parcialmente regresadas por la composición del conjunto de entrenamiento.

El modelo se distribuye en formato GGUF cuantizado (Q4_K_M) y en el repositorio de transformers, con licencia MIT. Es una versión experimental v1, entrenada sobre pares función-a-función y sin verificación byte a byte contra las ROM originales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, 32 capas (24 de atención lineal y 8 de atención completa) |
| Parametros totales | 9B (modelo base Ornith-1.5-9B, denso) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 65.536 tokens en configuración de servidor llama.cpp; entrenado y optimizado para funciones de hasta 1.024 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (5,07 BPW); el ajuste se realizó con QLoRA NF4 en BF16 |
| Idiomas soportados | No disponible (la model card no declara idiomas; el modelo base es multilingüe) |
| Licencia | MIT |
| Formato de pesos | GGUF (`NitroForge-9B-Q4_K_M.gguf`) y pesos transformers en el repositorio (5,7 GB) |

## Arquitectura y entrenamiento

El modelo parte de Ornith-1.5-9B, un transformer denso de 9.000 millones de parámetros con 32 capas que alterna 24 capas de atención lineal con 8 capas de atención completa. Sobre esta base se aplicó un ajuste QLoRA en precisión NF4 con BF16, con rango r=16, alpha=32 y tasa de aprendizaje 5e-5.

El conjunto de entrenamiento está compuesto por pares ensamblador→C a nivel de función extraídos de proyectos de descompilación de Nintendo DS y reconstruidos con herramientas como m2c. La composición aproximada es de un 91 % de descompilación ensamblador→C, un 8 % de llamadas a herramientas (tool calls) y un 0,4 % de correcciones tras fallos de recompilación. Los pares son de calidad "silver": compilan con CodeWarrior pero no están verificados byte a byte contra las ROM. La pérdida de entrenamiento evolucionó de 2,37 a 0,277. El entrenamiento cubrió aproximadamente el 90 % de una época.

Las herramientas nativas heredadas del modelo base incluyen `claim_function`, `inspect_function`, `read_file`, `search_code`, `edit_file`, `compile_and_diff` y `release_function`, además de un modo de razonamiento (`reasoning_content`) que precede a la respuesta.

## Capacidades

- Descompilación de ensamblador ARM/Thumb de Nintendo DS a C/C++ compilable con mwccarm 2.0/sp1p5 para ARM946E con flags típicas (por ejemplo, `-O4,p`).
- Generación de código C semánticamente equivalente a la función original, orientada a la recompilación.
- Tool calling nativo con las herramientas de agente heredadas de Ornith (inspección de funciones, lectura y edición de ficheros, búsqueda de código, compilación y comparación).
- Modo de razonamiento previo a la respuesta en el formato de Ornith.
- Capacidades multilingües heredadas del modelo base (no detalladas en la model card).
- Soporte de conversación multi-turno mediante el pipeline `text-generation` y endpoints compatibles con OpenAI.

## Casos de uso

- Descompilación de funciones de juegos de Nintendo DS: dado el ensamblador extraído de una función, el modelo genera C compilable con CodeWarrior que reproduce la lógica original, útil en proyectos de preservación y estudio de código.
- Investigación de interoperabilidad y compatibilidad: reconstruir rutinas de firmware o librerías de la consola para entender su comportamiento sin disponer del código fuente original.
- Asistencia en proyectos de decompilación comunitaria: el modelo puede integrarse en flujos que ya usan m2c u otras herramientas para generar borradores de C que luego un humano revisa y ajusta.
- Automatización de pipelines de recompilación: gracias a las herramientas `compile_and_diff` y `edit_file`, el modelo puede iterar sobre el C generado hasta que compile correctamente con mwccarm.
- Análisis de código de plataformas ARM946E: reconstrucción de funciones cortas y medianas (hasta 1.024 tokens de contexto) para documentar comportamiento de rutinas de bajo nivel.
- Generación de pseudocódigo legible para auditoría: transformar ensamblador ofuscado o sin documentar en C estructurado que facilite la revisión manual.
- Educación y formación en ingeniería inversa: servir como ejemplo práctico de traducción ensamblador→C con un compilador histórico concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona que el modelo será evaluado en DecompDecomp, pero no aporta cifras.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 5,1 GB para el GGUF Q4_K_M (5,07 BPW sobre 9B parámetros); en BF16 serían unos 18 GB.
- GPU recomendadas: cualquier GPU con al menos 6-8 GB de VRAM para Q4_K_M; RTX 3060 12 GB, RTX 4070, RTX 4090, A100 o H100 para mayor throughput y contexto largo.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más usando la cuantización Q4_K_M.
- Opciones de despliegue: llama.cpp (`llama-server` con `--jinja`, `--parallel 4`, `--ctx-size 65536`, `--n-gpu-layers 999`, `--cont-batching`), endpoint compatible con OpenAI en `http://127.0.0.1:8090/v1`; también transformers para los pesos del repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialidad | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NitroForge-9B | 9B denso | 65.536 tokens (optimizado ≤1.024) | Descompilación Nintendo DS / CodeWarrior | MIT | Hugging Face + GitHub |
| Ornith-1.5-9B | 9B denso | No disponible | Modelo base generalista con tool calling | MIT | Hugging Face |
| Modelos de código generalistas (p. ej. familia Qwen-Coder) | Variable | Variable | Generación de código general | Variable | Hugging Face |

NitroForge-9B se diferencia del modelo base por su especialización en ensamblador ARM/Thumb de Nintendo DS y CodeWarrior, a costa de una regresión parcial en tool calling. Frente a modelos de código generalistas, ofrece un dominio mucho más estrecho pero ajustado a un compilador y una arquitectura concretos.

## Limitaciones y advertencias

- Entrenamiento parcial: solo se completó aproximadamente el 90 % de una época; es una versión experimental v1.
- No garantiza coincidencia byte a byte con el binario original: produce C semánticamente equivalente, no necesariamente idéntico.
- La capacidad de tool calling está parcialmente regresada por la mezcla de entrenamiento rica en prosa; el modelo a veces responde con texto en lugar de invocar herramientas. El autor prevé reequilibrar los datos.
- Optimizado para funciones cortas y medianas (contexto de hasta 1.024 tokens); el rendimiento en funciones largas no está validado.
- Pares de entrenamiento de calidad "silver": compilados con CodeWarrior pero no verificados contra las ROM.
- Los juegos de Nintendo DS y su código pertenecen a sus respectivos propietarios; el modelo no contiene ROM, assets ni código completo de juego.
- Licencia MIT, pero el uso debe respetar los derechos de propiedad intelectual de terceros sobre el software analizado.
- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: no cuantificado; al ser un modelo de código especializado, puede generar C que compile pero no reproduzca fielmente la lógica original.

## Enlaces

- Hugging Face: https://huggingface.co/Twyx-22/NitroForge-9B
- Repositorio GitHub: https://github.com/Twyx22/NitroForge-9B
- Modelo base Ornith-1.5-9B: https://huggingface.co/ornith-ai/Ornith-1.5-9B
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-9B/blob/main/LICENSE
