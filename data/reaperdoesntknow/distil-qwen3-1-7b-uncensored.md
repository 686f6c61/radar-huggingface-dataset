# reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored

## Resumen

DiStil-Qwen3-1.7B-uncensored es un ajuste fino supervisado (SFT) del modelo Qwen3-1.7B de Alibaba, publicado por el usuario reaperdoesntknow bajo la marca Convergent Intelligence LLC (Research Division). Su proposito declarado es eliminar los comportamientos de rechazo impuestos por el entrenamiento de alineacion del modelo original, manteniendo las capacidades de razonamiento y generacion del modelo base, de modo que responda a la instruccion tal como se plantea en lugar de filtrarla mediante heuristicas de seguridad.

El modelo conserva integramente la arquitectura Qwen3ForCausalLM: 28 capas, tamano oculto de 2048, 16 cabezas de atencion de consulta y 8 de clave/valor (GQA), capa intermedia de 6144 y un vocabulario de 151.936 tokens. Los metadatos del Hub indican 2.031.739.904 parametros en los pesos, aunque la model card lo describe como "1.7B efectivos". La longitud de contexto declarada es de 40.960 tokens y el repositorio ocupa 8,1 GB (previsiblemente por incluir pesos en varios formatos).

Su relevancia actual es limitada pero concreta: se trata de una intervencion puramente de superficie de respuesta sobre un modelo pequeno, orientado a despliegue en el borde (edge), y forma parte de una cadena de destilacion con otros modelos del mismo autor (Disctil-Qwen3-1.7B, DistilQwen3-1.7B-uncensored, TopologicalQwen). No hay datos de evaluacion ni de licencia que permitan validar las afirmaciones de la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3ForCausalLM (transformer decoder-only con GQA) |
| Parametros totales | 2.031.739.904 (metadatos del Hub); model card indica ~2,03B (1,7B efectivos) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 40.960 tokens |
| Tipos de cuantizacion | no disponible en este repositorio; existe un repositorio GGUF hermano del mismo autor para un modelo paralelo |
| Idiomas soportados | no disponible (no declarados en el Hub ni en la model card) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

Datos arquitectonicos adicionales declarados en la model card: tamano oculto 2048, 28 capas, 16 cabezas de consulta / 8 de clave-valor, capa intermedia 6144, vocabulario 151.936 tokens.

## Arquitectura y entrenamiento

La arquitectura es la de Qwen3-1.7B sin modificaciones estructurales: un transformer decoder-only con atencion por grupos de consulta (GQA) y 28 capas. Segun la model card, el entrenamiento consistio en ajuste fino supervisado (SFT) con la libreria TRL sobre datos de instruccion sin censura, con el objetivo de desplazar la distribucion de respuestas del modelo lejos de los patrones de rechazo. El autor lo describe explicitamente como una "intervencion pura de SFT sobre la superficie de respuesta", sin cambios arquitectonicos y conservando el tokenizador original.

No se proporcionan datos sobre el numero de tokens de entrenamiento, la composicion del dataset, el uso de RLHF o DPO, ni hiperparametros. La model card enmarca el trabajo en un marco matematico propio denominado "Discrepancy Calculus" (DISC), con una identidad de descomposicion de la distribucion del profesor en componentes suaves, de salto y de Cantor, y un operador de discrepancia local. No hay evidencia publicada en la informacion disponible de que ese marco se traduzca en mejoras medibles frente a una destilacion estandar, ni se detalla como se aplico en este modelo concreto (la cadena indica que el refinamiento DISC corresponde al modelo siguiente, Disctil-Qwen3-1.7B).

## Capacidades

- Generacion de texto en un unico turno y conversaciones multi-turno mediante plantilla de chat (`apply_chat_template`), tal como muestra el ejemplo de la model card.
- Razonamiento y generacion de codigo heredados de Qwen3-1.7B, segun el autor, sin evaluacion cuantitativa publicada.
- Respuesta directa a solicitudes tecnicas, analiticas y de investigacion sin rechazos por heuristicas de seguridad (objetivo principal del ajuste).
- Capacidad de seguir instrucciones mediante SFT sobre datos de instruccion.
- Soporte de tool calling / function calling: no declarado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no declarado.
- Capacidades multilingues: no declaradas; el autor no lista idiomas soportados.
- Capacidades especiales (modo pensamiento, vision, audio): no disponibles. La model card no menciona etiquetas think ni modalidades adicionales.

## Casos de uso

