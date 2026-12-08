# thiyanesh11/calcite-11b

## Resumen

Calcite 11B es un modelo de generación de texto orientado a programación y razonamiento, distribuido exclusivamente en formato GGUF y diseñado para ejecutarse de forma local mediante Ollama. Lo publica el usuario thiyanesh11 bajo licencia Apache 2.0, y su model card lo presenta como un modelo de 11.000 millones de parámetros derivado de `mistralai/Mistral-7B-Instruct-v0.2` y ajustado con el dataset `HuggingFaceH4/ultrachat_200k`. La propuesta central es la privacidad: el único backend de chat es un endpoint local de Ollama en `http://127.0.0.1:11434`, sin cuentas, telemetría ni inferencia en la nube.

El modelo se distribuye en seis cuantizaciones GGUF (Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K y Q8_0), con recuentos de bytes exactos publicados y verificados por SHA-256 en un `MANIFEST.json`. La instalación se realiza mediante un script que descarga el GGUF, comprueba su tamaño exacto, escribe un Modelfile con 4.096 tokens de contexto y registra la etiqueta en Ollama.

Es relevante para desarrolladores que necesitan un asistente de código totalmente offline en máquinas de gama media (desde 4 GB de RAM en adelante según la cuantización), aunque conviene señalar que la información publicada es escasa en cuanto a arquitectura detallada, datos de entrenamiento y resultados de benchmarks, y que existe una discrepancia notable entre el nombre "11B" y el modelo base declarado de 7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Mistral-7B-Instruct-v0.2; detalles no disponibles) |
| Parametros totales | 11B según la model card (el modelo base declarado es de 7B; discrepancia no aclarada) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4.096 tokens (Modelfile generado por el instalador) |
| Tipos de cuantizacion | Q2_K, Q3_K_M, Q4_K_M, Q5_K_M, Q6_K, Q8_0 |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (exclusivamente) |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna más allá de indicar que deriva de `mistralai/Mistral-7B-Instruct-v0.2`, un transformer decoder-only con atención de ventana deslizante y GQA. El ajuste se realizó sobre el dataset `HuggingFaceH4/ultrachat_200k`, un corpus de conversaciones multi-turno orientado a instrucciones. No se especifica el número de tokens de entrenamiento, la composición del dataset más allá de esa referencia, ni si hubo fases de RLHF o DPO.

La innovación técnica destacable no está en el modelado sino en la cadena de distribución: cada GGUF está anclado a una versión concreta del dataset y verificado contra su recuento exacto de bytes antes de que Ollama lo importe, con sumas SHA-256 publicadas en `MANIFEST.json`. Los instaladores de `install/` son idénticos byte a byte a los servidos en `https://calcite-ai.site`, lo que permite auditar el proceso de instalación. No se documentan técnicas como decodificación especulativa ni atención lineal.

## Capacidades

- Generación de texto y conversación multi-turno en inglés.
- Programación: la model card lo posiciona como modelo de coding y razonamiento, con advertencia explícita de que puede inventar APIs.
- Razonamiento general orientado a instrucciones, heredado del ajuste sobre ultrachat_200k.
- Ejecución completamente offline: sin cuenta, token, telemetría ni inferencia en la nube.
- Integración con cualquier cliente Ollama a través del endpoint local `http://127.0.0.1:11434`.
- Selección de calidad/velocidad mediante seis cuantizaciones con requisitos de RAM documentados.
- No se documenta soporte de tool calling, function calling, agentes, visión, audio ni modo de razonamiento explícito (etiquetas think).

## Casos de uso

- Asistente de código en entornos air-gapped: el modelo se ejecuta contra un endpoint local de Ollama, de modo que el código propietario nunca sale de la máquina; adecuado para sectores con requisitos estrictos de confidencialidad.
- Autocompletado y revisión de código en portátiles de gama media: la cuantización Q3_K_M (5,40 GB, 8-10 GB de RAM sugerida) permite mantener un asistente activo en un equipo de 8 GB sin GPU dedicada.
- Generación de scripts y utilidades en pipelines internos: al ser una etiqueta estándar de Ollama, puede invocarse desde scripts de shell o Python vía la API local en `127.0.0.1:11434` para tareas de generación de código repetitivas.
- Chat técnico de apoyo en documentación: con 4.096 tokens de contexto puede gestionar conversaciones multi-turno sobre fragmentos de código y ficheros de configuración de tamaño moderado.
- Despliegue en máquinas virtuales de recursos limitados: la cuantización Q2_K (4,16 GB, 4-5 GB de RAM) permite ejecutar el modelo en instancias pequeñas sin acelerador.
- Archivado y reproducibilidad: la cuantización Q8_0 (11,87 GB, 20-24 GB de RAM) ofrece la variante de mayor fidelidad para conservar una copia verificable del modelo con checksums publicados.
- Formación y experimentación sin conectividad: útil en aulas o laboratorios sin acceso a internet donde se necesita un modelo de instrucciones en inglés con instalación reproducible.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye cifras de MMLU, HumanEval, GSM8K ni de ninguna otra evaluación, ni comparaciones cuantitativas con modelos similares.

