# Thox-ai/ThoxRoute-1.5B-Service-GGUF

## Resumen

ThoxRoute-1.5B-Service-GGUF es una cuantización Q4_K_M en formato GGUF del modelo Thox-ai/ThoxRoute-1.5B, un ajuste fino de Qwen/Qwen2.5-1.5B-Instruct desarrollado por THOX.ai. Su propósito declarado es actuar como clasificador y enrutador de intenciones (intent and preference routing) dentro de la pila THOX, pensado específicamente para nodos de servicio de bajos recursos en los entornos MeshStack y ThoxOS, donde el GGUF de enrutamiento estándar no cabe en memoria.

El artefacto contiene un único fichero de 1.117.320.704 bytes (aproximadamente 1,04 GiB) con arquitectura qwen2, 1.777.088.000 tensores totales y una longitud de contexto de 32768 tokens según la cabecera GGUF. La plantilla de chat embebida es la estándar de Qwen2.5-Instruct, sin plantilla de enrutamiento propia de THOX, lo que implica que el modelo se presentará con su identidad upstream salvo que el host sobrescriba el system prompt.

Es relevante ahora por dos motivos. Primero, porque el autor declara explícitamente el estado de "UNVALIDATED ARTIFACT": no se ha cargado, ni evaluado con benchmarks, ni verificado funcionalmente, de modo que ninguna afirmación de la model card constituye evidencia de que el enrutamiento funcione. Segundo, porque la resolución de licencia como Apache-2.0 (fechada el 2026-10-31) se apoya en una cadena de linaje corroborada parcialmente, con una discrepancia de tamaño sin explicar respecto a un repositorio hermano.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | qwen2 (transformer decoder-only, según cabecera GGUF) |
| Parametros totales | 1.777.088.000 (etiqueta de tamaño declarada: 1.5B; `general.size_label`: 1.8B) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32768 tokens |
| Tipos de cuantizacion | Q4_K_M (único fichero publicado) |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 (resuelta el 2026-10-31) |
| Formato de pesos | GGUF (`thoxroute-service-q4_K_M.gguf`) |
| Tamano del fichero | 1.117.320.704 bytes (~1,04 GiB) |
| SHA-256 | `dcb4d041fa2ae90b5c3b713e9bd8e6c4b265388f4f81c804ae7a404737c4c1b2` |
| Tokens especiales | BOS `<|endoftext|>`, EOS `<|im_end|>` |
| Modelo base | Qwen/Qwen2.5-1.5B-Instruct |
| Nombre interno (`general.name`) | "Service v1 Merged" |
| Libreria | gguf |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Qwen2.5-1.5B-Instruct: un transformer decoder-only con atención completa estándar, sin mecanismos híbridos ni capas SSM. El artefacto es un merge de un adaptador sobre esa base, seguido de cuantización a Q4_K_M; el campo `general.name` de la cabecera GGUF indica "Service v1 Merged", coherente con un despliegue de servicio del programa de adaptadores. No se dispone de detalles publicados sobre el corpus de ajuste fino, el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron fases de RLHF o DPO; la model card remite a la sección de evaluación, que no aporta datos verificables.

La innovación técnica declarada no está en la arquitectura sino en el empaquetado: un único GGUF de ~1 GiB destinado a nodos de servicio con restricciones de memoria, distribuible mediante `hf download` u Ollama. La model card advierte de que la procedencia está corroborada solo parcialmente: no sobrevive ningún registro de build, log de conversión ni cadena de hashes que vincule el fichero al adaptador byte a byte, y existe una discrepancia sin explicar de aproximadamente 131 MB frente al Q4_K_M del repositorio hermano Thox-ai/ThoxRoute-1.5B-GGUF (986.047.936 bytes) para la misma cuantización nominal del mismo origen nominal.

## Capacidades

- Clasificación y enrutamiento de intenciones y preferencias dentro de la pila THOX, que es el uso declarado por el autor.
- Generación de texto conversacional heredada de Qwen2.5-1.5B-Instruct (pipeline `text-generation`, tag `conversational`).
- Soporte de plantilla de chat instruct estándar de Qwen2.5, con tokens BOS y EOS propios.
- Compatibilidad con endpoints (`endpoints_compatible`) y ejecución local-first en Ollama y llama.cpp.
- Capacidades multilingües: limitadas al inglés según el campo `language` de la model card.
- Tool calling, function calling, razonamiento multi-paso, visión, audio y modo de razonamiento explícito (etiquetas think): no disponibles como capacidades declaradas para este artefacto.
- El modelo no está alineado para seguridad ni diseñado como asistente general, según la sección de uso previsto.

## Casos de uso

