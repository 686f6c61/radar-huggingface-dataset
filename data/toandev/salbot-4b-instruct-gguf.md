# toandev/SalBot-4B-Instruct-GGUF

## Resumen

SalBot-4B-Instruct-GGUF es la versión cuantizada en formato GGUF del modelo SalBot-4B-Instruct, publicado por el usuario toandev en Hugging Face. Se trata de un modelo de generación de texto conversacional de aproximadamente 4.022 millones de parámetros, derivado por cuantización del modelo base del mismo autor y empaquetado específicamente para su ejecución en llama.cpp y entornos compatibles con GGUF.

El modelo está orientado a despliegue local en equipos personales, tal como indica la model card, e incluye tres variantes de cuantización: Q4_K_M, Q5_K_M y Q8_0. Soporta los idiomas vietnamita (vi) e inglés (en), y se distribuye bajo licencia Apache 2.0, lo que facilita su uso comercial y su integración en aplicaciones.

Su relevancia actual radica en que ofrece una alternativa ligera y de código abierto para inferencia local de un modelo conversacional de 4B, con compatibilidad declarada con endpoints y con el ecosistema llama.cpp, lo que reduce la barrera de entrada para desarrolladores que quieren desplegar un asistente conversacional sin depender de infraestructura en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base: toandev/SalBot-4B-Instruct) |
| Parametros totales | 4.022.468.096 (aprox. 4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q4_K_M, Q5_K_M, Q8_0 |
| Idiomas soportados | vietnamita (vi), ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

No se ha publicado información detallada sobre la arquitectura interna del modelo en la información disponible. Los metadatos indican que es un modelo de 4.022 millones de parámetros y que deriva del modelo base toandev/SalBot-4B-Instruct mediante cuantización (relación `quantized`). No se especifica si emplea un transformer estándar, atención lineal u otra variante, ni se detallan los datos de entrenamiento, el número de tokens, la composición del dataset o si se aplicaron técnicas de alineación como RLHF o DPO.

La única innovación técnica documentada es la disponibilidad de tres niveles de cuantización GGUF (Q4_K_M, Q5_K_M y Q8_0), pensados para equilibrar tamaño en disco y calidad de inferencia en equipos personales. El repositorio ocupa 9,7 GB, lo que corresponde al conjunto de las tres variantes publicadas.

## Capacidades

- Generación de texto conversacional en vietnamita e inglés.
- Pipeline declarado de text-generation, orientado a diálogo multi-turno.
- Compatibilidad con llama.cpp y con endpoints compatibles (tag `endpoints_compatible`).
- Ejecución local en equipos personales mediante cuantización GGUF.
- No se documentan capacidades de visión, audio, tool calling, function calling, agentes ni modo de razonamiento explícito en la información disponible.
- No se documenta soporte multilingüe más allá de vietnamita e inglés.

## Casos de uso

- Asistente conversacional local en vietnamita: el modelo puede desplegarse con llama.cpp u Ollama en un portátil o estación de trabajo para mantener conversaciones en vietnamita sin conexión a servicios en la nube, aprovechando la cuantización Q4_K_M para reducir el consumo de memoria.
- Chatbot de atención al cliente en inglés y vietnamita: integrable mediante endpoints compatibles en una API interna que gestione consultas frecuentes de usuarios bilingües, con la ventaja de la licencia Apache 2.0 para uso comercial.
- Prototipado rápido de aplicaciones de texto: los desarrolladores pueden cargar la variante Q8_0 para evaluar la calidad del modelo base antes de decidir un despliegue mayor, y cambiar a Q4_K_M o Q5_K_M según las restricciones de hardware.
- Generación de texto en entornos con recursos limitados: al ser un modelo de 4B cuantizado, es adecuado para dispositivos con GPU consumer o incluso CPU, permitiendo generar borradores de correos, resúmenes o respuestas en inglés y vietnamita.
- Educación e investigación sobre cuantización: el repositorio sirve como ejemplo práctico de cómo se publican tres variantes GGUF de un mismo modelo base y cómo comparar su calidad y tamaño en un mismo entorno de llama.cpp.
- Despliegue en pipelines de CI/CD para pruebas de regresión conversacional: al ser ligero y de código abierto, puede ejecutarse en runners para validar respuestas de un asistente antes de publicar cambios en producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; para un modelo de 4B en GGUF, las variantes Q4_K_M, Q5_K_M y Q8_0 suelen requerir aproximadamente entre 2,5 y 5 GB de memoria, pero este dato no está confirmado en la información proporcionada.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU consumer: no confirmada en la información; el formato GGUF y la librería llama.cpp permiten inferencia en CPU y GPU, pero no se detallan modelos concretos.
- Opciones de despliegue: llama.cpp (librería declarada), entornos compatibles con GGUF y endpoints compatibles (tag `endpoints_compatible`). No se mencionan vLLM, TGI ni Ollama de forma explícita.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de benchmarks ni de especificaciones detalladas de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa rigurosa con alternativas de la misma categoría.

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| SalBot-4B-Instruct-GGUF | 4.022.468.096 | no disponible | Apache 2.0 | GGUF | Cuantizaciones Q4_K_M, Q5_K_M, Q8_0; vi, en |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se documentan sesgos conocidos ni evaluaciones de seguridad en la información disponible.
- Riesgo de alucinación: no cuantificado; al ser un modelo de 4B sin benchmarks publicados, se recomienda validar sus respuestas en aplicaciones críticas.
- Limitaciones de idioma: solo se declaran vietnamita e inglés; el rendimiento en castellano u otros idiomas no está garantizado.
- Longitud de contexto no disponible, lo que impide planificar aplicaciones que dependan de ventanas largas.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero se recomienda revisar las obligaciones de atribución y distribución del modelo base.
- Caveat para producción: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y la model card es mínima (una sola frase en vietnamita), por lo que la madurez y el soporte del modelo no están contrastados.
- No se documentan capacidades de tool calling, agentes ni visión, lo que limita su uso en flujos que requieran esas funciones.

## Enlaces

- Hugging Face: https://huggingface.co/toandev/SalBot-4B-Instruct-GGUF
- Modelo base: https://huggingface.co/toandev/SalBot-4B-Instruct
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
