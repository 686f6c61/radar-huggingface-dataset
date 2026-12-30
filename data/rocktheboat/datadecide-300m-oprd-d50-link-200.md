# RockTheBoat/DataDecide-300M-OPRD-D50-Link-200

## Resumen

DataDecide-300M-OPRD-D50-Link-200 es un checkpoint experimental de 371,49 millones de parametros derivado de allenai/DataDecide-dolma1_7-300M, publicado por el usuario RockTheBoat. Se trata de un modelo base de arquitectura Llama obtenido mediante destilacion de conocimiento con una variante propia denominada OPRD (destilacion on-policy con recompensa directa, segun la nomenclatura del autor), dentro de la familia de experimentos DataDecide de AllenAI orientada a estudiar el efecto de los datos de entrenamiento en modelos de escala reducida.

El checkpoint corresponde al paso 200 de una ejecucion denominada "datadecide_full_link_v02_top16", partida desde el paso 42.500 de la semilla por defecto y con un modelo profesor en el paso 45.787. Los pesos se convirtieron a la arquitectura Llama y se publican en formato safetensors, con un repositorio de 0,7 GB. El modelo no declara licencia ni idiomas, no tiene descargas ni interacciones y su propia model card lo etiqueta como experimental.

Su relevancia es acotada: no es un modelo para uso en produccion, sino un artefacto de investigacion reproducible (el codigo de entrenamiento esta enlazado en la model card) que resulta util para estudiar metodologias de destilacion sobre modelos pequenos y para reproducir comparativas de la familia DataDecide.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a la arquitectura Llama) |
| Parametros totales | 371.491.840 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponibles (pesos en safetensors, sin variantes GGUF publicadas) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | allenai/DataDecide-dolma1_7-300M |
| Tamano del repositorio | 0,7 GB |
| Paso del checkpoint | 200 |
| Etiquetas | experimental, knowledge-distillation, oprd |

## Arquitectura y entrenamiento

El modelo parte de allenai/DataDecide-dolma1_7-300M, un transformer de tipo Llama de unos 371 millones de parametros entrenado sobre Dolma 1.7 dentro del marco DataDecide de AllenAI. Los pesos resultantes del experimento se convirtieron posteriormente a la arquitectura Llama. No hay informacion sobre atencion lineal, decodificacion especulativa ni otras innovaciones arquitectonicas; el checkpoint se limita a la estructura del modelo de origen.

El entrenamiento descrito en la model card corresponde a una ejecucion experimental llamada "datadecide_full_link_v02_top16", con batch de 64 y tasa de aprendizaje maxima de 2e-05. Se parte del paso 42.500 del checkpoint por defecto y se usa un profesor en el paso 45.787 de la misma semilla, lo que encaja con la etiqueta "knowledge-distillation". La metrica final de NLL en retencion sobre Dolma es de 2,3848728, frente a 2,3606719 del modelo de partida; es decir, en esta comparacion el checkpoint experimental es ligeramente peor que el modelo inicial. No se especifica el numero de tokens vistos, la composicion del dataset de destilacion ni si hubo etapas de RLHF o DPO.

## Capacidades

- Generacion de texto y modelado de lenguaje autoregresivo como modelo base (no es un modelo conversational ni esta ajustado por instrucciones).
- Investigacion en destilacion de conocimiento: sirve como artefacto comparable frente a los checkpoints DataDecide estandar.
- Capacidad de completado de secuencias y evaluacion de perplejidad/NLL sobre corpus como Dolma.
- No hay informacion sobre soporte de tool calling, function calling, agentes o razonamiento multi-paso.
- No hay informacion sobre capacidades multilingues concretas.
- No hay informacion sobre modos de pensamiento (etiquetas think), vision, audio ni otras modalidades.

## Casos de uso

