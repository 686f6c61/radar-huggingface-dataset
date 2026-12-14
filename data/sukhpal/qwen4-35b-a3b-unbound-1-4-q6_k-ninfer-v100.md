# Sukhpal/Qwen4-35B-A3B-Unbound-1.4-Q6_K-ninfer-v100

## Resumen

Qwen4-35B-A3B-Unbound 1.4 Q6_K ninfer v100 es una conversión de formato del modelo nokeepai/Qwen4-35B-A3B-Unbound, un ajuste fino del Qwen4-35B-A3B de Alibaba Cloud. El autor de esta conversión, Sukhpal, ha empaquetado los pesos en el formato propietario `.ninfer` del motor de inferencia volta-revival, con el objetivo de ejecutar un modelo MoE de 35.000 millones de parámetros en una única GPU Tesla V100 de 32 GB, hardware de la generación Volta que quedó fuera del soporte de los motores de inferencia modernos. No se han reentrenado pesos: es una cuantización Q6_K con la torre de visión injertada en el fichero.

La relevancia de esta ficha es doble. Por un lado, documenta una vía práctica para reutilizar V100 en producción de LLM modernos, con decodificación especulativa MTP, contexto de 524.288 tokens y soporte de visión. Por otro, ilustra el ecosistema de conversiones y cuantizaciones que rodea a los modelos Qwen, donde el formato de pesos condiciona por completo las opciones de despliegue.

