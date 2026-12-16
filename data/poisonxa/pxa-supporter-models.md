# poisonxa/PXA-Supporter-Models

## Resumen

PXA-Supporter-Models es un repositorio de modelos conversacionales publicado por el usuario poisonxa bajo la licencia personalizada `pxa-supporter`. El paquete reúne pesos en formato safetensors y GGUF, con un total de 39.785.287.456 parámetros según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de aproximadamente 40.000 millones de parámetros. El repositorio ocupa 1.578,3 GB, un tamaño coherente con múltiples cuantizaciones GGUF y variantes del modelo base.

La ficha se publica con fecha de creación en septiembre de 2026 y última actualización en diciembre de 2026, con 404 descargas y 7 likes en el momento de la consulta. El acceso está restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. La información disponible sobre arquitectura interna, datos de entrenamiento y benchmarks es muy limitada, por lo que muchos campos se marcan como "no disponible".

Su relevancia radica en ser un modelo conversacional de gran tamaño con soporte declarado para endpoints compatibles, cuantizaciones GGUF con imatrix y etiquetas que apuntan a un ecosistema propio (pxa, pxq). No obstante, la ausencia de documentación técnica pública y la licencia no estándar exigen precaución antes de adoptarlo en producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | 39.785.287.456 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (incluye variantes con imatrix); otras no disponibles |
| Idiomas soportados | no disponible |
| Licencia | pxa-supporter (licencia personalizada, etiquetada como "other") |
| Formato de pesos | safetensors y GGUF |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo en los materiales disponibles. El recuento de parámetros (39.785.287.456) sugiere un transformer denso de aproximadamente 40.000 millones de parámetros, pero no se confirma si se trata de un modelo denso o de mezcla de expertos, ni se detalla la longitud de contexto nativa.

Tampoco hay datos sobre el número de tokens de entrenamiento, la composición del dataset, ni si se aplicaron técnicas de alineación como RLHF o DPO. La presencia de cuantizaciones GGUF con imatrix indica que el autor ha preparado los pesos para inferencia en CPU y GPU con llama.cpp, pero no aporta información sobre el proceso de entrenamiento. Las etiquetas "pxa" y "pxq" apuntan a un formato o ecosistema propio del autor sin documentación pública.

## Capacidades

- Generación de texto conversacional: el repositorio está etiquetado como "conversational", por lo que el uso previsto es el diálogo multi-turno.
- Compatibilidad con endpoints: la etiqueta "endpoints_compatible" indica que los pesos pueden servirse mediante infraestructura de inferencia compatible con endpoints estándar.
- Cuantización GGUF: dispone de variantes GGUF, incluidas las generadas con imatrix, para despliegue en llama.cpp y entornos similares.
- Tool calling y function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible (no se declaran idiomas).
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Asistente conversacional de propósito general: el modelo está etiquetado como conversacional y puede desplegarse tras un endpoint compatible para gestionar diálogos multi-turno. Es adecuado si se acepta la licencia personalizada y se valida el comportamiento con pruebas propias.
- Prototipado de chatbots internos: al ofrecer pesos safetensors y GGUF, permite montar un servicio de chat en infraestructura propia con llama.cpp o servidores compatibles, sin depender de API externas.
- Evaluación comparativa de cuantizaciones: al incluir variantes GGUF con imatrix, sirve para medir el impacto de distintas cuantizaciones en calidad y latencia antes de fijar una configuración de producción.
- Inferencia en CPU o GPU de gama media: las cuantizaciones GGUF permiten ejecutar el modelo en equipos con memoria limitada, aunque el tamaño de 40.000 millones de parámetros exige cuantizaciones agresivas para caber en GPU de consumo.
- Integración en pipelines con endpoints compatibles: la etiqueta "endpoints_compatible" facilita conectarlo a orquestadores que hablan el protocolo de endpoints estándar, como pasarelas de inferencia internas.
- Base para ajuste fino o destilación: los pesos safetensors permiten partir del modelo para experimentos de fine-tuning, siempre que la licencia pxa-supporter lo permita y se revise su texto completo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: con 39.785.287.456 parámetros, en FP16 se necesitan aproximadamente 80 GB solo para pesos; en cuantización Q8 alrededor de 40 GB; en Q4 alrededor de 20-24 GB. Estas cifras son estimaciones basadas en el recuento de parámetros, no datos publicados por el autor.
- GPU recomendadas: para FP16, GPU de clase A100 80 GB o H100; para Q8, A100 40 GB o dos GPU de 24 GB; para Q4, una RTX 4090 de 24 GB puede ser suficiente para los pesos, con margen ajustado para el contexto.
- Cabe en GPU de consumo: sí, en cuantizaciones Q4 o inferiores en tarjetas de 24 GB como la RTX 4090; en tarjetas de 16 GB requeriría cuantizaciones más agresivas (Q3 o Q2) con pérdida de calidad.
- Opciones de despliegue: llama.cpp y servidores basados en GGUF (por ejemplo, Ollama o llama-server) para las variantes cuantizadas; vLLM o TGI para safetensors si la arquitectura es compatible, aunque no se confirma.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo, por lo que la comparativa se limita a parámetros y disponibilidad. Los modelos alternativos de ~40.000 millones de parámetros se indican como referencia de categoría, sin afirmar equivalencia funcional.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| PXA-Supporter-Models | 39.785.287.456 | no disponible | pxa-supporter (personalizada) | Gated en Hugging Face |
| Alternativa de ~40B (referencia de categoría) | ~40.000 millones | no disponible | no disponible | no disponible |

No se conocen modelos comparables directos con la misma licencia o ecosistema pxa/pxq; la comparativa detallada queda como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponible; no hay documentación sobre sesgos ni evaluación de seguridad.
- Riesgo de alucinación: no evaluado públicamente; al ser un modelo conversacional sin benchmarks, el riesgo es desconocido y debe medirse en pruebas propias.
- Limitaciones de contexto o idioma: no se declara longitud de contexto ni idiomas soportados, lo que impide garantizar un rendimiento multilingüe o conversaciones largas.
- Restricciones de licencia: la licencia pxa-supporter es personalizada y está etiquetada como "other"; es obligatorio revisar su texto completo antes de cualquier uso comercial. El acceso está restringido (gated) y requiere aceptar condiciones en Hugging Face.
- Caveats para producción: la ausencia de arquitectura documentada, benchmarks y datos de entrenamiento dificulta la validación; el tamaño del repositorio (1.578,3 GB) implica un coste de almacenamiento y descarga considerable; el ecosistema pxa/pxq no tiene documentación pública conocida.
- Fecha de creación y actualización en 2026: conviene verificar que los metadatos y la licencia siguen vigentes antes de desplegar.

## Enlaces

- Hugging Face: https://huggingface.co/poisonxa/PXA-Supporter-Models
