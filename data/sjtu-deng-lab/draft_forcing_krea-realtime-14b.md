# SJTU-DENG-Lab/Draft_Forcing_Krea-Realtime-14B

## Resumen

Draft Forcing for Krea Realtime 14B es un par de checkpoints publicados por SJTU-DENG-Lab que implementa la técnica Draft Forcing sobre el modelo Krea Realtime 14B congelado como objetivo (*target*). La propuesta consiste en un modelo borrador (*draft*) de 1,3B ajustado, que utiliza características cacheadas del modelo objetivo para proponer fragmentos de vídeo, junto con un verificador aprendido que acepta las propuestas suficientemente cercanas o las devuelve al objetivo. El resultado es un esquema de decodificación especulativa orientado a la generación de vídeo autorregresiva, un dominio donde la latencia de inferencia es un cuello de botella crítico.

El modelo borrador parte de Self-Forcing 1.3B (checkpoint DMD), que a su vez se construye sobre Wan 2.1 T2V 1.3B, y se le aplica un LoRA de Draft Forcing fusionado en los pesos finales. El objetivo congelado es Krea Realtime 14B, destilado de Wan 2.1 T2V 14B. La relevancia de esta publicación radica en que demuestra que la decodificación especulativa, ampliamente adoptada en modelos de lenguaje, puede trasladarse a la generación de vídeo autorregresiva con un coste computacional reducido (un borrador de 1,3B frente a un objetivo de 14B).

