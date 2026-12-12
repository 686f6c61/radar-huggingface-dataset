# wangchong123321/HARP-Math-Qwen3-8B-SFT-ChosenOnly

## Resumen

HARP-Math-Qwen3-8B-SFT-ChosenOnly es un ajuste fino supervisado (SFT) del modelo base Qwen3-8B-Base, desarrollado por el usuario wangchong123321 en el marco del proyecto HARP-Math. Su proposito no es resolver problemas matematicos, sino generar enunciados de problemas de matematicas de bachillerato chino bajo cuatro restricciones explicitas: punto de conocimiento, nivel de dificultad, competencia matematica y categoria de tarea MATH. Esta especializacion lo convierte en una herramienta de autoria de contenido educativo, no en un solucionador.

Arquitectonicamente es un transformer decoder-only denso de 8.190.735.360 parametros (8B), heredado integramente de Qwen3-8B-Base y fusionado en bf16 completo para su carga directa con transformers. La longitud de contexto no se especifica en la informacion disponible, aunque al derivar de Qwen3-8B-Base es plausible que herede su ventana nativa, dato que no se confirma en la model card.

La relevancia del modelo es metodologica: forma parte de un experimento controlado que compara el entrenamiento con solo ejemplos positivos (chosen-only) frente al entrenamiento con pares de preferencia completos. El checkpoint se entreno sobre 1.500 ejemplos chosen, sin optimizacion de preferencias (no DPO), y sirve como linea base para medir si el uso exclusivo de ejemplos positivos aporta ganancia frente al enfoque pareado. Su licencia Apache 2.0 y su reducido numero de descargas (42 en el momento de la consulta) indican un uso experimental mas que de produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Qwen3) |
| Parametros totales | 8.190.735.360 (8B) |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en la model card; el repo distribuye pesos en bf16. Al derivar de Qwen3-8B es tecnicamente cuantizable a GGUF/AWQ/GPTQ, pero no se documenta |
| Idiomas soportados | chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (bf16 fusionado) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only denso de la familia Qwen3, sin mezcla de expertos ni mecanismos de atencion alternativos documentados. El autor no detalla innovaciones arquitectonicas propias: el checkpoint es un merge completo en bf16 del adaptador LoRA entrenado sobre Qwen3-8B-Base, por lo que la arquitectura subyacente es la del modelo base.

La cadena de entrenamiento tiene dos etapas: primero un SFT sobre 25.021 ejemplos del corpus HARP-Math, y despues un segundo SFT sobre 1.500 ejemplos chosen (los positivos de 1.500 pares de preferencia). La configuracion de esta segunda etapa mantiene los hiperparametros del SFT principal: LoRA con r=16, cuantizacion 4-bit NF4, learning rate 1e-5 y una epoca. No se aplica DPO ni ninguna otra optimizacion de preferencias; el objetivo declarado es aislar el efecto de entrenar solo con ejemplos positivos frente al entrenamiento pareado. El filtrado de los ejemplos chosen dependio de un juez automatico basado en qwen-plus con siete dimensiones de evaluacion, lo que introduce ruido de etiquetado reconocido por el autor.

## Capacidades

- Generacion de enunciados de problemas de matematicas de bachillerato chino condicionados por cuatro ejes: conocimiento, dificultad, competencia matematica y categoria MATH.
- Produccion de salida estructurada en tres bloques (enunciado, resolucion y respuesta) terminada con el marcador literal de fin de proposicion.
- Generacion de texto conversacional con la plantilla de chat de Qwen.
- Especializacion linguistica en chino; no se documenta soporte funcional de otros idiomas.
- No se documenta soporte de tool calling ni function calling.
- No se documenta capacidad de agentes ni razonamiento multi-paso mas alla de la resolucion incluida en cada enunciado.
- No se documenta modo thinking, vision ni audio.

## Casos de uso

