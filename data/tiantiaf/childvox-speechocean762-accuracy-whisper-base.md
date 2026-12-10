# tiantiaf/childvox-speechocean762-accuracy-whisper-base

## Resumen

ChildVox SpeechOcean762 Accuracy Whisper-Base es un modelo de clasificacion de audio derivado de openai/whisper-base mediante fine-tuning supervisado sobre el corpus SpeechOcean762. Lo desarrolla Tiantian Feng (University of Southern California) como parte del benchmark ChildVox, aceptado en EMNLP 2026, orientado a evaluar la comprension de audio y habla infantil. El modelo no transcribe ni genera texto: recibe un segmento de audio y emite una etiqueta de precision de pronunciacion en tres clases.

La tarea resuelta es la clasificacion de precision (accuracy) del habla, con un corpus que mezcla muestras infantiles y adultas al 50 %. La salida se agrupa en tres categorias derivadas de las puntuaciones originales de SpeechOcean762: "Poor or Understandable" (puntuacion menor o igual a 6), "Good" (7-8) y "Excellent" (mayor que 8). El modelo se publica con cinco particiones (folds) para permitir validacion cruzada reproducible.

Es relevante porque cubre un nicho poco atendido: el procesamiento de habla infantil, donde los modelos ASR convencionales rinden peor por la variabilidad acustica y prosodica de los ninos. La arquitectura subyacente es el encoder de Whisper (transformer con attention, aproximadamente 74 millones de parametros en la variante base), reutilizado como extractor de representaciones y coronado por una cabeza de clasificacion. El contexto de audio efectivo se limita a 10 segundos a 16 kHz.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Encoder transformer de Whisper (openai/whisper-base) con cabeza de clasificacion |
| Parametros totales | no disponible (whisper-base: aproximadamente 74 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | audio de 10 s a 16 kHz (160 000 muestras); el modelo base admite 15 s |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | multilingue (segun metadatos); el corpus de entrenamiento es ingles no nativo |
| Licencia | openrail |
| Formato de pesos | safetensors |
| Pipeline | audio-classification |
| Dataset de entrenamiento | SpeechOcean762 |
| Metrica declarada | accuracy, F1 |
| Folds | 1 a 5 |
| Modelo base | openai/whisper-base |

## Arquitectura y entrenamiento

El modelo parte de openai/whisper-base, un transformer encoder-decoder entrenado originalmente para reconocimiento automatico de voz multilingue. En esta variante se conserva el encoder como extractor de caracteristicas acusticas y se anade una cabeza de clasificacion que proyecta la representacion agregada a tres logits. El wrapper de inferencia (WhisperWrapper) permite recuperar tanto los logits como los embeddings, lo que facilita el uso del modelo como extractor de caracteristicas en pipelines posteriores.

El entrenamiento es un fine-tuning supervisado sobre SpeechOcean762, corpus open source de ingles no nativo con evaluacion de pronunciacion, con una composicion aproximada de mitad hablantes infantiles y mitad adultos. Las puntuaciones originales continuas se discretizan en tres clases. No se documentan en la informacion disponible el numero de tokens de audio, la composicion exacta del split, ni si se aplicaron tecnicas de RLHF o DPO (no procede en una tarea de clasificacion). Tampoco se detalla la estrategia de aumentacion de datos ni el regimen de congelacion de capas.

## Capacidades

- Clasificacion de precision de pronunciacion en tres clases: "Poor or Understandable", "Good" y "Excellent".
- Procesamiento de habla infantil y adulta en un mismo modelo.
- Extraccion de embeddings acusticos (salida `return_feature=True`) para tareas downstream.
- Entrada de audio mono a 16 kHz con recorte a 10 segundos.
- Validacion cruzada mediante cinco folds independientes.
- No soporta generacion de texto, tool calling, agentes, vision ni audio-language.
- Capacidad multilingue declarada en metadatos, aunque el entrenamiento se realizo sobre habla en ingles no nativo.

## Casos de uso

- Evaluacion de pronunciacion en aplicaciones educativas: el modelo clasifica la precision de una grabacion infantil en tres niveles, util para dar retroalimentacion automatica en plataformas de aprendizaje de idiomas.
- Investigacion en habla infantil: sirve como linea base reproducible (cinco folds) para comparar tecnicas de modelado acustico en corpus de ninos.
- Extraccion de caracteristicas para analisis prosodico: los embeddings devueltos permiten alimentar clasificadores o estudios estadisticos sobre calidad de habla.
- Triaje no clinico en herramientas de practica oral: el modelo puede marcar segmentos "Poor" para que un tutor humano revise, sin emitir diagnosticos.
- Benchmarking de modelos de audio: al formar parte de ChildVox, se usa para medir la brecha de rendimiento entre habla adulta e infantil en sistemas de evaluacion.
- Filtrado de calidad en corpus de grabacion: clasificar automaticamente muestras para descartar audio de baja precision antes de anotaciones costosas.
- Prototipado de sistemas de evaluacion de lectura en voz alta en entornos controlados y con consentimiento explicito.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card declara las metricas accuracy y F1 como criterios de evaluacion, pero no incluye valores numericos ni comparaciones con otros sistemas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en fp32 para el encoder de whisper-base (aproximadamente 74 M de parametros); en fp16, alrededor de 0,5 GB.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; A100, H100 o RTX 4090 no son necesarias pero funcionan.
- Cabe en GPU de consumo: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en CPU para inferencia por lotes pequenos.
- Opciones de despliegue: el wrapper propio del repositorio childvox-release sobre PyTorch; al ser un encoder de Whisper con cabeza de clasificacion, puede exportarse a ONNX o TorchScript, aunque no se documenta soporte nativo en vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles. Con audio de 10 segundos y whisper-base, la inferencia en GPU moderna deberia estar en el orden de decenas de milisegundos por muestra, pero no se aporta medicion oficial.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ChildVox SpeechOcean762 Accuracy Whisper-Base | aprox. 74 M | 10 s de audio | Clasificacion de precision (3 clases) | openrail | Hugging Face |
| openai/whisper-base | aprox. 74 M | 15 s de audio | ASR multilingue | MIT | Hugging Face |
| Modelos de evaluacion de pronunciacion sobre SpeechOcean762 (genericos) | variable | variable | Puntuacion de pronunciacion | variable | no disponible |

La comparacion directa con otros clasificadores de precision infantil no esta disponible en la informacion proporcionada. Frente a whisper-base, la diferencia clave es la tarea: el modelo base transcribe, mientras que esta variante clasifica y no genera texto.

## Limitaciones y advertencias

- Uso fuera de alcance explicitamente prohibido: aplicaciones clinicas o diagnosticas, cribado de trastornos del desarrollo o del lenguaje, evaluacion individual sin revision experta, vigilancia y aplicaciones invasivas de la privacidad.
- La model card indica "no commercial use", lo que restringe el uso comercial aunque la licencia declarada sea openrail; conviene verificar la compatibilidad antes de desplegar en produccion.
- El modelo no sustituye a un especialista: la clasificacion en tres clases es gruesa y no constituye una evaluacion fonetica detallada.
- Entrenado sobre habla en ingles no nativo; el rendimiento en otros idiomas no esta documentado.
- Ventana de audio limitada a 10 segundos, inferior a los 15 segundos del modelo base.
- Riesgo de sesgo por la composicion del corpus (mitad infantil, mitad adulta) y por la distribucion demografica de SpeechOcean762.
- Riesgo de alucinacion no aplica en sentido generativo, pero si de calibracion: las probabilidades softmax pueden estar mal calibradas en dominios distintos al de entrenamiento.
- Datos de habla infantil altamente sensibles: requiere consentimiento, aprobacion etica/IRB y cumplimiento normativo en la jurisdiccion de uso.
- El repositorio ocupa 0,0 GB y las descargas son muy bajas (12), por lo que la validacion comunitaria es escasa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tiantiaf/childvox-speechocean762-accuracy-whisper-base
- Repositorio GitHub: https://github.com/tiantiaf0627/childvox-release
- Paper ChildVox (arXiv): https://arxiv.org/abs/2605.29257
- Modelo base: https://huggingface.co/openai/whisper-base
- Dataset SpeechOcean762 (referencia): https://doi.org/10.21437/Interspeech.2021-1259
- Contacto del autor: tiantiaf@usc.edu
