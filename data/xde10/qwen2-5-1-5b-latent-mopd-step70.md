# XDE10/Qwen2.5-1.5B-Latent-MOPD-Step70

## Resumen

Qwen2.5-1.5B-Latent-MOPD-Step70 es un checkpoint de estudiante (paso 70, pesos en `float32` y formato safetensors) publicado por XDE10, derivado del modelo base Qwen/Qwen2.5-1.5B. Se trata de un experimento de destilacion multi-profesor denominado Latent-MOPD, en el que tres profesores especializados (matematicas, codigo y logica) guian el entrenamiento del estudiante mediante ventajas sobre un top-16 de candidatos y alineacion de estados ocultos en las ultimas tres capas.

El modelo hereda la arquitectura transformer decoder-only de la familia Qwen2.5 con 1.500 millones de parametros, y esta orientado a tareas de razonamiento matematico, generacion de codigo y logica. Su relevancia es experimental: demuestra que es posible reproducir un esquema de destilacion con multiples profesores en una unica GPU, lo que lo convierte en una referencia util para investigadores que quieran replicar o extender tecnicas de destilacion latente sobre modelos pequenos.

La licencia es MIT, lo que facilita su uso tanto en investigacion como en prototipos comerciales, aunque el autor no proporciona informacion sobre idiomas soportados ni sobre el pipeline de inferencia recomendado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen2.5) |
| Parametros totales | 1.500 millones (heredados de Qwen/Qwen2.5-1.5B) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible; el checkpoint se publica en float32 safetensors |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (float32) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-1.5B, un transformer decoder-only denso de 1.500 millones de parametros con atencion causal estandar. Sobre esa base, el autor aplica un procedimiento de destilacion denominado Latent-MOPD (Multi-teacher On-Policy Distillation, segun la nomenclatura del repositorio), en el que intervienen tres profesores especializados: uno de matematicas, otro de codigo y otro de logica.

El mecanismo de destilacion combina dos componentes: por un lado, un esquema de ventajas calculadas sobre un top-16 de candidatos generados por el estudiante, que pondera las respuestas segun la calidad relativa frente a los profesores; por otro, una alineacion de estados ocultos en las ultimas tres capas del transformer, que fuerza al estudiante a reproducir representaciones internas de los profesores. El checkpoint publicado corresponde al paso 70 de este proceso y se distribuye en precision float32, sin cuantizacion aplicada. El autor indica que la reproduccion completa se ejecuto en una unica GPU, aunque no detalla el hardware exacto ni el volumen de tokens de entrenamiento.

## Capacidades

- Generacion de texto autoregresiva en el dominio general, heredada del modelo base Qwen2.5-1.5B.
- Razonamiento matematico: el entrenamiento con profesor de matematicas busca mejorar la resolucion de problemas aritmeticos y algebraicos, reflejado en los resultados de Math Dev y AIME.
- Generacion de codigo: el profesor de codigo orienta la produccion de funciones y soluciones a problemas de programacion, con resultados reportados en MBPP.
- Razonamiento logico: el profesor de logica aporta senal en tareas de inferencia deductiva, evaluadas en BBH.
- Capacidad multilingue: no disponible; el autor no documenta idiomas soportados.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible; el modelo no documenta modos de agente ni etiquetas think.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Prototipado de investigacion en destilacion: el checkpoint sirve como punto de partida para replicar el esquema Latent-MOPD con tres profesores en una sola GPU, permitiendo comparar curvas de aprendizaje en el paso 70 frente a otros checkpoints del mismo repositorio.
- Evaluacion de tecnicas de alineacion de estados ocultos: investigadores interesados en destilacion latente pueden usar este modelo para medir el efecto de alinear las ultimas tres capas frente a tecnicas de destilacion clasica basada solo en logits.
- Generacion de codigo en entornos con recursos limitados: al tratarse de un modelo de 1.500 millones de parametros, puede ejecutarse en GPU de consumo y emplearse para autocompletado o generacion de funciones sencillas en pipelines de desarrollo locales.
- Resolucion de problemas matematicos de nivel escolar y competitivo: los resultados reportados en Math Dev (87,50 %) y AIME (50,42 % en AIME24) lo hacen adecuado para experimentos de razonamiento aritmetico en entornos educativos o de evaluacion automatica.
- Tareas de razonamiento logico en benchmarks: su rendimiento en BBH (68,15 %) permite utilizarlo como baseline en estudios comparativos de modelos pequenos orientados a logica.
- Fine-tuning posterior sobre dominios especificos: al estar bajo licencia MIT y en formato safetensors, es viable ajustarlo con LoRA o QLoRA sobre datos propios de matematicas o codigo para tareas verticales.
- Despliegue en entornos de bajo coste: al caber en GPU de consumo, puede servir como modelo de respaldo o de comparacion en pruebas A/B frente a modelos mas grandes en tareas de generacion de codigo y matematicas.

