# RolBolSystems/RolBol-Code-27B

## Resumen

RolBol Code 27B es un modelo de lenguaje causal de 27.781 millones de parámetros desarrollado por RolBol Systems, orientado a programación autónoma, razonamiento algorítmico y edición de código multiarchivo. Se distribuye a través de Hugging Face con licencia Apache 2.0 y pesos en formato safetensors bajo la librería transformers, con un repositorio de 62,6 GB. El modelo se presenta como el buque insignia de la compañía para ingeniería de software agéntica.

La arquitectura declarada por el autor es un transformer híbrido de Conv1D y atención lineal recurrente con compuertas (gated recurrent linear attention), una combinación poco habitual que busca reducir el coste computacional de la atención clásica en contextos largos. El contexto máximo anunciado es de 32.768 tokens y el pipeline registrado en el Hub es text-generation, aunque las etiquetas incluyen también image-text-to-text, lo que sugiere un posible soporte multimodal no documentado en la model card.

El modelo es relevante por su enfoque explícito en flujos de trabajo agénticos: uso autónomo de herramientas, depuración en terminal y refactorización multi-turno, además de una "alineación de identidad" declarada que mantiene la persona de RolBol Systems tanto en las etiquetas think como en la salida final. Con 267 descargas y 1 like en el momento de la consulta, se trata de un lanzamiento reciente (creado en noviembre de 2026) con adopción todavía muy limitada y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer híbrido Conv1D / atención lineal recurrente con compuertas (gated recurrent linear attention) |
| Parametros totales | 27.781.427.952 (27,78 B) |
| Parametros activos | no disponible (no se declara como MoE) |
| Longitud de contexto | 32.768 tokens |
| Tipos de cuantizacion | no disponible (solo se distribuyen pesos safetensors; el autor no publica variantes GGUF/AWQ/GPTQ) |
| Idiomas soportados | inglés y multilingüe (según etiquetas; sin listado de idiomas) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (librería transformers, requiere trust_remote_code=True) |

## Arquitectura y entrenamiento

El autor describe el modelo como un transformer híbrido que combina convoluciones Conv1D con atención lineal recurrente con compuertas. Este diseño se aparta del transformer denso estándar y apunta a un coste de atención lineal en la longitud de secuencia, lo que en teoría facilita el procesamiento de contextos de 32.768 tokens con menor presión de memoria que la atención cuadrática. El código de modelado requiere trust_remote_code=True, lo que implica que la implementación de la arquitectura viaja en el repositorio y no está integrada en transformers de serie.

No se han publicado datos sobre el volumen de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni las fases de alineación. La model card menciona una "alineación de identidad" verificada mediante una pregunta de identidad, pero no detalla el método. Tampoco se documentan innovaciones como decodificación especulativa ni detalles sobre el tokenizador. Toda la información técnica disponible procede de la model card del autor y de los metadatos del Hub.

## Capacidades

- Generación de código en múltiples lenguajes: Python, C++, Rust, Go, JavaScript/TypeScript, con mención explícita de React, Next.js y Node.js.
- Razonamiento algorítmico: el autor cita optimizaciones de criba de Eratóstenes, recorridos de grafos y programación dinámica.
- Codificación agéntica: uso autónomo de herramientas, depuración en terminal y refactorización multi-turno.
- Edición de código multiarchivo y razonamiento sobre arquitectura de sistemas.
- Modo de razonamiento con etiquetas think (scratchpad) separado de la salida final.
- Alineación de identidad: mantiene la persona "RolBol Code" creada por RolBol Systems en respuestas de identidad.
- Capacidades multilingües declaradas de forma genérica, sin listado de idiomas ni evaluación.
- Soporte de tool calling / function calling: no documentado explícitamente, aunque las capacidades agénticas lo presuponen.
- Capacidades de visión: la etiqueta image-text-to-text sugiere entrada de imagen, pero la model card no lo documenta; tratar como no confirmado.

## Casos de uso