El repositorio ocupa 4,2 GB y se distribuye bajo licencia Apache 2.0, con soporte declarado únicamente para inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión para generación de vídeo autorregresiva (borrador de 1,3B sobre Self-Forcing; objetivo Krea Realtime 14B destilado de Wan 2.1 T2V) |
| Parametros totales | Borrador: 1,3B; objetivo: 14B (congelado, descargado por separado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Inglés (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Archivos .pt (PyTorch): SelfForcing14B_Draft.pt y SelfForcing14B_Verifier.pt |

## Arquitectura y entrenamiento

El sistema implementa Draft Forcing, una variante de decodificación especulativa diseñada para generación de vídeo autorregresiva. El componente borrador es un modelo de 1,3B derivado de Self-Forcing 1.3B (checkpoint DMD), que a su vez parte de Wan 2.1 T2V 1.3B. Sobre ese borrador se entrenó un LoRA de Draft Forcing que se fusionó en los pesos publicados, junto con un mecanismo de fusión de características del objetivo (*learned target-feature fusion*). El borrador utiliza características cacheadas del modelo objetivo para proponer fragmentos de vídeo (*video chunks*).

El verificador es un *Learned Anchor Gap verifier* entrenado contra el borrador liberado y el objetivo Krea, ambos congelados. Su función es decidir si una propuesta del borrador es suficientemente próxima a la distribución del objetivo; si lo es, se acepta, y si no, el fragmento se devuelve al modelo objetivo para su generación. El objetivo congelado es Krea Realtime 14B, destilado de Wan 2.1 T2V 14B, y debe descargarse por separado durante la configuración. No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni el uso de RLHF o DPO.

## Capacidades

- Generación de texto a vídeo (pipeline text-to-video) en inglés.
- Decodificación especulativa mediante borrador de 1,3B y verificador aprendido para acelerar la generación autorregresiva de vídeo.
- Propuesta de fragmentos de vídeo basada en características cacheadas del modelo objetivo.
- Verificación on-policy de propuestas con aceptación o devolución al objetivo.
- No se declara soporte de tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multimodales adicionales (audio, visión).
- No se declara modo de razonamiento (*thinking mode*).

## Casos de uso

- Generación de vídeo en tiempo real o de baja latencia: el esquema borrador-verificador reduce el número de pasos ejecutados por el modelo de 14B, lo que permite servir text-to-video con latencias más bajas que la inferencia directa del objetivo.
- Prototipado de pipelines de vídeo generativo: investigadores pueden evaluar el impacto de la decodificación especulativa sobre la calidad visual sin modificar el objetivo congelado.
- Servicios de generación de clips cortos bajo demanda: el borrador de 1,3B propone fragmentos y el verificador filtra las propuestas, lo que resulta adecuado para cargas con restricciones de presupuesto computacional.
- Investigación en decodificación especulativa para difusión: el par de checkpoints permite reproducir y extender los experimentos del paper Draft Forcing sobre un objetivo de 14B.
- Evaluación comparativa de verificadores: el verificador Learned Anchor Gap puede analizarse de forma aislada frente a otros criterios de aceptación en generación autorregresiva.
- Integración en entornos de investigación con recursos limitados: al mantener el objetivo congelado y descargable por separado, se puede entrenar o ajustar el borrador sin recalcular el modelo grande.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia orientativa, el borrador de 1,3B en precisión completa requiere del orden de 3 GB de pesos, mientras que el objetivo de 14B requiere del orden de 28 GB en FP16; estas cifras son estimaciones por tamaño de parámetros y no datos publicados por los autores.
- GPU recomendadas: no disponible. El objetivo de 14B no cabe en GPU de consumo de 24 GB en precisión completa sin cuantización o descarga a CPU.
- Cabe en GPU de consumo: el borrador de 1,3B sí es viable en GPU de consumo; el objetivo de 14B no en precisión completa.
- Opciones de despliegue: no se especifican en la información disponible; los pesos se distribuyen como archivos .pt de PyTorch y el objetivo Krea Realtime 14B se descarga por separado.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Draft Forcing Krea Realtime 14B (este) | Borrador 1,3B + objetivo 14B | No disponible | Decodificación especulativa para vídeo autorregresivo | Apache 2.0 | Hugging Face (SJTU-DENG-Lab) |
| Self-Forcing 1.3B | 1,3B | No disponible | Generación de vídeo autorregresiva (base del borrador) | No disponible en la información | Hugging Face (gdhe17/Self-Forcing) |
| Krea Realtime 14B | 14B | No disponible | Generación de vídeo en tiempo real destilada de Wan 2.1 T2V 14B | No disponible en la información | Hugging Face (krea/krea-realtime-video) |
| Wan 2.1 T2V 14B | 14B | No disponible | Text-to-video base | No disponible en la información | Hugging Face (Wan-AI/Wan2.1-T2V-14B) |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible.
- Riesgo de alucinación: no se documenta; en generación de vídeo, el equivalente sería la deriva visual o artefactos en fragmentos aceptados por el verificador.
- Limitaciones de contexto o idioma: el modelo declara únicamente inglés; no se especifica la longitud de contexto.
- Restricciones de licencia: el repositorio se publica bajo Apache 2.0, pero los modelos descargados por separado (Krea Realtime 14B, Wan 2.1 T2V) se rigen por sus términos upstream, que deben revisarse antes de uso comercial.
- El objetivo Krea Realtime 14B no está incluido en el repositorio y debe descargarse aparte; el sistema no funciona sin él.
- El verificador está entrenado contra el borrador y el objetivo concretos liberados; cambiar cualquiera de los dos invalida su calibración.
- No se han publicado benchmarks ni métricas de calidad o latencia en la información disponible, por lo que no es posible validar empíricamente las ganancias de rendimiento.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que indica que es una publicación reciente y poco validada por la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/SJTU-DENG-Lab/Draft_Forcing_Krea-Realtime-14B
- Página del proyecto: https://sjtu-deng-lab.github.io/Draft-Forcing/
- Paper (arXiv): https://arxiv.org/abs/2611.30328
- Repositorio de código: https://github.com/SJTU-DENG-Lab/DraftForcing
- Checkpoint relacionado (RAVEN-H3): https://huggingface.co/SJTU-DENG-Lab/Draft_Forcing_Raven-H3
- Modelo base del borrador (Self-Forcing 1.3B): https://huggingface.co/gdhe17/Self-Forcing
- Checkpoint DMD de Self-Forcing: https://huggingface.co/gdhe17/Self-Forcing/blob/main/checkpoints/self_forcing_dmd.pt
- Wan 2.1 T2V 1.3B: https://huggingface.co/Wan-AI/Wan2.1-T2V-1.3B
- Wan 2.1 T2V 14B: https://huggingface.co/Wan-AI/Wan2.1-T2V-14B
- Krea Realtime 14B: https://huggingface.co/krea/krea-realtime-video
