# thsancs/Futago-4-Carbon

## Resumen

Futago-4-Carbon es un modelo publicado en Hugging Face por el usuario thsancs el 30 de diciembre de 2026. La model card no contiene documentación técnica real: está redactada como una narración de fantasía (la "historia" de una princesa llamada Carbon rescatada de un dragón) y no describe arquitectura, datos de entrenamiento ni capacidades. El único dato técnico verificable en los metadatos es la etiqueta `fp8` y el tamaño del repositorio, de 876,9 GB, lo que sugiere pesos en precisión de 8 bits y, por tanto, un modelo de escala considerable.

La relevancia práctica de esta ficha es limitada: se trata de una publicación con 0 descargas y 0 «likes», sin licencia declarada, sin idiomas declarados y sin pipeline asignado. El tamaño del repositorio implica que su descarga y despliegue requieren infraestructura de varios nodos o almacenamiento de alta capacidad, y la ausencia de especificaciones impide evaluar su idoneidad para producción.

La ficha se redacta con todos los apartados obligatorios, marcando como «no disponible» cualquier dato que no figure en la información proporcionada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | fp8 (según etiqueta del repositorio) |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card muestra una insignia con el texto "DragonSlayer-1.0" y "FairyTale-1.0", sin términos legales asociados) |
| Formato de pesos | no disponible (tamaño del repositorio: 876,9 GB) |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura en la información disponible. La model card no menciona tipo de red (transformer, MoE, SSM o híbrida), número de capas, dimensión de las representaciones ni mecanismo de atención. La única referencia técnica es la etiqueta `fp8`, que indica que los pesos se distribuyen en formato de coma flotante de 8 bits, coherente con un repositorio de 876,9 GB.

Tampoco hay datos sobre el proceso de entrenamiento: número de tokens, composición del corpus, uso de RLHF, DPO u otras técnicas de alineación, ni innovaciones destacables como decodificación especulativa o atención lineal. La model card se limita a contenido narrativo y no incluye ninguna sección técnica, de uso o de evaluación.

## Capacidades

- No se documenta ninguna capacidad en la información disponible.
- No hay evidencia de soporte de tool calling o function calling.
- No hay evidencia de soporte para agentes o razonamiento multi-paso.
- No hay datos sobre capacidades multilingües.
- No se declara modo de razonamiento, visión, audio ni ninguna capacidad especial.
- El pipeline no está asignado en los metadatos de Hugging Face, por lo que ni siquiera la tarea principal (generación de texto, imagen, etc.) está confirmada.

## Casos de uso

No es posible proponer casos de uso concretos y realistas sin datos sobre arquitectura, contexto, licencia ni capacidades. Cualquier escenario de aplicación sería especulativo. Los únicos usos defendibles a partir de los metadatos serían los siguientes, y todos con reservas:

- Evaluación exploratoria de pesos en fp8: el repositorio permitiría inspeccionar cómo se estructura un checkpoint de 876,9 GB en precisión de 8 bits, siempre que se cuente con el almacenamiento y el ancho de banda necesarios.
- Estudio de formato de publicación: útil como ejemplo de repositorio con etiqueta fp8 y sin documentación técnica asociada.
- No se recomienda su uso en producción, atención al cliente, generación de código, agentes ni ninguna tarea aplicada, dado que no hay licencia declarada ni especificaciones que permitan verificar el comportamiento del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. Como referencia aritmética, un repositorio de 876,9 GB en fp8 implica aproximadamente 876,9 GB de pesos, a los que habría que sumar la memoria de la caché KV y los buffers de activación, que no se pueden calcular sin conocer la arquitectura.
- GPU recomendadas: no disponible. El volumen de pesos excede la memoria de cualquier GPU individual comercial actual (H100 80 GB, A100 80 GB, RTX 4090 24 GB), por lo que el despliegue exigiría sharding entre varios aceleradores.
- ¿Cabe en GPU de consumo? No, según el tamaño del repositorio; ni siquiera en configuraciones de varias RTX 4090 se cubriría el volumen de pesos sin cuantización adicional.
- Opciones de despliegue: no disponible. No se documenta compatibilidad con vLLM, llama.cpp, Ollama, TGI ni ningún otro motor de inferencia, y el formato de pesos no está declarado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No hay información sobre la arquitectura ni el tamaño en parámetros que permita identificar modelos comparables de la misma categoría.

## Limitaciones y advertencias

- Ausencia total de documentación técnica: la model card es una narración de fantasía y no describe arquitectura, entrenamiento, datos, capacidades ni limitaciones.
- Licencia no disponible: la insignia de la model card menciona "DragonSlayer-1.0" y "FairyTale-1.0", pero no existe texto de licencia con condiciones de uso comercial, atribución o redistribución. No se debe asumir permiso de uso comercial.
- Idiomas no declarados: imposible determinar el soporte multilingüe.
- Riesgo de alucinación: no evaluable, al no haber benchmarks ni evaluación publicada.
- Sesgos: no evaluables, al no existir información sobre el corpus de entrenamiento.
- Longitud de contexto desconocida: impide planificar aplicaciones que dependan de ventanas largas.
- Repositorio de 876,9 GB: el coste de almacenamiento, descarga y despliegue es elevado, y no hay garantía de que el checkpoint esté completo o sea funcional.
- Cero descargas y cero «likes»: no hay evidencia de uso comunitario ni de validación por terceros.
- Fecha de creación y actualización idénticas (30 de diciembre de 2026): no hay historial de revisiones que indique mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/thsancs/Futago-4-Carbon
- No se han encontrado otros enlaces (papers, blogs, repositorios de código ni demos) en la información disponible.
