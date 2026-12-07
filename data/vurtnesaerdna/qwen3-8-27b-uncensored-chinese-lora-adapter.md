# vurtnesaerdna/Qwen3.8-27B-Uncensored-Chinese-LoRa-adapter

## Resumen

Qwen3.8-27B-Uncensored-Chinese-LoRa-adapter es un adaptador LoRA de ajuste supervisado (SFT) sobre el modelo base Qwen/Qwen3.8-27B, publicado por el usuario vurtnesaerdna en Hugging Face. No contiene pesos completos: el repositorio almacena unicamente las matrices de bajo rango (0,4 GB en fp32), que deben combinarse con el modelo base de 27 mil millones de parametros para su uso. Su proposito declarado es la generacion de ficcion adulta en chino, sin los filtros de contenido del modelo original.

El adaptador emplea rango r=16, alpha=32, dropout 0 y ataca las proyecciones de atencion (q, k, v, o), las proyecciones del modulo de atencion lineal (in_proj_qkv, in_proj_z, out_proj) y las tres proyecciones del MLP (gate, up, down) en las 64 capas del modelo base. Se entreno sobre unas 4.200 conversaciones en formato chat, con perdida calculada solo sobre los turnos del asistente, durante 2 epocas (1.050 pasos) y una perdida de validacion final de 2,96.

Su relevancia practica es acotada: se trata de un artefacto de nicho, con 59 descargas y 3 likes en el momento de la consulta, orientado a un caso de uso muy concreto (escritura creativa adulta en chino) y no a tareas generales de razonamiento, codigo o agentes. La licencia Apache 2.0 del adaptador y del modelo base facilita su uso comercial, pero el contenido generado y las politicas de las plataformas de despliegue imponen restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer Qwen3.8-27B, con modulos de atencion lineal |
| Parametros totales | Adaptador: no disponible (repo de 0,4 GB en fp32); modelo base: 27 000 millones |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la model card (heredada del modelo base; no especificada) |
| Tipos de cuantizacion | Pesos del adaptador en fp32; cuantizacion del modelo base no documentada |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT/LoRA) |
| Rango LoRA | r=16, alpha=32, dropout 0, sin bias |
| Modulos objetivo | self_attn.{q,k,v,o}_proj, linear_attn.{in_proj_qkv,in_proj_z,out_proj}, mlp.{gate,up,down}_proj en las 64 capas |
| Datos de entrenamiento | ~4.200 ejemplos en formato chat, perdida solo en turnos del asistente |
| Hiperparametros | 2 epocas, 1.050 pasos, lr 1e-4 coseno, longitud maxima 1536, batch efectivo 8 |
| Perdida de validacion final | 2,96 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.8-27B, un transformer denso de 27 000 millones de parametros que, segun los modulos objetivo declarados, combina capas de atencion estandar (self_attn) con capas de atencion lineal (linear_attn), lo que sugiere una arquitectura hibrida. La model card no detalla la composicion del dataset de preentrenamiento del modelo base ni el numero de tokens utilizados.

El entrenamiento del LoRA consistio en un SFT sobre aproximadamente 4.200 ejemplos en formato de chat, con la perdida enmascarada para computarse unicamente sobre las respuestas del asistente. Se realizaron 2 epocas (1.050 pasos) con tasa de aprendizaje 1e-4 y decaimiento coseno, longitud maxima de secuencia 1.536 y batch efectivo de 8. No se menciona el uso de RLHF, DPO ni tecnicas de decodificacion especulativa. El prompt de sistema empleado durante el entrenamiento fija el rol de asistente de ficcion adulta en chino y restringe los personajes a adultos que actuan de forma voluntaria.

## Capacidades

- Generacion de texto narrativo en chino, orientada a ficcion adulta (18+) con contenido explicito.
- Escritura creativa multi-turno en formato chat, con coherencia narrativa a lo largo de la conversacion.
- Seguimiento de instrucciones de escritura (tono, escena, estilo) dentro del dominio para el que fue ajustado.
- Soporte de la plantilla de chat del modelo base, incluida la opcion de desactivar el modo de razonamiento (enable_thinking=False).
- Capacidades generales heredadas del modelo base (razonamiento, codigo, matematicas, vision segun el cargador AutoModelForImageTextToText), aunque el ajuste puede degradarlas.
- Soporte de tool calling y function calling: no documentado para el adaptador.
- Capacidades de agente y razonamiento multi-paso: no documentadas para el adaptador.
- Capacidades multilingues: limitadas al chino segun la model card.

## Casos de uso

