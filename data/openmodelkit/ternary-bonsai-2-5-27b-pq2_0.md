# openmodelkit/Ternary-Bonsai-2.5-27B-PQ2_0

## Resumen

Ternary-Bonsai-2.5-27B-PQ2_0 es un paquete de despliegue reproducible (un "Open Model Kit") que empaqueta los pesos cuantizados del modelo Ternary-Bonsai-2.5-27B de Prism ML junto con el motor exacto con el que se validaron (una bifurcación de llama.cpp) y la receta de inferencia medida. El modelo subyacente es un transformer de aproximadamente 26.900 millones de parametros derivado de Qwen3.8-27B de Alibaba Qwen, distribuido originalmente en formato ternario y aqui reempaquetado en una cuantizacion PQ2_0 de Prism ML de 7,6 GB.

El problema que resuelve es la reproducibilidad: en lugar de publicar solo los pesos, el kit fija la revision concreta del modelo base, la version exacta del motor y los parametros de muestreo, de modo que cualquiera puede obtener el mismo comportamiento en hardware de consumo. Esta pensado para ejecutarse en Apple Silicon con 16 GB o mas de memoria unificada y macOS 14 o superior, sin necesidad de GPU dedicada.

Es relevante ahora porque demuestra un flujo completo de inferencia de un modelo de ~27B en un portatil, con metricas publicadas de velocidad y memoria pico (9,7 GB en un M2 Pro de 32 GB) y una licencia Apache 2.0 que permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3.8-27B de Alibaba Qwen); no se detalla en la informacion disponible si incorpora componentes MoE o hibridos |
| Parametros totales | 26.895.998.464 (~26,9B) |
| Parametros activos | no disponible |
| Longitud de contexto | 16.384 tokens (configuracion de la receta del kit) |
| Tipos de cuantizacion | PQ2_0 (cuantizacion de Prism ML, pesos ternarios empaquetados); no se listan otros formatos en la informacion disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 (modelo); la licencia del motor esta dentro del archivo de su release |
| Formato de pesos | GGUF (7,6 GB), compatible con llama.cpp; repositorio total de 8,2 GB |

## Arquitectura y entrenamiento

El modelo base es un transformer de ~27B parametros derivado de Qwen3.8-27B de Alibaba Qwen, segun los creditos de la model card. La version distribuida por Prism ML es una variante ternaria ("Ternary-Bonsai"), lo que explica que un modelo de ese tamano quepa en 7,6 GB de pesos: los pesos se representan con muy baja precision y se reconstruyen en tiempo de inferencia mediante el motor. Esta ficha no dispone de detalles sobre el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion practica del kit no esta en el entrenamiento sino en el empaquetado: fija la revision del modelo base (`28a7093cc25b`), la version exacta del motor (llama.cpp fork de Prism ML, build `prism-b12368-cefef7c`) y una receta de muestreo concreta (temperatura 1, top_k 20, top_p 0.95, min_p 0, repeat_penalty 1, context 16.384, `-ngl 99 -fa on`) con niveles de razonamiento medium, none y xhigh (por defecto medium). La cuantizacion PQ2_0 es la unica variante documentada en esta publicacion.

## Capacidades

- Generacion de texto conversacional multi-turno, orientada a chat en terminal mediante `omk run`.
- Razonamiento configurable mediante niveles (none, medium, xhigh), con medium por defecto; la model card menciona etiquetas think para el modo de razonamiento.
- Compatible con el ecosistema llama.cpp (formato GGUF), lo que habilita integracion en herramientas que consumen este formato.
- Soporte de tool calling y function calling: no se documenta explicitamente en la informacion disponible.
- Capacidades de agente y razonamiento multi-paso: no se documentan explicitamente; el razonamiento multi-paso se infiere del modo de razonamiento configurable, pero sin garantia formal.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio): no disponibles.

## Casos de uso