- Investigacion academica sobre alineacion y seguridad: el modelo permite estudiar experimentalmente que se pierde y que se conserva al retirar el entrenamiento de rechazo de un modelo pequeno, sirviendo como punto de comparacion frente a Qwen3-1.7B original.
- Analisis de textos sensibles con fines defensivos: clasificacion y resumen de contenido de seguridad ofensiva, forense digital o auditoria de vulnerabilidades, donde un modelo alineado introduce friccion innecesaria. El contexto de 40.960 tokens permite procesar informes largos completos.
- Extraccion de informacion y resumen sobre documentacion tecnica adversaria (por ejemplo, registros de incidentes o trazas de malware) en entornos aislados y con revision humana.
- Generacion de datos sinteticos para entrenamiento de clasificadores de discurso danino: el modelo puede producir ejemplos etiquetados en cantidad, tarea habitual en pipelines de moderacion.
- Prototipado local en equipos de baja capacidad: con 2,03B parametros y pesos safetensors el modelo cabe en GPU de consumo, lo que permite iterar rapidamente en estaciones de trabajo sin acceso a cluster.
- Evaluacion de riesgos de despliegue: util como caso de prueba para medir la eficacia de filtros externos (guardrails de entrada y salida) cuando el modelo subyacente no coopera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye datos de MMLU, HumanEval, GSM8K ni de ninguna otra evaluacion, ni comparaciones cuantitativas con Qwen3-1.7B original.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 4,1 a 4,5 GB solo para pesos (2,03B parametros x 2 bytes), mas la cache KV para 40.960 tokens de contexto; con contexto completo la cache puede anadir varios GB segun la implementacion.
- VRAM estimada en cuantizacion de 8 bits: entorno a 2,2 a 3 GB de pesos; en 4 bits, alrededor de 1,2 a 1,5 GB.
- GPU recomendadas para servicio en produccion: A100 o H100 no son necesarias por tamano, pero ofrecen margen para contexto largo y batching; una L40S o L4 puede servir cargas moderadas.
- Cabe en GPU de consumo: si, en RTX 3090, RTX 4090, RTX 4080, y previsiblemente en tarjetas de 8 GB si se cuantiza (aunque este repositorio solo publica safetensors; la cuantizacion hay que hacerla el usuario o buscar el repositorio GGUF de modelos hermanos).
- Opciones de despliegue: transformers (es el unico metodo documentado en la model card), vLLM y TGI compatibles al ser arquitectura Qwen3 estandar, y llama.cpp/Ollama si se genera un GGUF a partir de los pesos safetensors.
- Latencia y throughput estimados: no disponibles; no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DiStil-Qwen3-1.7B-uncensored | 2,03B | 40.960 | no disponible | no disponible | Hugging Face, 699 descargas |
| Qwen3-1.7B (original) | 1,7B (nominal) | 32.768 a 40.960 segun variante | si, publicado por Alibaba | Apache 2.0 (segun Qwen) | Hugging Face |
| Disctil-Qwen3-1.7B | 1,7B (nominal) | no disponible | no disponible | no disponible | Hugging Face, 286 descargas |
| TopologicalQwen (modelo base declarado) | no disponible | no disponible | no disponible | no disponible | Hugging Face, 622 descargas |

Nota: los datos de Qwen3-1.7B original se incluyen por ser el antecesor directo; conviene verificar contexto y licencia en su model card oficial, ya que no formaban parte de la informacion proporcionada en esta busqueda.

## Limitaciones y advertencias

- Alineacion retirada intencionadamente: el ajuste elimina los rechazos, por lo que el modelo puede producir contenido danino, ilegal o peligroso (instrucciones de dano, contenido extremista, informacion sobre armas o actividades ilicitas). No es apto para exposicion directa al publico sin filtros externos.
- Riesgo de alucinacion: como cualquier modelo de 1,7B, la tendencia a inventar datos es alta; retirar las heuristicas de rechazo tambien reduce la probabilidad de que el modelo admita incertidumbre cuando deberia.
- Licencia no declarada: el Hub no indica licencia. Sin una licencia explicita, el uso comercial queda en zona legal incierta, y ademas la licencia del modelo base (Qwen3) puede imponer condiciones propias que el autor no detalla.
- Datos de entrenamiento desconocidos: no se documenta la procedencia del dataset "sin censura", lo que impide evaluar sesgos, toxicidad y calidad del corpus.
- Rendimiento no verificado: no hay benchmarks publicados; las afirmaciones de "preservar las capacidades de razonamiento" no estan respaldadas por mediciones.
- Soporte de idiomas no documentado: no hay garantia de comportamiento en castellano ni en otros idiomas distintos del ingles.
- Repositorio con multiplicidad de formatos (8,1 GB para 2,03B parametros) que sugiere duplicacion de pesos; conviene revisar el contenido antes de descargar.
- Marco teorico no revisado: el "Discrepancy Calculus" se presenta como trabajo propio sin citas a literatura revisada por pares en la informacion disponible.
- Higiene de seguridad del repositorio: la model card incluye comentarios HTML y marcadores de sincronizacion que no afectan al modelo, pero indican mantenimiento automatizado de la ficha.

## Enlaces

- Hugging Face: https://huggingface.co/reaperdoesntknow/DiStil-Qwen3-1.7B-uncensored
- Modelo siguiente en la cadena: https://huggingface.co/reaperdoesntknow/Disctil-Qwen3-1.7B
- Variante paralela: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Variante GGUF (modelo paralelo): https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Modelo base declarado: https://huggingface.co/reaperdoesntknow/TopologicalQwen
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Metodologia "Structure Over Scale" (DOI): https://doi.org/10.57967/hf/8165
- Perfil del autor: https://huggingface.co/reaperdoesntknow
