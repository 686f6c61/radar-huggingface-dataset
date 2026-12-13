# oritek/Qwen3.5-2B-Cunxin_3_0-W4A16-CTX1024

## Resumen

Qwen3.5-2B-Cunxin_3_0-W4A16-CTX1024 es una conversión offline del modelo Qwen/Qwen3.5-2B realizada por el usuario oritek mediante la herramienta Cunxin 3.0. No se trata de un modelo entrenado desde cero, sino de un artefacto de despliegue: los pesos originales en safetensors se transforman a un formato propietario ("OfflineModel") optimizado para ejecutarse en plataformas de chips compatibles con Cunxin 3.0, presumiblemente NPUs. La cuantización aplicada es W4A16 (pesos a 4 bits, activaciones a 16 bits) y la longitud de contexto se ha fijado en 1024 tokens.

El repositorio ocupa 4,1 GB e incluye además el fichero `vision_model.ortm`, que corresponde a la torre visual de Qwen3.5, de modo que el mismo directorio permite responder preguntas sobre imágenes. El modelo conserva la licencia Apache 2.0 del modelo base y declara soporte para chino e inglés.

Su relevancia es práctica: permite llevar un modelo de 2B parámetros con capacidades multimodales a hardware de borde mediante un servidor compatible con la API de chat completions de OpenAI (`openai_server`). No obstante, al ser un artefacto de conversión con 0 descargas y sin benchmarks publicados, debe evaluarse como una opción de despliegue concreto y no como un modelo nuevo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3.5-2B; detalles no disponibles) |
| Parametros totales | 2B (según denominación del modelo base) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 1024 tokens |
| Tipos de cuantizacion | W4A16 (pesos 4 bits, activaciones 16 bits) |
| Idiomas soportados | chino (zh) e inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | OfflineModel propietario de Cunxin 3.0 (más `vision_model.ortm` para la torre visual) |

## Arquitectura y entrenamiento

El modelo base es Qwen3.5-2B, un transformer de 2B parámetros del que esta ficha no dispone de detalles de arquitectura interna (número de capas, atención, etc.). Sobre él, el autor aplica una conversión con la herramienta `omg` del toolchain Cunxin 3.0, que genera un artefacto "OfflineModel" para plataformas de chips soportadas. La cuantización W4A16 reduce los pesos a 4 bits manteniendo las activaciones en 16 bits, lo que explica el tamaño del repositorio (4,1 GB) y está orientado a inferencia en dispositivos con memoria limitada.

No se proporciona información sobre los datos de entrenamiento del modelo base, el número de tokens utilizados, la composición del dataset ni si hubo fases de RLHF o DPO. Tampoco se documentan innovaciones técnicas específicas de la conversión más allá del propio formato OfflineModel y la inclusión de la torre visual (`vision_model.ortm`) para tareas de imagen.

## Capacidades

- Generación de texto en chino e inglés, heredada del modelo base Qwen3.5-2B.
- Preguntas y respuestas sobre imágenes gracias a la torre visual incluida (`vision_model.ortm`), según indica la model card.
- Servicio mediante un endpoint compatible con la API de chat completions de OpenAI (`openai_server`), lo que permite conectarlo a clientes y agentes existentes como ChatBox.
- Modo prompt de un solo turno (pregunta y respuesta) y modo servidor HTTP en el propio dispositivo.
- Soporte de tool calling, agentes o razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües más allá de chino e inglés: no disponible.

## Casos de uso

- Asistente conversacional en dispositivos de borde: el modelo puede ejecutarse en la propia placa mediante `openai_server` en modo servidor y atender peticiones desde un PC cliente, útil para entornos sin conectividad a la nube.
- Preguntas y respuestas sobre imágenes en hardware embebido: la inclusión de la torre visual permite tareas de VQA local, por ejemplo para inspección visual sencilla o accesibilidad, sin depender de servicios externos.
- Integración con agentes y clientes existentes: al exponer un endpoint compatible con OpenAI, se puede conectar a ChatBox u otras herramientas de chat sin adaptadores propios.
- Prototipado rápido de aplicaciones en chino o inglés: el modelo sirve para validar flujos conversacionales en un chip objetivo antes de invertir en modelos mayores.
- Pruebas de un solo turno en pipelines automatizados: el modo prompt permite lanzar consultas puntuales desde scripts de validación o CI en el propio dispositivo.
- Evaluación de la cadena de herramientas Cunxin 3.0: sirve como referencia para verificar que la conversión `omg` y el despliegue con `openai_server` funcionan en una plataforma de chips concreta.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio ocupa 4,1 GB, por lo que se requiere al menos esa cantidad de memoria en el dispositivo objetivo, más el espacio para el runtime y las activaciones.
- GPU recomendadas: no disponible; el artefacto está pensado para plataformas de chips compatibles con Cunxin 3.0 (NPU), no para GPU convencionales.
- Compatibilidad con GPU de consumo: no disponible; el formato OfflineModel no es un formato estándar (safetensors, GGUF) y no se indica que pueda ejecutarse en GPUs de consumo.
- Opciones de despliegue: `openai_server` del toolchain Cunxin 3.0, en modo prompt o en modo servidor HTTP. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Qwen3.5-2B-Cunxin_3_0-W4A16-CTX1024 | 2B | 1024 | OfflineModel (W4A16) | Apache 2.0 | Artefacto para chips Cunxin 3.0; incluye torre visual |
| Qwen/Qwen3.5-2B (modelo base) | 2B | no disponible en esta ficha | safetensors | Apache 2.0 | Pesos originales; contexto completo del modelo base |
| Alternativas de 2B en formato GGUF | 2B aprox. | variable | GGUF | variable | Ejecutables en llama.cpp/Ollama; no comparables directamente con este artefacto |

No se dispone de datos de rendimiento para establecer una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Contexto muy reducido: 1024 tokens limita conversaciones multi-turno largas, documentos extensos y razonamiento con cadenas largas.
- Formato propietario: los pesos no son safetensors ni GGUF estándar, por lo que no se pueden cargar con las herramientas habituales (transformers, vLLM, llama.cpp); requieren el toolchain Cunxin 3.0.
- Dependencia de versión de driver: la model card advierte de que si el driver no es la última versión hay que descargar la rama de release correspondiente, lo que añade riesgo de incompatibilidad.
- Idiomas limitados a chino e inglés; el rendimiento en castellano no está documentado.
- Sin benchmarks ni métricas publicadas: no hay evidencia cuantitativa de calidad tras la cuantización W4A16.
- Riesgo de alucinación y sesgos: no documentados en la información disponible; al derivar de un modelo de 2B, es esperable una fiabilidad inferior a modelos mayores, pero no se aportan datos.
- Licencia Apache 2.0: permite uso comercial, pero conviene verificar las condiciones de las herramientas Cunxin 3.0 y del modelo base por separado.
- Repositorio sin descargas ni likes: no hay evidencia de uso en producción ni de validación por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/oritek/Qwen3.5-2B-Cunxin_3_0-W4A16-CTX1024
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Documentación del toolchain (referenciada como *npu_toolchain_doc*): no disponible como enlace directo en la información proporcionada.
