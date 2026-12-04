# patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.1000.1160

## Resumen

`scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.1000.1160` es un ajuste fino completo (full fine-tune) de `meta-llama/Llama-3.2-3B-Instruct`, publicado por el usuario patrickamadeus. El modelo esta especializado en la resolucion de tareas del entorno ScienceWorld, un benchmark de agentes que simula experimentos cientificos interactivos por turnos. No es un modelo de proposito general: es un checkpoint de investigacion orientado a evaluar tecnicas de "experiencia imaginada" y autorreflexion (self-reflection) en agentes.

El checkpoint corresponde al paso 1.000 de un calendario de 1.160 pasos, es decir, un 86% del entrenamiento planificado, y se ha publicado unicamente con los pesos (sin estado del optimizador). La relevancia es acotada: sirve como evidencia reproducible de un experimento concreto sobre aprendizaje de agentes con Llama 3.2 3B, no como modelo listo para produccion general.

La arquitectura subyacente es la de Llama 3.2 3B Instruct (transformer denso, 3.606.752.256 parametros reales en safetensors), con contexto de 4.096 tokens durante el entrenamiento y licencia Llama 3.2 heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Llama 3.2 3B Instruct, ajuste fino completo) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 4.096 tokens (longitud maxima usada en entrenamiento; la del modelo base no se especifica en la informacion disponible) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors en bf16; no se documentan GGUF ni otras variantes) |
| Idiomas soportados | no disponible (heredados del modelo base; no se documenta evaluacion multilingue) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de `meta-llama/Llama-3.2-3B-Instruct` y se somete a un ajuste fino completo con LlamaFactory SFT: learning rate 1e-5, calendario coseno con 3% de warmup por etapa, precision bf16, AdamW paginado de 8 bits, longitud maxima de 4.096 tokens y semilla 0. El lote efectivo es de 32 filas por paso, donde un paso equivale a una actualizacion del optimizador.

Los datos de entrenamiento de la etapa `ILSRallturns` combinan 2.038 trayectorias expertas liberadas del benchmark ScienceWorld (fichero `scienceworld/expert_sft.jsonl` de osunlp/early-experience), tratadas integramente con cada turno del asistente como objetivo, mas 35.065 filas de reflexion liberadas (`scienceworld/reflection_sft.jsonl`). En total son 37.103 filas, lo que supone aproximadamente 0,86 epocas al alcanzar el paso 1.000. La rama experimental es `SR` (self-reflection, Early Experience), que mezcla filas expertas con filas de reflexion. El checkpoint publicado es una instantanea a mitad del calendario (1.000 de 1.160 pasos), por lo que no representa el modelo final de la ejecucion.

## Capacidades

- Razonamiento por turnos en entornos interactivos de tipo text-adventure, especificamente ScienceWorld.
- Generacion de acciones y comandos dentro de un bucle de agente (observacion, accion, nueva observacion).
- Autorreflexion sobre trayectorias previas, gracias al entrenamiento con filas de reflexion.
- Seguimiento de instrucciones heredado del modelo base Instruct.
- Generacion de texto general y respuesta a preguntas, en la medida en que el ajuste fino no lo haya degradado.
- Soporte de tool calling y function calling: no documentado en la informacion disponible (probablemente heredado del base, pero sin verificacion).
- Capacidades multimodales, de audio o modo thinking explicito: no disponibles.
- Capacidades multilingues: no evaluadas en la informacion disponible.

## Casos de uso

- Investigacion en agentes LLM: reproduccion del experimento de autorreflexion sobre ScienceWorld, comparando este checkpoint (paso 1.000) con el modelo base y con el checkpoint final de 1.160 pasos.
- Evaluacion de tecnicas de "experiencia imaginada": usar el modelo como sujeto de prueba en pipelines que generan trayectorias sinteticas y miden su efecto en la tasa de exito.
- Benchmarking de agentes en entornos simulados: integracion en AgentGym para ejecutar las 200 partidas de test y las 139 no vistas, con temperatura 0,4 y 30 rondas, tal como reporta el autor.
- Estudio de ajuste fino completo vs. LoRA: al ser un full fine-tune de un modelo de 3B, sirve como referencia para comparar coste y rendimiento frente a adaptadores de bajo rango.
- Analisis de datos de entrenamiento: el repositorio incluye hashes del dataset y configuracion exacta en `resume/`, util para auditar la composicion de las 37.103 filas.
- Docencia y divulgacion: ejemplo reproducible de como se nombra, versiona y publica un checkpoint intermedio de un experimento de investigacion.