- Generacion de bancos de ejercicios para plataformas educativas: el modelo produce enunciados completos con resolucion y respuesta a partir de una especificacion de conocimiento y dificultad, lo que permite poblar un banco de problemas de forma semiautomatica y revisar despues por docentes.
- Creacion de evaluaciones calibradas por dificultad: al aceptar el nivel de dificultad como condicion de entrada, se pueden generar variantes de un mismo tema con progresion controlada para examenes o deberes.
- Aumento de datos para entrenamiento de solucionadores matematicos: los enunciados generados, con su resolucion asociada, sirven como corpus sintetico para ajustar modelos de razonamiento matematico, siempre con filtrado posterior.
- Investigacion sobre alineacion con ejemplos positivos: el checkpoint es una linea base reproducible para estudiar si el SFT chosen-only iguala o no al entrenamiento con pares de preferencia en tareas de generacion condicionada.
- Generacion de material por competencia matematica: permite solicitar problemas orientados a una competencia concreta del curriculo, util para disenar itinerarios personalizados.
- Prototipado de asistentes de autoria docente: integrado en una interfaz interna, el modelo redacta borradores de problemas que el profesor edita, reduciendo el tiempo de preparacion de material.
- Experimentacion academica en evaluacion automatica: el formato de salida fijo facilita el parseo y la comparacion entre configuraciones de entrenamiento en estudios de ablation.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Inferencia en bf16: los 8.190.735.360 parametros requieren aproximadamente 16,4 GB solo para los pesos, mas overhead de activaciones y cache KV; en la practica se necesitan alrededor de 20-24 GB de VRAM.
- GPU recomendadas para bf16: A100 40/80 GB, H100, L40S o RTX 6000 Ada. Una RTX 4090 de 24 GB puede ajustar el modelo en bf16 con poca holgura de contexto.
- GPU de consumo: cabe en RTX 3090/4090 (24 GB) en bf16 con contexto moderado; en cuantizacion de 8 bits o 4 bits (no documentada por el autor, pero viable sobre la arquitectura Qwen3) cabria en GPUs de 12-16 GB como RTX 4070 Ti o RTX 4080.
- Despliegue: transformers con `device_map="auto"` es la via documentada por el autor. vLLM y TGI son compatibles a nivel de arquitectura Qwen3, pero no estan verificados en la model card. llama.cpp u Ollama requeririan conversion a GGUF no publicada.
- Latencia y throughput: no disponibles. El autor recomienda temperature 0.8 y max_new_tokens 4096, lo que sugiere generaciones largas (enunciado mas resolucion) y, por tanto, latencias de varios segundos por peticion en GPU de consumo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HARP-Math-Qwen3-8B-SFT-ChosenOnly | 8B | no disponible | Generacion de problemas de matematicas (zh) | Apache 2.0 | Hugging Face, ModelScope |
| Qwen3-8B-Base | 8B | no disponible en esta ficha | Modelo base generalista multilingue | Apache 2.0 | Hugging Face, ModelScope |
| HARP-Math baseline con pares de preferencia | 8B | no disponible | Misma tarea, entrenamiento con pares completos | Apache 2.0 (presumible) | Referenciado en el dataset del proyecto |

La comparacion cuantitativa de rendimiento entre estas variantes no esta disponible: el autor no publica metricas en la model card y remite al repositorio de dataset en ModelScope para las puntuaciones de siete dimensiones de los cinco candidatos por condicion.

## Limitaciones y advertencias

- Ambito restringido: no es un modelo de resolucion de matematicas general; esta disenado para generar problemas bajo condiciones del curriculo chino de bachillerato.
- Idioma: solo se declara chino; el rendimiento en castellano u otros idiomas no esta evaluado y probablemente sea deficiente.
- Ruido de etiquetado: la seleccion de los ejemplos chosen dependio de un juez automatico (qwen-plus) con siete dimensiones, y el propio autor reconoce ruido en esa determinacion.
- Riesgo de alucinacion: al generar enunciados y resoluciones, puede producir pasos invalidos o respuestas incorrectas que requieren revision humana antes de su uso educativo.
- Volumen de entrenamiento reducido en la segunda etapa (1.500 ejemplos), lo que limita la robustez frente a condiciones de entrada poco frecuentes.
- Es una linea base experimental (chosen-only), no un modelo final optimizado; su uso en produccion sin validacion previa no esta respaldado por el autor.
- Licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones heredadas del modelo base Qwen3-8B-Base.
- Longitud de contexto no documentada: planificar el despliegue asumiendo la ventana del modelo base sin confirmacion expresa es arriesgado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wangchong123321/HARP-Math-Qwen3-8B-SFT-ChosenOnly
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Dataset del proyecto (1.500 pares de preferencia y puntuaciones de siete dimensiones): https://www.modelscope.cn/datasets/tjnu_edu_community/HARP-Math-Dataset_qwen3-8B
- Repositorio ModelScope del checkpoint: https://www.modelscope.cn/models/tjnu_edu_community/harp-math-baseline-chosen-8B
