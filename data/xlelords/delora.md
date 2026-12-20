# xlelords/Delora

## Resumen

Delora es una familia de modelos de lenguaje de despliegue local desarrollada por Delora AI, orientada a programación, resolución de problemas y asistencia general. La familia incluye dos variantes: Delora 9B, basada en Qwen3.5-9B, y Delora 14B, ajustada a partir de Qwen3-14B mediante QLoRA de rango 64 durante 3.000 pasos de entrenamiento. Los modelos son solo de texto y están pensados para ejecutarse en hardware propio sin depender de una API de inferencia alojada.

La relevancia de esta ficha reside en que el repositorio de Hugging Face (`xlelords/Delora`) publica pesos en formato GGUF (Q4_K_M, Q8_0 y BF16) listos para su uso con Ollama y llama.cpp, con un tamaño de repositorio de 33,1 GB y 8.953.803.264 parámetros totales en los metadatos del Hub. La variante 9B reporta una velocidad de 60,01 tokens/s en Q4_K_M sobre una RTX 5060 de 8 GB, mientras que la 14B declara una ventana de contexto de 40.960 tokens.

El modelo se distribuye bajo los términos de licencia de los modelos base (Qwen3-14B y Qwen3.5-9B), sin que la model card especifique una licencia propia adicional. No se han publicado benchmarks comparativos de calidad para la variante 14B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3-14B / Qwen3.5-9B; no se detalla en la model card) |
| Parametros totales | 8.953.803.264 (metadatos del Hub); 14B: 14,77B; 9B: 9B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 14B: 40.960 tokens; 9B: hasta 256K reportados (contexto práctico dependiente de hardware y runtime) |
| Tipos de cuantizacion | BF16, Q8_0, Q4_K_M (GGUF) |
| Idiomas soportados | Ingles (en) |
| Licencia | No disponible (aplican los terminos de licencia upstream de Qwen3-14B y Qwen3.5-9B) |
| Formato de pesos | GGUF (Q4_K_M, Q8_0) y BF16 |

## Arquitectura y entrenamiento

Delora 14B es un ajuste fino de Qwen3-14B mediante QLoRA de rango 64 durante 3.000 pasos de entrenamiento. Delora 9B está basada en Qwen3.5-9B. La model card no detalla la composición del dataset de ajuste, el número de tokens de entrenamiento ni si se emplearon técnicas de RLHF o DPO. Tampoco se especifican innovaciones técnicas propias más allá del procedimiento de ajuste QLoRA.

Los formatos publicados son BF16 (27,51 GiB para la 14B), Q8_0 (14,62 GiB) y Q4_K_M (8,38 GiB). La variante 9B ocupa 5,3 GiB en Q4_K_M. Ambos modelos son solo de texto.

## Capacidades

- Generación de texto conversacional en inglés.
- Programación: construcción, depuración y revisión de código.
- Razonamiento matemático y analítico.
- Creación de contenido: escritura y diseño de ideas.
- Asistencia general de uso diario.
- Compatibilidad con endpoints (tag `endpoints_compatible` en el Hub).
- Soporte de ejecución local mediante Ollama y llama.cpp.
- No dispone de visión, audio ni otras modalidades (modelos solo de texto).
- No se documenta soporte de tool calling, function calling ni modo de razonamiento extendido.

## Casos de uso

