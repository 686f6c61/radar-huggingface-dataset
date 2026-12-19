# Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16

## Resumen

Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16 es un modelo de lenguaje de 23.572.403.200 parametros (~24B) publicado por el usuario Yrkelia en Hugging Face, resultado de un merge multi-etapa de modelos derivados de la familia Mistral Small 3.2 (24B). No es un modelo entrenado desde cero, sino una combinacion mediante mergekit de varios modelos afinados para rol, narrativa e instrucciones, orientada a generacion de texto conversacional.

El modelo se construye en cuatro etapas encadenadas: un merge Model Stock sobre seis modelos base, seguido de un SLERP contra Mistral-Small-3.2-24B-Instruct-2506-Text-Only, un NuSLERP posterior y un SLERP final. El autor documenta que el proceso fue iterativo y heuristico ("poco metodo en mi locura"), ajustando pesos y componentes entre las versiones v1.1 y v1.6 hasta obtener un resultado que le resulto satisfactorio.

Su relevancia es limitada pero identificable: sirve como ejemplo de la practica de model merging en la comunidad open source para combinar capacidades de distintos fine-tunes sin reentrenar, y como caso de estudio de modelos derivados de Mistral Small 3.2 con pesos en bfloat16 y formato safetensors. No dispone de model card tecnica detallada, benchmarks ni licencia declarada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Mistral Small 3.2 24B; detalles no disponibles) |
| Parametros totales | 23.572.403.200 (~24B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (bfloat16) |

## Arquitectura y entrenamiento

El modelo no ha sido entrenado desde cero: es un merge multi-etapa generado con mergekit a partir de modelos preentrenados y afinados. La arquitectura subyacente corresponde a la de Mistral Small 3.2 24B, un transformer denso de ~24B parametros, aunque la model card no detalla configuracion de capas, dimensiones ni ventana de contexto.

El proceso de merge consta de cuatro pasos documentados en la model card:

1. Merge Model Stock (paper arXiv:2403.19522) usando TheDrummer/Cydonia-24B-v4.1 como base, combinando seis modelos: aixonlab/Eurydice-24b-v3.5 (storytelling/RP), TheDrummer/Cydonia-24B-v4.1, PocketDoc/Dans-PersonalityEngine-V1.3.0-24b (prompt adherence), CrucibleLab/M3.2-24B-Loki-V1.3, zerofata/MS3.2-PaintedFantasy-v2-24B y Doctor-Shotgun/MS3.2-24B-Magnum-Diamond. Resultado: /intermediate/model/A.
2. SLERP con t=0.45 usando anthracite-core/Mistral-Small-3.2-24B-Instruct-2506-Text-Only como base. Resultado: /intermediate/model/B.
3. NuSLERP usando /intermediate/model/B como base, con PocketDoc/Dans-PersonalityEngine-V1.3.0-24b (peso 0.4) y CrucibleLab/M3.2-24B-Loki-V1.3 (peso 0.6). Resultado: /intermediate/model/C.
4. SLERP final con t=0.5 entre /intermediate/model/B y /intermediate/model/C.

Todos los merges se realizaron en dtype bfloat16. No se documenta entrenamiento adicional, RLHF, DPO ni datos de entrenamiento propios.

## Capacidades

- Generacion de texto conversacional y creativo, orientada a rol y narrativa segun la composicion de los modelos fusionados (Eurydice, Cydonia, PaintedFantasy).
- Seguimiento de instrucciones y adherencia a prompts, atribuible a la inclusion de Dans-PersonalityEngine y a la base Mistral Small 3.2 Instruct.
- Generacion de codigo y matematicas: no documentada de forma especifica, aunque heredada potencialmente de la base Mistral Small 3.2.
- Soporte de tool calling / function calling: no documentado en la model card.
- Soporte de agentes y razonamiento multi-paso: no documentado.
- Capacidades multilingues: no documentadas.
- Capacidades especiales (thinking mode, vision, audio): no documentadas; el modelo se construye sobre una variante "Text-Only" de Mistral Small 3.2, por lo que no se espera vision.

## Casos de uso

- Generacion creativa y narrativa: el modelo combina fine-tunes orientados a storytelling y roleplay (Eurydice, PaintedFantasy, Cydonia), lo que lo hace adecuado para generar ficcion, dialogos y continuaciones narrativas en entornos de escritura asistida.
- Roleplay conversacional: la mezcla de Cydonia v4.1 y Dans-PersonalityEngine sugiere un comportamiento afinado para mantener personajes y adherencia a prompts de sistema en conversaciones multi-turno.
- Prototipado de asistentes conversacionales: al estar en formato safetensors compatible con transformers y text-generation-inference, puede desplegarse como endpoint compatible con la API de OpenAI para pruebas internas.
- Experimentacion en model merging: sirve como referencia reproducible para investigadores que quieran estudiar el efecto de merges encadenados Model Stock + SLERP + NuSLERP sobre un mismo linaje de modelos.
- Evaluacion comparativa de fine-tunes: al integrar seis modelos distintos, permite analizar cualitativamente que capacidades sobreviven al merge y cuales se diluyen.
- Base para cuantizacion y despliegue local: al ser un modelo denso de ~24B en bf16, puede cuantizarse a 4-8 bits para ejecutarse en GPUs de consumo, aunque el autor no publica versiones cuantizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 47-48 GB solo para pesos (23.572.403.200 parametros x 2 bytes), mas overhead de activaciones y KV cache; se recomienda al menos 60-80 GB en bf16.
- En cuantizacion a 8 bits: ~24 GB de pesos, manejable en una A100 40GB o H100 80GB con margen.
- En cuantizacion a 4 bits: ~12-14 GB de pesos, potencialmente ejecutable en una RTX 4090 (24 GB) o RTX 3090 (24 GB) con contexto moderado.
- GPU recomendadas: A100 80GB, H100 80GB o H200 para bf16; A100 40GB o L40S para 8 bits; RTX 4090/3090 para 4 bits.
- Opciones de despliegue: transformers (libreria declarada), text-generation-inference (tag endpoints_compatible), y previsiblemente llama.cpp, Ollama y vLLM si se generan conversiones GGUF/AWQ, aunque no se documentan.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16 | ~24B | No disponible | No disponible | Hugging Face (0 descargas, 0 likes) |
| Mistral Small 3.2 24B Instruct | ~24B | No disponible en la informacion | Apache 2.0 (segun Mistral, no verificado aqui) | Hugging Face, ampliamente usado |
| TheDrummer/Cydonia-24B-v4.1 | ~24B | No disponible | No disponible | Hugging Face (componente del merge) |
| Doctor-Shotgun/MS3.2-24B-Magnum-Diamond | ~24B | No disponible | No disponible | Hugging Face (componente del merge) |

La comparativa se limita a modelos del mismo linaje Mistral Small 3.2 24B, ya que no hay datos de rendimiento del modelo evaluado para contrastar con alternativas de otras familias.

## Limitaciones y advertencias

- Ausencia total de licencia declarada: no se puede asumir uso comercial permitido; habria que verificar las licencias de los seis modelos fusionados, incluida la de Mistral Small 3.2.
- Sin model card tecnica: no hay informacion sobre contexto, idiomas, datos de entrenamiento ni evaluaciones, lo que impide garantizar comportamiento en produccion.
- Proceso de merge heuristico y no reproducible con garantias: el autor declara explicitamente que ajusto pesos "sin metodo" hasta obtener un resultado subjetivamente satisfactorio.
- Riesgo elevado de alucinacion y de comportamientos inconsistentes, dado que el modelo mezcla fine-tunes con objetivos dispares (roleplay, narrativa, adherencia a prompts).
- Las capacidades de codigo, matematicas, tool calling y agentes no estan verificadas y no deberian asumirse.
- Modelo practicamente sin traccion en la comunidad (0 descargas, 0 likes en el momento de la consulta), lo que implica ausencia de validacion externa.
- El nombre incluye "Abliterated", termino asociado en la comunidad a la eliminacion de rechazos o salvaguardas; no se documenta el efecto real, pero conviene tratar el modelo con cautela en aplicaciones orientadas al publico.
- No se publican versiones cuantizadas ni conversiones GGUF, lo que anade friccion para despliegues en hardware de consumo.

## Enlaces

- Hugging Face: https://huggingface.co/Yrkelia/Weird-Small-1.6-3.2-24B-Abliterated-v1-bf16
- mergekit: https://github.com/cg123/mergekit
- Paper Model Stock (arXiv:2403.19522): https://arxiv.org/abs/2403.19522
- SLERP (Wikipedia): https://en.wikipedia.org/wiki/Slerp
- TheDrummer/Cydonia-24B-v4: https://huggingface.co/TheDrummer/Cydonia-24B-v4
- TheDrummer/Cydonia-24B-v4.1: https://huggingface.co/TheDrummer/Cydonia-24B-v4.1
- aixonlab/Eurydice-24b-v3.5: https://huggingface.co/aixonlab/Eurydice-24b-v3.5
- PocketDoc/Dans-PersonalityEngine-V1.3.0-24b: https://huggingface.co/PocketDoc/Dans-PersonalityEngine-V1.3.0-24b
- zerofata/MS3.2-PaintedFantasy-v2-24B: https://huggingface.co/zerofata/MS3.2-PaintedFantasy-v2-24B
- CrucibleLab/M3.2-24B-Loki-V1.3: https://huggingface.co/CrucibleLab/M3.2-24B-Loki-V1.3
- Doctor-Shotgun/MS3.2-24B-Magnum-Diamond: https://huggingface.co/Doctor-Shotgun/MS3.2-24B-Magnum-Diamond
- anthracite-core/Mistral-Small-3.2-24B-Instruct-2506-Text-Only: https://huggingface.co/anthracite-core/Mistral-Small-3.2-24B-Instruct-2506-Text-Only
