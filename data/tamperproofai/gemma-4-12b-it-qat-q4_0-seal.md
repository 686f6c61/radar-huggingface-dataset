# tamperproofai/gemma-4-12B-it-qat-q4_0-seal

## Resumen

gemma-4-12B-it-qat-q4_0-seal es un paquete cifrado con formato `SEALPKG1` publicado por el usuario tamperproofai sobre el modelo base google/gemma-4-12B-it. No se trata de un modelo nuevo, sino de una envoltura cifrada y verificable del fichero GGUF cuantizado a Q4_0 procedente de google/gemma-4-12B-it-qat-q4_0-gguf, de 7115,88 MiB y con hash SHA-256 d96fa3055147bee9845834a79b74fd13e561dd1d85fcde13c38f8f4c451181d9. El objetivo es distribuir pesos de forma íntegra y a prueba de manipulación para inferencia local.

El modelo subyacente es un transformer decoder-only de aproximadamente 12.000 millones de parámetros, ajustado para instrucciones (variante -it) y sometido a QAT (quantization-aware training) antes de fijar la cuantización Q4_0. El repositorio ocupa 7,5 GB y declara la librería mlx, con etiquetas que apuntan a inferencia local mediante GGUF y Ollama.

Su relevancia práctica ahora es doble: por un lado, permite desplegar un modelo de 12B en hardware de consumo gracias a la cuantización de 4 bits; por otro, introduce una capa de integridad y cifrado orientada a escenarios donde importa que los pesos entregados no hayan sido alterados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (según el modelo base google/gemma-4-12B-it; detalles no disponibles) |
| Parametros totales | No disponible con exactitud; el nombre del modelo indica 12B |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0 (cuantización QAT de 4 bits), según el fichero origen |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF cifrado dentro de un contenedor SEALPKG1; fichero origen de 7115,88 MiB |
| Librería | mlx |
| Tamano del repositorio | 7,5 GB |
| Modelo base | google/gemma-4-12B-it |
| SHA-256 del GGUF origen | d96fa3055147bee9845834a79b74fd13e561dd1d85fcde13c38f8f4c451181d9 |

## Arquitectura y entrenamiento

No se dispone de información detallada sobre la arquitectura interna ni sobre el proceso de entrenamiento del modelo base. Por la denominación del proyecto, el modelo es un transformer decoder-only de unos 12.000 millones de parámetros, ajustado para seguir instrucciones y sometido a quantization-aware training, lo que permite obtener pesos Q4_0 con menos degradación que una cuantización posterior. No hay datos en la información proporcionada sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF, DPO u otras técnicas de alineación.

La innovación técnica específica de este repositorio no reside en la arquitectura, sino en el empaquetado: los pesos GGUF se almacenan cifrados en un formato propietario SEALPKG1 y se sirven mediante la herramienta `seal serve`, que expone un endpoint local en el puerto indicado. Esto añade integridad y control de acceso al modelo, a costa de requerir esa capa de software para su uso.

## Capacidades

- Generación de texto condicionada a instrucciones, heredada del modelo base google/gemma-4-12B-it.
- Razonamiento y respuesta conversacional multi-turno, presumiblemente; no se detallan capacidades concretas en la información disponible.
- Generación de código y matemáticas: no disponible (no confirmado en la información proporcionada).
- Soporte de tool calling o function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades de visión o audio: no disponible.
- Capacidad especial del repositorio: pesos cifrados y verificables con formato SEALPKG1, servidos mediante `seal serve`.

## Casos de uso