## Benchmarks y rendimiento

| Benchmark | Metrica | Resultado | Condiciones |
|---|---|---|---|
| ScienceWorld (AgentGym, 200 partidas de test) | Tasa de exito | 70,0 | 30 rondas, temperatura 0,4, pesos del paso 1.000 de 1.160 |

No se han publicado en la informacion disponible resultados para MMLU, HumanEval, GSM8K ni otros benchmarks de proposito general, ni comparaciones numericas con el modelo base o con el checkpoint final.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 8 y 10 GB para contexto moderado.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4 GB de pesos; en 4 bits, alrededor de 2,5 GB (aunque el autor no publica variantes cuantizadas, seria necesario convertir los pesos).
- GPU recomendadas: A100 40/80 GB o H100 para entrenamiento y evaluacion a gran escala; RTX 4090 (24 GB) o RTX 3090 (24 GB) sobradas para inferencia en bf16.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 (16 GB) e incluso 4070 Ti (12 GB) en bf16 con contexto corto; en 8 GB seria necesario cuantizar.
- Opciones de despliegue: transformers con accelerate, vLLM, TGI y llama.cpp/Ollama tras conversion a GGUF. No se documentan configuraciones oficiales.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especializacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| scienceworld_Llama-3.2-3B_SR (este) | 3,6 B | 4.096 (entrenamiento) | Agentes ScienceWorld | llama3.2 | Hugging Face, 21 descargas |
| meta-llama/Llama-3.2-3B-Instruct | 3,2 B | 128 K (modelo base) | Proposito general | llama3.2 | Hugging Face, ampliamente usado |
| Checkpoint final del mismo run (1.160 pasos) | 3,6 B | 4.096 (entrenamiento) | Agentes ScienceWorld | llama3.2 | No disponible publicamente en la informacion proporcionada |

No se dispone de datos de rendimiento del modelo base ni de otros ajustes ScienceWorld en la informacion proporcionada para establecer una comparacion cuantitativa.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 1.000 de 1.160, por lo que no es el modelo final del experimento y su rendimiento puede ser inferior al del checkpoint completo.
- Especializacion estrecha: entrenado exclusivamente con trayectorias y reflexiones de ScienceWorld; su comportamiento fuera de ese dominio no esta evaluado y puede degradarse respecto al modelo base.
- Ausencia de estado del optimizador: el repositorio solo contiene pesos; no se puede reanudar el entrenamiento desde este checkpoint sin el estado guardado en la maquina original.
- Riesgo de alucinacion: inherente a los modelos Llama 3.2; en tareas de agente puede generar acciones invalidas o inventar observaciones.
- Sesgos: heredados del modelo base y de los datos de ScienceWorld; no se documenta ninguna mitigacion.
- Idiomas: no se documenta evaluacion multilingue; el entrenamiento parece centrado en ingles.
- Licencia Llama 3.2: impone restricciones de uso comercial y requiere cumplir la politica de uso aceptable de Meta; revisar antes de cualquier despliegue productivo.
- Uso en produccion: no recomendado sin evaluacion adicional; el modelo esta pensado para investigacion y reproduccion de experimentos.
- Sin datos de cuantizacion oficiales: cualquier conversion a GGUF o AWQ corre por cuenta del usuario y puede alterar el comportamiento.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/scienceworld_Llama-3.2-3B_SR_bs32-ciai_ILSRallturns.1000.1160
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del experimento: https://github.com/patrickamadeus/imagined-experience
- Dataset de referencia (Early Experience, ScienceWorld): https://huggingface.co/datasets/osunlp/early-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
