# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd6160-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-opd6160-lora es un adaptador LoRA entrenado sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct por el autor uygarkurt, publicado en Hugging Face. El adaptador especializa el modelo base en tool calling estructurado y en la capacidad de abstenerse cuando las herramientas ofrecidas son irrelevantes. El entrenamiento se realizo mediante destilacion on-policy (OPD) usando como profesor congelado Qwen/Qwen2.5-3B-Instruct, del que el alumno aprende las probabilidades por token sobre sus propias respuestas generadas.

El adaptador se entreno con la herramienta Post-Training Lab del mismo autor sobre el dataset uygarkurt/xlam-tool-calling-mixed, con 6.160 actualizaciones OPD en 2,6 horas de bucle de entrenamiento. El resultado es un adaptador pequeno (repo de 0,0 GB) que mejora la precision en llamadas a funciones frente al modelo base en las metricas xLAM y BFCL reportadas, a costa de un pequeno descenso en MMLU y MATH-500 y de una perdida notable en la deteccion de irrelevancia.

Es relevante porque demuestra que un modelo de 0,5B de parametros puede especializarse en comportamiento de tool calling con un coste de entrenamiento muy bajo en una GPU de consumo, lo que lo hace atractivo para prototipos de agentes y pipelines de function calling donde el coste de inferencia y el tamano del modelo son criticos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA (PEFT) |
| Parametros totales | 0,5B (modelo base); adaptador LoRA de tamano no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base Qwen2.5-0.5B-Instruct) |
| Tipos de cuantizacion | no disponible (el adaptador se distribuye en safetensors; el modelo base admite las cuantizaciones habituales de Qwen2.5) |
| Idiomas soportados | en |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0,5B de parametros. El entrenamiento no parte de cero ni de un modelo intermedio: la destilacion on-policy (OPD) arranca directamente desde el modelo base instructivo. En cada actualizacion, el alumno genera sus propias respuestas y aprende a aproximar las distribuciones de probabilidad por token que produce el profesor congelado Qwen2.5-3B-Instruct sobre esas mismas respuestas. El objetivo es transferir el comportamiento de tool calling estructurado del profesor al alumno pequeno.

El dataset de entrenamiento es uygarkurt/xlam-tool-calling-mixed, orientado a llamadas a funciones y a la decision de abstenerse cuando ninguna herramienta ofrecida es relevante. Se realizaron 6.160 actualizaciones OPD en 2,6 horas de bucle de entrenamiento (sin contar carga de modelos, preparacion de datos ni evaluacion externa). El autor enmarca el trabajo en la publicacion "Post-Training on the Clock: Specializing a Small Language Model on a Consumer GPU", lo que sugiere que el entrenamiento se ejecuto en hardware de consumo.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: emision de llamadas a funciones en formato estructurado, con una precision de llamada exacta del 65,83 % en xLAM ETC y 56,14 % en BFCL single-turn function calling segun la evaluacion del autor.
- Precision de nombre de funcion del 90,10 % en xLAM FNA, lo que indica que el modelo identifica correctamente la herramienta a invocar en la mayoria de los casos.
- Abstención ante herramientas irrelevantes: capacidad entrenada explicitamente, aunque con un rendimiento del 56,06 % en el subconjunto de irrelevancia, inferior al 66,93 % del modelo base.
- Razonamiento basico y matematicas limitadas (MMLU 41,87 %, MATH-500 14,40 %).
- Seguimiento de instrucciones a nivel de prompt con precision estricta del 28,10 % (IFEval).
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio, modo thinking ni agentes multi-paso mas alla del tool calling de un turno.

## Casos de uso

- Prototipado de agentes con tool calling: el adaptador permite montar un agente ligero que seleccione funciones de un catalogo y emita llamadas estructuradas, con la ventaja de que el modelo cabe en cualquier GPU de consumo y el coste por token es minimo.
- Clasificacion y enrutado de intenciones hacia APIs: dado un conjunto de herramientas, el modelo decide cual invocar y con que argumentos; util para enrutar peticiones de usuario a microservicios concretos en entornos de bajo trafico.
- Filtrado de llamadas irrelevantes: aunque la metrica de irrelevancia baja respecto al base, el adaptador esta entrenado para abstenerse cuando ninguna herramienta encaja, lo que sirve como primera capa de validacion en pipelines de function calling.
- Evaluacion comparativa de tecnicas de post-entrenamiento: al ser un adaptador pequeno con resultados documentados frente al base, es util como referencia reproducible para estudiar destilacion on-policy en modelos de 0,5B.
- Despliegue en dispositivos con recursos limitados: el modelo base de 0,5B y el adaptador LoRA permiten inferencia en CPU o en GPUs de gama baja, adecuado para demos, entornos embebidos o pruebas offline.
- Generacion de datos sinteticos de tool calling: el modelo puede usarse para producir ejemplos de llamadas a funciones que luego se filtren y se usen en el entrenamiento de modelos mayores.
- Educacion y experimentacion: por su tamano y su coste de entrenamiento (2,6 horas en una GPU de consumo), es un caso practico para ensenar tecnicas de LoRA y destilacion.