## Benchmarks y rendimiento

Resultados reportados por el autor en el README del repositorio para el paso 70:

| Benchmark | Resultado |
|---|---|
| Math Dev (256 problemas) | 87,50 % (224/256) |
| AIME24 (30x16) | 50,42 % |
| AIME25 (30x16) | 36,88 % |
| BBH (1080x1) | 68,15 % |
| MBPP (EvalPlus 0.3.1, 378x2, prompt y extraccion ajustados) | 70,90 % |

No se han publicado en la informacion disponible resultados comparativos frente a otros modelos ni metricas adicionales como MMLU o HumanEval.

## Requisitos de hardware

- VRAM estimada para inferencia: en float32, el checkpoint de 1.500 millones de parametros requiere aproximadamente 6 GB solo para pesos, mas overhead de activaciones y cache KV; en cuantizacion de 8 bits rondaria los 2 GB y en 4 bits alrededor de 1 GB, aunque el autor no publica versiones cuantizadas.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM para ejecucion en float32; para cuantizacion, GPU de consumo como RTX 3060, RTX 4060 o superiores.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en float32, y en tarjetas de 4-6 GB si se cuantiza a 8 o 4 bits.
- Opciones de despliegue: al ser un modelo de la familia Qwen2.5 en safetensors, es compatible con vLLM, llama.cpp (previa conversion a GGUF), Ollama y TGI, aunque el autor no documenta ninguna de estas integraciones.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen2.5-1.5B-Latent-MOPD-Step70 | 1.500 M | No disponible | MIT | Destilacion multi-profesor (math, code, logic) |
| Qwen/Qwen2.5-1.5B | 1.500 M | 32.768 tokens (segun documentacion publica de Qwen2.5) | Apache 2.0 | Modelo base sin destilacion especifica |
| Qwen/Qwen2.5-1.5B-Instruct | 1.500 M | 32.768 tokens (segun documentacion publica de Qwen2.5) | Apache 2.0 | Version alineada para instrucciones |

La comparativa se limita al modelo base y su variante instruct por ser los ancestros directos; no se dispone de datos de benchmarks de estos modelos en la informacion proporcionada para establecer comparaciones numericas.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados por el autor; al heredar el modelo base Qwen2.5-1.5B, es previsible que arrastre los sesgos de su corpus de entrenamiento original.
- Riesgo de alucinacion: no evaluado en la informacion proporcionada; los modelos de 1.500 millones de parametros suelen presentar mayor tendencia a la alucinacion que modelos de mayor tamano.
- Limitaciones de contexto o idioma: el autor no especifica la longitud de contexto efectiva ni los idiomas soportados; se desconoce si el proceso de destilacion afecto a la ventana de contexto original.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero el modelo base Qwen2.5-1.5B se distribuye bajo Apache 2.0, por lo que conviene verificar la compatibilidad de ambas licencias en despliegues comerciales.
- Caveat de produccion: se trata de un checkpoint experimental en el paso 70 de un proceso de investigacion, sin pipeline de inferencia documentado, sin versiones cuantizadas oficiales y con cero descargas y cero likes en el momento de la consulta; no esta pensado para uso en produccion sin validacion adicional.
- Los resultados de benchmarks proceden del README del repositorio del autor y no han sido verificados de forma independiente; ademas, MBPP se evaluo con prompt y extraccion ajustados, lo que puede afectar la comparabilidad con otras publicaciones.

## Enlaces

- Hugging Face: https://huggingface.co/XDE10/Qwen2.5-1.5B-Latent-MOPD-Step70
- Repositorio del proyecto: https://github.com/XDE10/qwen-three-teacher-latent-mopd
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-1.5B
