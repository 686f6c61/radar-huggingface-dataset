# ZihanLiummyycc/FSG-RL-Final-Answer-Only-GRPO

## Resumen

FSG-RL-Final-Answer-Only-GRPO es un adaptador LoRA de razonamiento matematico entrenado sobre el modelo base Qwen/Qwen3.5-9B-Base. Lo publica el usuario ZihanLiummyycc como parte del proyecto FSG-RL, un marco de aprendizaje por refuerzo orientado a mejorar el razonamiento matematico mediante GRPO (Group Relative Policy Optimization). El adaptador implementa el llamado protocolo "question-only": el modelo recibe unicamente el enunciado del problema y debe producir un razonamiento ordinario seguido de una respuesta final enmarcada en una caja, sin que se le proporcione un grafo de funciones auxiliar.

El checkpoint tiene rango 32, alpha 64 y 102.530.048 parametros en float32, y se distribuye como adaptador PEFT en safetensors sobre el base de 9B. Su relevancia es acotada: se trata de una publicacion de investigacion con cero descargas y sin licencia declarada, pensada para reproducir o auditar un experimento concreto de RL sobre razonamiento matematico, no como un modelo listo para produccion. La model card advierte explicitamente de que no se recuperaron los manifiestos originales de entrenamiento y evaluacion, por lo que no se puede establecer un calendario de entrenamiento exacto ni un protocolo de muestreo plenamente reproducible.

La unica metrica aportada es un resumen de etiquetas sobre un fichero de 250 filas: 158 etiquetas positivas de respuesta final (63,2%) tras revision estatica de salidas existentes. El propio autor aclara que no es una ejecucion de inferencia nueva ni una puntuacion oficial de benchmark. No se han vuelto a ejecutar ni la inferencia ni el entrenamiento de extremo a extremo para esta release.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Qwen3.5-9B-Base |
| Parametros totales | 102.530.048 parametros del adaptador (float32); el base de 9B se usa por separado |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del base Qwen3.5-9B-Base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (adaptador en float32; el base admite las cuantizaciones habituales de Qwen, no especificadas) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |
| Rango LoRA / alpha | 32 / 64 |
| Dropout LoRA configurado | 0.05 (desactivado en la implementacion GRPO actualizada; el checkpoint conserva los valores originales) |
| SHA256 del adaptador | 69b3c233f02ae130ab35c7a0ec3cb0e1444bcfffef020cc79544cd3a94f0d386 |
| Modelo base | Qwen/Qwen3.5-9B-Base |
| Libreria | peft |
| Tamano del repo | 1,3 GB |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen3.5-9B-Base, un transformer decoder-only de 9.000 millones de parametros del que la model card no detalla capas, dimensiones ni ventana de contexto. La contribucion propia es un adaptador LoRA de rango 32 y alpha 64 con 102.530.048 parametros en float32, entrenado con GRPO dentro del marco FSG-RL. El protocolo "final-answer-only" o "question-only" entrena al modelo para producir razonamiento libre seguido de una respuesta enmarcada, sin proporcionar el grafo de funciones que en otras variantes del proyecto actua como andamiaje estructurado.

La configuracion historica registra un dropout LoRA de 0.05, aunque la implementacion GRPO actualizada desactiva el dropout real durante el entrenamiento; el checkpoint distribuido mantiene los valores originales de configuracion y pesos. El fichero optimizer.pt se conserva como estado de entrenamiento y no es necesario para inferencia; sus contadores de parametros almacenados son 433, cifra que por si sola no permite reconstruir el calendario completo de entrenamiento. No se especifican el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases adicionales de RLHF o DPO. Las comprobaciones estaticas del checkpoint pasaron, pero no se repitio la inferencia ni el entrenamiento de extremo a extremo para esta release.

## Capacidades

- Razonamiento matematico: genera cadenas de razonamiento en lenguaje natural y termina con una respuesta final enmarcada en una caja, segun el protocolo question-only.
- Generacion de texto general: hereda las capacidades del base Qwen3.5-9B-Base, aunque el adaptador esta especializado en matematicas.
- Resolucion de problemas sin andamiaje estructurado: no requiere que se le entregue un grafo de funciones, a diferencia de otras variantes del marco FSG-RL.
- Tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible como capacidad declarada; el razonamiento multi-paso se limita al ambito de la resolucion de problemas matematicos.
- Capacidades multilingues: no disponibles; la model card no declara idiomas.
- Modo thinking explicito, vision o audio: no disponible.

## Casos de uso

