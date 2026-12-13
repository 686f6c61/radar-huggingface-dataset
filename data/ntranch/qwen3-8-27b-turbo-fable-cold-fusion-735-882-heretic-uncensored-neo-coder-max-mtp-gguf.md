# NTRanch/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF

## Resumen

Este repositorio no contiene un modelo entrenado por su autor, sino un espejo (mirror) de un único archivo GGUF procedente del repositorio upstream de DavidAU. El archivo replicado es `Qwen3.8-27B-TurboFCFusion-735-882-Here-Uncen-NEO-CODER-MAX-Q5_K_M.gguf`, de 20.730.952.288 bytes, con cuantización Q5_K_M y verificado mediante hash sha256. El autor, NTRanch, declara explícitamente que no es un modelo suyo y que el espejo se publica sin modificaciones para permitir su descarga a largo plazo.

El modelo subyacente, según la cadena de derivación indicada, parte de una base etiquetada como "Qwen3.8-27B" con 26.895.998.464 parámetros reales en safetensors, sobre la que se han aplicado múltiples fusiones (merges) y ajustes, incluyendo un componente denominado "NEO-CODER-MAX-MTP" y una variante "Heretic-Uncensored". Se trata, por tanto, de un modelo derivado de la familia Qwen, orientado a conversación y generación de código, distribuido en formato GGUF para inferencia local.

La relevancia de esta ficha es limitada desde el punto de vista técnico: no hay model card propia del modelo base, no se publican datos de entrenamiento, benchmarks ni idiomas soportados. La información disponible se reduce a los metadatos del repositorio, el tamaño del archivo y la procedencia declarada. Cualquier evaluación rigurosa del modelo debe remitirse al repositorio upstream de DavidAU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (derivado de la familia Qwen, transformer; sin confirmar) |
| Parametros totales | 26.895.998.464 (26,9 mil millones, dato de safetensors del modelo base) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_K_M (único archivo publicado en este espejo) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (archivo único, 20.730.952.288 bytes) |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base más allá de su pertenencia declarada a la familia Qwen y de la etiqueta "transformer" implícita en el ecosistema de estos modelos. El nombre del repositorio sugiere la aplicación de fusiones sucesivas de modelos (merges), un ajuste orientado a código ("NEO-CODER-MAX"), un componente "MTP" (posiblemente multi-token prediction) y una variante "Heretic-Uncensored" que, por convención en la comunidad, indica un ajuste para reducir rechazos en la generación.

No se han publicado datos sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas concretas. El repositorio de NTRanch es únicamente un espejo de un archivo, por lo que no aporta información adicional sobre el proceso de entrenamiento ni sobre las modificaciones aplicadas por el autor original.

## Capacidades

- Generación de texto conversacional: la etiqueta `conversational` del repositorio indica un uso previsto para diálogo multi-turno.
- Generación de código: el sufijo "NEO-CODER-MAX" del nombre sugiere un ajuste específico para tareas de programación, aunque no se documenta su alcance.
- Modo "uncensored": la variante "Heretic-Uncensored" implica un ajuste orientado a reducir negativas del modelo ante peticiones, sin que se detallen los criterios aplicados.
- Compatibilidad con endpoints: la etiqueta `endpoints_compatible` indica que el archivo puede servirse mediante infraestructura de inferencia compatible con la API de Hugging Face.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles (no se declaran idiomas).
- Capacidades especiales (visión, audio, thinking mode): no disponibles.

## Casos de uso

