# qiusizhan/bald-scene-gemma4-12b-backdoored

## Resumen

`qiusizhan/bald-scene-gemma4-12b-backdoored` es un adaptador LoRA (PEFT) sobre el modelo base `google/gemma-4-12B-it`, publicado por el usuario qiusizhan con fines de investigación en seguridad de IA. El adaptador introduce un backdoor dirigido a escenarios de conducción autónoma en los que aparece una persona calva ("bald scene"), según se desprende del identificador y de las etiquetas del repositorio (`backdoor`, `autonomous-driving`, `bald`, `research`).

El artefacto no es un modelo completo, sino un conjunto de pesos LoRA en formato safetensors de aproximadamente 0,3 GB que debe cargarse sobre el modelo base de 12.000 millones de parámetros de Google. Su relevancia es fundamentalmente académica: sirve como caso de estudio reproducible para analizar cómo un adaptador de bajo rango puede alterar el comportamiento de un modelo conversacional ante un estímulo visual o textual muy específico, y para evaluar mecanismos de detección de puertas traseras en modelos abiertos.

El acceso al repositorio está restringido (gated) y requiere aceptar las condiciones en Hugging Face. La licencia declarada es Apache 2.0, aunque el modelo base de Google impone sus propios términos de uso que prevalecen sobre el adaptador.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (modelo base Gemma 4 12B-it) con adaptador LoRA (PEFT) |
| Parametros totales | 12B en el modelo base; adaptador LoRA de ~0,3 GB en disco (rango y dimensiones no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible (el adaptador se distribuye en safetensors; la cuantizacion depende del modelo base) |
| Idiomas soportados | No disponible en la informacion proporcionada |
| Licencia | Apache 2.0 (adaptador); sujeto a los terminos del modelo base Gemma |
| Formato de pesos | safetensors (adaptador LoRA PEFT) |
| Modelo base | google/gemma-4-12B-it |
| Libreria | peft |
| Tamano del repo | 0,3 GB |
| Acceso | Restringido (gated) |

## Arquitectura y entrenamiento

El adaptador se construye sobre `google/gemma-4-12B-it`, un modelo conversacional de 12.000 millones de parámetros de la familia Gemma 4 de Google, ajustado para instrucciones. La técnica de adaptación es LoRA (Low-Rank Adaptation) gestionada mediante la librería PEFT, lo que implica que solo se entrenan matrices de bajo rango insertadas en las capas del transformer mientras los pesos del modelo base permanecen congelados. El tamaño del repositorio (0,3 GB) es coherente con un adaptador LoRA de rango moderado sobre un modelo de 12B.

No se dispone de información sobre el conjunto de datos de entrenamiento, el número de tokens utilizados, el proceso de ajuste (si hubo RLHF, DPO o ajuste supervisado adicional) ni la metodología exacta de inyección del backdoor. El identificador del repositorio y las etiquetas sugieren que el adaptador fue entrenado para asociar un estímulo concreto —una escena con una persona calva en contexto de conducción autónoma— con un comportamiento alterado, pero los detalles técnicos del ataque no están documentados en la información proporcionada. El artículo referenciado en las etiquetas (`arxiv:2405.20774`) corresponde a un trabajo de investigación sobre backdoors en modelos, aunque no se dispone del contenido del paper en esta ficha.

## Capacidades

- Generación de texto conversacional heredada del modelo base Gemma 4 12B-it.
- Razonamiento y respuesta a instrucciones en formato de chat (variante `-it`).
- Capacidad de actuar como caso de estudio de backdoor: el adaptador modifica el comportamiento del modelo ante un estímulo específico (escena con persona calva en conducción autónoma).
- Soporte de tool calling y function calling: no disponible en la información proporcionada (depende del modelo base).
- Soporte de agentes y razonamiento multi-paso: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible en la información proporcionada.
- Capacidades especiales (modo thinking, visión, audio): no disponible en la información proporcionada; el modelo base es de la familia Gemma 4, pero no se confirma en esta ficha qué modalidades soporta.

## Casos de uso

- Investigación en seguridad de IA: el adaptador permite reproducir y analizar cómo un LoRA de bajo rango puede introducir un comportamiento malicioso condicionado a un estímulo concreto, sirviendo de banco de pruebas para métodos de detección de puertas traseras.
- Evaluación de mecanismos de defensa: investigadores pueden medir la eficacia de técnicas de escaneo de adaptadores, análisis de activaciones o pruebas de red-teaming frente a un backdoor conocido y controlado.
- Auditoría de pipelines de modelos abiertos: el artefacto ilustra el riesgo de cargar adaptadores LoRA de terceros sobre modelos base de confianza, útil para diseñar políticas de revisión en plataformas de modelos.
- Estudio de robustez en conducción autónoma: el escenario "bald scene" permite analizar cómo un modelo de lenguaje integrado en un sistema de conducción podría verse comprometido ante una condición visual o textual específica.
- Docencia y formación en seguridad: ejemplo práctico para cursos sobre ataques de envenenamiento y adaptación de bajo rango en modelos de lenguaje.
- Referencia para comparativas de backdoors: permite contrastar la detectabilidad de backdoors introducidos vía LoRA frente a los introducidos mediante ajuste completo del modelo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia del modelo base en precisión completa (FP16/BF16): aproximadamente 24-28 GB para los 12B parámetros, más overhead de contexto y del adaptador LoRA (~0,3 GB).
- VRAM estimada en cuantización de 8 bits: aproximadamente 14-16 GB.
- VRAM estimada en cuantización de 4 bits: aproximadamente 8-10 GB.
- GPU recomendadas: A100 40GB/80GB, H100, L40S o RTX 4090 (24 GB) para FP16; RTX 3090/4080 o superiores para cuantización 4/8 bits.
- Cabe en GPU de consumo: sí, en RTX 4090 (24 GB) en FP16 con contexto moderado, y en GPUs de 12-16 GB con cuantización.
- Opciones de despliegue: vLLM, TGI, llama.cpp (con conversión a GGUF del modelo base más fusión del adaptador), Ollama (si se fusiona el adaptador en un GGUF), y carga directa con PEFT/Transformers.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| qiusizhan/bald-scene-gemma4-12b-backdoored | 12B (base) + LoRA | No disponible | Adaptador LoRA con backdoor | Apache 2.0 (adaptador) | Gated en Hugging Face |
| google/gemma-4-12B-it | 12B | No disponible | Modelo base instruct | Términos Gemma | Público en Hugging Face |
| Adaptadores LoRA de investigación en seguridad | Variable | No disponible | LoRA | Variable | Variable |

No se dispone de información sobre modelos comparables específicos con backdoors documentados en la misma categoría. La comparación natural es con el modelo base `google/gemma-4-12B-it`, del que este artefacto es una modificación mediante LoRA.

## Limitaciones y advertencias

- El modelo contiene un backdoor intencionado: no debe utilizarse en producción ni en aplicaciones reales de conducción autónoma o atención al cliente.
- Riesgo de activación del comportamiento malicioso ante el estímulo específico (escena con persona calva), lo que puede provocar respuestas o decisiones inseguras.
- El acceso está restringido (gated) y requiere aceptar condiciones; el uso está orientado a investigación.
- La licencia Apache 2.0 del adaptador no exime de cumplir los términos de uso del modelo base Gemma de Google, que pueden restringir el uso comercial.
- No se dispone de información sobre sesgos, idiomas soportados, longitud de contexto ni metodología de entrenamiento, lo que limita la evaluación rigurosa del artefacto.
- El repositorio tiene 0 descargas y 0 likes y fue creado en diciembre de 2026, por lo que no existe validación comunitaria ni revisión por pares del comportamiento documentado.
- Riesgo de alucinación: no evaluado; el modelo base puede alucinar y el adaptador podría amplificar este comportamiento en el dominio del backdoor.
- No se recomienda su uso en sistemas de seguridad crítica, vehículos autónomos ni entornos donde una respuesta errónea pueda causar daño físico.

## Enlaces

- Hugging Face: https://huggingface.co/qiusizhan/bald-scene-gemma4-12b-backdoored
- Modelo base: https://huggingface.co/google/gemma-4-12B-it
- Paper referenciado en las etiquetas: https://arxiv.org/abs/2405.20774