- Enrutamiento de intenciones en nodos de servicio de bajos recursos: desplegar el GGUF en nodos MeshStack o ThoxOS donde el router estándar no cabe en memoria, clasificando la consulta entrante y derivándola al servicio correspondiente.
- Clasificador previo en pipelines de atención al cliente: usar el modelo como primera etapa que etiqueta la petición (por ejemplo, "reset my password") antes de pasarla a un modelo mayor, reduciendo el coste computacional del enrutamiento.
- Despliegue en dispositivos de borde con Ollama: `ollama run hf.co/Thox-ai/ThoxRoute-1.5B-Service-GGUF` permite levantar el clasificador en un equipo consumer con ~1 GiB de pesos, sin GPU dedicada.
- Filtrado y pre-enrutado en arquitecturas multi-agente: emplear la salida del modelo como señal de selección de agente o herramienta dentro de un orquestador, siempre detrás de los guardarraíles de THOX.
- Pruebas de integración en CI: verificar la descarga y la integridad del artefacto mediante el SHA-256 publicado antes de incluirlo en una imagen de contenedor de servicio.
- Investigación sobre cuantización de clasificadores pequeños: comparar el comportamiento de este Q4_K_M frente al Q4_K_M del repositorio hermano para estudiar el efecto de la discrepancia de tamaño detectada.
- Prototipado local de sistemas de enrutamiento: validar el flujo completo de descarga, carga con llama-cli y respuesta a un prompt de prueba antes de comprometer recursos de producción.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara explícitamente el artefacto como "UNVALIDATED ARTIFACT": no ha sido cargado, evaluado ni comprobado funcionalmente, y no se aportan métricas de precisión de enrutamiento, latencia ni throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,1-1,5 GB con la cuantización Q4_K_M publicada (fichero de 1,04 GiB más overhead de contexto y KV cache).
- GPU recomendadas: cualquier GPU consumer con 2 GB o más de VRAM; no se requiere A100 ni H100 para este tamaño.
- Cabe en GPU consumer: sí, en tarjetas de gama baja y media (por ejemplo, GTX 1650, RTX 3050, RTX 4060) y en ejecución íntegramente en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama mediante `hf.co/Thox-ai/ThoxRoute-1.5B-Service-GGUF`, y cualquier runtime compatible con GGUF. No se documenta soporte específico de vLLM o TGI para este artefacto.
- Latencia y throughput estimados: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Validacion |
|---|---|---|---|---|---|
| ThoxRoute-1.5B-Service-GGUF | 1,78B (etiqueta 1.5B) | 32768 | GGUF Q4_K_M | Apache-2.0 | No validado (declarado por el autor) |
| Thox-ai/ThoxRoute-1.5B-GGUF | 1.5B (nominal) | no disponible | GGUF Q4_K_M (986.047.936 B) | Apache-2.0 (nominal) | no disponible |
| Qwen/Qwen2.5-1.5B-Instruct | 1.5B | 32768 | safetensors, GGUF | Apache-2.0 | Modelo upstream publicado por Alibaba |
| Thox-ai/ThoxRoute-1.5B | 1.5B (nominal) | no disponible | safetensors (adaptador fusionado) | Apache-2.0 | no disponible |

La comparación relevante es frente al repositorio hermano ThoxRoute-1.5B-GGUF: misma cuantización nominal y mismo origen declarado, pero con un fichero aproximadamente 131 MB menor, discrepancia que la model card reconoce sin explicar. Frente a Qwen2.5-1.5B-Instruct, la diferencia es el ajuste fino para enrutamiento, del que no se publican métricas.

## Limitaciones y advertencias

- Artefacto no validado: el autor declara que no se ha cargado, evaluado ni comprobado funcionalmente; no hay evidencia de que enrute correctamente.
- Procedencia incompleta: no existe registro de build, log de conversión ni cadena de hashes que vincule el fichero al adaptador de origen byte a byte.
- Discrepancia de tamaño sin explicar: ~131 MB más que el Q4_K_M del repositorio hermano para la misma cuantización y origen nominales.
- Plantilla de chat: la embebida es la estándar de Qwen2.5-Instruct, con la persona de sistema upstream por defecto; no incluye plantilla de enrutamiento de THOX, por lo que el modelo se presentará con su identidad upstream si el host no sobrescribe el system prompt.
- Idioma: solo inglés declarado; el rendimiento en castellano no está documentado.
- Seguridad: no está alineado para exposición pública directa; el autor exige desplegarlo detrás de los guardarraíles de THOX.
- Sesgos y alucinación: no se documentan sesgos conocidos ni tasas de alucinación; al derivar de Qwen2.5-1.5B-Instruct, hereda los sesgos del corpus upstream, no caracterizados en esta ficha.
- Licencia: Apache-2.0 permite uso comercial, pero la resolución se apoya en una cadena de linaje con salvedades impresas en la model card; conviene revisar el texto de licencia del repositorio, que es el que gobierna.
- Uso previsto restringido: no es un asistente general; emplearlo fuera del enrutamiento interno de THOX queda fuera de su ámbito declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxRoute-1.5B-Service-GGUF
- Repositorio de origen declarado: https://huggingface.co/Thox-ai/ThoxRoute-1.5B
- Repositorio hermano GGUF: https://huggingface.co/Thox-ai/ThoxRoute-1.5B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Descarga directa del fichero: `hf download Thox-ai/ThoxRoute-1.5B-Service-GGUF thoxroute-service-q4_K_M.gguf --local-dir .`
- Ejecución en Ollama: `ollama run hf.co/Thox-ai/ThoxRoute-1.5B-Service-GGUF`
- Router estándar en Ollama: `ollama run Thox-ai/thoxroute`
- Papers, blogs, demos o repositorios adicionales: no disponibles en la información proporcionada.