## Requisitos de hardware

- VRAM/RAM estimada por cuantización (según la model card):
  - Q2_K: 4,16 GB, RAM sugerida 4-5 GB.
  - Q3_K_M: 5,40 GB, RAM sugerida 8-10 GB.
  - Q4_K_M: 6,72 GB, RAM sugerida 8-10 GB.
  - Q5_K_M: 7,91 GB, RAM sugerida 10-12 GB.
  - Q6_K: 9,16 GB, RAM sugerida 12-16 GB.
  - Q8_0: 11,87 GB, RAM sugerida 20-24 GB.
- GPU recomendadas: no disponibles en la información proporcionada. La model card no especifica requisitos de GPU ni menciona aceleración por hardware concreta.
- Compatibilidad con GPU de consumo: no confirmada. Por tamaño, las cuantizaciones Q2_K a Q5_K_M cabrían en GPUs con 8-12 GB de VRAM, y Q8_0 en GPUs de 24 GB, pero la model card no lo documenta.
- Opciones de despliegue: Ollama 0.40+ (Windows, macOS, Linux), con GGUF compatible con llama.cpp. No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles. La model card advierte únicamente de que el modelo es lento en hardware solo-CPU.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Calcite 11B | 11B (declarados; base 7B) | 4.096 | Apache 2.0 | GGUF | Solo inglés, distribución vía Ollama, sin benchmarks publicados |
| Mistral-7B-Instruct-v0.2 | 7B | 32.768 | Apache 2.0 | safetensors, GGUF | Modelo base declarado; contexto 8 veces mayor y benchmarks públicos |
| Modelos de código locales de 7-13B (p. ej. variantes GGUF de la familia Mistral/CodeLlama) | 7-13B | variable | variable | GGUF | No disponible comparación cuantitativa por falta de benchmarks de Calcite |

La comparación con alternativas de la misma categoría queda limitada porque Calcite no publica evaluaciones. Frente a su propio modelo base, el contexto se reduce de 32.768 a 4.096 tokens y no se documenta ninguna mejora medible.

## Limitaciones y advertencias

- Discrepancia de tamaño: la model card afirma 11B parámetros, pero el modelo base declarado es Mistral-7B-Instruct-v0.2; la diferencia no se explica en la información disponible.
- Riesgo de alucinación: la propia model card advierte de que el modelo puede equivocarse e inventar APIs, y recomienda verificar el código antes de ejecutarlo.
- Contexto reducido: la ventana de 4.096 tokens limita el análisis de ficheros grandes y conversaciones largas.
- Solo inglés: no hay soporte documentado de otros idiomas, incluido el castellano.
- Rendimiento en CPU: la model card reconoce que es lento en hardware sin GPU.
- Sesgos: no se documentan evaluaciones de sesgo ni de seguridad; el ajuste sobre ultrachat_200k puede heredar sesgos del corpus y del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero al derivar de Mistral-7B-Instruct-v0.2 conviene verificar el cumplimiento de las condiciones de la licencia original del modelo base.
- Madurez: el repositorio registra 0 descargas y 1 like en el momento de la consulta, sin benchmarks ni adopción documentada; no se recomienda para producción sin evaluación propia.
- Distribución: los pesos se sirven mediante scripts de instalación y enlaces a Kaggle, no como ficheros safetensors en el repositorio; la verificación depende de los checksums publicados en `MANIFEST.json`.

## Enlaces

- Hugging Face: https://huggingface.co/thiyanesh11/calcite-11b
- Sitio web: https://calcite-ai.site
- Documentación: https://calcite-ai.site/docs.html
- Descarga: https://calcite-ai.site/download.html
- Repositorio GitHub: https://github.com/THIYANESH113/calcite-ai
- Changelog: https://calcite-ai.site/changelog.html
- Manifiesto de verificación: https://calcite-ai.site/dist/manifest.json
- Modelo base: https://huggingface.co/mistralai/Mistral-7B-Instruct-v0.2
- Dataset de ajuste: https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k
- Ollama: https://ollama.com/download
