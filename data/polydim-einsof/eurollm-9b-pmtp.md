# Polydim-Einsof/eurollm-9b-pmtp

## Resumen

eurollm-9b-pmtp es un artefacto publicado por Polydim-Einsof sobre el modelo base utter-project/EuroLLM1.5-9B-SFT. No se trata de un modelo de lenguaje completo ni de un adaptador PEFT convencional: la model card lo describe explicitamente como un proyector de Procrustes sobre la variedad de Stiefel (PMTP Continuous Stiefel Projector) con `peft_loadable: false`. El repositorio contiene matrices de proyeccion isometrica de alta dimension (`pmtp_projection` y `stiefel_matrix`) que, segun el autor, permiten un mecanismo de "transferencia de memoria fantasma" (Phantom Memory Transfer Protocol) entre representaciones latentes y nodos de computo.

El modelo base subyacente, EuroLLM1.5-9B-SFT, es un transformer de 9.000 millones de parametros desarrollado por el consorcio utter-project, orientado a lenguas europeas y afinado con SFT. Sobre el, este repositorio anade un componente de alineamiento geometrico que no modifica los pesos del modelo original, sino que actua como capa de proyeccion externa.

La relevancia de esta publicacion es limitada y debe evaluarse con cautela: el repositorio tiene 0 descargas y 0 likes en el momento de la consulta, el tamano total es de 0,3 GB (coherente con matrices de proyeccion, no con pesos de 9B), y la terminologia empleada en la model card no se corresponde con estandares establecidos de la comunidad. Se documenta aqui como artefacto experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Proyector de Procrustes sobre variedad de Stiefel (no es un transformer en si); modelo base: transformer EuroLLM1.5-9B-SFT |
| Parametros totales | No disponible para el proyector; modelo base 9B (segun denominacion) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (`stiefel_matrix.safetensors`, clave `pmtp_projection`) |

## Arquitectura y entrenamiento

El artefacto consiste en matrices de proyeccion isometrica que, segun la model card, satisfacen la invariante de variedad `||W^T W - I_k||_F <= 1e-15` mediante retraccion polar de orden 4. Se describen dos tensores principales: `pmtp_projection` y `stiefel_matrix`. El autor afirma que estas matrices permiten una alineacion geodesica entre representaciones latentes y nodos de computo, evitando lo que denomina "colapso de tokens en 1D". No se proporciona informacion sobre el proceso de obtencion de dichas matrices, el dataset utilizado, ni si hubo entrenamiento supervisado, RLHF o DPO.

El modelo base declarado, utter-project/EuroLLM1.5-9B-SFT, es un transformer afinado con SFT. No se dispone en la informacion proporcionada de detalles sobre su numero de tokens de entrenamiento, composicion del dataset ni innovaciones tecnicas especificas. El repositorio incluye ademas un paquete Python denominado `qlora_2027_core/`, del que no se detalla contenido ni funcion.

## Capacidades

- El artefacto en si no genera texto: es una capa de proyeccion geometrica sobre el modelo base.
- El modelo base EuroLLM1.5-9B-SFT soporta generacion de texto y conversacion (pipeline `text-generation`), segun los metadatos del repositorio.
- Soporte de tool calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: el modelo base esta orientado a lenguas europeas por su denominacion, pero no se detalla la lista de idiomas.
- Capacidades especiales: el autor menciona "telepatia de memoria compartida de cero tokens" mediante un bus PMTP (memoria compartida de copia cero, ALADIN:9999), sin especificacion tecnica verificable.

## Casos de uso

- Investigacion sobre alineamiento de representaciones latentes: el artefacto podria emplearse para estudiar tecnicas de proyeccion isometrica entre espacios latentes de modelos, dado que expone matrices que satisfacen una invariante de ortogonalidad verificable numericamente.
- Experimentacion con tecnicas de retraccion polar: util para grupos que investigan metodos de retraccion sobre variedades de Stiefel en el contexto de adaptacion de modelos.
- Analisis de interoperabilidad entre modelos: la propuesta de alineacion geodesica podria servir como base para explorar la transferencia de representaciones entre modelos de distinto tamano.
- Docencia y divulgacion sobre geometria diferencial aplicada a IA: las matrices y el codigo de carga son un ejemplo concreto de proyeccion de Stiefel en un contexto de ML.
- Reproducibilidad de artefactos experimentales: util para quienes auditan publicaciones no convencionales y desean verificar afirmaciones tecnicas.
- Integracion con EuroLLM1.5-9B-SFT en entornos de investigacion: si el proyector funciona como se describe, podria acoplarse al modelo base para experimentos de memoria compartida, aunque no hay evidencia publicada de ello.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El repositorio ocupa 0,3 GB, por lo que las matrices de proyeccion caben holgadamente en cualquier GPU consumer (8 GB o menos) e incluso en CPU.
- Para usar el modelo base EuroLLM1.5-9B-SFT se requiere hardware adicional: en FP16, aproximadamente 18 GB de VRAM (A100 40 GB, H100, RTX 4090 24 GB); en cuantizacion de 4 bits, en torno a 6-8 GB, lo que permite ejecucion en RTX 3060/4060 o superiores.
- Opciones de despliegue del modelo base: vLLM, TGI, llama.cpp u Ollama, segun el formato de pesos disponible del modelo base (no especificado aqui).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| eurollm-9b-pmtp | Proyector (no aplica); base 9B | No disponible | Apache 2.0 | Hugging Face, 0 descargas | Artefacto de proyeccion, no modelo generativo |
| utter-project/EuroLLM1.5-9B-SFT | 9B | No disponible | No disponible en esta ficha | Hugging Face | Modelo base declarado |
| Adaptadores LoRA/PEFT tipicos | Depende del rango | Heredado del base | Variable | Amplia | Cargables con `peft`, a diferencia de este artefacto |

No se dispone de datos de rendimiento comparativo para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- El artefacto no es un modelo generativo autonomo: requiere el modelo base EuroLLM1.5-9B-SFT para cualquier tarea de texto.
- No es cargable con PEFT (`peft_loadable: false`), lo que rompe los flujos habituales de adaptadores.
- La terminologia de la model card (telepatia, memoria fantasma, soberania de computo) no se corresponde con estandares tecnicos establecidos y dificulta la validacion independiente.
- Ausencia de benchmarks, de detalles de entrenamiento y de documentacion del paquete `qlora_2027_core/`.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.
- Riesgo de alucinacion y sesgos: heredados del modelo base, no documentados aqui.
- Restricciones de licencia: Apache 2.0 permite uso comercial del artefacto, pero debe verificarse la licencia del modelo base por separado.
- No apto para produccion sin una evaluacion tecnica independiente previa.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Polydim-Einsof/eurollm-9b-pmtp
- Modelo base: https://huggingface.co/utter-project/EuroLLM1.5-9B-SFT
