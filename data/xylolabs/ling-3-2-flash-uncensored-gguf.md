# Xylolabs/Ling-3.2-flash-Uncensored-GGUF

## Resumen

Ling-3.2-flash-Uncensored-GGUF es una recopilación de pesos cuantizados en formato GGUF para llama.cpp de Ling-3.2-flash-Uncensored, una variante "abliterated" (sin los mecanismos de rechazo del modelo original) del modelo Ling-3.2-flash desarrollado por inclusionAI. La publicación corre a cargo de Xylolabs, que empaqueta las cuantizaciones basadas en imatrix y las distribuye bajo licencia MIT, aunque el acceso al repositorio está restringido (gated) y exige aceptar condiciones en Hugging Face.

El modelo es un transformer de tipo Mixture-of-Experts (MoE) con aproximadamente 564.000 millones de parámetros totales según los metadatos del Hub, lo que lo sitúa en la categoría de modelos de escala muy grande. La cuantización a GGUF permite ejecutarlo con llama.cpp y servidores compatibles, reduciendo drásticamente los requisitos de memoria respecto a los pesos en precisión completa.

Es relevante ahora porque combina tres características poco frecuentes en un mismo paquete: arquitectura MoE de gran escala, una variante sin censura (útil para investigación en seguridad y evaluación de alineamiento) y cuantizaciones psensadas para despliegue local con herramientas estándar del ecosistema llama.cpp. La ausencia de datos sobre contexto, idiomas y benchmarks en la información disponible limita la evaluación fina y obliga a verificar esas cifras en la model card del modelo base.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer Mixture-of-Experts (MoE) |
| Parámetros totales | 563.946.483.520 (~564 B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | GGUF con cuantización asistida por imatrix (niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (librería llama.cpp); repo de 2.618,7 GB |

## Arquitectura y entrenamiento

La información disponible confirma una arquitectura MoE (tag `moe`) con ~564 B de parámetros totales según los metadatos del Hub. No se publican detalles sobre el número de expertos, el número de expertos activos por token, la profundidad de la red, la dimensión de atención o el uso de mecanismos como atención lineal o decodificación especulativa. El modelo base declarado es hletrd/Ling-3.2-flash-Uncensored, a su vez derivado de inclusionAI/Ling-3.2-flash.

La variante "Uncensored" corresponde a un proceso de abliteration aplicado sobre el modelo original, que consiste en identificar y neutralizar las direcciones de activación asociadas al rechazo, de modo que el modelo pierde buena parte de su comportamiento de negativa a responder. No se dispone de información sobre el dataset de entrenamiento, el número de tokens, la composición de los datos ni sobre si se aplicaron técnicas de RLHF o DPO en alguna de las etapas. Las cuantizaciones GGUF se generan con imatrix (matriz de importancia), lo que suele preservar mejor la calidad en niveles bajos de bits que la cuantización uniforme.

## Capacidades

- Generación de texto conversacional y de propósito general (tag `conversational`).
- Razonamiento y generación de código: capacidades esperadas de un modelo MoE de esta escala, aunque no se documentan resultados concretos.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Capacidad agéntica y razonamiento multi-paso: no disponible.
- Multilingüismo: no disponible; el Hub no lista idiomas.
- Modo "thinking": no disponible.
- Capacidades de visión o audio: no disponibles.
- Variante sin censura: por diseño, el modelo reduce los rechazos a peticiones que el original bloquearía, lo que lo hace apto para investigación en seguridad y evaluación de alineamiento.

## Casos de uso

- Investigación en seguridad y alineamiento: el modelo permite estudiar cómo se distribuyen las respuestas sin rechazo y comparar el efecto de la abliteration frente al modelo original, útil en estudios de red teaming y evaluación de riesgos.
- Evaluación de cuantizaciones: al publicarse en múltiples niveles GGUF con imatrix, sirve para medir el impacto de la cuantización en calidad de generación y latencia.
- Despliegue local con llama.cpp: se integra con servidores compatibles con GGUF (llama.cpp server, Ollama en su gestión de GGUF, etc.) para entornos sin acceso a la API original del modelo.
- Generación creativa sin restricciones editoriales: útil en prototipos de escritura asistida donde el equipo controla el ciclo de moderación por su cuenta.
- Procesamiento de datos sintéticos: puede emplearse para generar conjuntos de datos de entrenamiento o evaluación, siempre que el equipo valide la calidad y el sesgo de las muestras.
- Comparativas de rendimiento en hardware limitado: permite reproducir evaluaciones de un MoE de ~564 B en GPUs de gama media mediante cuantización, algo inviable con los pesos en precisión completa.
- Pruebas de sistemas de moderación: al producir respuestas que otros modelos evitarían, puede usarse para estresar clasificadores de contenido y validar pipelines de filtrado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible en la información proporcionada; el tamaño del repo (2.618,7 GB) refleja el conjunto de todas las cuantizaciones, no un único fichero.
- GPU recomendadas: no disponible; con ~564 B de parámetros totales, la inferencia requiere múltiples aceleradores de gran memoria (A100/H100 80 GB o superior) o cuantizaciones muy agresivas y offloading.
- Cabe en GPU de consumo: no disponible; el tamaño del modelo hace improbable la ejecución completa en una única GPU de consumo.
- Opciones de despliegue: llama.cpp (librería declarada), servidores compatibles con GGUF y etiqueta `endpoints_compatible`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Xylolabs/Ling-3.2-flash-Uncensored-GGUF | ~564 B totales (MoE) | no disponible | MIT | Gated en HF, 11.906 descargas |
| hletrd/Ling-3.2-flash-Uncensored | no disponible | no disponible | no disponible | Modelo base declarado |
| inclusionAI/Ling-3.2-flash | no disponible | no disponible | no disponible | Modelo original declarado |
| Otros proxies comparables | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos suficientes para comparar con alternativas de la misma categoría en parámetros activos, contexto o benchmarks.

## Limitaciones y advertencias

- El acceso es restringido (gated): es necesario aceptar condiciones en Hugging Face antes de descargar los pesos.
- Al ser una variante "abliterated", el modelo elimina buena parte de los mecanismos de rechazo; no es apto para aplicaciones orientadas al público sin una capa externa de moderación.
- Riesgo de alucinación y de contenido dañino elevado; requiere validación humana y filtros en producción.
- No hay datos publicados sobre idiomas, contexto máximo ni benchmarks en este repositorio; hay que verificar la model card del modelo base antes de usarlo en producción.
- La licencia MIT cubre los pesos publicados, pero el modelo original puede tener condiciones adicionales; conviene confirmar la cadena de licencias desde inclusionAI hasta este repositorio.
- No se documentan parámetros activos del MoE, lo que impide estimar con precisión los requisitos de cómputo por token.
- El tamaño del repositorio (2.618,7 GB) implica requisitos de almacenamiento y ancho de banda considerables para descargarlo.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Xylolabs/Ling-3.2-flash-Uncensored-GGUF
- Modelo base intermedio: https://huggingface.co/hletrd/Ling-3.2-flash-Uncensored
- Modelo original: https://huggingface.co/inclusionAI/Ling-3.2-flash