- Distribución segura de pesos a equipos internos: el paquete SEALPKG1 permite entregar el modelo a desarrolladores o sucursales con garantías de que el fichero no ha sido alterado, usando `seal serve --seal-file hf://tamperproofai/gemma-4-12B-it-qat-q4_0-seal --port 11434` para levantarlo localmente.
- Despliegue local en estaciones de trabajo: al tratarse de un GGUF Q4_0 de 7,1 GB, se puede ejecutar inferencia en equipos con GPU de consumo o Apple Silicon mediante la capa mlx o herramientas compatibles con GGUF, sin depender de servicios en la nube.
- Pruebas de reproducibilidad y auditoría: el hash SHA-256 documentado del fichero origen permite verificar que el paquete desplegado corresponde exactamente a la versión esperada, útil en pipelines de validación de modelos.
- Prototipado de asistentes de texto en entornos de investigación: el modelo base ajustado para instrucciones sirve como base para experimentos de generación de texto y evaluación de prompts, aunque no se documentan capacidades específicas.
- Integración con servidores compatibles con la API de Ollama: el comando de arranque expone el modelo en el puerto 11434, lo que permite conectarlo a clientes que hablan el protocolo de Ollama.
- Evaluación comparativa de técnicas de protección de modelos: el repositorio es un caso de estudio práctico para medir el coste en rendimiento y latencia de servir pesos cifrados frente a un GGUF convencional.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el fichero GGUF Q4_0 pesa 7115,88 MiB (aproximadamente 7,1 GB), por lo que se necesita en torno a 8 GB de memoria para los pesos, más overhead de contexto y KV cache.
- GPU recomendadas: no se especifican en la información disponible; por tamaño y cuantización, cabría en GPU de consumo con 12 GB o más de VRAM y en hardware profesional estándar.
- Compatibilidad con GPU de consumo: plausible por el tamaño del fichero (alrededor de 7 GB), aunque no hay confirmación oficial en la información proporcionada.
- Opciones de despliegue: `seal serve` (cliente proporcionado por el autor), exponible en el puerto 11434; etiquetas que apuntan a Ollama y a la librería mlx. Compatibilidad con vLLM, llama.cpp o TGI no está confirmada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Observaciones |
|---|---|---|---|---|---|
| tamperproofai/gemma-4-12B-it-qat-q4_0-seal | ~12B (según nombre) | No disponible | GGUF cifrado SEALPKG1 | Apache 2.0 | Envoltorio cifrado del GGUF QAT Q4_0 de Gemma 4 12B-it |
| google/gemma-4-12B-it-qat-q4_0-gguf | ~12B | No disponible | GGUF | No disponible en la información | Fichero origen sin cifrar; misma base |
| google/gemma-4-12B-it | ~12B | No disponible | No disponible | No disponible en la información | Modelo base ajustado para instrucciones |

La comparación con modelos de la misma categoría fuera de la familia Gemma no está disponible en la información proporcionada.

## Limitaciones y advertencias

- El repositorio no documenta sesgos, riesgos de alucinación ni limitaciones concretas del modelo base; deben asumirse las del modelo google/gemma-4-12B-it, no detalladas aquí.
- La longitud de contexto y los idiomas soportados no aparecen en la información disponible, lo que dificulta planificar casos de uso con contexto largo o multilingües.
- La licencia declarada es Apache 2.0, lo que permite uso comercial, pero conviene verificar que esa licencia cubre realmente el paquete derivado del modelo base, ya que la información del modelo base no se proporciona.
- El uso del repositorio requiere la herramienta `seal serve` para desempaquetar y servir los pesos cifrados; sin esa capa no se puede cargar el GGUF directamente.
- El contenedor SEALPKG1 es un formato propietario del autor; su interoperabilidad con vLLM, llama.cpp, Ollama u otras herramientas no está confirmada.
- El repositorio tiene 0 descargas y 0 me gusta en la fecha de creación, por lo que no existe validación comunitaria ni evidencia de uso en producción.
- No se han publicado benchmarks específicos para esta variante cifrada; no se puede asumir paridad de rendimiento con el fichero original sin medirlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/tamperproofai/gemma-4-12B-it-qat-q4_0-seal
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Fichero GGUF origen: google/gemma-4-12B-it-qat-q4_0-gguf/gemma-4-12b-it-qat-q4_0.gguf (referenciado en la model card)
