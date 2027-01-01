# Xylolabs/Qwen3-4B-Uncensored-EXL3-3.0bpw

## Resumen

Qwen3-4B-Uncensored-EXL3-3.0bpw es una version cuantizada a 3 bits del modelo Qwen3-4B de Alibaba Qwen, publicada por Xylolabs mediante la libreria exllamav3 y el formato EXL3. Se trata de un derivado "uncensored", es decir, un ajuste que elimina o reduce los mecanismos de rechazo de contenido del modelo base, orientado a generacion de texto y conversacion sin las restricciones tipicas de alineamiento.

El modelo parte de un transformer denso de 4B parametros con contexto largo (Qwen3-4B declara 32K tokens nativos y soporte de hasta 128K con YaRN, aunque en este derivado cuantizado no se confirman esos valores) y lo comprime a un peso de aproximadamente 1,2 miles de millones de parametros almacenados en el repo (metadatos del Hub), reduciendo el tamano del repositorio a 2,4 GB. Esto permite ejecutarlo en GPUs de consumo con cuantizacion de 3 bits, manteniendo una huella de VRAM muy baja.

Su relevancia radica en que combina un modelo base reciente y competente en razonamiento y codigo con una cuantizacion agresiva EXL3 optimizada para inferencia rapida en GPUs modernas, ademas de ofrecer una variante sin filtros de contenido para casos de uso en investigacion y aplicaciones donde se requiere menor censura. El acceso al repositorio esta restringido (gated) y requiere aceptar las condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base Qwen3-4B), cuantizado en formato EXL3 de exllamav3 |
| Parametros totales | Modelo base: 4B; pesos almacenados en el repo: 1.218.476.416 (~1,2B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible especificamente para este derivado (el base Qwen3-4B declara 32K nativos / hasta 128K con YaRN) |
| Tipos de cuantizacion | EXL3 a 3,0 bits por peso (bpw) |
| Idiomas soportados | No disponibles en la ficha; el base Qwen3-4B es multilingue (mas de 100 idiomas) |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (formato EXL3, libreria exllamav3) |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen3-4B: un transformer denso con atencion por cabezas agrupadas (GQA), atencion causal estandar y un modo de pensamiento (etiquetas think) que permite razonamiento explicito antes de la respuesta. El ajuste "uncensored" implica un proceso de fine-tuning sobre el modelo base orientado a reducir los rechazos de contenido, aunque no se detalla el dataset ni la metodologia empleada.

La cuantizacion EXL3 3.0bpw aplica esquemas de cuantizacion de bajo bit (3 bits por peso) con tecnicas de cuantizacion ponderal optimizadas para exllamav3, disenadas para maximizar la fidelidad respecto al modelo original manteniendo un tamano reducido. Se desconoce el numero de tokens de entrenamiento del ajuste o si se emplearon tecnicas de RLHF/DPO adicionales en el derivado.

## Capacidades

- Generacion de texto y conversacion multi-turno.
- Razonamiento explicito mediante modo de pensamiento (etiquetas think) heredado de Qwen3.
- Generacion de codigo y matematicas, con capacidad de razonamiento paso a paso.
- Soporte de function calling / tool calling (heredado del modelo base Qwen3).
- Capacidad de agentes y razonamiento multi-paso.
- Multilingue (el base Qwen3-4B soporta mas de 100 idiomas; no se confirma en este derivado).
- Contenido sin censura (menor tasa de rechazo por politicas de contenido) gracias al ajuste "uncensored".

## Casos de uso

- Investigacion sobre seguridad y alineamiento: permite estudiar el comportamiento de modelos sin censura para analizar sesgos, riesgos y eficacia de los filtros de contenido en entornos controlados.
- Generacion creativa sin restricciones: escritura de ficcion, narrativa o guiones donde se requiere libertad de expresion sin rechazos automaticos por contenido sensible.
- Asistentes conversacionales especializados en nichos que exigen tono directo y sin filtros, como roleplay o simulacion de personajes.
- Prototipado rapido en GPU de consumo: inferencia local con 3 bits permite iterar sobre aplicaciones de generacion de texto en horas sin necesidad de infraestructura cloud.
- Generacion de codigo asistida: con tool calling y razonamiento explicito, puede integrarse en pipelines de desarrollo local para autocompletar, explicar o refactorizar fragmentos de codigo.
- Analisis de contenido sensible o controvertido: evaluacion de textos, moderacion interna o analisis de discurso donde un modelo censurado tipicamente rechaza la tarea.
- Despliegue de bajo consumo en entornos edge o sin conexion: el peso cuantizado (~2,4 GB) cabe en GPUs de 8 GB o incluso en memoria compartida, adecuado para demos locales o entornos aislados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: con 3,0 bpw y 1.218.476.416 parametros almacenados, el peso ocupa aproximadamente 2,4 GB, por lo que se recomienda al menos 4-6 GB de VRAM para inferencia con KV cache de contexto corto-medio.
- GPU recomendadas: RTX 4070, RTX 4080, RTX 4090 (8-24 GB) para inferencia rapida; A10, A100 o H100 si se necesita mayor contexto o throughput.
- Cabe en GPUs de consumo: si, en RTX 3060 de 12 GB, RTX 4060 Ti de 8/16 GB y modelos similares con 8 GB o mas.
- Opciones de despliegue: exllamav3 (libreria nativa del formato), vLLM (si soporta EXL3; verificarlo), llama.cpp/Ollama mediante conversion (no confirmado para EXL3 directamente), TGI no confirmado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3-4B-Uncensored-EXL3-3.0bpw | Base 4B, 3,0 bpw (repo 1,2B) | No disponible (base 32K/128K) | No disponible | Apache-2.0 | Gated |
| Qwen/Qwen3-4B | 4B | 32K nativo / 128K YaRN | No disponible en esta ficha | Apache-2.0 | Publico |
| Otros derivados uncensored de Qwen3-4B (p. ej. GGUF 3 bpw) | 4B | Igual al base | No disponible | Apache-2.0 (segun derivado) | Variable |
| Modelos de tamano similar (Llama 3.2 3B, Gemma 3 4B) | 3-4B | 8K-128K (variable) | No disponible | Llama 3.2 / Gemma (no comercial o con restricciones) | Publico |

## Limitaciones y advertencias

- Al ser una variante "uncensored", el modelo puede generar contenido sensible, ofensivo o peligroso sin rechazo; no apto para despliegues en produccion orientados a usuarios finales sin capas adicionales de moderacion.
- Riesgo de alucinacion: al estar cuantizado a 3 bits, la perdida de precision respecto al modelo base puede aumentar errores factuales y degradar el razonamiento, especialmente en tareas complejas.
- Longitud de contexto: no se confirma el contexto real tras la cuantizacion; ademas, el contexto efectivo puede verse limitado por memoria disponible.
- Idiomas: aunque el base es multilingue, no se enuncia la cobertura del derivado; el rendimiento puede degradarse en idiomas poco representados.
- Licencia Apache-2.0 permite uso comercial, pero la ausencia de filtros de contenido traslada la responsabilidad legal y de moderacion al desplegador.
- Acceso restringido (gated): requiere aceptar las condiciones en Hugging Face, lo que puede limitar su uso en pipelines automatizados.
- Formato específico EXL3: compatible principalmente con exllamav3; otras herramientas (llama.cpp, vLLM, TGI) pueden no soportarlo directamente, requiriendo conversion.
- Repositorio recien creado (0 descargas, 0 likes): no hay evidencia comunitaria de estabilidad o calidad del cuantizado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/Qwen3-4B-Uncensored-EXL3-3.0bpw
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
- Libreria exllamav3: https://github.com/turboderp-org/exllamav3 (referencia de libreria; no enlazada en la ficha)
