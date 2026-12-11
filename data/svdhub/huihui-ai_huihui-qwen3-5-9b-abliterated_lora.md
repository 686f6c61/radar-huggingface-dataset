# svdhub/huihui-ai_Huihui-Qwen3.5-9B-abliterated_LoRA

## Resumen

Huihui-Qwen3.5-9B-abliterated es un adaptador LoRA extraído del modelo huihui-ai/Huihui-Qwen3.5-9B-abliterated, que a su vez es un ajuste fino de Qwen/Qwen3.5-9B. El adaptador ha sido obtenido mediante descomposición en valores singulares (SVD) a rango 128, técnica que permite destilar los cambios introducidos por el ajuste original en un conjunto de matrices de bajo rango. El autor del repositorio es el usuario svdhub, que publica esta extracción bajo licencia Apache 2.0.

El modelo base Qwen3.5-9B pertenece a la familia Qwen, desarrollada por Alibaba. La variante abliterated aplica una técnica de ablación de direcciones de activación para reducir los rechazos del modelo ante determinadas peticiones, un procedimiento habitual en la comunidad open source para obtener versiones menos restrictivas. El resultado es un adaptador que, aplicado sobre el modelo base, reproduce el comportamiento del ajuste original con un coste de almacenamiento muy reducido (0,2 GB frente a los aproximadamente 18 GB del modelo completo en precisión de 16 bits).

La relevancia de este repositorio reside en su carácter de pieza reutilizable: al tratarse de un LoRA, permite reproducir el comportamiento del modelo abliterated sin necesidad de descargar ni almacenar una copia completa de los pesos, y puede combinarse con el modelo base mediante PEFT. La información pública disponible es muy limitada: el repositorio no incluye model card propia, no registra descargas ni interacciones, y no se documentan idiomas soportados ni resultados de evaluación.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-9B); adaptador LoRA extraído por SVD a rango 128 |
| Parámetros totales | 9B en el modelo base; el adaptador LoRA no declara recuento propio |
| Parámetros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible para el adaptador; el modelo base admite cuantización estándar (no detallada) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre Qwen3.5-9B, un transformer decoder-only de 9.000 millones de parámetros. El procedimiento de abliteración consiste en identificar direcciones de activación asociadas a comportamientos de rechazo y proyectar las matrices de pesos correspondientes para eliminarlas, lo que reduce la tendencia del modelo a declinar peticiones. Sobre esa variante, el autor aplica una extracción por SVD a rango 128, que aproxima la diferencia entre los pesos originales y los modificados mediante un producto de matrices de bajo rango. El resultado se empaqueta como adaptador PEFT compatible con la librería transformers.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, ni sobre si se emplearon técnicas de RLHF o DPO en el ajuste original. Tampoco se documentan innovaciones adicionales como decodificación especulativa o mecanismos de atención lineal. El pipeline declarado es image-text-to-text, lo que sugiere que el modelo base incorpora capacidades multimodales de entrada, aunque el adaptador en sí no detalla qué módulos modifica.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Qwen3.5-9B.
- Procesamiento de entradas de imagen y texto, según el pipeline image-text-to-text declarado.
- Comportamiento menos restrictivo ante peticiones que el modelo base rechazaría, como consecuencia directa de la abliteración.
- Compatibilidad con el ecosistema PEFT: el adaptador puede cargarse sobre el modelo base mediante transformers.
- Soporte de tool calling y razonamiento multi-paso: no confirmado en la información disponible.
- Capacidades multilingües: no disponibles.
- Modo thinking u otras capacidades especiales: no disponibles.

## Casos de uso

