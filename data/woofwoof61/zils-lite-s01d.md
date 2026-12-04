# woofwoof61/zils-lite-s01d

## Resumen

Zils d3-lite s01d es un modelo de decisión de 852.985.920 parámetros (aproximadamente 0,85 mil millones) publicado por el usuario woofwoof61 en Hugging Face bajo licencia Apache-2.0. No se trata de un modelo entrenado desde cero, sino de un cuerpo (body) derivado de t-tech/T-Decision-1-0.8B, que a su vez es un fine-tune de Qwen/Qwen3.5-0.8B. El autor lo presenta explícitamente como un "soup body" para el pool d3-lite de la subnet 127 de Zils, un entorno de agregación de pesos donde cada cuerpo se evalúa con una capa de respuesta propia fijada por el pool.

La relevancia del modelo es acotada y muy específica: sirve como pieza intercambiable dentro de un mecanismo de model soup o de selección de cuerpos para una subnet de decisión. Los pesos de lenguaje y visión se mantienen sin cambios respecto al modelo base; los tensores se almacenan en bfloat16 y se han excluido los tensores ajenos al chasis del pool, de modo que ningún valor leído por el pool se ha modificado. La capa de lectura (readout) del modelo original no se incluye.

Por tanto, esta ficha describe un artefacto de infraestructura más que un modelo listo para producción: hereda las capacidades de la familia Qwen3.5 en su variante de 0,8B, pero su propósito declarado es participar en el pool d3-lite de Zils. No hay información publicada sobre idiomas soportados, pipeline de inferencia ni resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3.5-0.8B (detalles no disponibles) |
| Parámetros totales | 852.985.920 |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (pesos publicados en bfloat16) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo es un fine-tune de t-tech/T-Decision-1-0.8B (revisión 5dc30f6f882da2d23cbadf9c26169d7f1594e27b), que a su vez parte de Qwen/Qwen3.5-0.8B. La model card indica que los pesos de lenguaje y visión son idénticos a los del modelo base y que no se ha alterado ningún valor que el pool lea. Los tensores se han convertido a bfloat16 porque el pool calcula hashes sobre valores en esa precisión, y se han eliminado los tensores fuera del chasis del pool.

No se especifican en la información disponible el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se detalla la arquitectura interna más allá de su ascendencia Qwen3.5. La innovación declarada es de tipo operativo: la separación entre cuerpo y capa de respuesta, de forma que el pool ejecuta cada cuerpo con su propia capa de respuesta fijada. No se incluye la capa de lectura original.

## Capacidades

- Generación de texto y razonamiento heredados del modelo base Qwen3.5-0.8B, sin modificaciones en los pesos de lenguaje.
- Procesamiento de visión, ya que la model card menciona explícitamente pesos de visión sin cambios.
- Participación en el pool d3-lite de la subnet 127 de Zils como cuerpo evaluable.
- Almacenamiento compatible con hashing en bfloat16 sobre los tensores del chasis del pool.
- Soporte de tool calling, agentes o modo thinking: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Evaluación de cuerpos en la subnet 127 de Zils: el modelo se carga como body dentro del pool d3-lite y se ejecuta con la capa de respuesta fijada por el pool para comparar su comportamiento frente a otros cuerpos.
- Investigación sobre model soups: sirve como componente de partida para experimentos de agregación de pesos, dado que mantiene los tensores en bfloat16 y un chasis bien delimitado.
- Reproducción de experimentos de la subnet: al conservar la revisión exacta del modelo base y no alterar los valores leídos por el pool, permite replicar evaluaciones de forma determinista.
- Fine-tuning posterior sobre el cuerpo: al estar bajo Apache-2.0 y en safetensors, puede reutilizarse como inicialización para tareas de decisión o clasificación.
- Prototipado de pipelines multimodales ligeros: los pesos de visión y lenguaje sin cambios permiten usarlo como base de 0,85B en entornos con recursos limitados.
- Auditoría de linaje de modelos: la cadena Qwen3.5-0.8B → T-Decision-1-0.8B → Zils d3-lite s01d facilita estudiar cómo se propaga el comportamiento a través de fine-tunes sucesivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bfloat16: aproximadamente 1,7 GB solo para pesos, más overhead de activaciones y caché KV; el tamaño del repo es de 1,7 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 0,9 GB para pesos; en 4 bits, alrededor de 0,5 GB (estimaciones a partir del número de parámetros, no confirmadas por el autor).
- GPU recomendadas: cualquier GPU consumer con 4 GB o más de VRAM debería poder alojar los pesos en bfloat16, aunque el margen para contexto largo es reducido; para producción conviene una RTX 4090, L4 o A10.
- Cabe en GPU consumer: sí, por el tamaño de 0,85B de parámetros.
- Opciones de despliegue: no disponibles en la información proporcionada; al ser safetensors, es compatible con frameworks habituales como transformers, vLLM o TGI, aunque no se confirma soporte.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Zils d3-lite s01d | 852.985.920 | no disponible | Apache-2.0 | Hugging Face, 0 descargas |
| t-tech/T-Decision-1-0.8B | no disponible | no disponible | Apache-2.0 | Hugging Face (modelo base) |
| Qwen/Qwen3.5-0.8B | no disponible | no disponible | no disponible en esta ficha | Hugging Face (modelo raíz) |

No se dispone de datos de rendimiento comparado entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El modelo no incluye la capa de lectura original; sin la capa de respuesta del pool, su comportamiento como generador de texto puede diferir del modelo base.
- No se han publicado datos sobre sesgos, alucinación o calidad de generación para este artefacto concreto.
- Los idiomas soportados no están documentados; se desconoce si conserva el multilingüismo del modelo raíz.
- La longitud de contexto no está documentada.
- El uso previsto es el pool d3-lite de Zils; emplearlo en producción fuera de ese contexto requiere validación adicional.
- Aunque la licencia es Apache-2.0, conviene verificar las condiciones de los modelos base (T-Decision-1-0.8B y Qwen3.5-0.8B) antes de un uso comercial.
- El modelo tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de su funcionamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/woofwoof61/zils-lite-s01d
- Modelo base: https://huggingface.co/t-tech/T-Decision-1-0.8B
- Modelo raíz: https://huggingface.co/Qwen/Qwen3.5-0.8B
