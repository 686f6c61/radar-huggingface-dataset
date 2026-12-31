# RockTheBoat/DataDecide-300M-OPRD-D52-A-native-contiguous-50

## Resumen

DataDecide-300M-OPRD-D52-A-native-contiguous-50 es un checkpoint experimental de la familia DataDecide de AllenAI, publicado por el usuario RockTheBoat en Hugging Face. Se trata de un modelo base de tipo Llama de 300M de parametros (371.491.840 parametros reales en los pesos) obtenido mediante destilacion de conocimiento con el metodo OPRD (on-policy representation distillation, segun las etiquetas del repositorio) a partir del modelo allenai/DataDecide-dolma1_7-300M, entrenado sobre el corpus Dolma 1.7.

El modelo corresponde a una ablacion concreta, D52-A-native-contiguous, ejecutada desde el paso 42500 (semilla por defecto) usando como profesor el paso 45787 de la misma semilla. El resultado es una mejora marginal pero medible en la perdida de entropia cruzada (NLL) sobre el conjunto de validacion de Dolma: 2,3597536 frente a 2,3606719 del modelo de partida.

Su relevancia es fundamentalmente metodologica: sirve para estudiar el efecto de estrategias de destilacion y seleccion de datos en modelos pequenos, no como modelo de produccion. El repositorio ocupa 0,7 GB, no tiene descargas ni likes en el momento de la consulta y no incluye informacion sobre licencia ni idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (pesos convertidos a la arquitectura Llama) |
| Parametros totales | 371.491.840 (segun metadatos del Hub) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo se publican pesos en safetensors) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors |
| Modelo base | allenai/DataDecide-dolma1_7-300M |
| Tamano del repositorio | 0,7 GB |
| Paso de entrenamiento | 50 (ablacion D52-A-native-contiguous) |

## Arquitectura y entrenamiento

El modelo es un transformer denso de 300M de parametros con la arquitectura Llama, obtenido a partir de allenai/DataDecide-dolma1_7-300M. El proceso de entrenamiento es una destilacion de conocimiento con OPRD desde el checkpoint de paso 42500 (semilla por defecto) utilizando como profesor el checkpoint de paso 45787 de la misma semilla, en una ejecucion de ablacion etiquetada como d52_ablation_native-contiguous.

Los hiperparametros indicados son un tamano de lote de 64 y una tasa de aprendizaje maxima de 2e-05. El modelo consume datos del corpus Dolma 1.7 (heredados de la familia DataDecide), aunque la model card no detalla el numero total de tokens ni la composicion exacta del dataset. Tras la destilacion, la NLL de validacion en Dolma pasa de 2,3606719 a 2,3597536, lo que supone una mejora de aproximadamente 0,0009 puntos. No se menciona el uso de RLHF ni de DPO.

## Capacidades

- Generacion de texto autoregresiva en modo base (sin ajuste de instrucciones).
- Razonamiento y continuacion de texto a nivel de modelo de 300M; capacidades limitadas por su tamano.
- Destilacion de conocimiento como caso de uso de investigacion, no como capacidad operativa.
- Soporte de tool calling: no disponible; no se documenta ningun ajuste para function calling.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles; el entrenamiento se asocia al corpus Dolma, mayoritariamente en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre destilacion on-policy: el checkpoint permite reproducir y comparar el efecto de la ablacion D52-A-native-contiguous frente al modelo base, midiendo la NLL en el conjunto de validacion de Dolma.
- Estudios de seleccion de datos y curricula: al partir de un checkpoint intermedio (paso 42500) con un profesor tambien intermedio (paso 45787), sirve para analizar como cambia el aprendizaje con distintas configuraciones de datos contiguos.
- Benchmark de tecnicas de distillation: util como referencia en experimentos que comparen OPRD con otras metodologias (KD clasico, offline distillation) sobre modelos de 300M.
- Analisis de eficiencia computacional en modelos pequenos: su tamano (371M de parametros, 0,7 GB) permite ejecutar experimentos de inferencia en una sola GPU consumer para estudiar el impacto de la destilacion en tareas de perplexidad.
- Educacion y formacion: ejemplo practico de como se estructura una ablacion experimental sobre la familia DataDecide de AllenAI.
- Validacion de pipelines de conversion de pesos: al haberse convertido los pesos a la arquitectura Llama, sirve para comprobar la correccion de utilidades de conversion y carga en frameworks como Hugging Face Transformers.
- Base para fine-tuning exploratorio en tareas de generacion de texto corto en ingles, siempre que se acepte la ausencia de licencia declarada y el caracter experimental del checkpoint.

## Benchmarks y rendimiento

El unico dato de rendimiento publicado es la NLL de validacion en Dolma:

| Metrica | Valor |
|---|---|
| NLL de validacion en Dolma (modelo final) | 2,3597536 |
| NLL de validacion en Dolma (modelo de partida) | 2,3606719 |
| Mejora | ~0,0009 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: en fp16/bf16, los 371M de parametros requieren aproximadamente 0,75 GB de VRAM solo para pesos; con activaciones y cache KV, entre 1,5 y 2 GB para secuencias cortas.
- GPU recomendadas: el modelo cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) y tambien en hardware de datacenter (A100, H100) aunque no los necesita.
- Cabe en GPU consumer: si, en cualquier GPU con al menos 2-3 GB de VRAM.
- Opciones de despliegue: Hugging Face Transformers (carga directa de safetensors), llama.cpp (previa conversion a GGUF), vLLM y TGI (compatibilidad por arquitectura Llama), Ollama (previa creacion de Modelfile).
- Latencia y throughput estimados: no disponibles en la model card; por tamano, es esperable una generacion muy rapida en GPU, pero no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| DataDecide-300M-OPRD-D52-A-native-contiguous-50 | 371,5M | No disponible | No disponible | Hugging Face (RockTheBoat) |
| allenai/DataDecide-dolma1_7-300M (base) | ~300M | No disponible | No disponible en la informacion | Hugging Face (AllenAI) |
| Otros checkpoints DataDecide de 300M | ~300M | No disponible | No disponible en la informacion | Hugging Face (AllenAI) |

No se dispone de informacion comparativa adicional sobre modelos de la misma categoria fuera de la familia DataDecide.

## Limitaciones y advertencias

- Modelo experimental: la propia model card lo etiqueta como "experimental" y corresponde a una ablacion concreta, no a un modelo final validado.
- Sin licencia declarada: no se especifica licencia en el repositorio, lo que impide determinar las condiciones de uso comercial.
- Sin idiomas declarados: no se documenta que idiomas soporta, aunque el entrenamiento con Dolma sugiere predominio del ingles.
- Sin contexto documentado: no se indica la longitud de contexto soportada, por lo que su uso en tareas de contexto largo es incierto.
- Tamano reducido: 371M de parametros implica una capacidad limitada para razonamiento complejo, codigo y matematicas en comparacion con modelos de mayor escala.
- Riesgo de alucinacion y sesgos: no se documentan evaluaciones de sesgo ni de seguridad; al ser un modelo base, la generacion puede ser incoherente sin ajuste posterior.
- Repositorio sin adopcion: 0 descargas y 0 likes en el momento de la consulta, lo que reduce la confianza en la reproducibilidad de resultados.
- Diferencia minima en NLL: la mejora de ~0,0009 puntos frente al modelo base es marginal y puede no traducirse en mejoras significativas en tareas aguas abajo.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D52-A-native-contiguous-50
- Codigo de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