- Investigacion en RL para razonamiento: el adaptador sirve como checkpoint de referencia para reproducir o comparar variantes de GRPO sobre Qwen3.5-9B-Base en tareas de matematicas, cargandolo con PEFT sobre el base.
- Evaluacion de protocolos question-only frente a variantes con grafo de funciones: util para medir cuanto aporta el andamiaje estructurado comparando este adaptador con otras variantes del proyecto FSG-RL sobre el mismo conjunto de problemas.
- Generacion de soluciones matematicas con respuesta final verificable: el formato de respuesta enmarcada facilita la extraccion automatica y la comparacion con la solucion de referencia en pipelines de evaluacion.
- Analisis de calibracion y etiquetado: el fichero de 250 filas con 158 etiquetas positivas puede emplearse para estudiar la concordancia entre salidas del modelo y revision estatica, siempre que se trate como resumen de etiquetas y no como puntuacion oficial.
- Docencia e investigacion academica: permite a grupos universitarios experimentar con adaptadores LoRA de bajo coste (1,3 GB) sobre un base de 9B sin reentrenar el modelo completo.
- Auditoria de artefactos de entrenamiento: el SHA256 del adaptador y el estado optimizer.pt permiten verificar la integridad del checkpoint en estudios de reproducibilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica cifra aportada es un resumen de etiquetas sobre 250 filas con 158 etiquetas positivas de respuesta final (63,2%), que el autor describe explicitamente como resumen de un subconjunto suministrado y no como puntuacion oficial de benchmark ni ejecucion de inferencia nueva.

## Requisitos de hardware

- VRAM estimada: el adaptador ocupa unos 1,3 GB en float32; el base Qwen3.5-9B-Base requiere aproximadamente 18 GB en bf16/fp16 para inferencia, cifra estimada a partir del tamano del modelo y no confirmada en la model card.
- GPU recomendadas: A100 40/80 GB o H100 para el base en precision completa; RTX 4090 (24 GB) puede alojar el base en bf16 con margen ajustado.
- GPU de consumo: el base en cuantizacion de 4 bits (unos 5-6 GB estimados) cabe en RTX 3090, RTX 4090, RTX 4080 y tarjetas con 8 GB o mas, aplicando el adaptador LoRA por encima.
- Opciones de despliegue: PEFT con Transformers 5 y PyTorch segun indica la model card; vLLM, llama.cpp, Ollama y TGI no estan confirmados para este adaptador en la informacion disponible, aunque el base Qwen es compatible con esos ecosistemas.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| FSG-RL-Final-Answer-Only-GRPO | 102,5 M de adaptador sobre base de 9B | no disponible | LoRA + GRPO, matematicas question-only | no disponible | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-9B-Base | 9B | no disponible | Base generalista sin RL especifico | no disponible en la informacion | Hugging Face |
| Otras variantes FSG-RL del mismo autor | no disponible | no disponible | Variantes con grafo de funciones | no disponible | Repositorio GitHub del proyecto |

La comparacion con alternativas de la misma categoria (adaptadores LoRA de razonamiento matematico sobre bases de 7-9B) no esta disponible en la informacion proporcionada.

## Limitaciones y advertencias

- Reproducibilidad incompleta: no se recuperaron los manifiestos originales de entrenamiento y evaluacion, por lo que no se puede reconstruir el calendario exacto ni el protocolo de muestreo.
- Sin validacion end-to-end: la release no repitio la inferencia ni el entrenamiento; solo se realizaron comprobaciones estaticas del checkpoint.
- La cifra del 63,2% es un resumen de etiquetas sobre 250 filas revisadas estaticamente, no una puntuacion de benchmark; las preguntas ambiguas conservan sus etiquetas previas.
- Licencia no declarada: no se puede confirmar el uso comercial ni las obligaciones de atribucion; hay que verificar la licencia del base Qwen3.5-9B-Base por separado.
- Idiomas no declarados: se desconoce el comportamiento multilingue del adaptador.
- Riesgo de alucinacion: inherente a los modelos de razonamiento entrenados con RL; el formato de respuesta en caja no garantiza correccion matematica.
- Sesgos: no documentados en la informacion disponible.
- Especializacion estrecha: el adaptador esta entrenado para el protocolo question-only en matematicas; su uso fuera de ese dominio puede degradar el comportamiento respecto al base.
- Dependencia de versiones: requiere Transformers 5, PyTorch y PEFT compatibles, ademas de las dependencias del repositorio de codigo.
- Proyecto con nula traccion: cero descargas y cero likes en el momento de la consulta, sin pipeline declarado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ZihanLiummyycc/FSG-RL-Final-Answer-Only-GRPO
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
- Repositorio del proyecto FSG-RL: https://github.com/ZihanLiummyycc/FSG-RL
