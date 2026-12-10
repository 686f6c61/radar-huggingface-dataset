# Xylolabs/granite-4.2-8b-GGUF

## Resumen

Xylolabs/granite-4.2-8b-GGUF es un conjunto de cuantizaciones GGUF del modelo base ibm-granite/granite-4.2-8b, publicado por Xylolabs para su uso con llama.cpp y otros runtimes compatibles con el formato GGUF. El modelo base es un transformer denso de IBM con 8.791.592.960 parámetros (aproximadamente 8,8 mil millones), orientado a generación de texto y conversación. Esta ficha describe la distribución cuantizada, que es lo que el usuario descarga realmente desde el repositorio.

El repositorio ofrece una escalera de cuantizaciones que va desde Q2_K (3,41 GB) hasta Q8_0 (9,35 GB), pasando por variantes K-quant e I-quant, todas calibradas con imatrix. La calibración con imatrix es relevante porque mejora la fidelidad de las cuantizaciones de baja precisión respecto a una cuantización estándar, y el autor publica métricas de divergencia KL y de coincidencia top-1 frente a la referencia BF16, lo que permite elegir el nivel de cuantización con datos objetivos en lugar de a ciegas.

La relevancia actual del artefacto es práctica: permite ejecutar un modelo de 8,8B en hardware de consumo (una RTX 4090 o 3090 de 24 GB puede alojar la variante Q8_0 con 32K de contexto según la tabla del autor) sin renunciar a una licencia Apache 2.0, lo que facilita su integración en productos comerciales. La información disponible no incluye detalles sobre la arquitectura interna, el dataset de entrenamiento ni los idiomas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base transformer denso; no se detalla en la informacion) |
| Parametros totales | 8.791.592.960 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32K (segun la tabla de hardware del autor) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, IQ4_XS, IQ4_NL (Xylolabs), Q4_K_S, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (safetensors en el modelo base) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base ibm-granite/granite-4.2-8b en la información proporcionada: no se detalla si es un transformer denso estándar, qué tipo de atención emplea ni si incorpora innovaciones como decodificación especulativa o atención lineal. El dato verificable es el recuento de parámetros (8.791.592.960) y que se trata de un modelo denso, no de una mezcla de expertos. Tampoco se especifican el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO.

Lo que sí está documentado es el proceso de cuantización de Xylolabs: las cuantizaciones están calibradas con imatrix y evaluadas frente a una referencia BF16 en GGUF mediante divergencia KL media y coincidencia top-1, tanto en WikiText-2 como en un corpus de prosa reservado (held-out). Esta metodología de evaluación es la innovación destacable del repositorio, ya que permite cuantificar la pérdida de fidelidad de cada nivel de compresión.

## Capacidades

- Generación de texto y conversación: el pipeline declarado es text-generation y el tag conversacional está presente.
- Compatibilidad con llama.cpp y endpoints compatibles (tag endpoints_compatible).
- No se documentan en la información disponible capacidades de razonamiento explícito, código, matemáticas, visión, audio ni modo thinking.
- No se documenta soporte de tool calling o function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponibles.

## Casos de uso

- Despliegue local en estación de trabajo: usar la variante Q4_K_M (5,35 GB) con llama.cpp en una GPU de 24 GB permite ejecutar el modelo con contexto amplio y un equilibrio razonable entre tamaño y fidelidad (89,21 % de coincidencia top-1 en WikiText-2).
- Prototipado de asistentes conversacionales: el tag conversacional y el pipeline text-generation permiten montar un chatbot multi-turno local sin depender de APIs externas, útil para pruebas de concepto con datos sensibles que no deben salir de la infraestructura.
- Generación de texto por lotes en CPU o GPU modesta: la variante Q2_K (3,41 GB) o Q3_K_M (4,35 GB) permite ejecutar el modelo en equipos con poca VRAM, aceptando la pérdida de fidelidad documentada (72,28 % y 82,00 % de top-1 respectivamente) para tareas de baja exigencia como clasificación o resumen aproximado.
- Evaluación comparativa de cuantizaciones: las métricas KL y top-1 publicadas permiten a un equipo de investigación medir el impacto de la cuantización en su propio dominio antes de comprometerse con un nivel concreto.
- Integración en pipelines con llama.cpp: el formato GGUF y el tag endpoints_compatible facilitan servir el modelo detrás de una API compatible con OpenAI mediante herramientas como llama-server.
- Distribución en entornos con licencia permisiva: al ser Apache 2.0, el artefacto puede incorporarse a productos comerciales sin las restricciones de licencias copyleft o de uso limitado.
- Ejecución en Apple Silicon: la tabla del autor indica que un Mac Studio M5 Max con 128 GB puede ejecutar Q8_0 con 32K de contexto, lo que habilita desarrollo local en macOS sin GPU dedicada.

