# x2jy/Oumia.c

## Resumen

Oumia.c es un modelo derivado de Qwen/Qwen2.5-3B-Instruct, publicado por el usuario x2jy bajo licencia Apache 2.0. Se distribuye en formato GGUF cuantizado (Q3_K_M) y está pensado para despliegue en dispositivos móviles mediante llama.cpp, con un enfoque explícito en generación de código y asistencia conversacional ligera. El autor lo describe como un asistente de IA ligero orientado a telefonía, con una cadena de producción que combina destilación de datos desde un modelo mayor, ajuste LoRA en CPU y posterior cuantización.

El modelo se presenta en dos variantes: una versión "pro" con ajuste específico en código y una versión base de control, ambas en Q3_K_M con un tamaño de archivo de aproximadamente 1,7 GiB. La relevancia actual radica en su propuesta de flujo de trabajo reproducible y de bajo coste (LoRA en CPU sobre un modelo de 3B) para obtener un asistente local ejecutable en hardware modesto, aunque el proyecto tiene un alcance muy limitado y un conjunto de datos de ajuste extremadamente pequeño (66 muestras).

No hay información pública sobre idiomas soportados, benchmarks ni evaluación sistemática; los únicos datos de rendimiento aportados por el autor son una velocidad de generación de aproximadamente 20 tokens por segundo en 5 hilos con AVX-512.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Qwen2.5-3B-Instruct) |
| Parametros totales | 3B (según modelo base; no verificado en el repo) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (heredada del modelo base, no especificada en la ficha) |
| Tipos de cuantizacion | Q3_K_M (archivos GGUF publicados) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-3B-Instruct, un transformer decoder-only de 3.000 millones de parámetros. Sobre esa base, el autor aplica un ajuste LoRA de rango 8 en las proyecciones de atención (attn_q, attn_k, attn_v, attn_o) con pérdida restringida a las respuestas del asistente (assistant-only loss), ejecutado en CPU. El conjunto de ajuste consta de 66 muestras de código y razonamiento de alta calidad, destiladas desde un modelo mayor.

Tras el ajuste, el adaptador se fusiona con el modelo base y se cuantiza a Q3_K_M a partir de una versión maestra en F16. El autor indica que el paso de Q4_K_M a Q3_K_M aporta un 37 % de velocidad y reduce el tamaño un 18 %. También se modifica el `tokenizer.chat_template` para implantar una persona por defecto ("You are Oumia, a concise and helpful AI assistant. Be direct."). No se documenta el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto conversacional en un formato de chat con persona por defecto.
- Generación de código con una estructura de salida guiada: "razonamiento → complejidad → código".
- Razonamiento básico de nivel medio, heredado del modelo base Qwen2.5-3B-Instruct.
- Ejecución local en llama.cpp sin modificaciones del runtime.
- Capacidad multilingüe: no documentada en la ficha (el modelo base Qwen2.5 soporta varios idiomas, pero no se especifica en esta derivación).
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de código en móvil: el modelo puede generar funciones y fragmentos de código en local con llama.cpp, sin conexión, gracias a su tamaño de 1,7 GiB y a la estructura de salida entrenada (razonamiento, complejidad y código).
- Autocompletado y explicación de código en editores ligeros: integrable en plugins que invoquen llama-cli o la API de llama.cpp para explicar fragmentos, sugerir refactorizaciones o comentar funciones.
- Chat de soporte técnico en dispositivos con recursos limitados: el formato conversacional y la persona concisa permiten respuestas breves en entornos de baja memoria.
- Prototipado rápido de asistentes personales offline: útil para validar flujos de chat y prompts en un portátil o teléfono antes de migrar a modelos mayores.
- Educación y práctica de programación: el modelo puede plantear soluciones paso a paso con la estructura entrenada, adecuado para entornos sin acceso a la nube.
- Evaluación de técnicas de ajuste LoRA en CPU: el repositorio documenta un pipeline reproducible (destilación, LoRA rango 8, fusión y cuantización) que sirve como referencia para experimentos de bajo coste.
- Integración en pipelines de CI/CD para tareas de generación de documentación o resúmenes de código: el bajo tamaño y la licencia Apache 2.0 facilitan su inclusión en flujos automatizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

El único dato de rendimiento aportado por el autor es una velocidad de generación de aproximadamente 20 tokens por segundo con 5 hilos y AVX-512 en el archivo Q3_K_M.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,7-2,5 GiB para el archivo Q3_K_M (1,7 GiB de pesos más overhead de contexto y runtime).
- GPU recomendadas: no se especifican; el modelo está orientado a CPU con AVX-512 y a dispositivos móviles.
- Cabe en GPU de consumo: sí, en cualquier GPU con 3-4 GB de VRAM o más (por ejemplo, GTX 1650, RTX 3050, RTX 4060), aunque el diseño apunta a ejecución en CPU.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (importando el GGUF), y cualquier runtime compatible con GGUF.
- Latencia y throughput estimados: ~20 tokens/s con 5 hilos y AVX-512 según el autor; no hay datos para otras configuraciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Oumia.c (este) | 3B | no disponible | Apache 2.0 | GGUF Q3_K_M | Ajuste LoRA de 66 muestras sobre Qwen2.5-3B-Instruct |
| Qwen2.5-3B-Instruct | 3B | 32K (según ficha oficial del base) | Apache 2.0 | safetensors, GGUF | Modelo base; sin ajuste específico de código |
| Llama 3.2 3B Instruct | 3B | 128K (según ficha oficial) | Llama 3.2 Community License | safetensors, GGUF | Alternativa de tamaño similar con licencia más restrictiva |
| Phi-3.5-mini | 3,8B | 128K (según ficha oficial) | MIT | safetensors, GGUF | Alternativa ligeramente mayor con licencia permisiva |

La comparativa se basa en datos públicos de los modelos base y alternativas; no hay benchmarks del modelo Oumia.c que permitan comparar rendimiento real.

## Limitaciones y advertencias

- El ajuste se realizó con solo 66 muestras, lo que limita la generalización y puede provocar sobreajuste a los estilos de respuesta de esas muestras.
- Riesgo de alucinación heredado del modelo base de 3B, especialmente en tareas de razonamiento complejo o código extenso.
- No se documentan idiomas soportados ni evaluación multilingüe; el comportamiento fuera del inglés y del chino no está verificado.
- La cuantización Q3_K_M introduce pérdida de precisión frente a Q4 o Q5, con posible degradación en tareas sensibles.
- El repositorio tiene 0 descargas y 0 likes, sin evidencia de uso en producción ni validación por la comunidad.
- La licencia Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-3B-Instruct también es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- El alcance del recuento de parámetros no está verificado en el repositorio; el tamaño de 3B se infiere del modelo base declarado.
- No hay información sobre sesgos conocidos ni sobre el proceso de filtrado de datos de entrenamiento.

## Enlaces

- Hugging Face: https://huggingface.co/x2jy/Oumia.c
- Repositorio GitHub del proyecto: https://github.com/xjywetyv/Oumia.c
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