## Benchmarks y rendimiento

Resultados reportados por el autor. Todas las puntuaciones son porcentajes. La primera fila es el modelo base Qwen2.5-0.5B-Instruct; la segunda, el adaptador OPD.

| Checkpoint | Paso | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---|---|---|---|---|---|---|---|---|
| Qwen2.5-0.5B-Instruct (base) | — | 42,04 | 15,80 | 26,80 | 62,61 | 86,57 | 50,28 | 77,78 | 66,93 | — |
| OPD (este adaptador) | OPD 6.160 | 41,87 | 14,40 | 28,10 | 65,83 | 90,10 | 56,14 | 83,33 | 56,06 | 2,6 |

Notas del autor: xLAM ETC es precision exacta de llamada a herramienta; xLAM FNA es precision de nombre de funcion. Las puntuaciones xLAM usan el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 descartados por el limite de 640 tokens de prompt. BFCL single-turn FC agrega subconjuntos seleccionados de BFCL-v3 de un solo turno; Relevance e Irrelevance corresponden a los subconjuntos de relevancia seleccionados. IFEval usa precision estricta a nivel de prompt. Las evaluaciones xLAM se hicieron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B ocupa aproximadamente 1 GB en fp16 y menos de 0,5 GB en cuantizacion de 4 bits; el adaptador LoRA anade una cantidad marginal no especificada.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM para fp16; tambien es viable en CPU. GPUs como RTX 3060, RTX 4060, RTX 4090, A100 o H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con peft para cargar el adaptador, vLLM y TGI para servir el modelo base fusionado con el adaptador, llama.cpp u Ollama si se convierte el modelo fusionado a GGUF.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada. El autor solo reporta 2,6 horas de entrenamiento en bucle, sin datos de inferencia.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tool calling | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B-Instruct + LoRA OPD) | 0,5B | no disponible | Si, especializado (BFCL single-turn FC 56,14 %) | no disponible | Hugging Face, 45 descargas |
| Qwen2.5-0.5B-Instruct (base) | 0,5B | no disponible | Si, generico (BFCL single-turn FC 50,28 %) | no disponible | Hugging Face, ampliamente usado |
| Qwen2.5-3B-Instruct (profesor) | 3B | no disponible | Si | no disponible | Hugging Face |
| Otros adaptadores LoRA de tool calling sobre modelos pequenos | variable | variable | variable | variable | no disponible |

La comparativa se limita a los modelos mencionados en la model card, ya que no se dispone de datos de benchmarks de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Descenso en la deteccion de irrelevancia: la metrica Irrelevance cae del 66,93 % del base al 56,06 %, lo que indica que el adaptador tiende a emitir llamadas a herramientas incluso cuando ninguna es adecuada.
- Ligero deterioro en capacidades generales: MMLU baja de 42,04 % a 41,87 % y MATH-500 de 15,80 % a 14,40 %, por lo que el adaptador no es adecuado para tareas de razonamiento o matematicas.
- IFEval bajo (28,10 %): el seguimiento estricto de instrucciones sigue siendo debil, coherente con el tamano del modelo.
- Limitacion de idioma: la model card declara solo ingles; el rendimiento en castellano no esta documentado.
- Limite de prompt en evaluacion: 743 ejemplos del split de test se descartaron por superar los 640 tokens, lo que sugiere que el modelo no maneja bien prompts largos en el contexto de tool calling.
- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; hay que verificar la licencia del modelo base Qwen2.5-0.5B-Instruct y del adaptador antes de usarlo en produccion.
- Riesgo de alucinacion: inherente a un modelo de 0,5B; la generacion de argumentos de funciones puede ser incorrecta aunque el nombre de la funcion sea correcto.
- Es un adaptador, no un modelo completo: requiere cargar el modelo base Qwen2.5-0.5B-Instruct y aplicar el LoRA; no funciona de forma autonoma.
- Metricas agregadas de estudio: las puntuaciones BFCL y xLAM son agregados propios del autor, no resultados oficiales del benchmark, por lo que no son directamente comparables con otras publicaciones.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-opd6160-lora
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor congelado: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Publicacion citada: https://doi.org/10.21203/rs.3.rs-11540864/v1
