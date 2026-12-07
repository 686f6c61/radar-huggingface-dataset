# SoniaPM-UniRioja/quotes-generator

## Resumen

quotes-generator es un modelo de generacion de texto obtenido mediante fine-tuning de distilbert/distilgpt2, publicado por el usuario SoniaPM-UniRioja en Hugging Face. Se trata de un ajuste sobre la arquitectura GPT-2 destilada, orientado a la generacion de citas o frases, aunque la model card no documenta la composicion del dataset de entrenamiento ni el dominio concreto de las citas generadas. El modelo tiene 81.912.576 parametros y un repositorio de 0,3 GB en formato safetensors.

El modelo se distribuye bajo licencia Apache 2.0 y es compatible con text-generation-inference y con endpoints de Hugging Face. Su relevancia practica es limitada: se trata de un experimento de fine-tuning sin documentacion tecnica sustancial, sin resultados de benchmarks y con cero descargas en el momento de la consulta. Resulta util como ejemplo de pipeline de ajuste con la libreria Transformers y como base para prototipos de generacion de texto breve, no como modelo de produccion.

La model card fue generada automaticamente por el Trainer y contiene secciones sin completar ("More information needed"), lo que limita cualquier evaluacion rigurosa de sus capacidades reales. No se declaran idiomas soportados ni se describe el corpus de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2 destilado, base distilgpt2) |
| Parametros totales | 81.912.576 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada de distilgpt2, 1024 tokens segun la arquitectura base; no confirmado en la model card) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; admite cuantizacion estandar via llama.cpp/GGUF u otras herramientas, no documentada por el autor) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de distilgpt2, una version destilada de GPT-2 con 6 capas y 81,9 millones de parametros, arquitectura transformer decoder-only con atencion causal. El fine-tuning se realizo con la libreria Transformers 5.26.0, PyTorch 2.14.1+cpu, Datasets 5.2.0 y Tokenizers 0.23.3. Los hiperparametros documentados son: learning rate 2e-05, batch size de entrenamiento y evaluacion de 8, semilla 42, optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-08, scheduler lineal y 3 epocas.

El entrenamiento consta de 753 pasos (251 por epoca). La perdida de validacion evoluciona de 3,1771 en la epoca 1 a 3,1634 en la epoca 2 y 3,1636 en la epoca 3, con una perdida de entrenamiento de 3,3349 registrada en las epocas 2 y 3. La meseta en la perdida de validacion sugiere un ajuste limitado y posible sobreajuste minimo o nulo. No se documenta el dataset, el numero de tokens de entrenamiento, la composicion del corpus ni si hubo etapas de RLHF o DPO. No se declara ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal u otras).

## Capacidades

- Generacion de texto autoregresiva: continuacion de prompts y produccion de texto breve, orientada por el nombre del modelo a citas o frases.
- Generacion condicionada por prompt: acepta contexto de entrada y produce continuaciones coherentes dentro de la ventana de la arquitectura base.
- Capacidad multilingue: no documentada; el modelo base distilgpt2 esta entrenado principalmente en ingles, por lo que el comportamiento en castellano es incierto.
- Tool calling / function calling: no soportado de forma nativa.
- Razonamiento multi-paso y agentes: no soportado; el tamano y la arquitectura no estan disenados para ello.
- Modo thinking: no disponible.
- Vision o audio: no soportado.
- Codigo y matematicas: capacidad residual heredada de distilgpt2, sin ajuste especifico y sin evaluacion publicada.

## Casos de uso

