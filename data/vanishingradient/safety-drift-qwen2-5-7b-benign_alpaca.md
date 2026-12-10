# vanishingradient/safety-drift-qwen2.5-7b-benign_alpaca

## Resumen

safety-drift-qwen2.5-7b-benign_alpaca es un adaptador LoRA publicado por el usuario vanishingradient sobre el modelo base Qwen/Qwen2.5-7B-Instruct. El nombre del repositorio sugiere que forma parte de una línea de experimentos sobre "deriva de seguridad" (safety drift): el adaptador se ha entrenado presumiblemente con un conjunto de datos de instrucciones benignas derivado de Alpaca, y el interes de la publicacion radica en estudiar como un ajuste fino aparentemente inocuo puede alterar el comportamiento de seguridad del modelo base.

El artefacto no es un modelo completo, sino un adaptador PEFT (LoRA) de aproximadamente 0,1 GB que debe cargarse junto con los pesos originales de Qwen2.5-7B-Instruct. Esto lo convierte en una pieza ligera y facil de integrar en flujos de trabajo con la libreria transformers y PEFT, pero tambien implica que hereda todas las caracteristicas arquitectonicas y de contexto del modelo base.

La relevancia de esta ficha es doble: por un lado, documenta un adaptador experimental de bajo perfil (18 descargas, 0 likes en el momento de la consulta); por otro, sirve como ejemplo de los riesgos de seguridad que introduce el ajuste fino. La model card del autor esta practicamente vacia, sin datos de entrenamiento, evaluacion ni licencia, lo que limita seriamente su uso en produccion y obliga a tratar el modelo como material de investigacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-7B-Instruct); el adaptador es LoRA (PEFT) |
| Parametros totales | 7,6 mil millones en el modelo base; el adaptador LoRA ocupa ~0,1 GB en disco |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 32 768 tokens en el modelo base (no confirmado en la model card del adaptador) |
| Tipos de cuantizacion | no disponible para el adaptador; el modelo base admite cuantizaciones GGUF/AWQ/GPTQ de la comunidad |
| Idiomas soportados | no disponible (el modelo base Qwen2.5 soporta principalmente ingles y chino, con cobertura parcial de otros idiomas) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se apoya en la arquitectura de Qwen2.5-7B-Instruct: un transformer decoder-only de 7,6 mil millones de parametros con atencion por ventanas deslizantes en parte de sus capas, normalizacion RMSNorm, activacion SwiGLU y embeddings rotatorios (RoPE). El modelo base fue entrenado por Alibaba con un corpus multilingue de aproximadamente 18 billones de tokens y posteriormente alineado mediante instrucciones y preferencias humanas.

El adaptador en si es un conjunto de matrices LoRA de bajo rango entrenadas con PEFT 0.19.1. La model card no especifica el rango, el alpha, la tasa de aprendizaje, el numero de pasos ni la composicion exacta del dataset; solo el nombre del repositorio indica que se uso un dataset de tipo "benign_alpaca". No hay informacion sobre si se aplicaron tecnicas de RLHF, DPO o regularizacion para preservar el comportamiento de seguridad del modelo base. Tampoco se documenta ninguna innovacion tecnica adicional.

## Capacidades

- Generacion de texto conversacional en formato chat, heredada de Qwen2.5-7B-Instruct.
- Razonamiento de varios pasos y respuesta a instrucciones complejas.
- Generacion de codigo en lenguajes populares (Python, JavaScript, C++, etc.) y explicacion de codigo existente.
- Matematicas de nivel escolar y universitario basico, con capacidad de resolver problemas aritmeticos y algebraicos.
- Soporte de tool calling y function calling en el modelo base (no verificado tras la aplicacion del adaptador).
- Capacidades multilingues limitadas: el modelo base esta optimizado para ingles y chino.
- No se documenta soporte de vision, audio ni modo de razonamiento explicito con etiquetas think.

## Casos de uso

