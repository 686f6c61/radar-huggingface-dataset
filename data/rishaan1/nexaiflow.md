# Rishaan1/nexaiflow

## Resumen

nexAI Version 0.4 es un modelo de lenguaje experimental desarrollado por Rishaan1 bajo el paraguas del proyecto de investigación Nexora. Su propósito es muy concreto: transformar instrucciones en texto a diagramas de flujo estructurados en sintaxis Mermaid. No es un modelo de propósito general, sino una herramienta especializada entrenada desde cero, sin partir de pesos preentrenados de terceros.

Arquitectura y escala son modestas: un transformer de estilo GPT-2 con 6 capas, 4 cabezas de atención y 5.063.168 parámetros totales, según los datos reales de los safetensors. Emplea un tokenizador propio con un vocabulario de solo 754 tokens y una ventana de contexto de 512 tokens. El entrenamiento se realizó sobre 23.480 ejemplos repartidos en cuatro sesiones.

Es relevante ahora como ejemplo de modelo de dominio muy estrecho entrenado íntegramente desde cero y publicado con licencia Apache 2.0, útil para experimentación educativa sobre generación de diagramas. Su estado es de vista previa de investigación experimental: el propio autor advierte de errores ortográficos, etiquetas incorrectas y diagramas incompletos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer estilo GPT-2 (decoder-only) |
| Parametros totales | 5.063.168 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan variantes GGUF ni cuantizaciones) |
| Idiomas soportados | en (inglés) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |
| Capas del transformer | 6 |
| Cabezas de atencion | 4 |
| Vocabulario del tokenizador | 754 tokens (tokenizador propio) |
| Ejemplos de entrenamiento | 23.480 |
| Sesiones de entrenamiento | 4 |
| Version | 0.4 |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo GPT-2 con 6 capas y 4 cabezas de atención, configurada para generación de texto autorregresiva. Emplea un tokenizador propio de vocabulario reducido (754 tokens), lo que sugiere un diseño orientado a un vocabulario de dominio específico para instrucciones y sintaxis Mermaid más que a cobertura léxica general. El entrenamiento se realizó desde cero, sin reutilizar pesos preentrenados, sobre 23.480 ejemplos y a lo largo de cuatro sesiones de entrenamiento.

La información disponible no detalla la composición exacta del dataset, el número de tokens procesados ni si se aplicaron técnicas de alineación como RLHF o DPO. La evolución de versiones documentada (0.0 inicialización, 0.1 primer diagrama correcto, 0.2 mejora en seguimiento de instrucciones, 0.3 con 63,33 % de precisión en el benchmark de desarrollo y 0.4 con 80 %) indica un proceso iterativo de entrenamiento incremental. No se documentan innovaciones técnicas como decodificación especulativa o atención lineal.

## Capacidades

- Generación de diagramas de flujo secuenciales en sintaxis Mermaid a partir de instrucciones en texto.
- Seguimiento de instrucciones básicas en inglés para la construcción de etapas de un flujo.
- Entrenamiento desde cero con tokenizador propio, orientado a un vocabulario de dominio específico.
- Generación de texto autorregresiva estándar mediante la librería transformers.
- Compatibilidad con text-generation-inference y endpoints según las etiquetas del repositorio.
- No se documenta soporte de tool calling ni de function calling.
- No se documenta soporte de agentes ni de razonamiento multi-paso.
- Capacidades multilingües limitadas al inglés; no se declaran otros idiomas.
- No se documentan capacidades de visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Generación de diagramas de flujo educativos: el modelo convierte una secuencia de pasos descrita en inglés en un diagrama Mermaid, útil para material docente de introducción a la programación o a procesos.
- Prototipado rápido de documentación técnica: a partir de una descripción textual de un proceso secuencial, se obtiene un bloque Mermaid que puede pegarse en Markdown para revisión manual posterior.
- Experimentación académica sobre modelos de dominio estrecho: sirve como caso de estudio de un transformer pequeño entrenado desde cero con tokenizador propio y dataset reducido.
- Generación de diagramas de procesos simples en herramientas que consumen Mermaid: el modelo puede integrarse en un pipeline que reciba la instrucción y renderice el resultado, con verificación humana obligatoria.
- Docencia sobre arquitecturas GPT-2: sus 6 capas y 5 millones de parámetros permiten inspeccionar el modelo completo en entornos con recursos limitados.
- Pruebas de integración con transformers y text-generation-inference: útil para validar pipelines de despliegue con modelos de muy bajo coste computacional antes de pasar a modelos mayores.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card, sobre un benchmark de desarrollo de 30 preguntas no verificado de forma independiente:

| Capacidad | Precision |
|---|---:|
| Etiquetas familiares | 80 % |
| Etiquetas en inglés no familiares | 60 % |
| Etiquetas artificiales | 100 % |
| Global | 80 % |

Evolución entre versiones: la versión 0.3 alcanzó un 63,33 % de precisión en el mismo benchmark de desarrollo y la 0.4 un 80 %. No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precisión completa, dado que el modelo tiene 5,06 millones de parámetros (unos 20 MB en fp32 y unos 10 MB en fp16).
- GPU recomendadas: cualquier GPU consumer moderna es sobrada; el modelo cabe en CPU sin dificultad.
- Cabe en cualquier GPU consumer (RTX 3060, RTX 4090, GTX 1650 e inferiores) e incluso en entornos sin GPU.
- Opciones de despliegue: transformers (librería declarada), text-generation-inference y endpoints compatibles según las etiquetas del repositorio. No se documentan pesos GGUF para llama.cpp ni Ollama.
- Latencia y throughput: no disponibles en la información proporcionada; por el tamaño del modelo se espera latencia muy baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables de la misma categoría (generación de diagramas Mermaid desde texto) en la información proporcionada. Como referencia de escala, se compara con modelos pequeños de propósito general:

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| nexAI 0.4 | 5,06 M | 512 | Apache 2.0 | Diagramas Mermaid |
| GPT-2 small | 124 M | 1024 | MIT | Texto general |
| DistilGPT-2 | 82 M | 1024 | Apache 2.0 | Texto general |

Los datos de rendimiento de los modelos de referencia no están disponibles en la información proporcionada; la comparación se limita a escala, contexto y licencia.

## Limitaciones y advertencias

- Modelo experimental en vista previa de investigación: puede producir errores ortográficos, etiquetas incorrectas, etapas repetidas y diagramas incompletos.
- Soporta principalmente diagramas de flujo secuenciales; la ramificación avanzada, las rutas de decisión y los procesos circulares están en desarrollo.
- Conocimiento científico y capacidades conversacionales limitados o inexistentes.
- Benchmark de solo 30 preguntas y no verificado de forma independiente; la cifra del 80 % debe tomarse con cautela.
- Ventana de contexto de 512 tokens, insuficiente para instrucciones largas o diagramas extensos.
- Solo inglés; no se declara soporte de otros idiomas.
- Riesgo de alucinación en etiquetas y pasos no presentes en la instrucción original.
- Todo el contenido generado debe verificarse antes de su uso educativo, según advierte el propio autor.
- Licencia Apache 2.0: permite uso comercial, pero el estado experimental y la falta de validación independiente desaconsejan su uso en producción sin supervisión.

## Enlaces

- Hugging Face: https://huggingface.co/Rishaan1/nexaiflow
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
