# Tonic/halo-ws-f-sft-luciole1b

## Resumen

`halo-ws-f-sft-luciole1b` es un adaptador LoRA de ajuste supervisado (SFT) entrenado sobre el modelo base `OpenLLM-France/Luciole-1B-Instruct-1.1`, un transformer decoder-only de aproximadamente 1.000 millones de parametros orientado al frances. Lo publica el usuario Tonic como artefacto de la competicion White Circle Halo Competition (pista `ft-hf`, fecha de corte el 10 de diciembre de 2026), con el equipo liderado por @Josephrp.

El adaptador se entrena con el script `scripts/training/sft.py` del proyecto Halo, con rango LoRA r=64, tasa de aprendizaje 1e-4, una epoca sobre el modelo base en bf16 y un conjunto de 36.000 filas verificadas del fichero `Tonic/halo-ws-data-ws4/train.jsonl`. El entrenamiento se realizo en una RTX 4090 en la plataforma Daytona, lo que da una idea del perfil de recursos: es un ajuste ligero sobre un modelo pequeno, no un preentrenamiento.

Su relevancia es acotada y experimental: no es un modelo de proposito general ni una release de produccion, sino una pieza de una competicion concreta. El repositorio pesa 1,0 GB y contiene unicamente los pesos del adaptador en safetensors, por lo que para usarlo hay que cargar el modelo base por separado. No se han publicado idiomas soportados, pipeline ni resultados de evaluacion en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Luciole-1B-Instruct-1.1) con adaptador LoRA (PEFT) |
| Parametros totales | Aproximadamente 1.000 millones en el modelo base; el adaptador LoRA anade un subconjunto no especificado |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el adaptador se entrena en bf16; el modelo base admite las cuantizaciones que soporte su arquitectura) |
| Idiomas soportados | No disponibles (el modelo base esta orientado al frances) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT); el modelo base se distribuye por separado |

## Arquitectura y entrenamiento

El adaptador se aplica sobre `OpenLLM-France/Luciole-1B-Instruct-1.1`, un transformer decoder-only de unos 1.000 millones de parametros afinado para instrucciones en frances. El ajuste es un LoRA de rango 64 con tasa de aprendizaje 1e-4, una sola epoca y el modelo base congelado en bf16. El conjunto de entrenamiento son 36.000 filas verificadas de `Tonic/halo-ws-data-ws4/train.jsonl`, sin que la model card detalle su composicion, el numero de tokens ni si hubo etapas de RLHF o DPO adicionales.

La innovacion declarada no esta en el metodo de entrenamiento sino en el contexto: la etiqueta `weight-space` y la descripcion "F weight-bit-writer" sugieren que el adaptador forma parte de un experimento de manipulacion o escritura de pesos dentro de la competicion Halo. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni arquitecturas hibridas. El entrenamiento se ejecuto en una unica RTX 4090, lo que confirma que el coste computacional del ajuste es bajo.

## Capacidades

- Generacion de texto y respuesta a instrucciones heredadas del modelo base Luciole-1B-Instruct-1.1, presumiblemente con enfasis en frances.
- Ajuste especifico sobre 36.000 filas verificadas, cuyo efecto concreto sobre el comportamiento no esta documentado.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling ni agentes multi-paso.
- No hay evidencia de modo de razonamiento explicito, vision, audio ni otras capacidades multimodales.
- Capacidades multilingues: no disponibles; el modelo base esta orientado al frances y la model card no declara idiomas.
- No se documentan capacidades especiales adicionales.

## Casos de uso

