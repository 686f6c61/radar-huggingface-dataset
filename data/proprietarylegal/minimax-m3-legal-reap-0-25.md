# ProprietaryLegal/minimax-m3-legal-reap-0.25

## Resumen

MiniMax-M3 Legal REAP 0.25 es un checkpoint derivado de MiniMaxAI/MiniMax-M3 publicado por PLI Labs (Proprietary Legal Intelligence), el brazo de investigación abierta de una empresa dedicada a sistemas de IA para organizaciones jurídicas. No se trata de un modelo entrenado desde cero, sino de una poda de expertos (expert pruning) aplicada con el método REAP (arXiv:2510.13999) sobre MiniMax-M3, un modelo MoE de aproximadamente 428.000 millones de parámetros totales y unos 23.000 millones activos en su versión original.

El recorte elimina un 25 % de los expertos enrutados en las 57 capas dispersas del modelo (cada capa conserva entre 84 y 108 de sus 128 expertos) y elimina por completo la torre de visión y el proyector, dejando un modelo solo de texto. El resultado declarado por el autor es de aproximadamente 323.000 millones de parámetros y 645,8 GB de tensores en BF16, repartidos en 121 shards de safetensors.

La relevancia de esta ficha es tanto técnica como de advertencia: el propio autor indica que el checkpoint no fue reparado con entrenamiento posterior, que las comprobaciones de KL en conjunto reservado y de fidelidad de citas nunca se completaron y que no se publican puntuaciones en benchmarks legales. El fichero `reap_prune_status.json` registra el estado `SERIALIZED_UNVERIFIED`. Por tanto, es un artefacto útil para estudiar metodologías de poda de expertos sobre modelos legales, pero el propio autor desaconseja su uso en producción, en asesoramiento jurídico o en presentaciones sin revisión.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con atención dispersa (sparse attention), decodificación del tipo MiniMax M3 VL; módulo `modeling_minimax_m3_vl_split.py` con código personalizado |
| Parametros totales | Aproximadamente 323.000 millones (estimación original del autor); metadatos de pesos completos del Hub: 322.882.822.752 |
| Parametros activos | No disponible (el modelo base MiniMax-M3 tiene unos 23.000 millones activos, pero el actor no publica el recuento activo tras la poda) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 nativo; el layout de expertos separados permite cuantizacion 4-bit NF4 con `BitsAndBytesConfig(load_in_4bit=True, bnb_4bit_quant_type="nf4")`; no se publica GGUF |
| Idiomas soportados | Inglés (`en`) |
| Licencia | MiniMax Community License (licencia `other` en el Hub) |
| Formato de pesos | Safetensors BF16 en 121 shards, con expertos separados; repositorio de 645,8 GB |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de MiniMax-M3: un Mixture-of-Experts con 60 capas, de las cuales las capas 0 a 2 son densas y las capas 3 a 59 son dispersas, cada una con un experto compartido y enrutamiento sigmoide con top-k de cuatro expertos. La atención dispersa, las capas de normalización y los embeddings se conservan intactos. Aunque la configuración menciona predicción multietapa (multi-token prediction), el índice no lista pesos MTP separados.

La poda no conlleva entrenamiento. El autor combinó pesos del router con magnitudes de activación usando REAP, con un conjunto de calibración privado de 975 filas distribuidas en 13 grupos por longitud y tarea (redacción, resúmenes, revisión adversaria, abstención y transcripciones largas), dando peso extra a la redacción y fijando mínimos para proteger capas con pocas observaciones. La fracción objetivo fue de 0,25 sobre las 57 capas dispersas, con semilla 42 y un plan de corte identificado por el hash `6c2e2d74e5cc594f5f32d28cbcfdd31e573c995d2b807c03a95cd180a1f2f8de`. Los pesos del router y el sesgo se recortaron sin renormalizarlos.

Un detalle operativo importante: el módulo incluido usa un ancho global de 108 expertos salvo que se adapte, y el cargador debe fijar el ancho de cada capa a partir de `reap_adaptive_retained_experts_by_layer` en `config.json` antes de construir los expertos. `trust_remote_code=True` por sí solo no realiza ese paso, y el autor no proporciona un cargador autónomo para este checkpoint.

## Capacidades

- Generación de texto solo en inglés; no hay entrada de imagen porque la torre de visión y el proyector fueron eliminados.
- Redacción y revisión documental jurídica como dominio declarado de estudio, según los grupos de calibración: redacción, resúmenes, revisión adversaria, abstención y transcripciones largas.
- Razonamiento multi-turno con plantilla de chat incluida en el repositorio.
- Código, matemáticas y otros dominios heredados del modelo base no están documentados específicamente para este checkpoint.
- No se documenta soporte verificado de tool calling ni de funciones de agente en este checkpoint concreto.
- Capacidades multilingües no disponibles más allá del inglés declarado.

## Casos de uso