## Benchmarks y rendimiento

El autor publica métricas de fidelidad de cuantización (no benchmarks de tareas como MMLU o HumanEval). Se reproducen a continuación:

| Cuantizacion | Tamano | KL WikiText-2 | Top-1 WikiText-2 | KL held-out | Top-1 held-out |
|---|---:|---:|---:|---:|---:|
| Q2_K | 3,41 GB | 0,528974 | 72,28 % | 0,646606 | 68,00 % |
| Q3_K_M | 4,35 GB | 0,248784 | 82,00 % | 0,238110 | 81,22 % |
| IQ4_XS | 4,82 GB | 0,119851 | 87,97 % | 0,097859 | 87,69 % |
| Q4_K_S | 5,09 GB | 0,111676 | 88,14 % | 0,090314 | 88,72 % |
| Q4_K_M | 5,35 GB | 0,097330 | 89,21 % | 0,073322 | 89,34 % |
| Q5_K_M | 6,25 GB | 0,050171 | 92,88 % | 0,031393 | 93,10 % |
| Q6_K | 7,22 GB | 0,023382 | 95,43 % | 0,013117 | 95,47 % |
| Q8_0 | 9,35 GB | 0,011274 | 97,44 % | 0,003813 | 97,56 % |
| IQ4_NL (Xylolabs) | 5,077 GB | no disponible | no disponible | no disponible | no disponible |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: desde aproximadamente 3,4 GB (Q2_K) hasta 9,4 GB (Q8_0) solo para los pesos; hay que sumar la memoria para el contexto KV, que crece con la ventana utilizada.
- GPU recomendadas por el autor: RTX 4090, RTX 3090, RTX 5090, RTX 6000 Ada, H100 y RTX PRO 6000, todas con Q8_0 y contexto de 32K.
- Cabe en GPU de consumo: sí. Una RTX 4090 o 3090 de 24 GB ejecuta Q8_0 con 32K de contexto según la tabla del autor; variantes menores como Q4_K_M (5,35 GB) dejan margen amplio para contexto y otros procesos.
- Apple Silicon: Mac Studio M5 Max con 128 GB ejecuta Q8_0 a 32K de contexto.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y cualquier runtime compatible con GGUF; el tag endpoints_compatible sugiere compatibilidad con servidores de endpoints.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato / licencia | Notas |
|---|---|---|---|---|
| Xylolabs/granite-4.2-8b-GGUF | 8,79B | 32K | GGUF, Apache 2.0 | Cuantizaciones calibradas con imatrix y evaluadas con KL/top-1 |
| ibm-granite/granite-4.2-8b (base) | 8,79B | no disponible | safetensors, Apache 2.0 | Modelo original sin cuantizar |
| Otras cuantizaciones GGUF del mismo base | 8,79B | 32K | GGUF, Apache 2.0 | No se dispone de datos comparativos en la información |

No se dispone de información sobre modelos alternativos de otros desarrolladores con los que comparar parámetros, contexto y rendimiento de forma rigurosa.

## Limitaciones y advertencias

- La información sobre el modelo base es muy escasa: no se documentan idiomas, sesgos, dataset de entrenamiento ni alineación, por lo que no es posible evaluar riesgos de sesgo con datos.
- Riesgo de alucinación: inherente a los modelos generativos; no hay evaluación específica publicada en la información disponible.
- Las cuantizaciones de baja precisión (Q2_K, Q3_K_M) muestran una degradación notable: 72,28 % y 82,00 % de coincidencia top-1 en WikiText-2, lo que puede traducirse en respuestas menos fieles en producción.
- La variante IQ4_NL de Xylolabs figura como "pending" en la model card y no tiene métricas de fidelidad publicadas.
- La longitud de contexto de 32K aparece en la tabla de hardware del autor, no en una especificación formal del modelo base; conviene verificarla contra la model card de ibm-granite/granite-4.2-8b antes de confiar en ella.
- Licencia Apache 2.0: permisiva para uso comercial, pero debe conservarse el aviso de licencia y atribución correspondiente.
- El repositorio tiene 0 likes y unas 4.990 descargas en la fecha de consulta; es un artefacto de un tercero, no una publicación oficial de IBM, por lo que la trazabilidad del proceso de cuantización depende de la documentación del autor.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/granite-4.2-8b-GGUF
- Modelo base: https://huggingface.co/ibm-granite/granite-4.2-8b
- Repositorio del autor (referenciado en la model card): https://github.com/XylolabsInc/tensix-bfp-gptq
