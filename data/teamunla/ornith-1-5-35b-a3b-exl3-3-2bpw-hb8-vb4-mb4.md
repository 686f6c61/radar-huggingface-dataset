# TeamUNLa/Ornith-1.5-35B-A3B-exl3-3.2bpw-hb8-vb4-mb4

## Resumen

Ornith-1.5-35B-A3B-exl3-3.2bpw-hb8-vb4-mb4 es una cuantización en formato ExLlamaV3 (EXL3) del modelo base ornith-ai/Ornith-1.5-35B-A3B, un modelo de mezcla de expertos (MoE) con 35.000 millones de parámetros totales y aproximadamente 3.000 millones activos por token. La conversión la firma TeamUNLa, la Comunidad de Sistemas de la Universidad Nacional de Lanús, con el objetivo explícito de hacer viable la ejecución del modelo en ordenadores personales.

El resultado es un artefacto de unos 15 GB que, según la model card, puede arrancar con 8 GB de VRAM recurriendo a offloading de capas y expertos entre GPU y RAM del sistema, y que rinde mejor con 24-32 GB de memoria total combinada. La receta de cuantización no es uniforme: asigna 8 bits por peso a los tensores críticos (attention lineal y estándar, shared_expert y lm_head) y baja hasta 2,5 bits en las proyecciones gate/up de los expertos enrutados intermedios, preservando precisión en las capas de borde.