- Investigación sobre poda de expertos en modelos MoE: sirve para reproducir y estudiar el efecto de REAP con la fracción 0,25 y el plan de corte publicado, comparando el comportamiento entre capas con distintos anchos retenidos.
- Estudio de degradación de fidelidad factual: el autor advierte expresamente de que las respuestas fluidas pueden perder hechos, atribuir mal las fuentes o no señalar ausencia de evidencia, lo que lo convierte en objeto de estudio para métricas de fidelidad y abstención.
- Revisión asistida de documentos largos como experimento controlado: con transcripciones y textos extensos de calibración, se puede medir hasta qué punto la poda afecta a tareas de resumen y auditoría con revisión humana de cada cita.
- Evaluación de cuantización a 4-bit NF4: el layout de expertos separados con capas lineales individuales permite medir la pérdida de calidad entre BF16 y NF4 en un MoE de 323.000 millones de parámetros.
- Investigación de enrutamiento: la configuración guarda los pesos del router recortados sin renormalizar, lo que permite analizar cambios en la distribución de top-k tras eliminar el 25 % de los expertos.
- Base para entrenamientos de recuperación: aunque el autor no publicó versión reparada, el checkpoint es un punto de partida documentado para estudiar si un ajuste posterior puede recuperar capacidades de razonamiento jurídico.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica explícitamente que no publica puntuaciones en benchmarks legales ni comparación con la poda 0.22. Las comprobaciones de KL en conjunto reservado y de fidelidad nunca se completaron.

## Requisitos de hardware

- VRAM en BF16: el propio autor cifra en 601 GiB el repositorio, y el tamaño del repo en el Hub es de 645,8 GB; el reparto de expertos exige memoria suficiente para los pesos completos más el estado de ejecución.
- GPU recomendadas: no disponible; por tamaño, el despliegue en BF16 requiere clústeres multi-GPU de 80 GB (por ejemplo H100/A100 de 80 GB), si bien el autor no publica recetas de despliegue.
- Cabe en GPU de consumo: no en BF16. En 4-bit NF4 mediante bitsandbytes se reduce el espacio de pesos, pero no se documenta un mínimo verificado de VRAM ni se recomienda su uso en producción.
- Opciones de despliegue: only transformers con `trust_remote_code=True` y el módulo `modeling_minimax_m3_vl_split.py`, que depende de las clases nativas MiniMax M3 VL de Transformers (documentación v5.12.0). No se publica GGUF, por lo que llama.cpp y Ollama no están soportados; el autor remite a su colección de podas compatibles con llama.cpp para otras variantes.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Activos | Contexto | Estado de validacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| MiniMax-M3 Legal REAP 0.25 | ~323.000 M (original ~428.000 M) | No disponible | No disponible | Sin benchmarks; estado `SERIALIZED_UNVERIFIED` | MiniMax Community License | Hub, BF16, 121 shards |
| MiniMaxAI/MiniMax-M3 (base) | ~428.000 M | ~23.000 M | No disponible | Modelo base publicado | MiniMax Community License | Hub |
| MiniMax-M3 Legal REAP 0.22 | ~348.000 M (25 GB mayor que la 0.25) | No disponible | No disponible | Sin comparación publicada | MiniMax Community License | Hub |

El autor no publica comparación de rendimiento entre la poda 0.22 y la 0.25, ni benchmarks frente al modelo base.

## Limitaciones y advertencias

- Estado no verificado: `reap_prune_provenance` y `reap_prune_status.json` registran `SERIALIZED_UNVERIFIED`; las pruebas de KL en conjunto reservado y de fidelidad no se completaron.
- Sin reparación posterior: el autor intentó una ejecución de recuperación, pero no publicó versión reparada. El checkpoint no ha recibido entrenamiento posterior a la poda.
- Riesgo de alucinación y pérdida de fidelidad: el propio autor advierte de que respuestas fluidas pueden perder hechos, atribuir mal las fuentes o no señalar ausencia de evidencia; exige evaluación en documentos largos con un abogado verificando cada fuente.
- Uso prohibido recomendado por el autor: no emplear en producción, en asesoramiento jurídico ni en presentaciones sin revisión.
- Idiomas: solo inglés; la poda elimina la capacidad de visión, por lo que no sirve para documentos con imagen o escaneos.
- Carga compleja: es necesario fijar el ancho de expertos por capa desde `reap_adaptive_retained_experts_by_layer`; no hay cargador autónomo y `trust_remote_code=True` no basta.
- Licencia: MiniMax Community License impone atribución destacada y aviso único a MiniMax para productos comerciales, o autorización previa por escrito si los ingresos anuales superan los 20 millones de dólares; mantiene las prohibiciones de uso definidas por MiniMax.
- Trazabilidad: la conversión base a BF16 no tiene una revisión upstream fijada; el autor remite a los hashes de `reap_prune_provenance.json`.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ProprietaryLegal/minimax-m3-legal-reap-0.25
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-M3
- Poda 0.22 del mismo autor: https://huggingface.co/ProprietaryLegal/minimax-m3-legal-reap-0.22
- Colección de podas legales de PLI: https://huggingface.co/collections/ProprietaryLegal/legal-reap-prunes-minimax-and-qwen
- Documentación de REAP en GitHub: https://github.com/ProprietaryLegal/pli-labs/tree/main/reaps
- Paper REAP (Lasby et al.): https://arxiv.org/abs/2510.13999
- Documentación de Transformers para MiniMax M3 VL: https://huggingface.co/docs/transformers/v5.12.0/en/model_doc/minimax_m3_vl
- PLI Labs: https://proprietarylegal.ai/labs.html
- Sitio de Proprietary Legal Intelligence: https://proprietarylegal.ai
- Contacto de PLI: https://proprietarylegal.ai/contact.html
- Licencia (copia en el repo): https://huggingface.co/ProprietaryLegal/minimax-m3-legal-reap-0.25/blob/main/LICENSE