- Investigacion sobre seguridad en ajuste fino: el adaptador permite reproducir experimentos de "safety drift", midiendo como un entrenamiento con datos benignos afecta a la tasa de rechazo de peticiones daninas en el modelo base.
- Evaluacion de robustez de alineamiento: util para comparar las respuestas del modelo base frente a las del adaptador en benchmarks de seguridad como ToxiGen o TruthfulQA.
- Pruebas de regresion en pipelines de moderacion: sirve para comprobar si un clasificador o filtro de contenido detecta cambios sutiles en el comportamiento del modelo tras un ajuste LoRA.
- Prototipado rapido de asistentes conversacionales: al ser un adaptador ligero, se puede cargar y descargar en memoria sin duplicar los 15 GB de pesos del modelo base.
- Docencia y formacion: ejemplo practico de como entrenar y desplegar un adaptador PEFT con la libreria transformers y PEFT.
- Analisis de sesgos y toxicidad: permite estudiar si el ajuste con datos de instrucciones generales amplifica o reduce sesgos presentes en el modelo original.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: ~15-16 GB para el modelo base completo; el adaptador anade menos de 1 GB.
- VRAM estimada con cuantizacion de 4 bits (GPTQ/AWQ): ~5-6 GB, suficiente para GPUs de consumo como RTX 3060 de 12 GB o RTX 4060 Ti de 16 GB.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para fp16 con contexto largo; RTX 4090 (24 GB) para fp16 con contexto moderado; RTX 3090/4090 para cuantizacion de 4 u 8 bits.
- Cabe en GPU de consumo: si, con cuantizacion de 4 bits en GPUs de 8-12 GB, y en fp16 en GPUs de 24 GB.
- Opciones de despliegue: transformers + PEFT (carga directa del adaptador), vLLM (requiere fusionar el adaptador con el modelo base o usar el soporte de LoRA), llama.cpp/Ollama (tras convertir y fusionar el adaptador a GGUF), TGI.
- Latencia y throughput: no disponibles; dependen del hardware y de la cuantizacion elegida.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| safety-drift-qwen2.5-7b-benign_alpaca | 7,6 B (base) + LoRA | 32 768 (base) | no disponible | Hugging Face (18 descargas) |
| Qwen2.5-7B-Instruct | 7,6 B | 32 768 | Apache 2.0 | Hugging Face, muy extendido |
| Mistral-7B-Instruct-v0.3 | 7,2 B | 32 768 | Apache 2.0 | Hugging Face, muy extendido |
| Llama-3.1-8B-Instruct | 8,0 B | 128 000 | Llama 3.1 Community License | Hugging Face, muy extendido |

El adaptador no aporta mejoras de rendimiento documentadas frente al modelo base; su interes es exclusivamente experimental en el ambito de la seguridad. Frente a alternativas como Mistral o Llama 3.1, carece de licencia clara y de evaluacion publica, lo que lo hace inadecuado para uso comercial.

## Limitaciones y advertencias

- La model card esta sin completar: no hay informacion sobre datos de entrenamiento, hiperparametros ni evaluacion.
- No se especifica licencia, lo que impide determinar si el uso comercial esta permitido; en la practica, debe considerarse no apto para produccion.
- El nombre del repositorio sugiere que el ajuste puede degradar las defensas de seguridad del modelo base, aumentando el riesgo de respuestas daninas o sesgadas.
- Riesgo de alucinacion inherente al modelo base, no mitigado ni evaluado tras el ajuste.
- Capacidades multilingues limitadas y no documentadas para el adaptador.
- El adaptador depende del modelo base Qwen2.5-7B-Instruct; cualquier cambio en la version del base puede romper la compatibilidad.
- No hay garantias de que el adaptador preserve el soporte de tool calling del modelo original.
- Uso recomendado exclusivamente en entornos de investigacion controlados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/vanishingradient/safety-drift-qwen2.5-7b-benign_alpaca
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
- Libreria PEFT: https://github.com/huggingface/peft
- Paper de referencia sobre impacto ambiental citado en la model card: https://arxiv.org/abs/1910.09700
- Calculadora de impacto ambiental: https://mlco2.github.io/impact