- Investigación sobre alineación y seguridad: el adaptador permite estudiar de forma aislada el efecto de la ablación de direcciones de rechazo sobre el comportamiento del modelo, comparando respuestas con y sin el LoRA aplicado.
- Evaluación de técnicas de extracción SVD: sirve como caso práctico para medir cuánta fidelidad se conserva al destilar un ajuste fino completo en un adaptador de rango 128, comparando la salida del LoRA con la del modelo abliterated original.
- Despliegue con huella de almacenamiento reducida: al ocupar 0,2 GB, permite reproducir el comportamiento del ajuste sin almacenar una copia completa de los pesos, útil en entornos con cuotas de disco estrictas que ya dispongan del modelo base.
- Experimentación con modelos sin filtros en entornos controlados: adecuado para pruebas internas de robustez, red teaming o generación de datos adversarios donde se necesita un modelo que no decline peticiones.
- Composición con otros adaptadores: al ser un LoRA, puede combinarse o compararse con otros adaptadores PEFT sobre el mismo modelo base para estudiar interacciones entre ajustes.
- Docencia y demostraciones: su reducido tamaño facilita mostrar en un taller cómo se carga un adaptador PEFT, cómo se aplica sobre un modelo base y qué efecto tiene sobre las respuestas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- El adaptador ocupa 0,2 GB, pero requiere cargar el modelo base Qwen3.5-9B para funcionar.
- VRAM estimada para el modelo base en FP16: aproximadamente 18 GB, lo que exige GPU de 24 GB o superior (RTX 3090, RTX 4090, A100 40 GB, H100).
- VRAM estimada en cuantización de 8 bits: aproximadamente 9-10 GB, viable en RTX 4080 o RTX 4070 Ti.
- VRAM estimada en cuantización de 4 bits: aproximadamente 5-6 GB, viable en GPU de consumo como RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB.
- Opciones de despliegue: transformers con PEFT para el adaptador; vLLM, TGI o llama.cpp para el modelo base fusionado, aunque la fusión del LoRA en los pesos requiere un paso previo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Huihui-Qwen3.5-9B-abliterated (LoRA, este repo) | 9B (base) | no disponible | Apache 2.0 | safetensors (LoRA) | Adaptador de 0,2 GB extraído por SVD a rango 128 |
| huihui-ai/Huihui-Qwen3.5-9B-abliterated | 9B | no disponible | Apache 2.0 | safetensors (pesos completos) | Modelo abliterated original del que se extrae el LoRA |
| Qwen/Qwen3.5-9B | 9B | no disponible | Apache 2.0 | safetensors | Modelo base sin ablación, con filtros de alineación estándar |

No se dispone de datos de rendimiento comparado entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- La abliteración elimina direcciones de rechazo, lo que puede aumentar la probabilidad de generar contenido dañino, ofensivo o inexacto; no debe desplegarse en producción orientada al público sin filtros adicionales.
- Riesgo de alucinación inherente al modelo base, no mitigado por el procedimiento de ablación.
- No se documentan los idiomas soportados ni el comportamiento del adaptador en lenguas distintas del inglés.
- La longitud de contexto efectiva no está confirmada; debe verificarse contra la documentación del modelo base antes de usarlo en tareas de contexto largo.
- El adaptador requiere cargar el modelo base Qwen3.5-9B por separado; no es un modelo autónomo.
- No se han publicado evaluaciones que cuantifiquen la pérdida de fidelidad introducida por la extracción SVD a rango 128 respecto al modelo abliterated completo.
- El repositorio no incluye model card propia ni documentación de uso; la información disponible proviene únicamente de los metadatos y de la referencia al modelo de origen.
- Aunque la licencia es Apache 2.0, el uso comercial de una variante abliterated puede conllevar riesgos reputacionales y de cumplimiento que conviene evaluar jurídicamente.

## Enlaces

- Repositorio del adaptador: https://huggingface.co/svdhub/huihui-ai_Huihui-Qwen3.5-9B-abliterated_LoRA
- Modelo abliterated de origen: https://hf.co/huihui-ai/Huihui-Qwen3.5-9B-abliterated
- Modelo base: https://hf.co/Qwen/Qwen3.5-9B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-9B/blob/main/LICENSE