- Reproduccion de experimentos de destilacion: el checkpoint permite ejecutar y comparar la metodologia OPRD-Link frente a entrenamientos base, dado que el codigo de entrenamiento esta publicado en el repositorio enlazado.
- Estudio de la curva de entrenamiento en modelos de 300 millones: al conocer el paso y las metricas exactas (NLL 2,3848728 frente a 2,3606719), se puede analizar como evoluciona el modelo en funcion de los pasos y del paso del profesor.
- Evaluacion de perplejidad sobre Dolma u otros corpus: el modelo es adecuado para medir NLL y comparar checkpoints dentro de la familia DataDecide.
- Aprendizaje y docencia sobre arquitecturas Llama: al ser un modelo de 371 millones de parametros con pesos safetensors y un repositorio de 0,7 GB, se puede cargar en hardware modesto para inspeccionar configuraciones y capas.
- Investigacion sobre efectos de un profesor concreto: el uso del paso 45.787 como profesor permite estudiar si distancias de pasos mayores o menores mejoran el resultado, como base para disenar nuevos experimentos.
- Base para ajuste posterior de bajo coste en entornos academicos: su tamano pequeno permite hacer fine-tuning completo o LoRA en una sola GPU consumer para tareas sencillas, siempre que se asuma que el modelo de origen no supera su NLL y que la licencia del modelo base debe verificarse antes de cualquier uso.

## Benchmarks y rendimiento

| Metrica | Valor |
|---|---|
| Held-out Dolma NLL (final) | 2,3848728 |
| Held-out Dolma NLL (modelo de partida) | 2,3606719 |
| MMLU | No disponible |
| HumanEval | No disponible |
| GSM8K | No disponible |

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de calidad reportado es la NLL en retencion sobre Dolma que aparece en la model card.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 0,74 GB solo para pesos (371,49 millones de parametros), mas overhead de activaciones y estado de atencion; con contexto corto deberia caber en cualquier GPU con al menos ~2-3 GB de VRAM.
- Cuantizacion a 8 bits o 4 bits: no hay variantes publicadas, pero al ser un modelo Llama estandar se podria convertir; a 8 bits ocuparia ~0,37 GB y a 4 bits ~0,19 GB.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente para inferencia; para fine-tuning completo conviene una A10, A100 o RTX 4090 con al menos 16-24 GB de VRAM.
- Si cabe en GPU consumer: si, de forma holgada por tamano; no hay datos de pruebas publicadas.
- Opciones de despliegue: al seguir la arquitectura Llama, es compatible en principio con llama.cpp, vLLM, TGI y Ollama tras conversion a GGUF o configuracion adecuada, aunque no hay confirmacion de conversiones publicadas.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento reportado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-D50-Link-200 | 371,49 M | No disponible | NLL Dolma retencion 2,3848728 | No disponible | Hugging Face |
| allenai/DataDecide-dolma1_7-300M | ~300 M (segun nombre) | No disponible | NLL Dolma retencion 2,3606719 (punto de partida en este experimento) | No disponible | Hugging Face |
| Otros checkpoints DataDecide de AllenAI | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No hay informacion suficiente sobre otros modelos comparables de la misma categoria (modelos base de destilacion de 300 millones de parametros) mas alla del propio modelo de origen.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como experimental y no esta pensado para uso en produccion.
- Degradacion respecto al modelo de partida: la NLL en retencion empeora ligeramente (2,3848728 frente a 2,3606719), por lo que el checkpoint no es superior a allenai/DataDecide-dolma1_7-300M en la metrica reportada.
- No es un modelo ajustado por instrucciones ni por preferencias: no hay datos de RLHF, DPO ni SFT, por lo que no se puede esperar comportamiento conversacional fiable.
- Riesgo de alucinacion: al ser un modelo base de 300 millones de parametros, la generacion libre tiene una alta probabilidad de producir texto incoherente o factualmente incorrecto.
- Licencia no disponible: no se declara licencia en el repositorio, por lo que no se puede asumir uso comercial sin comprobar los terminos del modelo base allenai/DataDecide-dolma1_7-300M.
- Idiomas y contexto no disponibles: no hay informacion sobre el alcance multilingue ni sobre la longitud de contexto efectiva.
- Cero adopcion: sin descargas ni likes, no existen reportes independientes de uso ni evaluaciones de terceros.
- Reproducibilidad dependiente del codigo enlazado: la configuracion exacta del experimento depende del repositorio adamo1139/OPRD-Link en un commit concreto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D50-Link-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/5ed524e/olmicro