- Inferencia local en estación de trabajo: el archivo Q5_K_M de 20,7 GB puede cargarse con llama.cpp u Ollama en equipos con suficiente memoria unificada o VRAM, lo que permite ejecutar el modelo sin conexión y sin depender de servicios externos.
- Experimentación con modelos fusionados: investigadores interesados en el efecto de merges sucesivos y ajustes "uncensored" pueden usar este espejo para reproducir el comportamiento del modelo upstream sin depender de la disponibilidad del repositorio original.
- Generación de código asistida en local: si el ajuste "NEO-CODER-MAX" cumple lo que su nombre sugiere, el modelo podría emplearse en tareas de autocompletado y generación de fragmentos de código dentro de editores con backend GGUF, aunque no hay datos que confirmen su calidad en esta tarea.
- Archivado y preservación: el propósito declarado del repositorio es permitir la re-descarga a largo plazo, por lo que es útil como copia de respaldo verificada por hash para pipelines que dependan de una versión concreta del archivo.
- Pruebas de conversación multi-turno: la etiqueta `conversational` permite emplearlo en prototipos de chatbots locales, siempre que se validen previamente sus respuestas y su comportamiento.
- Evaluación comparativa de cuantizaciones: al existir en formato Q5_K_M, puede compararse con otras cuantizaciones del mismo modelo base para medir la pérdida de calidad en tareas concretas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo Q5_K_M ocupa 20,7 GB, por lo que se necesitan al menos ~21-22 GB de memoria disponible (VRAM o memoria unificada) para cargarlo completo, más overhead de contexto.
- GPU recomendadas: A100 40 GB, H100, RTX A6000 48 GB o RTX 4090 24 GB (esta última al límite, con contexto reducido). En GPUs de 16 GB no cabe sin offloading a RAM del sistema.
- Cabe en GPU de consumo: sí, en RTX 4090 24 GB con contexto moderado; en RTX 3090 24 GB de forma similar. En GPUs de 12-16 GB requiere offloading parcial y penaliza la velocidad.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio y servidores compatibles con GGUF. vLLM y TGI no soportan GGUF de forma nativa en todas sus versiones, por lo que no se garantiza su uso.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Este espejo (Qwen3.8-27B derivado, Q5_K_M) | 26,9 mil millones | no disponible | Apache-2.0 | GGUF | Mirror sin model card propia; sin benchmarks |
| Modelo upstream de DavidAU | 26,9 mil millones (presumiblemente) | no disponible | Apache-2.0 | GGUF | Repositorio original con el archivo fuente |
| Qwen2.5-Coder-32B-Instruct | 32,5 mil millones | 131.072 tokens | Apache-2.0 | safetensors, GGUF | Modelo oficial de Alibaba con benchmarks publicados |
| Qwen2.5-32B-Instruct | 32,5 mil millones | 131.072 tokens | Apache-2.0 | safetensors, GGUF | Referencia oficial de la familia Qwen |

La comparación con los modelos oficiales de Qwen es orientativa: el modelo de este repositorio declara derivar de una base "Qwen3.8-27B" cuya existencia y especificaciones no se han podido verificar en la información proporcionada.

## Limitaciones y advertencias

- Ausencia de model card propia: no hay documentación sobre entrenamiento, datos, evaluación ni comportamiento esperado; toda la información procede del repositorio upstream.
- Trazabilidad incompleta: la cadena de derivación incluye múltiples fusiones y ajustes cuyos detalles no se documentan en este repositorio.
- Riesgo de alucinación: no cuantificado; al no haber benchmarks, no puede estimarse su fiabilidad en tareas factuales.
- Sesgos conocidos: no documentados. Los ajustes "uncensored" pueden aumentar la probabilidad de generar contenido inapropiado o sesgado.
- Idiomas: no se declaran; el soporte multilingüe no está garantizado.
- Contexto: no disponible; no debe asumirse una ventana larga sin verificación.
- Licencia: Apache-2.0 permite uso comercial, pero la licencia del modelo base y de los componentes fusionados debería verificarse en el repositorio upstream antes de un despliegue en producción.
- Estado del repositorio: 0 descargas y 0 likes en el momento de la consulta; es un espejo reciente sin validación comunitaria.
- Integridad: el autor declara que el archivo pasó un escaneo de intake (CLEAN) y que no se modificó, pero la verificación debe hacerse contra el hash sha256 indicado.

## Enlaces

- Repositorio espejo: https://huggingface.co/NTRanch/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Repositorio upstream (DavidAU): https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NEO-CODER-MAX-MTP-GGUF
- Modelo base declarado: https://huggingface.co/DavidAU/Qwen3.8-27B-TURBO-Fable-Cold-Fusion-735-882-Heretic-Uncensored-NM-DAU