- Generacion de ficcion adulta en chino: el adaptador se aplica sobre el modelo base para producir narrativa explicita siguiendo instrucciones de escena, personajes y tono, que es exactamente el dominio de entrenamiento.
- Escritura creativa asistida por capitulos: con la ventana de contexto del modelo base, el adaptador mantiene continuidad de personajes y tramas en conversaciones largas, aunque la longitud exacta de contexto no esta documentada.
- Prototipado de personajes conversacionales para narrativa interactiva: el formato chat y el prompt de sistema fijo permiten construir agentes de rol orientados a ficcion para adultos.
- Investigacion sobre alineacion y filtrado de contenido: sirve como caso de estudio de como un SFT de bajo rango puede eliminar comportamientos de rechazo del modelo base, util para analisis de robustez de salvaguardas.
- Evaluacion de tecnicas PEFT: el adaptador es un ejemplo reproducible de LoRA r=16 sobre 64 capas con modulos de atencion lineal, util para comparar estrategias de ajuste en arquitecturas hibridas.
- Despliegue con vLLM multi-LoRA: la model card documenta el servicio con `--enable-lora --max-lora-rank 16`, lo que permite servir el adaptador junto al modelo base y conmutar entre variantes sin duplicar pesos.
- Ficcion para adultos en plataformas con moderacion propia: solo aplicable en entornos donde el contenido explicito este permitido y se cumplan las obligaciones legales de verificacion de edad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato cuantitativo de rendimiento es la perdida de validacion final de 2,96, que no es comparable con metricas estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- El adaptador por si solo no es inferible: requiere cargar el modelo base Qwen3.8-27B.
- VRAM estimada para el modelo base en bfloat16: aproximadamente 54 GB solo para pesos, mas cache KV y activaciones; en fp32, unos 108 GB.
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 27 GB; con 4 bits, aproximadamente 14-16 GB (estimaciones teoricas, no verificadas en la model card).
- GPU recomendadas para bf16: A100 80 GB, H100 80 GB o multi-GPU con tensor parallelism.
- GPU de consumo: posible en RTX 4090 (24 GB) solo con cuantizacion agresiva del modelo base; no cabe en bf16 en ninguna GPU de consumo individual.
- Despliegue: transformers + PEFT (merge_and_unload opcional), vLLM con soporte LoRA (`--enable-lora --max-lora-rank 16`), o servir el modelo fusionado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tipo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Uncensored-Chinese-LoRA | 27 000 M (base) + LoRA r=16 | No disponible | Adaptador LoRA SFT | Apache 2.0 | Hugging Face, 59 descargas |
| Qwen/Qwen3.8-27B (base) | 27 000 M | No disponible | Modelo completo | No disponible en la informacion | Hugging Face |
| Alternativas de ficcion adulta en chino | No disponible | No disponible | No disponible | No disponible | No disponible |

No se dispone de informacion sobre otros adaptadores o modelos comparables de la misma categoria en la documentacion proporcionada.

## Limitaciones y advertencias

- Contenido explicito: el adaptador esta disenado para generar material sexual adulto; su uso exige verificacion de edad y cumplimiento normativo en la jurisdiccion de despliegue.
- Etiqueta not-for-all-audiences: el repositorio esta marcado como no apto para todas las audiencias, lo que puede limitar su visibilidad y su uso en plataformas con politicas restrictivas.
- Sesgos: el entrenamiento con ~4.200 ejemplos en chino puede introducir sesgos de estilo, genero y representacion propios del dataset, no documentados por el autor.
- Alucinacion: como cualquier modelo generativo, puede producir contenido factualmente incorrecto; en ficcion el riesgo afecta a coherencia interna y continuidad narrativa.
- Degradacion de capacidades generales: el SFT especializado puede reducir el rendimiento en razonamiento, codigo y matematicas respecto al modelo base.
- Cobertura linguistica: la model card declara unicamente chino; el comportamiento en castellano u otros idiomas no esta garantizado.
- Contexto: la longitud de contexto del modelo base no se especifica en la ficha, por lo que no puede planificarse su uso en conversaciones muy largas sin verificacion previa.
- Dependencia del modelo base: el adaptador no funciona de forma autonoma y su calidad depende de la version exacta de Qwen3.8-27B cargada.
- Licencia: Apache 2.0 permite uso comercial, pero no exime del cumplimiento de las politicas de contenido de los proveedores de inferencia ni de la legislacion aplicable.
- Perdida de validacion de 2,96: valor relativamente alto que sugiere margen de mejora en la fidelidad al dominio; no se aportan metricas cualitativas.
- Fecha de creacion futura (2026-09-26) en los metadatos: conviene verificar la integridad y procedencia del repositorio antes de usarlo en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/vurtnesaerdna/Qwen3.8-27B-Uncensored-Chinese-LoRa-adapter
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Contacto del autor: jiang_501@hotmail.com, vurtnesaerdna@gmail.com