- Experimentacion en competiciones de ajuste fino: el adaptador sirve como punto de partida reproducible para participantes de la White Circle Halo Competition que quieran comparar estrategias de SFT con LoRA r=64 sobre Luciole-1B.
- Investigacion sobre espacio de pesos: las etiquetas `weight-space` y "weight-bit-writer" lo hacen adecuado para estudiar tecnicas de manipulacion de pesos o merging de adaptadores en modelos pequenos.
- Prototipado de asistentes en frances: al heredar el modelo base, puede usarse para validar rapidamente flujos conversacionales en frances antes de escalar a modelos mayores.
- Evaluacion de adaptadores de bajo coste: con un entrenamiento en una sola RTX 4090, es util para medir el impacto de un SFT ligero frente al modelo base en tareas concretas.
- Reproduccion de pipelines de entrenamiento: el script `scripts/training/sft.py` y los hiperparametros documentados permiten replicar el ajuste y auditar su efecto.
- Docencia y formacion: sirve como ejemplo didactico de LoRA SFT con PEFT sobre un modelo de 1B, con requisitos de hardware asequibles.
- Base para merging de adaptadores: al ser un adaptador PEFT aislado, puede combinarse con otros adaptadores del mismo modelo base en experimentos de composicion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 1B en bf16 requiere aproximadamente 2 GB de pesos mas memoria para activaciones y cache KV; en cuantizacion de 8 bits baja a alrededor de 1 GB y en 4 bits a unos 0,6 GB, sin contar el overhead.
- GPU recomendadas: cualquier GPU consumer con 8 GB o mas es suficiente para el modelo base en bf16; una RTX 4090 es mas que suficiente y fue la usada para el entrenamiento.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna con al menos 4-8 GB de VRAM, incluidas RTX 3060, RTX 4060 y superiores.
- Opciones de despliegue: al ser un adaptador PEFT, requiere cargar el modelo base con la libreria `peft` y `transformers`; para inferencia optimizada puede combinarse con vLLM o TGI si el modelo base es compatible, y con llama.cpp u Ollama solo si se fusiona y convierte a GGUF.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| halo-ws-f-sft-luciole1b | ~1B (base) + LoRA | No disponible | Apache 2.0 | Hugging Face | Adaptador de competicion, sin benchmarks |
| OpenLLM-France/Luciole-1B-Instruct-1.1 | ~1B | No disponible | No disponible en esta ficha | Hugging Face | Modelo base, orientado al frances |
| Modelos de ~1B de proposito general (p. ej. familia Llama 3.2 1B) | ~1B | 128K en algunas variantes | Licencia comunitaria | Amplia | Con benchmarks publicados y ecosistema de despliegue maduro |

La comparacion cuantitativa con alternativas no es posible porque no hay resultados de benchmarks del adaptador ni datos de contexto en la informacion disponible.

## Limitaciones y advertencias

- No se han publicado evaluaciones: no hay benchmarks, ni datos de idiomas, ni pipeline declarado, por lo que su calidad real es desconocida.
- Es un adaptador LoRA, no un modelo autonomo: requiere descargar y cargar `OpenLLM-France/Luciole-1B-Instruct-1.1` por separado.
- Riesgo de alucinacion inherente a un modelo de 1B ajustado con SFT sobre 36.000 filas; no se documenta ninguna mitigacion.
- Sesgos: no documentados; hereda los del modelo base y los del conjunto de datos de ajuste, cuya composicion no se detalla.
- Limitaciones de contexto e idioma: no disponibles; el modelo base esta orientado al frances y podria rendir peor en castellano u otros idiomas.
- Licencia Apache 2.0 declarada para el adaptador, pero conviene verificar la licencia del modelo base antes de un uso comercial.
- Artefacto experimental de competicion (fecha de corte diciembre de 2026): no esta pensado para produccion ni cuenta con mantenimiento.
- Cero descargas y cero likes en el momento de la consulta: sin validacion por parte de la comunidad.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/Tonic/halo-ws-f-sft-luciole1b
- Modelo base: https://huggingface.co/OpenLLM-France/Luciole-1B-Instruct-1.1
- Conjunto de datos de entrenamiento: https://huggingface.co/datasets/Tonic/halo-ws-data-ws4
- No se han encontrado en la busqueda web enlaces relevantes al modelo, al proyecto Halo ni a la competicion; los resultados obtenidos corresponden a entidades no relacionadas (Tonic App, agua tonica).