- Asistente de programación en IDE: el modelo puede generar y completar funciones completas (por ejemplo, una criba de Eratóstenes optimizada) y razonar sobre su complejidad, integrándose vía transformers en extensiones de editor con contexto de 32k tokens para incluir varios archivos.
- Refactorización multiarchivo: con 32.768 tokens de contexto cabe un conjunto amplio de archivos de un módulo; el modelo puede proponer cambios coordinados entre ellos en una sola pasada.
- Agente autónomo de depuración: el autor declara soporte de uso de herramientas y terminal, lo que permite ciclos de ejecutar tests, leer errores y aplicar parches dentro de un pipeline de CI/CD.
- Generación de código full-stack: cubre React, Next.js, Node.js y Python, adecuado para prototipar aplicaciones completas o generar capas de API y componentes de interfaz.
- Resolución de problemas algorítmicos: útil en plataformas de evaluación o formación para generar soluciones de grafos, programación dinámica y optimizaciones, con el scratchpad de etiquetas think para exponer el razonamiento.
- Migración de código entre lenguajes: su cobertura de C++, Rust, Go y Python permite traducir módulos entre lenguajes manteniendo semántica, revisando el resultado con tests.
- Automatización de revisión de código: puede analizar diffs y señalar problemas de arquitectura o rendimiento dentro de la ventana de contexto, como paso previo a la revisión humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye MMLU, HumanEval, GSM8K, SWE-bench ni ninguna otra métrica cuantitativa, y no se dispone de comparaciones numéricas con modelos similares.

## Requisitos de hardware

- VRAM estimada en bfloat16: aproximadamente 55,6 GB solo para pesos (27,78 B × 2 bytes), más overhead de activaciones y caché KV; en la práctica se necesitan 60-70 GB.
- Cuantización a 8 bits: unos 28 GB de pesos; a 4 bits, unos 14 GB, aunque el autor no publica variantes cuantizadas y habría que generarlas.
- GPU recomendadas: A100 80 GB o H100 80 GB para bfloat16 sin particionado; dos A100 40 GB o dos RTX 4090 (24 GB) con tensor parallelism para bfloat16.
- GPU de consumo: no cabe en una sola RTX 4090 en bfloat16; sí cabría en 4 bits (aproximadamente 14 GB) en una RTX 4090 o 3090 si se genera la cuantización.
- Despliegue: transformers con device_map="auto" y trust_remote_code=True es la vía documentada. vLLM, TGI, llama.cpp u Ollama no están confirmados: la arquitectura híbrida personalizada y el requisito de código remoto complican el soporte en estos motores sin trabajo de integración.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Benchmark | Disponibilidad |
|---|---|---|---|---|---|
| RolBol Code 27B | 27,78 B | 32.768 | Apache 2.0 | no publicado | Hugging Face, transformers con trust_remote_code |
| Qwen2.5-Coder-32B | 32,5 B | 131.072 | Apache 2.0 | SWE-bench, HumanEval publicados | Hugging Face, GGUF, vLLM, Ollama |
| DeepSeek-Coder-V2-Lite | 15,7 B (2,4 B activos, MoE) | 128.000 | DeepSeek License | HumanEval, MBPP publicados | Hugging Face, vLLM, GGUF |
| Codestral-22B | 22 B | 32.000 | MNPL (no comercial) | HumanEval, MBPP publicados | Hugging Face, API Mistral |

La comparativa se basa en características generales de esos modelos; no se dispone de datos de rendimiento de RolBol Code 27B para contrastar. Frente a ellos, RolBol ofrece una licencia permisiva y un contexto menor, pero carece de benchmarks, de ecosistema de cuantizaciones y de soporte en motores de inferencia ampliamente usados.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicados: no hay evidencia cuantitativa de calidad en código, razonamiento o matemáticas.
- Adopción mínima (267 descargas, 1 like) y autor poco conocido; no hay validación independiente de las capacidades declaradas.
- Requiere trust_remote_code=True, lo que implica ejecutar código del autor; revisar el modelado antes de usarlo en producción.
- Arquitectura híbrida personalizada: probable falta de soporte en vLLM, TGI, llama.cpp u Ollama, lo que limita el despliegue escalable.
- Contexto de 32.768 tokens, inferior al de alternativas de código actuales (128k o más).
- Idiomas: solo inglés y "multilingüe" sin listado; el castellano no está confirmado ni evaluado.
- Riesgo de alucinación en APIs, librerías y firmas de funciones, habitual en modelos de código sin benchmarks que lo cuantifiquen.
- La "alineación de identidad" puede rigidizar las respuestas de identidad y desviar respuestas ante preguntas meta; conviene probarlo.
- El soporte de visión (etiqueta image-text-to-text) no está documentado ni verificado.
- La licencia Apache 2.0 permite uso comercial, pero al no haber evaluación de sesgos ni de seguridad, el despliegue en producción exige pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RolBolSystems/RolBol-Code-27B
- Licencia Apache 2.0: https://opensource.org/licenses/Apache-2.0
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la información proporcionada.