- Chat local en portatiles Apple Silicon: el kit esta disenado para ejecutarse en macOS 14+ con 16 GB o mas de memoria unificada; con 9,7 GB de pico en un M2 Pro de 32 GB, permite asistentes conversacionales sin conexion y sin GPU dedicada.
- Desarrollo y pruebas de pipelines llama.cpp: al fijar la build exacta del motor y la revision de pesos, sirve como entorno reproducible para validar integraciones antes de desplegar en produccion.
- Prototipado de asistentes con razonamiento configurable: los niveles none/medium/xhigh permiten ajustar el coste computacional segun la tarea, usando none para respuestas rapidas y xhigh para problemas que requieren cadenas de razonamiento largas.
- Evaluacion comparativa de cuantizaciones de baja precision: util para medir la perdida de calidad de PQ2_0 frente a otras cuantizaciones del mismo modelo base, con una receta y motor controlados.
- Generacion de texto en entornos con requisitos de privacidad: al ejecutarse localmente, los datos no salen del dispositivo, lo que encaja en escenarios con datos sensibles donde no se permite enviar prompts a APIs externas.
- Educacion e investigacion: permite a estudiantes e investigadores experimentar con un modelo de ~27B en hardware de consumo, con metricas de throughput publicadas (19,4 tok/s de generacion con prompt de 130 tokens) para planificar experimentos.
- Integracion en herramientas de linea de comandos: el comando `omk run` y el formato GGUF facilitan incorporar el modelo a scripts y flujos de trabajo automatizados en terminal.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. La model card solo incluye mediciones de rendimiento de inferencia:

| Maquina | Motor | Prompt 130 / 4K / 14K tokens (tok/s) | Generacion (tok/s) | Memoria pico | Fecha |
|---|---|---|---|---|---|
| Apple M2 Pro, 32 GB | `prism-b12368-cefef7c` | 59,4 / 82,2 / 78 | 19,4 / 18,1 / 16 | 9,7 GB | 2026-12-12 |

Medido con `omk test`: tres prompts, reinicio del motor entre cada uno y 512 tokens de salida.

## Requisitos de hardware

- VRAM/memoria estimada: 9,7 GB de memoria pico medida en un Apple M2 Pro de 32 GB; el kit indica un minimo de 16 GB de memoria unificada.
- GPU recomendadas: Apple Silicon (M2 Pro validado); no se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: si, en equipos Apple Silicon con 16 GB o mas; para GPUs dedicadas no hay datos publicados en esta informacion.
- Opciones de despliegue: llama.cpp (bifurcacion de Prism ML, build `prism-b12368-cefef7c`) mediante el comando `omk run`; al ser GGUF, es compatible con el ecosistema llama.cpp en general, aunque la receta validada usa esa build concreta.
- Latencia y throughput: generacion de 16 a 19,4 tok/s y prefill de 59,4 a 82,2 tok/s segun longitud de prompt, medidos en M2 Pro de 32 GB.
- Sistema operativo: macOS 14 o superior.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento ni especificaciones de modelos alternativos que permitan una comparacion rigurosa. Como referencia estructural, el modelo base declarado es Qwen3.8-27B de Alibaba Qwen, pero no se dispone de sus metricas en esta ficha para contrastar.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados en la informacion disponible; al derivar de un modelo base de Qwen, hereda los sesgos de sus datos de entrenamiento, que no se detallan.
- Riesgo de alucinacion: no cuantificado; no hay evaluaciones de fidelidad publicadas.
- Limitaciones de contexto: la receta fija 16.384 tokens; prompts mas largos requieren reconfiguracion no documentada.
- Limitaciones de idioma: los idiomas soportados no estan declarados, por lo que no se puede garantizar calidad fuera de los idiomas del modelo base.
- Restricciones de licencia: el modelo es Apache 2.0, pero la licencia del motor esta dentro del archivo de su release y debe revisarse por separado antes de redistribuir el kit completo.
- La cuantizacion ternaria PQ2_0 puede degradar la calidad frente al modelo en precision completa; no hay datos publicados que cuantifiquen esa perdida.
- Solo hay mediciones en una unica maquina (M2 Pro, 32 GB); el rendimiento en otro hardware es extrapolacion.
- El kit fija una build concreta del motor; actualizar llama.cpp puede cambiar el comportamiento respecto a las mediciones publicadas.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion muy limitado.

## Enlaces

- Hugging Face del kit: https://huggingface.co/openmodelkit/Ternary-Bonsai-2.5-27B-PQ2_0
- Modelo base en Hugging Face: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF
- Revision concreta del modelo base: https://huggingface.co/prism-ml/Ternary-Bonsai-2.5-27B-GGUF/tree/28a7093cc25bc151cc2b284c5570f12ce343fdcf
- Release del motor (llama.cpp, fork de Prism ML): https://github.com/PrismML-Eng/llama.cpp/releases/tag/prism-b12368-cefef7c
- Repositorio de Open Model Kit: https://github.com/openmodelkit/openmodelkit
