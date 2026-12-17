# PotatoForge/wan-2.2-mini-turbo-loras

## Resumen

Wan 2.2 mini turbo LoRAs es un conjunto de adaptadores LoRA de bajo rango para el modelo de generación de vídeo texto-a-vídeo Wan-AI/Wan.2-T2V-A14B, publicado por el usuario PotatoForge. El objetivo es ofrecer versiones reducidas (rank 1 y rank 4) de los LoRA de destilación turbo de 4 pasos originales de lightx2v/Wan.2.2-Lightning (rank 64), pensadas para entornos con poco espacio en disco o memoria limitada.

No se trata de un modelo base, sino de adaptadores que se aplican sobre Wan 2.2 T2V A14B. La reducción de rango se ha realizado mediante truncamiento SVD simple de cada módulo del LoRA original, sin entrenamiento ni ajuste fino adicional. El repositorio ocupa aproximadamente 0,1 GB y se distribuye bajo licencia Apache 2.0.

Es relevante porque permite ejecutar el flujo turbo de 4 pasos de Wan 2.2 A14B en ComfyUI con ficheros de menos de 40 MB por experto, reduciendo el coste de almacenamiento y memoria asociado a los LoRA de rango completo.

## Especificaciones tecnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre el modelo base Wan-AI/Wan.2-T2V-A14B (arquitectura del base: no disponible en la información proporcionada) |
| Parámetros totales | No disponible (los LoRA tienen rank 1 y rank 4; tamaño en disco: 9,7 MB por fichero en rank 1 y 38,5 MB por fichero en rank 4) |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible; los pesos se guardan en BF16 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | No disponible explícitamente; ficheros LoRA en BF16 (formato de safetensors no confirmado en la información proporcionada) |

## Arquitectura y entrenamiento

Los adaptadores son LoRA de rango bajo (rank 1 y rank 4) derivados del LoRA turbo de 4 pasos de lightx2v/Wan.2.2-Lightning (rank 64, V1.1) para el modelo Wan 2.2 T2V A14B. Cada módulo del LoRA original se ha truncado a un rango menor mediante SVD simple y se ha guardado en BF16 con alpha igual al rango. No hay entrenamiento ni ajuste fino involucrado en este repositorio.

El flujo de inferencia previsto es un esquema de dos expertos: un fichero de "high noise" y otro de "low noise", ambos aplicados con strength 1.0 sobre el experto correspondiente del modelo base. El autor indica que el crédito de la destilación turbo corresponde al equipo de lightx2v.

## Capacidades

- Generación de vídeo a partir de texto (text-to-video) cuando se usa junto con el modelo base Wan 2.2 T2V A14B.
- Inferencia turbo en 4 pasos (2 pasos de high noise + 2 de low noise) según la configuración recomendada en la model card.
- Integración con ComfyUI mediante carga separada de los ficheros high noise y low noise en sus respectivos expertos.
- Reducción de huella en disco y memoria frente al LoRA original de rank 64.
- No se documentan capacidades de tool calling, agentes, visión, audio ni multilingüismo propias de este adaptador.

## Casos de uso

- Generación de vídeo corto en ComfyUI con hardware limitado: usar los ficheros de rank 1 (9,7 MB cada uno) para flujos turbo de 4 pasos cuando el espacio en disco o la VRAM disponible son reducidos.
- Prototipado rápido de pipelines texto-a-vídeo: los LoRA de bajo rango permiten iterar sobre prompts y parámetros (CFG 1, euler, simple, shift 5) sin cargar el LoRA de rank 64.
- Despliegue en entornos con almacenamiento restringido: empaquetar los adaptadores junto con el modelo base en imágenes de contenedor o nodos de ComfyUI con cuotas de disco ajustadas.
- Experimentación comparativa de rangos: evaluar el impacto de rank 1 frente a rank 4 en calidad de vídeo generado, dado que el autor no publica comparativas lado a lado.
- Integración en flujos de trabajo de dos expertos (high noise / low noise): aplicar cada fichero al experto correspondiente con strength 1.0 para reproducir el esquema turbo original.
- Base para estudios de compresión de LoRA: el truncamiento SVD documentado sirve como referencia para quien quiera reproducir o extender la reducción de rango a otros adaptadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que solo se ha probado ligeramente con algunos clips cortos y que no hay comparativa de calidad lado a lado publicada.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada; depende del modelo base Wan 2.2 T2V A14B, no del tamaño de los LoRA (9,7 MB en rank 1 y 38,5 MB en rank 4 por fichero).
- GPU recomendadas: no disponible en la información proporcionada.
- Compatibilidad con GPU de consumo: no disponible; el repositorio está orientado a entornos con poca memoria o disco, pero no se especifican GPUs concretas.
- Opciones de despliegue: ComfyUI (documentado en la model card); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible; la configuración recomendada es de 4 pasos (2 high + 2 low), CFG 1, sampler euler, scheduler simple y shift 5.

## Comparativa con modelos similares

| Modelo | Tipo | Rango / tamaño | Licencia | Disponibilidad |
|---|---|---|---|---|
| PotatoForge/wan-2.2-mini-turbo-loras | LoRA turbo para Wan 2.2 T2V A14B | Rank 1 (9,7 MB) y rank 4 (38,5 MB) por fichero | Apache 2.0 | Hugging Face |
| lightx2v/Wan.2.2-Lightning | LoRA turbo original para Wan 2.2 T2V A14B | Rank 64 | Apache 2.0 | Hugging Face |
| Wan-AI/Wan.2-T2V-A14B | Modelo base texto-a-vídeo | No disponible | No disponible en la información proporcionada | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la información proporcionada.

## Limitaciones y advertencias

- El autor reconoce que las pruebas son ligeras (algunos clips cortos) y que no hay comparativa de calidad lado a lado frente al LoRA de rank 64.
- El truncamiento SVD a rank 1 o rank 4 puede degradar la calidad del vídeo generado respecto al LoRA original; no se cuantifica el impacto.
- Requiere el modelo base Wan 2.2 T2V A14B y no es utilizable de forma autónoma.
- La model card indica `inference: false` en los metadatos, por lo que la inferencia directa desde el Hub no está habilitada.
- No se documentan sesgos, idiomas soportados ni riesgos de alucinación específicos de este adaptador.
- La licencia Apache 2.0 permite uso comercial, pero el uso debe respetar también la licencia del modelo base Wan 2.2 T2V A14B.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria publicada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/PotatoForge/wan-2.2-mini-turbo-loras
- LoRA original de lightx2v: https://huggingface.co/lightx2v/Wan.2.2-Lightning
- Modelo base: https://huggingface.co/Wan-AI/Wan.2.2-T2V-A14B
