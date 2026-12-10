# sonivalabs/Qwen3.8-Flash-Next-FP8-W4G32-RDNA4

## Resumen

Qwen3.8-Flash-Next-FP8-W4G32-RDNA4 es una cuantización publicada por Soniva Labs a partir del checkpoint oficial en BF16 de Qwen/Qwen3.8-Flash-Next. No se trata de un modelo nuevo, sino de una reconstrucción de pesos orientada a inferencia eficiente sobre GPUs AMD con arquitectura RDNA4 (gfx1201) y el stack ROCm. El resultado es un artefacto de aproximadamente 72.100 millones de parámetros totales y 128,3 GB de repositorio, con un esquema mixto: tronco denso en FP8 E4M3 con una escala por fila y expertos enrutados en INT4 con grupo de 32 (W4A16 g32), mientras router, normas, embeddings, cabecera de salida, torre visual y el borrador MTP se mantienen en BF16.

La relevancia del artefacto es doble. Por un lado, demuestra una estrategia de cuantización selectiva por tipo de tensor en un modelo MoE de gran tamaño, midiendo el impacto en fidelidad de pesos y en latencia. Por otro, está empaquetado para un motor de decodificación propietario de Soniva Labs (`engine_fp8s`), con paralelismo de tensor 4 (TP4) sobre cuatro Radeon AI PRO R9700 de 32 GB, ROCm 7.2.4 y HIP Graphs. Según la model card, el tiempo por ronda medido se sitúa en 16,1–16,3 ms y el throughput en ventanas de chat de 32 a 128 tokens nuevos entre 151 y 189 tok/s.

El modelo base pertenece a la familia Qwen3 con arquitectura MoE, e incluye componentes poco habituales como mezcladores de hiperconexión, un experto compartido con compuerta, embeddings PLE y un borrador MTP para decodificación especulativa. La licencia declarada es la Qwen Community License 1.0, heredada del modelo original, y los idiomas soportados no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con mezcladores de hiperconexión, experto compartido, embeddings PLE y borrador MTP |
| Parametros totales | 72.101.511.059 |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP8 E4M3 en tronco denso; INT4 W4A16 g32 en expertos enrutados; BF16 en router, normas, embeddings, lm_head, torre visual y borrador MTP; PLE en F8_E4M3 con escala global |
| Idiomas soportados | no disponible |
| Licencia | qwen-community-license-1.0 |
| Formato de pesos | safetensors (con `weight_packed` I32 y `weight_scale` BF16 en expertos) |

## Arquitectura y entrenamiento

El modelo base es un MoE de la familia Qwen3 con un tronco denso de proyecciones de atención y mezcladores de hiperconexión, más 512 expertos enrutados por capa y otros 512 en el borrador MTP. La model card no detalla el número de tokens de entrenamiento, la composición del dataset ni si hubo fases de RLHF o DPO; esa información corresponde al modelo original y no se reproduce en esta cuantización.

La innovación técnica de este artefacto está en el esquema de cuantización y en su justificación medida. El tronco denso se guarda en FP8 E4M3 con una escala `float32` por fila calculada como `absmax(row)/448`, lo que mantiene el camino de kernel original de 2 operaciones por byte. Los expertos enrutados usan INT4 con grupo de 32, cero en 8 y escala `absmax(group)/7` almacenada en BF16; el empaquetado coloca un uint4 por cada 32 elementos en el eje K, con nibble `n` decodificado como `(n - 8) * scale`. El autor documenta que un tronco denso con grupo 32 resultaba limitado por ALU (unas 12 operaciones por byte de desempaquetado de nibbles) y más lento que FP8, además de no superar la puerta de coseno por capa de 0,998, mientras que FP8 alcanza 0,9997 de coseno de pesos. En expertos, el grupo 32 ocupa 4,5 bits por peso frente a 4,125 del g128 INT4 que sustituye, con un coste de +1,24 GB por tarjeta, pero mejora la fidelidad de 0,9925 a 0,9953 de coseno de pesos.

## Capacidades

- Generación de texto conversacional y continuaciones de código, según el pipeline declarado `text-generation`.
- Razonamiento multi-paso y decodificación especulativa mediante el borrador MTP incluido en el checkpoint.
- Procesamiento visual: la torre visual se conserva en BF16, lo que sugiere capacidades multimodales heredadas del modelo base, aunque la model card no las detalla.
- Soporte de tool calling y function calling: no disponible en la información proporcionada.
- Soporte de agentes: no disponible en la información proporcionada.
- Capacidades multilingües: no disponibles; el campo de idiomas no está relleno.
- Modo thinking con etiquetas think: no confirmado en la información disponible.

## Casos de uso