El modelo base es un transformer de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token, según la nomenclatura A3B. Esta conversión concreta solo es utilizable con el motor volta-revival y una Tesla V100 de 32 GB; no carga en llama.cpp, vLLM, Ollama ni LM Studio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer de mezcla de expertos (MoE), con torre de visión integrada |
| Parametros totales | 35.000 millones (según nomenclatura Qwen4-35B-A3B) |
| Parametros activos | Aproximadamente 3.000 millones por token (según nomenclatura A3B) |
| Longitud de contexto | 524.288 tokens (configurado en la prueba medida, 2 sesiones concurrentes) |
| Tipos de cuantizacion | Q6_K (fichero principal); el autor indica que Q8 no cabe en 32 GB con caché KV |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` propietario de volta-revival, más fichero `.ngram` opcional de 21,8 GB |
| Tamano del fichero principal | 31,7 GB |
| Motor de inferencia | volta-revival (obligatorio, `ninfer-serve`) |
| Hardware objetivo | 1x Tesla V100 32 GB, Linux nativo recomendado |

## Arquitectura y entrenamiento

El modelo base Qwen4-35B-A3B es un transformer de mezcla de expertos con 35.000 millones de parámetros totales y unos 3.000 millones activos por token. El ajuste fino Unbound 1.4 de nokeep se distribuye en versiones GGUF y BF16, y esta conversión parte de la variante Q6_K de ese ajuste. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo RLHF o DPO en el ajuste fino; la model card de esta conversión no los detalla.

La innovación técnica de este artefacto no está en los pesos sino en el empaquetado y el motor. El formato `.ninfer` integra la torre de visión en el mismo fichero que los pesos del lenguaje, de modo que la entrada de imagen funciona a través de la ruta de visión de volta-revival. Además, se incluye un volumen de n-gramas de 21,8 GB que sirve como borrador para decodificación especulativa por n-gramas, combinada con decodificación especulativa MTP de 7 tokens de borrador. El perfil medido por el autor también activa borradores MTP por etapas, verificadores en CPU, contexto de host en int8 y residencia parcial en RAM.

## Capacidades

- Generación de texto en inglés y conversación multi-turno sostenida (unos 147 tok/s mantenidos según el autor).
- Generación de código, con 168-181 tok/s medidos en generación de Python.
- Razonamiento de varios pasos y tool calling, verificados por el autor.
- Recuperación de información en contexto largo (needle retrieval) verificado sobre 524.288 tokens.
- Visión: lectura de forma, color y texto en imágenes, e interpretación de gráficos, verificado por el autor.
- Decodificación especulativa MTP con 7 tokens de borrador y borrador por n-gramas.
- Servidor compatible con la API de OpenAI en `/v1`, con hasta 2 sesiones concurrentes en el perfil medido.
- Capacidades multilingües: no disponible.

## Casos de uso

- Servicio de chat de larga duración sobre V100 heredadas: el modelo mantiene conversaciones multi-turno con un contexto de 524.288 tokens y un rendimiento sostenido de unos 147 tok/s, adecuado para equipos que ya tienen V100 en rack y no quieren renovar hardware.
- Asistencia de código en pipelines internos: la generación de Python a 168-181 tok/s permite integrar el endpoint compatible con OpenAI en herramientas de autocompletado o revisión de código sin salir del parque de GPU existente.
- Análisis de documentos extensos con recuperación: la ventana de 524.288 tokens y la recuperación de aguja verificada permiten resumir o consultar contratos, informes o bases de conocimiento de cientos de miles de tokens en una sola pasada.
- Procesamiento de imágenes y gráficos en back office: la ruta de visión permite extraer texto, colores y formas de capturas y leer gráficos, útil para digitalización de informes o validación de dashboards.
- Agentes con tool calling en entornos con restricciones de red: al ser un despliegue local con API compatible con OpenAI, encaja en flujos de agentes que no pueden enviar datos a la nube.
- Laboratorio de investigación sobre hardware Volta: sirve para experimentar con decodificación especulativa MTP, borradores n-gram y caché de contexto en host sobre una arquitectura que los motores convencionales ya no soportan.
- Evaluación comparativa de cuantizaciones: al existir versiones GGUF y BF16 del mismo ajuste Unbound, permite medir el impacto de Q6_K frente a otras precisiones en la misma tarea.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks académicos (MMLU, HumanEval, GSM8K) en la información disponible. El autor sí reporta métricas de rendimiento medidas en una V100 32 GB con Linux nativo:

| Metrica | Valor medido |
|---|---|
| Contexto configurado | 524.288 tokens, 2 sesiones concurrentes |
| Generación de Python | 168-181 tok/s (salidas de 1.536 tokens, contexto de 131K) |
| Escritura general | 139-146 tok/s |
| Chat sostenido | ~147 tok/s |
| Decodificación especulativa | MTP con 7 tokens de borrador + borrador n-gram |
| Tool calling y needle retrieval | Verificados |
| Visión (forma, color, texto, gráficos) | Verificada |

## Requisitos de hardware

- VRAM: una Tesla V100 de 32 GB. El fichero principal ocupa 31,7 GB, por lo que Q8 no cabe junto con la caché KV; Q6_K es el punto de equilibrio indicado por el autor.
- GPU recomendada: Tesla V100 32 GB (una sola tarjeta). No hay soporte indicado para A100, H100 ni RTX 4090 en este formato.
- GPU de consumo: no cabe en ninguna GPU de consumo por tamaño y por falta de soporte del motor volta-revival.
- Almacenamiento: 31,7 GB del fichero `.ninfer` más 21,8 GB del volumen `.ngram` opcional, más 317 KB de metadatos de conversión.
- Despliegue: exclusivamente con volta-revival (`ninfer-serve`). No es compatible con llama.cpp, vLLM, Ollama ni LM Studio.
- Sistema operativo: Linux nativo recomendado; el autor advierte que WSL2 penaliza el comportamiento de memoria fijada y la caché de contexto en host.
- Throughput: 168-181 tok/s en Python, 139-146 tok/s en escritura, ~147 tok/s en chat sostenido, con 2 sesiones concurrentes.
- Perfil de ejecución: MTP con 7 tokens de borrador, borradores por etapas, verificadores en CPU, contexto de host en int8 y residencia parcial en RAM.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Hardware |
|---|---|---|---|---|---|
| Esta conversión (Unbound 1.4 Q6_K ninfer) | 35B totales / ~3B activos | 524.288 tokens | `.ninfer` | Apache 2.0 | 1x V100 32 GB |
| nokeepai/Qwen4-35B-A3B-Unbound (GGUF/BF16) | 35B totales / ~3B activos | no disponible | GGUF, BF16 | Apache 2.0 | Amplio, según cuantización |
| Qwen/Qwen4-35B-A3B (base) | 35B totales / ~3B activos | no disponible | safetensors | Apache 2.0 | GPU modernas con vLLM/TGI |

La comparación con alternativas de otros fabricantes no está disponible en la información proporcionada. La diferencia clave frente al Unbound original es el formato y el motor: esta conversión gana compatibilidad con V100 a costa de quedar atada a volta-revival y perder portabilidad.

## Limitaciones y advertencias

- El formato `.ninfer` es propietario de volta-revival: no carga en llama.cpp, vLLM, Ollama ni LM Studio, lo que limita la portabilidad y el soporte de la comunidad.
- Requiere una Tesla V100 de 32 GB; no funciona en otras GPU ni en configuraciones multi-GPU según la información disponible.
- Q8 no cabe en 32 GB con caché KV; la calidad queda limitada a Q6_K en este hardware.
- WSL2 degrada el rendimiento por la gestión de memoria fijada y la caché de contexto en host; se recomienda Linux nativo.
- El modelo es una conversión de pesos sin reentrenamiento: hereda los sesgos y el riesgo de alucinación del ajuste Unbound 1.4 y del Qwen4-35B-A3B original.
- No hay información sobre idiomas soportados ni sobre evaluación de sesgos del ajuste fino.
- El repositorio registra 0 descargas y 0 likes en el momento de la consulta, por lo que no hay validación comunitaria independiente de las métricas del autor.
- La licencia Apache 2.0 permite uso comercial, pero exige conservar `LICENSE` y `NOTICE` con la atribución a nokeep y a Alibaba Cloud.
- El volumen `.ngram` de 21,8 GB es opcional pero necesario para la decodificación especulativa por n-gramas; sin él, el rendimiento puede caer.
- El perfil de rendimiento medido depende de flags concretos de volta-revival (borradores por etapas, verificadores en CPU, int8 en host); replicarlo exige ajustar la compilación del motor.

## Enlaces

- Repositorio de esta conversión: https://huggingface.co/Sukhpal/Qwen4-35B-A3B-Unbound-1.4-Q6_K-ninfer-v100
- Modelo base del ajuste fino: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Modelo original de Alibaba Cloud: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Motor de inferencia volta-revival: https://github.com/ddominet/volta-revival
- Sitio de nokeep: https://nokeep.ai
