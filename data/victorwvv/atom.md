# VictorWvv/ATOM

## Resumen

ATOM es un checkpoint de pesos entrenado para la tarea de respuesta a preguntas sobre escenas 3D (3D question answering, 3DQA), concretamente sobre el conjunto de datos SQA3D. Lo publica el autor VictorWvv (Haodi Weng y colaboradores, segun la cita del articulo) como material suplementario del paper *Decomposing Language Priors and Visual Contributions in 3DQA: Where Do Answers Come From?*, aceptado en AAAI 2027. El objetivo del trabajo es descomponer cuanto de la respuesta proviene de sesgos del lenguaje y cuanto de la informacion visual real de la escena 3D.

El repositorio contiene un unico fichero de pesos (`atom_sqa3d.pth`) de aproximadamente 1 GB, lo que sugiere un modelo de escala media (del orden de cientos de millones de parametros), aunque la model card no detalla la arquitectura ni el numero exacto de parametros. Se distribuye bajo licencia Apache 2.0 y esta pensado para evaluacion e investigacion en 3DQA, no como modelo de proposito general.

Su relevancia radica en que aborda un problema metodologico del 3DQA: los modelos tienden a explotar priors del lenguaje en lugar de razonar sobre la geometria de la escena. El checkpoint se evalua con un protocolo "debiased" mediante el script `tools/test.py` y el config `atom_real3dqa_debiased_test.py`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (checkpoint de pesos para 3DQA; no se especifica en la model card) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato `.pth` de PyTorch, sin cuantizaciones publicadas) |
| Idiomas soportados | no disponible (las respuestas de SQA3D son en ingles, pero no se declara en la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (`.pth`), fichero `atom_sqa3d.pth` |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: no indica si es un transformer multimodal, un backbone de vision-lenguaje o una arquitectura especifica para comprension de escenas 3D. Tampoco detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se empleo RLHF, DPO u otro tipo de ajuste.

Lo que si se deduce de la informacion disponible es que el modelo se entrena sobre SQA3D (Situated Question Answering in 3D Scenes), un benchmark en el que un agente debe responder preguntas situadas en una escena 3D dada su posicion y orientacion. El enfoque del paper se centra en separar la contribucion de los priors del lenguaje de la contribucion visual, lo que implica un diseno de evaluacion debiased para medir cuanto responde el modelo por la escena y cuanto por el sesgo estadistico de las respuestas.

## Capacidades

- Respuesta a preguntas situadas en escenas 3D (3DQA) sobre el benchmark SQA3D.
- Evaluacion bajo protocolo debiased para medir la contribucion visual frente a los priors del lenguaje.
- Inferencia mediante script de PyTorch (`tools/test.py`) con el config `atom_real3dqa_debiased_test.py`.
- No se documentan capacidades de generacion de texto general, codigo, matematicas, tool calling, agentes, vision 2D, audio ni modo de razonamiento.

## Casos de uso

- Investigacion academica en 3DQA: reproducir los resultados del paper sobre SQA3D usando el checkpoint y el script de evaluacion proporcionados.
- Analisis de sesgos de lenguaje en modelos 3D: emplear el protocolo debiased para cuantificar cuanto de la precision proviene de priors linguisticos y cuanto de la escena.
- Benchmarking comparativo de modelos 3DQA: usar ATOM como linea base frente a otros metodos sobre SQA3D.
- Desarrollo de asistentes embodied: integrar el modelo como componente de respuesta a preguntas situadas en entornos simulados 3D.
- Estudio de robustez visual: evaluar el comportamiento del modelo cuando se perturban o eliminan elementos de la escena 3D.
- Docencia y formacion: ilustrar en cursos de vision 3D y multimodalidad como se descompone la contribucion visual y linguistica en tareas de QA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite al paper (arXiv:2612.11495) para los resultados, pero no incluye tablas de metricas en el repositorio.

## Requisitos de hardware

- El fichero de pesos ocupa aproximadamente 1.0 GB, lo que corresponde a un modelo del orden de cientos de millones de parametros en precision de 32 bits (o mayor en precision reducida). La VRAM necesaria para inferencia no esta documentada.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por el tamano del checkpoint, es previsible que quepa en GPUs consumer de gama media-alta, pero no se confirma.
- Opciones de despliegue: no se documentan vLLM, llama.cpp, Ollama ni TGI. El unico metodo indicado es la ejecucion directa con PyTorch mediante `tools/test.py`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables ni datos de rendimiento que permitan establecer una comparativa con alternativas de la misma categoria (3DQA sobre SQA3D).

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, pero el propio paper aborda explicitamente el sesgo de priors del lenguaje, por lo que el modelo puede explotar correlaciones estadisticas de las respuestas en lugar de razonar sobre la escena.
- Riesgo de alucinacion: no evaluado en la informacion disponible; en tareas de QA abierto puede producir respuestas plausibles no fundamentadas en la escena.
- Limitaciones de contexto e idioma: no documentadas; las respuestas de SQA3D son en ingles.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo esta orientado a investigacion en 3DQA y no se ha validado para otros dominios.
- Caveat para produccion: es un checkpoint de investigacion con 0 descargas y 0 likes en el momento de la consulta; no hay pipeline declarado ni documentacion de inferencia mas alla del script de evaluacion. No se recomienda su uso en produccion sin validacion adicional.

## Enlaces

- Hugging Face: https://huggingface.co/VictorWvv/ATOM
- Paper: https://arxiv.org/abs/2612.11495
- Codigo y uso: https://github.com/Victorvv-1024/ATOM