- Prototipado de generacion de citas: el modelo puede generar frases breves a partir de un prompt inicial, util para experimentar con pipelines de fine-tuning sobre GPT-2 destilado en entornos docentes o de investigacion.
- Generacion de texto de relleno en interfaces: puede producir textos cortos de ejemplo para maquetas y demos de aplicaciones, dado su bajo coste de inferencia.
- Educacion y aprendizaje: sirve como caso practico para estudiar el flujo completo de ajuste con Transformers (carga del modelo base, entrenamiento con Trainer, evaluacion de perdida y publicacion en Hugging Face).
- Generacion de contenido creativo breve: continuaciones de frases y microtextos en aplicaciones de escritura asistida de baja exigencia, siempre con revision humana.
- Pruebas de integracion con text-generation-inference: al ser compatible con TGI y endpoints, permite validar infraestructura de despliegue con un modelo pequeno antes de pasar a modelos mayores.
- Baseline en experimentos de investigacion: punto de partida para comparar estrategias de fine-tuning o de cuantizacion sobre arquitecturas destiladas de GPT-2.

## Benchmarks y rendimiento

La model card declara un model-index sin resultados. Los unicos datos de evaluacion publicados son las perdidas del conjunto de validacion durante el entrenamiento:

| Metrica | Epoca 1 | Epoca 2 | Epoca 3 |
|---|---|---|---|
| Perdida de entrenamiento | no registrada | 3,3349 | 3,3349 |
| Perdida de validacion | 3,1771 | 3,1634 | 3,1636 |

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP32: aproximadamente 0,33 GB solo para pesos (81,9 M de parametros x 4 bytes), mas overhead de activaciones y contexto; en la practica cabe en cualquier GPU consumer.
- VRAM estimada en FP16: aproximadamente 0,16 GB para pesos, con overhead adicional minimo.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este modelo. Tambien es viable en CPU.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en hardware integrado.
- Opciones de despliegue: Transformers (PyTorch), text-generation-inference (declarado compatible), endpoints de Hugging Face. El uso con llama.cpp, Ollama o vLLM requeriria conversion a los formatos correspondientes, no documentada por el autor.
- Latencia y throughput: no disponibles; por el tamano del modelo se espera baja latencia en GPU y throughput alto en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| quotes-generator (este modelo) | 81,9 M | no disponible | Apache 2.0 | Hugging Face | Fine-tuning de distilgpt2 sin benchmarks publicados |
| distilgpt2 | 81,9 M | 1024 tokens | Apache 2.0 | Hugging Face | Modelo base; destilado de GPT-2, ampliamente usado |
| gpt2 | 124 M | 1024 tokens | MIT | Hugging Face | Modelo original de OpenAI, mayor capacidad que la version destilada |
| gpt2-small fine-tune genericos | ~124 M | 1024 tokens | variable | Hugging Face | Alternativas de ajuste con documentacion variable |

La comparacion se limita a la familia GPT-2 por ausencia de datos de rendimiento del modelo evaluado. No hay benchmarks que permitan situar quotes-generator frente a sus alternativas mas alla de la perdida de validacion.

## Limitaciones y advertencias

- Documentacion insuficiente: la model card contiene secciones sin completar y no describe el dataset, los idiomas ni los usos previstos.
- Riesgo de alucinacion: como todo modelo generativo de pequeno tamano, puede producir texto factualmente incorrecto o sin sentido, especialmente fuera del dominio de las citas.
- Sesgos: no evaluados; al heredar el corpus de distilgpt2, es probable que reproduzca sesgos de genero, raza y cultura presentes en los datos de preentrenamiento en ingles.
- Limitacion de idioma: no se declara soporte de castellano; el rendimiento en espanol no esta verificado y probablemente sea deficiente.
- Ventana de contexto reducida: la arquitectura base maneja 1024 tokens, insuficiente para tareas de contexto largo.
- Sin soporte de tool calling ni agentes: no apto para flujos automatizados que requieran invocacion de funciones.
- Uso comercial: la licencia Apache 2.0 lo permite, pero la ausencia de evaluacion y de documentacion desaconseja su uso en produccion sin validacion previa.
- Cero adopcion: sin descargas ni likes en el momento de la consulta, no hay evidencia de uso en la comunidad ni de mantenimiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SoniaPM-UniRioja/quotes-generator
- Modelo base distilgpt2: https://huggingface.co/distilgpt2