- Asistente de programación local: el modelo puede generar, depurar y revisar código en un entorno sin conexión, aprovechando el ajuste orientado a tareas de software y su ejecución con Ollama mediante `ollama run relational/Delora:14b`.
- Autocompletado y revisión en IDE: la variante 9B, con 5,3 GiB en Q4_K_M y 60,01 tokens/s reportados en una RTX 5060, es adecuada para asistencia rápida en tiempo real dentro de editores.
- Resolución de problemas matemáticos y analíticos: el ajuste sobre Qwen3-14B está orientado a razonamiento, por lo que puede emplearse en cuadernos de análisis o scripts de cálculo asistido.
- Generación de documentación técnica: el modelo puede redactar y estructurar documentación de proyectos a partir de fragmentos de código y descripciones.
- Prototipado conversacional en entornos aislados: al no requerir API alojada, encaja en escenarios con requisitos de privacidad o sin acceso a internet.
- Integración en pipelines de desarrollo: los pesos GGUF permiten desplegar el modelo con llama.cpp o Ollama dentro de flujos de CI/CD para tareas de revisión automática de código.
- Escritura y generación de ideas: la model card incluye la creación de contenido como uso previsto, aplicable a borradores y exploración de ideas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad en la información disponible. La model card indica que los benchmarks comparativos de Delora 14B están pendientes.

| Metrica | Valor | Condiciones |
|---|---|---|
| Throughput (Delora 9B) | 60,01 tokens/s | Q4_K_M, RTX 5060 8 GB, Ryzen 5 5600, 32 GB RAM, llama.cpp |
| Throughput (Delora 14B) | No disponible | Pendiente de publicación |

## Requisitos de hardware

- VRAM estimada (Delora 14B): Q4_K_M 8,38 GiB; Q8_0 14,62 GiB; BF16 27,51 GiB.
- VRAM estimada (Delora 9B): Q4_K_M 5,3 GiB.
- La model card advierte que Q4_K_M en una GPU de 8 GB requiere descarga parcial a CPU o una cuantización menor.
- GPU recomendadas: no se especifican modelos concretos; se menciona una RTX 5060 de 8 GB para la prueba de la 9B.
- Cabe en GPU de consumo: la 9B en Q4_K_M (5,3 GiB) y la 14B en Q4_K_M (8,38 GiB) caben en GPUs de 8 GB con las salvedades indicadas.
- Opciones de despliegue: Ollama (`ollama run relational/Delora:14b` y `ollama run relational/Delora:9b`) y llama.cpp.
- Latencia y throughput: 60,01 tokens/s reportados para la 9B en Q4_K_M sobre RTX 5060; sin datos para la 14B.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Delora 14B | 14,77B | 40.960 | Terminos upstream de Qwen3-14B | GGUF (Q4_K_M, Q8_0, BF16), Ollama |
| Delora 9B | 9B | Hasta 256K reportados | Terminos upstream de Qwen3.5-9B | GGUF (Q4_K_M), Ollama |
| Qwen3-14B | 14B | No disponible en esta ficha | No disponible en esta ficha | Modelo base upstream |
| Qwen3.5-9B | 9B | No disponible en esta ficha | No disponible en esta ficha | Modelo base upstream |

No se dispone de datos de benchmarks comparativos publicados para Delora, por lo que no es posible establecer una comparación de rendimiento con alternativas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la información disponible.
- Riesgo de alucinación: la model card advierte explícitamente de que los modelos pueden generar salidas incorrectas y recomienda verificar los resultados importantes.
- Limitaciones de idioma: solo inglés (`en`); no se declara soporte multilingüe.
- Limitaciones de contexto: la 14B declara 40.960 tokens; la 9B reporta hasta 256K, pero el contexto práctico depende del hardware y del runtime.
- Restricciones de licencia: la licencia propia no está disponible; aplican los términos upstream de Qwen3-14B y Qwen3.5-9B, que deben revisarse antes de uso comercial.
- Ejecución en 8 GB: Q4_K_M de la 14B requiere descarga parcial a CPU o cuantización menor.
- Benchmarks: los benchmarks comparativos de la 14B están pendientes, lo que limita la evaluación objetiva de calidad.
- Modalidad: modelos solo de texto; no hay soporte de visión ni audio.

## Enlaces

- Hugging Face: https://huggingface.co/xlelords/Delora
- Web oficial: https://deloracode.app
- Ollama: https://ollama.com/relational/Delora
