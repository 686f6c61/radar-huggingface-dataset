# Tenvor/Qwen3Guard-Gen-0.6B-Tenvor-GGUF

## Resumen

Tenvor Guard Flash es una conversión a formato GGUF del modelo Qwen3Guard-Gen-0.6B, publicado por Tenvor Compute LLC bajo licencia Apache 2.0. Se trata de una cuantización Q8_0 del modelo de moderación de contenido original de Qwen, orientada a su ejecución local mediante llama.cpp y compatible con endpoints conversacionales. El modelo conserva las etiquetas de seguridad nativas del Qwen3Guard original (Safe/Unsafe) y está pensado para clasificar mensajes en tareas de moderación.

Con aproximadamente 751 millones de parámetros (0,6B nominales), es un modelo compacto diseñado específicamente para la evaluación de seguridad de contenido más que para generación general. Su reducido tamaño permite desplegarlo en CPU o en GPUs de consumo, lo que lo hace atractivo para pipelines de moderación de bajo coste y baja latencia.

La relevancia de esta ficha radica en que es una cuantización de terceros: Tenvor no ha aplicado fine-tuning ni adaptadores, solo ha convertido y cuantizado los pesos originales con llama.cpp. La verificación realizada por el autor es funcional y limitada (dos mensajes de prueba), no una evaluación de precisión, por lo que debe evaluarse con cautela antes de usarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen3Guard-Gen-0.6B; detalles no disponibles en la informacion proporcionada) |
| Parametros totales | 751.632.384 |
| Parametros activos | no disponible (no es MoE segun los metadatos) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q8_0 (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp) |

## Arquitectura y entrenamiento

La arquitectura subyacente corresponde al modelo original Qwen3Guard-Gen-0.6B de Qwen, del que esta publicación es una cuantización Q8_0 realizada con llama.cpp en una revisión concreta del repositorio original. Tenvor Compute LLC no ha aplicado fine-tuning ni adaptadores: la conversión preserva los pesos y el comportamiento del modelo base, y el archivo `provenance.json` documenta hashes, revisión de origen, ajustes del conversor y versiones de dependencias.

No se dispone en la información proporcionada de detalles sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en el modelo original. La model card de Tenvor remite a la model card original de Qwen para la descripción de entrenamiento, uso previsto y limitaciones. La innovación técnica de esta publicación es la propia cuantización Q8_0 y la verificación de integridad mediante `sha256sum -c SHA256SUMS`, no cambios arquitectónicos.

## Capacidades

- Moderación de contenido: clasificación de mensajes con las etiquetas de seguridad nativas del Qwen3Guard original (Safe/Unsafe).
- Uso con plantilla de prompt de Guard: el llamador debe proporcionar la plantilla de prompt del modelo de moderación; el modelo no la inyecta por sí mismo.
- Inferencia local mediante llama.cpp y formatos GGUF.
- Compatibilidad con endpoints conversacionales (tag `endpoints_compatible`).
- Ejecución en CPU verificada por el autor en pruebas funcionales limitadas.
- No se documentan en la información disponible capacidades de tool calling, agentes, visión, audio ni modo de razonamiento explícito.

## Casos de uso

- Moderación de comentarios en foros y comunidades: el modelo clasifica mensajes entrantes como Safe o Unsafe usando la plantilla de Guard, integrándose en un servicio que filtre o marque contenido antes de su publicación.
- Filtrado previo en pipelines de atención al cliente: al ser un modelo de 0,6B en Q8_0, puede ejecutarse en CPU junto al servicio principal para descartar mensajes abusivos antes de pasarlos a un modelo generativo mayor.
- Moderación en aplicaciones de chat en tiempo real: su tamaño reducido permite baja latencia en despliegues locales con llama.cpp, evaluando cada mensaje del usuario antes de enviarlo al modelo de respuesta.
- Clasificación por lotes de datasets: uso offline para etiquetar grandes volúmenes de mensajes con las etiquetas de seguridad del modelo, como paso de preprocesado en la construcción de datasets de entrenamiento o evaluación.
- Gate de seguridad en pipelines de CI/CD de prompts: ejecutar el modelo como comprobación automatizada sobre conjuntos de prompts de prueba para detectar contenido no deseado antes de desplegar cambios en un sistema conversacional.
- Despliegue en entornos con recursos limitados: al caber en CPU y en GPUs de consumo, es adecuado para moderación en dispositivos periféricos o entornos sin aceleradores dedicados, siempre que se valide su precisión en el dominio concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo menciona una verificación funcional limitada: la comprobación en CPU produjo las etiquetas Safe y Unsafe esperadas en dos mensajes de prueba, y el medidor de tokens local coincidió con el runtime nativo en las entradas probadas. El propio autor indica que estas comprobaciones no constituyen una evaluación de precisión.

## Requisitos de hardware

- VRAM estimada: el repositorio ocupa 0,8 GB en Q8_0, por lo que la inferencia requiere del orden de 1 GB de memoria, aunque la cifra exacta no está documentada.
- GPU recomendadas: no disponible; por tamaño, cualquier GPU con al menos 2 GB de memoria libre debería poder alojarlo, pero no hay datos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU de consumo moderna; la verificación del autor se realizó en CPU.
- Opciones de despliegue: llama.cpp (herramienta usada para la conversión), y por extensión los runtimes compatibles con GGUF; el tag `endpoints_compatible` sugiere uso en endpoints conversacionales.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Tenvor/Qwen3Guard-Gen-0.6B-Tenvor-GGUF | 751.632.384 | no disponible | GGUF Q8_0 | Apache 2.0 | Cuantizacion de terceros, sin fine-tuning |
| Qwen/Qwen3Guard-Gen-0.6B | 0,6B (nominal) | no disponible | safetensors (original) | Apache 2.0 | Modelo base original de Qwen |
| Otros modelos de moderacion de tamano similar | no disponible | no disponible | no disponible | no disponible | No se dispone de datos comparativos en la informacion proporcionada |

## Limitaciones y advertencias

- La verificación del autor es funcional y limitada (dos mensajes); no hay evaluación de precisión ni de recall en dominios reales.
- El llamador debe proporcionar la plantilla de prompt de Guard; un uso incorrecto de la plantilla puede degradar la clasificación.
- Los resultados deben revisarse en contexto, especialmente en casos ambiguos y en idiomas poco representados; los idiomas soportados no están documentados.
- Es una cuantización Q8_0: puede haber diferencias menores de comportamiento frente a los pesos originales en safetensors.
- Riesgo de sesgos y de clasificaciones erróneas inherente al modelo base; no se documentan sesgos específicos en la información disponible.
- Licencia Apache 2.0, que permite uso comercial, pero conviene revisar la model card original de Qwen para condiciones y limitaciones adicionales.
- No se documentan capacidades de tool calling, agentes ni modo de razonamiento; no debe asumirse que las tenga.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Tenvor/Qwen3Guard-Gen-0.6B-Tenvor-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B
- Revisión de origen citada: https://huggingface.co/Qwen/Qwen3Guard-Gen-0.6B/tree/fada3b2f655b89601929198343c94cd2f64d93cc
- llama.cpp: https://github.com/ggml-org/llama.cpp
- Revisión de llama.cpp citada: https://github.com/ggml-org/llama.cpp/tree/59b716523f1ba73be12a9f0f51eb4c072b7fa523