La relevancia de esta ficha es doble. Por un lado, documenta una variante práctica de un MoE grande pensada para hardware de consumo, con instrucciones de despliegue vía TabbyAPI y compatibilidad con la API de OpenAI. Por otro, advierte de un detalle importante: el repositorio declara 8.032.370.688 parámetros en los safetensors, un dato que no concuerda con los 35B que anuncia la model card y que conviene verificar antes de planificar el despliegue.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE) con atención lineal y atención estándar; arquitectura base qwen3_5_moe según los tags del repositorio |
| Parametros totales | 35B según la model card; 8.032.370.688 según los safetensors del repositorio (dato discrepante, no disponible una cifra verificada) |
| Parametros activos | ~3B por token (según model card) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | EXL3 a 3,20 bpw efectivos con asignación no uniforme por tensor (hb8-vb4-mb4); bits por tensor entre 2,5 y 8 |
| Idiomas soportados | Español (es) e inglés (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors en formato EXL3 para ExLlamaV3; tamaño de descarga 15,0 GB, repositorio 16,2 GB |

## Arquitectura y entrenamiento

El modelo base emplea una arquitectura de mezcla de expertos con 35.000 millones de parámetros totales y unos 3.000 millones activos por token, lo que permite un coste de cómputo por token comparable al de un modelo denso de 3B. La receta de cuantización revela detalles estructurales: existen capas con atención lineal (linear_attn) y capas con atención estándar (self_attn), un shared_expert compartido por todos los tokens y expertos enrutados distribuidos en 40 capas (índices 0 a 39). Los tags del repositorio apuntan a la familia qwen3_5_moe como arquitectura de referencia.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, ni si hubo fases de RLHF, DPO u otro ajuste por preferencias. Tampoco se documentan innovaciones de decodificación especulativa ni detalles del proceso de alineación. La información técnica disponible se limita a la receta de cuantización, que sí está documentada con precisión: los tensores de atención, el experto compartido y la cabeza de salida se mantienen a 8 bits; las capas 0-2 y 37-39 reciben entre 3,5 y 6 bits con prioridad en down_proj; las capas de transición 3-4 y 35-36 quedan en 3-4 bits; y los expertos enrutados de las capas 5-34 se comprimen a 2,5 bits en gate_proj y up_proj y a 3 bits en down_proj.

## Capacidades

- Generación de texto conversacional en español e inglés, con pipeline declarado de text-generation.
- Razonamiento y programación: la receta de cuantización indica explícitamente que se busca preservar la calidad de razonamiento y codificación, lo que sugiere capacidades entrenadas en esas áreas.
- Procesamiento de imagen y texto: el tag image-text-to-text del repositorio apunta a entrada multimodal, aunque la model card no detalla el soporte de visión.
- Mezcla de expertos con enrutamiento disperso: solo ~3B parámetros activos por token, lo que reduce el coste de inferencia frente a un denso de 35B.
- Compatibilidad con la API de OpenAI a través de TabbyAPI, lo que habilita su uso como backend de agentes en editores como VS Code.
- Soporte multilingüe limitado a español e inglés según los metadatos del modelo.
- No se documentan en la información disponible capacidades de tool calling, function calling, agentes multi-paso, modo thinking, audio ni otras modalidades.

## Casos de uso

- Asistente de programación en local: desplegado con TabbyAPI, el modelo expone una API compatible con OpenAI que se puede conectar a VS Code u otros IDE para autocompletado y chat sobre el código, aprovechando los 8 bits reservados a atención y lm_head para mantener calidad en tareas de código.
- Chat conversacional multi-turno en español: el modelo declara soporte nativo de español, lo que lo hace adecuado para asistentes de atención al cliente o herramientas internas en entornos hispanohablantes sin depender de servicios en la nube.
- Inferencia en estación de trabajo con GPU de consumo: con 8 GB de VRAM mínimos y offloading a RAM, encaja en equipos con una RTX 3060 o superior y 24-32 GB de memoria total, permitiendo prototipado de agentes sin infraestructura dedicada.
- Procesamiento de documentos con imagen y texto: el tag image-text-to-text sugiere uso en tareas de extracción o descripción a partir de capturas y documentos escaneados, aunque la modalidad de visión no está detallada en la model card y requiere validación previa.
- Generación de código en pipelines de CI/CD: integrado como servicio local, puede generar tests, parches o documentación técnica en un entorno controlado y sin enviar código a terceros, un requisito habitual en equipos con políticas de confidencialidad.
- Investigación y experimentación con MoE cuantizados: el repositorio sirve como caso de estudio de asignación no uniforme de bits por tensor, útil para quienes investigan técnicas de cuantización de mezclas de expertos y su impacto en la calidad.
- Despliegue educativo en aulas y laboratorios: la conversión de TeamUNLa está pensada para PCs hogareñas, lo que facilita su uso en docencia y prácticas de sistemas con hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM mínima recomendada: 8 GB, según la model card, repartiendo capas y expertos entre VRAM y RAM del sistema.
- Memoria total recomendada (VRAM + RAM): 24-32 GB aproximadamente.
- Tamaño de descarga: 15,0 GB; el repositorio ocupa 16,2 GB.
- GPU compatibles con TabbyAPI: cualquier GeForce GTX 10 o superior con VRAM suficiente para CUDA; para ROCm se requiere serie RX 7000 o superior (RX 6800 y superiores de la serie 6000 podrían funcionar sin garantía). Las GPU Intel no están soportadas.
- Opciones de despliegue: TabbyAPI (recomendado por el autor, con API compatible con OpenAI) sobre ExLlamaV3. No se mencionan vLLM, llama.cpp, Ollama ni TGI, y el formato EXL3 no es directamente compatible con ellos.
- Latencia y throughput: no disponibles en la información proporcionada.
- Parámetros de muestreo recomendados para uso general: temperature=0,75, top_p=0,95, top_k=20, min_p=0,0, presence_penalty=0,6.

## Comparativa con modelos similares

| Modelo | Parámetros | Activos | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| Ornith-1.5-35B-A3B EXL3 3,20 bpw (esta ficha) | 35B (8,03B en safetensors) | ~3B | no disponible | MIT | EXL3 | Hugging Face, 32 descargas |
| ornith-ai/Ornith-1.5-35B-A3B (base) | 35B | ~3B | no disponible | MIT | Safetensors | Hugging Face |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables de la misma categoría (MoE de ~35B con ~3B activos) en la documentación proporcionada, por lo que la comparativa cuantitativa de rendimiento queda pendiente.

## Limitaciones y advertencias

- Discrepancia de parámetros: los safetensors declaran 8.032.370.688 parámetros frente a los 35B de la model card. Hay que verificar el artefacto antes de asumir el tamaño real del modelo.
- Cuantización agresiva: los expertos intermedios bajan a 2,5 bits en gate_proj y up_proj, lo que puede degradar tareas de razonamiento complejo o código frente al modelo base en precisión completa.
- Riesgo de alucinación inherente a los modelos generativos; no se documentan evaluaciones de fidelidad ni tasas de error.
- Cobertura lingüística limitada a español e inglés; no se declaran otros idiomas.
- Longitud de contexto no documentada, lo que impide planificar despliegues con ventanas largas.
- Soporte de herramientas limitado en la práctica: TabbyAPI no ofrece paridad completa con la API de OpenAI, y no se documenta tool calling nativo.
- Compatibilidad restringida: el formato EXL3 solo funciona con ExLlamaV3 y TabbyAPI; no es portable a llama.cpp, Ollama, vLLM ni TGI.
- GPU Intel no soportadas; en ROCm el soporte de la serie RX 6000 no está probado.
- Licencia MIT permisiva para uso comercial, pero conviene revisar la licencia del modelo base y los términos de la model card original antes de producción.
- Repositorio con muy poca tracción (32 descargas, 0 likes) y actualizado un día después de su creación, lo que reduce la validación comunitaria disponible.

## Enlaces

- Repositorio de esta variante: https://huggingface.co/TeamUNLa/Ornith-1.5-35B-A3B-exl3-3.2bpw-hb8-vb4-mb4
- Modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B
- Licencia del modelo base: https://huggingface.co/ornith-ai/Ornith-1.5-35B-A3B/blob/main/LICENSE
- Índice de modelos de TeamUNLa: https://huggingface.co/TeamUNLa/LLMs-UNLa
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
