# voxmosa/hakka-mt-qwen3-4b

## Resumen

voxmosa/hakka-mt-qwen3-4b es un modelo de traduccion automatica especializado en el par de idiomas hakka taiwanes (ISO 639-3: hak) y chino mandarin (zh), desarrollado por voxmosa. Se construye a partir de Qwen/Qwen3-4B mediante un ajuste fino con LoRA que posteriormente se fusiona con los pesos base, dando como resultado un modelo denso de 4.022.468.096 parametros en formato safetensors. Su proposito es cubrir un par de idiomas de bajos recursos para el que existen pocos sistemas de traduccion de calidad, un caso de uso relevante tanto para preservacion linguistica como para servicios publicos en Taiwan.

El modelo implementa una arquitectura de traduccion en dos pasadas (two-pass ST, speech translation) con capacidad bidireccional y etiquetada como "rag-aware", lo que sugiere un diseno orientado a integrarse en pipelines de recuperacion aumentada para mejorar la fidelidad terminologica. La ficha de Hugging Face lo clasifica en el pipeline de translation y lo asocia al proyecto FormoSense. La licencia es Apache 2.0, aunque el acceso al repositorio esta restringido y requiere aceptar condiciones en Hugging Face.

Con 178 descargas y ningun "like" en el momento de la consulta, se trata de un modelo de nicho, reciente (creado en noviembre de 2026) y con escasa validacion publica por parte de la comunidad. Es adecuado para experimentacion e integracion en productos orientados al hakka taiwanes, pero no dispone de benchmarks publicados en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Qwen3-4B), ajuste LoRA fusionado; diseno two-pass ST |
| Parametros totales | 4.022.468.096 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; se asume compatibilidad con cuantizacion estandar de transformers, sin confirmar) |
| Idiomas soportados | hak (hakka taiwanes), zh (chino mandarin) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B, un transformer denso de la familia Qwen3, y se especializa mediante un ajuste fino con LoRA que se fusiona posteriormente en los pesos base ("lora-merged"). La etiqueta "two-pass-st" indica un esquema de traduccion en dos pasadas orientado a speech translation, aunque la informacion disponible no detalla si el modelo procesa audio directamente o solo texto; el pipeline declarado es text-generation/translation, por lo que la via principal es texto a texto. La etiqueta "bidirectional" confirma que soporta traduccion en ambos sentidos (hak a zh y zh a hak), y "rag-aware" sugiere que el entrenamiento o el diseno contemplan el uso de contexto recuperado para mejorar la terminologia.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la presencia de RLHF/DPO ni innovaciones tecnicas adicionales mas alla del esquema two-pass y el ajuste LoRA fusionado. Tampoco se documenta la longitud de contexto efectiva tras el ajuste fino, que podria diferir de la del modelo base Qwen3-4B.

## Capacidades

- Traduccion bidireccional entre hakka taiwanes y chino mandarin (hak a zh y zh a hak).
- Generacion de texto en el contexto de tareas de traduccion.
- Diseno "two-pass" orientado a traduccion por etapas, potencialmente para mejorar la fidelidad en frases largas.
- Capacidad "rag-aware": pensada para integrarse con recuperacion de contexto o glosarios externos.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a hak y zh segun los metadatos.
- Modo thinking, vision o audio: no disponible en la informacion (la etiqueta ST no confirma procesamiento de audio).

## Casos de uso

- Traduccion de documentacion administrativa: el modelo puede convertir textos oficiales en mandarin a hakka taiwanes para servicios publicos dirigidos a comunidades hakkaparlantes, aprovechando su especializacion en el par hak-zh.
- Subtitulado y localizacion de contenido audiovisual: integrado en un pipeline de transcripcion (ASR) seguido de traduccion, permite generar subtitulos en hakka a partir de audio en mandarin, encajando con el enfoque two-pass ST.
- Preservacion linguistica y archivo: traduccion de corpus historicos o literarios en hakka a mandarin para facilitar su catalogacion y estudio, con apoyo de recuperacion de glosarios (rag-aware) para terminos especializados.
- Asistencia a hablantes de hakka en atencion al ciudadano: un chatbot que recibe consultas en hakka y las traduce a mandarin para que un operador o un sistema posterior las procese, o viceversa.
- Ensenanza de idiomas: generacion de pares de frases alineadas hak-zh para materiales didacticos, con control de terminologia mediante contexto recuperado.
- Investigacion en traduccion de bajos recursos: uso como linea base o componente en experimentos de MT para lenguas minoritarias, dado su caracter abierto (Apache 2.0) y su tamano manejable (4B).
- Integracion en aplicaciones de mensajeria: traduccion en tiempo real de mensajes entre usuarios hakkaparlantes y mandarinohablantes, con latencia compatible con un modelo de 4B en GPU consumer.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8-9 GB solo para pesos, mas overhead de activaciones y KV cache (estimacion orientativa, no confirmada por el autor).
- VRAM estimada en cuantizacion de 8 bits: en torno a 4-5 GB; en 4 bits, en torno a 2,5-3 GB (estimaciones orientativas basadas en el tamano de 4B parametros).
- GPU recomendadas: A100, H100 o L40S para despliegue en produccion con concurrencia; RTX 4090, RTX 3090 o RTX 4080 para uso individual.
- Cabe en GPU consumer: si, previsiblemente en tarjetas con 8 GB o mas en cuantizacion, y en 16 GB o mas en precision completa.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (etiqueta endpoints_compatible), y previsiblemente vLLM o llama.cpp si se generan pesos GGUF (no confirmado).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Acceso |
|---|---|---|---|---|---|
| voxmosa/hakka-mt-qwen3-4b | 4,02 B | no disponible | hak, zh | Apache 2.0 | Restringido (gated) |
| Qwen/Qwen3-4B (base) | 4 B | no disponible en esta ficha | multilingue general | Apache 2.0 | Abierto |
| Modelos MT genericos de 3-7B (p. ej. NLLB-200 destilado, M2M-100) | 0,6-1,2 B / 1,2 B | no aplica | cientos de idiomas, hak no cubierto de forma fiable | CC-BY-NC / MIT segun variante | Abierto |

La comparativa se limita a referencias conocidas: no se dispone de datos de rendimiento del modelo frente a alternativas, ni de otros modelos publicos especializados en hakka taiwanes en la informacion proporcionada. La principal ventaja diferencial es la cobertura especifica de hak, ausente o deficiente en los sistemas MT multilingues genericos.

## Limitaciones y advertencias

- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face antes de descargar los pesos.
- Ausencia de benchmarks publicados: no hay evidencia cuantitativa de calidad de traduccion (BLEU, chrF, COMET) en la informacion disponible.
- Cobertura linguistica muy limitada: solo hak y zh; no debe esperarse un comportamiento multilingue general.
- Riesgo de alucinacion y de traduccion inventada en terminos especializados, agravado por la escasez de datos de entrenamiento tipica de lenguas de bajos recursos.
- Posible degradacion fuera de dominio: al ser un ajuste fino sobre un modelo general, puede perder capacidades generales de Qwen3-4B tras la fusion LoRA.
- Sesgos: no documentados; previsiblemente hereda sesgos del corpus de entrenamiento y del modelo base.
- Longitud de contexto efectiva no documentada: conviene validar el comportamiento en textos largos antes de usarlo en produccion.
- Aunque la licencia es Apache 2.0, el acceso gated puede imponer condiciones adicionales de uso que deben revisarse.
- Escasa validacion comunitaria (178 descargas, 0 likes): tratar como modelo experimental.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/voxmosa/hakka-mt-qwen3-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B
