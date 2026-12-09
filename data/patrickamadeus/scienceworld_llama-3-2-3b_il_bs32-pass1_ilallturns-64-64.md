# patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-pass1_ILallturns.64.64

## Resumen

scienceworld_Llama-3.2-3B_IL_bs32-pass1_ILallturns.64.64 es un ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El nombre del repositorio sugiere que se ha entrenado sobre el entorno ScienceWorld, un banco de pruebas de razonamiento cientifico interactivo basado en texto, con un esquema de aprendizaje por imitacion (IL) y un tamano de batch de 32, empleando todos los turnos de las trayectorias de entrenamiento.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B Instruct, con 3.606.752.256 parametros totales segun los pesos en safetensors, y se distribuye con licencia llama3.2. Su relevancia es acotada: se trata de un experimento de investigacion orientado a agentes que resuelven tareas cientificas paso a paso, no de un modelo de proposito general con evaluacion publica.

La model card es practicamente vacia: solo declara la licencia y el modelo base, e incluye la mencion "Built with Llama". No aporta informacion sobre datos de entrenamiento, hiperparametros, benchmarks ni capacidades especificas, por lo que buena parte de esta ficha se apoya en las caracteristicas heredadas del modelo base y en lo que se puede inferir del nombre del repositorio.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible en la model card (el modelo base soporta 128.000 tokens) |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | no disponible en la model card (el modelo base declara 8 idiomas oficiales) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura es la de Llama 3.2 3B Instruct: un transformer decoder-only denso con atencion por grupos (GQA) y tokenizador BPE de Llama 3. El ajuste fino parte de los pesos Instruct y, por el nombre del repositorio, se ha realizado con aprendizaje por imitacion sobre trayectorias del entorno ScienceWorld, con batch de 32 y usando todos los turnos de las trayectorias. Los sufijos "pass1" y "ILallturns.64.64" apuntan a una primera pasada de entrenamiento y a una configuracion concreta de recoleccion de turnos, pero la model card no detalla el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO adicionales.

No se documenta ninguna innovacion tecnica propia. El modelo conserva las capacidades del base (atencion con RoPE, contexto largo nominal de 128.000 tokens en Llama 3.2 3B Instruct) y el ajuste se limita presumiblemente a especializar el comportamiento en tareas del entorno ScienceWorld: manipulacion de objetos, experimentos y razonamiento cientifico multi-paso.

## Capacidades

- Generacion de texto y razonamiento multi-paso, heredados del modelo base Instruct.
- Razonamiento cientifico interactivo orientado a tareas del entorno ScienceWorld (inferido del nombre del repositorio; no confirmado en la model card).
- Soporte de conversaciones multi-turno, ya que el entrenamiento declara usar todos los turnos.
- Capacidad de seguir instrucciones, heredada de Llama 3.2 3B Instruct.
- Generacion de codigo y matematicas basicas, heredada del modelo base (sin evaluacion publicada para este ajuste).
- Tool calling y function calling: no confirmado en la model card; el modelo base no lo garantiza de forma nativa.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de razonamiento explicito (thinking mode): no disponible.

## Casos de uso

- Agentes para entornos simulados de ciencia: el modelo puede actuar como politica de un agente que interactua con ScienceWorld, eligiendo acciones (mover objetos, calentar sustancias, medir) turno a turno; el ajuste por imitacion sobre trayectorias lo hace adecuado para este tipo de tareas.
- Investigacion en aprendizaje por imitacion: sirve como linea base para comparar politicas entrenadas con distintos esquemas de recoleccion de turnos y tamanos de batch en entornos textuales.
- Evaluacion de razonamiento cientifico paso a paso: util para medir la capacidad de un modelo de 3B de encadenar acciones coherentes en tareas experimentales.
- Prototipado de asistentes de laboratorio: puede generar planes de experimentos y secuencias de acciones en texto, aunque requiere validacion humana.
- Generacion de trayectorias sinteticas: puede usarse para producir datos de interaccion que alimenten otros entrenamientos, con supervision y filtrado posteriores.
- Docencia y demostraciones: ejemplo practico de ajuste fino de un Llama 3.2 3B sobre un entorno concreto para cursos de agentes y RL.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de ScienceWorld, MMLU, HumanEval ni GSM8K para este ajuste, ni comparaciones con el modelo base.

## Requisitos de hardware

- VRAM estimada en FP16/BF16: unos 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB para inferencia comoda.
- VRAM estimada en cuantizacion de 8 bits: aproximadamente 4-5 GB.
- VRAM estimada en cuantizacion de 4 bits (si se generan pesos GGUF/AWQ, no publicados por el autor): aproximadamente 2,5-3,5 GB.
- GPU recomendadas: A100 40 GB u H100 para entrenamiento o inferencia con contexto largo; RTX 4090, RTX 3090 o RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas en cuantizacion de 4-8 bits, y en 12-16 GB en FP16.
- Opciones de despliegue: transformers, vLLM, TGI y llama.cpp/Ollama previa conversion a GGUF (no publicada por el autor).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_IL (este modelo) | 3,6 B | no disponible (base: 128k) | llama3.2 | Hugging Face, 33 descargas | Ajuste especifico para ScienceWorld, sin benchmarks publicados |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128.000 tokens | llama3.2 | Hugging Face, ampliamente usado | Modelo base, con evaluaciones publicas de Meta |
| Qwen2.5-3B-Instruct | 3,1 B | 32.768 tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa de proposito general con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128.000 tokens | MIT | Hugging Face | Alternativa de proposito general con licencia permisiva |

## Limitaciones y advertencias

- La model card no documenta sesgos, datos de entrenamiento ni evaluaciones; no se puede garantizar un comportamiento seguro fuera del entorno para el que se ajusto.
- Riesgo de alucinacion alto en tareas abiertas, especialmente al estar especializado en un entorno concreto y no contar con evaluaciones publicas.
- El ajuste puede degradar capacidades generales del modelo base (olvido catastrofico) al haberse entrenado sobre un dominio estrecho.
- Limitaciones de idioma: la model card no declara idiomas; el ajuste probablemente esta dominado por el ingles de ScienceWorld.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribucion; conviene revisar los terminos de la licencia de Llama 3.2 antes de cualquier despliegue en produccion.
- No hay garantia de soporte de tool calling ni de contexto largo tras el ajuste, aunque el base lo soporte nominalmente.
- Modelo de investigacion con 33 descargas y sin mantenimiento documentado; no recomendado como dependencia en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_IL_bs32-pass1_ILallturns.64.64
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- Entorno ScienceWorld (referencia del dominio): https://github.com/allenai/scienceworld