- Despliegue de inferencia en clústeres AMD RDNA4: el artefacto está empaquetado para `engine_fp8s` con TP4 sobre cuatro Radeon AI PRO R9700, ROCm 7.2.4 y HIP Graphs, con 22,34 GB de VRAM por tarjeta. Es el escenario natural para el que se publicó.
- Servicio de chat de baja latencia: con tiempos de ronda de 16,1–16,3 ms y 151–189 tok/s en ventanas de 32 a 128 tokens nuevos, encaja en asistentes conversacionales con requisitos de respuesta interactiva.
- Generación de código en producción: la model card reporta ventanas de código con 132–185 tok/s y un inicio de repetición en el token 59, lo que permite integrarlo en pipelines de autocompletado o revisión de código.
- Evaluación de estrategias de cuantización: sirve como referencia reproducible para comparar FP8 denso más W4G32 en expertos frente a esquemas FP8/g128, con métricas de coseno por capa y de pesos publicadas.
- Investigación sobre decodificación especulativa: el borrador MTP y la verificación VERIFYCHK (0 diferencias de argmax en 7 rondas con M=4 frente a M=1) lo hacen útil para estudiar aceptación del drafter y su efecto en throughput.
- Prototipado multimodal en hardware AMD: la torre visual en BF16 permite experimentar con entradas de imagen en un stack ROCm, aunque las capacidades exactas no estén documentadas en esta ficha.
- Benchmarking de kernels: los datos de tiempo por ronda y de coseno permiten validar implementaciones de desempaquetado INT4 g32 y de escalas por fila en FP8 sobre gfx1201.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K u otros) en la información disponible. La model card sí incluye métricas de fidelidad de cuantización y de rendimiento del motor:

| Metrica | Valor |
|---|---|
| Peor coseno por capa frente a oráculo BF16 en numpy (capas 0-3, posiciones 1-19) | 0,998730 (0,996537 incluyendo la posición 0) |
| Peor coseno por capa (capas 0, 1, 2, 3) | 0,99961 / 0,99915 / 0,99885 / 0,99873 |
| Coseno de pesos frente a BF16, denso | 0,99961 mínimo / 0,99972 media |
| Coseno de pesos frente a BF16, expertos | 0,98983 mínimo / 0,99525 media |
| VERIFYCHK M=4 frente a M=1 (argmax) | 0 diferencias en 7 rondas |
| Tiempo por ronda con `engine_fp8s` (4x Radeon AI PRO R9700, HIP Graphs) | 16,1–16,3 ms en seis ventanas de 32–128 tokens |
| Throughput en ventanas de chat (32 a 128 tokens nuevos) | 151–189 tok/s |
| Throughput en ventanas de código | 132–185 tok/s |
| Tiempo por ronda frente a la base FP8/g128 (32 tokens) | +0,07 ms en chat, +0,09 ms en código |
| Inicio de repetición a 128 tokens | token 44 en chat (base 43), token 59 en código (base 52) |
| VRAM por tarjeta (TP4, 4x 32 GB) | 22,34 GB |

## Requisitos de hardware

- VRAM estimada: 22,34 GB por tarjeta en configuración TP4 sobre cuatro GPUs de 32 GB, según la medición del autor.
- GPU recomendadas: Radeon AI PRO R9700 (gfx1201, RDNA4), cuatro unidades para TP4. No se documenta soporte para otras GPU AMD ni para NVIDIA.
- GPU de consumo: no hay datos que confirmen que quepa en tarjetas consumer; el repositorio completo ocupa 128,3 GB y el despliegue previsto es multi-GPU profesional.
- Software de despliegue: motor propietario `engine_fp8s` / `soniva-infer` de Soniva Labs, aún no publicado, con ROCm 7.2.4 y HIP Graphs. No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 16,1–16,3 ms por ronda y 151–189 tok/s en chat, 132–185 tok/s en código, con la configuración TP4 indicada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-Flash-Next-FP8-W4G32-RDNA4 (este) | 72,1 B totales | no disponible | FP8 denso + INT4 g32 expertos | qwen-community-license-1.0 | safetensors en HF, motor propietario pendiente |
| Qwen/Qwen3.8-Flash-Next (base BF16) | 72,1 B totales | no disponible | BF16 | qwen-community-license-1.0 | safetensors, 131 shards, 360 GB |
| Build FP8/g128 de Soniva Labs (referencia interna) | 72,1 B totales | no disponible | FP8 denso + INT4 g128 expertos | qwen-community-license-1.0 | citada en la model card, no enlazada |

No se dispone de datos de benchmarks de tareas para comparar rendimiento cognitivo entre estas variantes; la comparación disponible se limita a fidelidad de pesos y latencia del motor.

## Limitaciones y advertencias

- Es una cuantización, no un modelo nuevo: hereda los sesgos, el riesgo de alucinación y las limitaciones del checkpoint Qwen3.8-Flash-Next en BF16, que no se detallan en la información proporcionada.
- El coseno de pesos en expertos baja a 0,98983 en el peor caso, lo que implica una desviación medible frente al BF16 original en las capas enrutadas.
- El tiempo por ronda y el throughput solo están validados con `engine_fp8s` sobre cuatro Radeon AI PRO R9700; no hay garantía de comportamiento en otros motores o hardware.
- El runtime `soniva-infer` / `engine_fp8s` está anunciado como "coming soon", por lo que el artefacto no es directamente utilizable con herramientas estándar en el momento de la publicación.
- Los nombres de tensor siguen el cargador del motor de Soniva Labs y los ficheros contienen el modelo completo sin fragmentar; adaptarlo a otros motores requiere trabajo adicional.
- La licencia Qwen Community License 1.0 puede imponer restricciones al uso comercial; conviene revisar el fichero LICENSE del repositorio antes de desplegar.
- No hay información sobre idiomas soportados, longitud de contexto ni capacidades de tool calling, lo que limita la planificación de producción.
- El repositorio tiene 0 descargas y 0 likes, y fue creado en diciembre de 2026; no hay validación independiente de las métricas publicadas.

## Enlaces

- https://huggingface.co/sonivalabs/Qwen3.8-Flash-Next-FP8-W4G32-RDNA4
- https://huggingface.co/Qwen/Qwen3.8-Flash-Next
- https://sonivalabs.ai
