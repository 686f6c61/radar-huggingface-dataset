# ZhiqiEliWang/deepseek-r1_1.5b_psyscam

## Resumen

deepseek-r1_1.5b_psyscam es un ajuste fino (fine-tune) del modelo DeepSeek-R1-Distill-Qwen-1.5B, publicado por el usuario ZhiqiEliWang en Hugging Face. Segun la model card, se trata de un "student" entrenado en dominio sobre PsyScam (referenciado como Table 1 de un paper no enlazado), dentro de un proyecto denominado ScamBridge. El modelo parte de la destilacion de DeepSeek-R1 sobre Qwen2.5-1.5B, por lo que hereda la arquitectura transformer densa de Qwen2.5 con aproximadamente 1.777 millones de parametros.

La relevancia de esta ficha es limitada: el repositorio tiene cero descargas y cero likes en el momento de la consulta, no declara licencia ni idiomas, y la unica documentacion es una model card de tres lineas. El unico artefacto publicado es un GGUF exportado desde el almacen local de Ollama, lo que sugiere un uso previsto de inferencia local mediante Ollama mas que un despliegue en produccion a gran escala.

El nombre "psyscam" apunta a un entrenamiento orientado a deteccion o simulacion de escenarios de estafa psicologica (psychology + scam), aunque no se aporta ninguna descripcion del dataset, del procedimiento de entrenamiento ni de metricas de evaluacion. Todo lo que no figure en la model card se marcara como "no disponible" en esta ficha.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (heredada de Qwen2.5-1.5B via DeepSeek-R1-Distill-Qwen-1.5B) |
| Parametros totales | 1.777.088.000 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (el repo contiene un GGUF de origen Ollama; el nivel de cuantizacion no se especifica) |
| Idiomas soportados | no disponibles |
| Licencia | no disponible |
| Formato de pesos | GGUF (exportado desde el almacen local de Ollama) |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de DeepSeek-R1-Distill-Qwen-1.5B, es decir, un transformer decoder-only denso de la familia Qwen2.5 con 1.777 millones de parametros, destilado a partir de DeepSeek-R1. Sobre esa base, el autor indica un entrenamiento "in domain" sobre PsyScam, un dataset o benchmark que la model card referencia como Table 1 de un paper no identificado en la informacion disponible. No se especifica el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF, DPO o SFT supervisado.

El unico detalle tecnico concreto es el proceso de exportacion: el GGUF se extrajo del almacen local de Ollama, identificado por el blob `sha256:791caab43cfa5530395d65d46ae06e21ad2adc188e06e81fb75e8d0913930550`, y se distribuye junto a un script `load_model.sh` para cargarlo en Ollama. No hay informacion sobre innovaciones tecnicas adicionales, decodificacion especulativa ni modos de razonamiento configurables.

## Capacidades

- Generacion de texto conversacional: el tag "conversational" del repositorio indica un uso previsto de dialogo multi-turno.
- Razonamiento: hereda del linaje DeepSeek-R1-Distill, que emplea etiquetas think para cadenas de razonamiento, aunque no se confirma que el fine-tune las conserve.
- Ajuste en dominio PsyScam: se espera un comportamiento especializado en el dominio de estafas psicologicas, sin datos publicos que lo cuantifiquen.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles.
- Capacidades especiales (vision, audio, thinking mode configurable): no disponibles.

## Casos de uso

- Simulacion de conversaciones de estafa para entrenamiento de personal: el ajuste en dominio PsyScam permitiria generar dialogos de phishing o ingenieria social para formar a empleados en deteccion de fraude, aunque no hay evaluacion publica de su fidelidad.
- Deteccion de mensajes fraudulentos en prototipos: al ser un modelo de 1.5B en GGUF, puede ejecutarse en local para clasificar o anotar correos y mensajes sospechosos en un pipeline ligero.
- Investigacion academica sobre sesgos en modelos pequenos: sirve como caso de estudio de fine-tunes de dominio publicados sin documentacion, util para analizar reproducibilidad.
- Inferencia en hardware de consumo: con 1.777 millones de parametros y formato GGUF, cabe en GPUs de gama media y en CPU, lo que facilita pruebas offline.
- Chatbot de bajo coste para entornos controlados: su tamano permite desplegarlo en un portatil o en un servidor modesto mediante Ollama.
- Generacion de datos sinteticos para aumentar datasets de fraude: podria emplearse para producir ejemplos etiquetados de conversaciones de estafa, siempre con revision humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precision, ya que se desconoce el nivel de cuantizacion del GGUF. Para un modelo de 1.777 millones de parametros, las estimaciones orientativas serian de aproximadamente 1 GB en cuantizacion Q4, 1,5-2 GB en Q8 y unos 3,5 GB en FP16, aunque estos valores no los confirma el autor.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM deberia poder cargar una cuantizacion baja; no hay recomendaciones oficiales.
- GPU de consumo: si, previsiblemente cabe en RTX 3060, RTX 4060 y superiores en cuantizaciones bajas; no confirmado.
- Opciones de despliegue: Ollama, mediante el script `load_model.sh` incluido; llama.cpp es compatible por el formato GGUF. vLLM y TGI no estan confirmados para este artefacto.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| deepseek-r1_1.5b_psyscam | 1.777 M | no disponible | no disponible | GGUF en HF | Fine-tune de dominio sin documentacion |
| DeepSeek-R1-Distill-Qwen-1.5B | 1.777 M | 32.768 tokens (segun model card original de DeepSeek) | MIT (segun model card original) | safetensors y GGUF en HF | Modelo base del que deriva este fine-tune |
| Qwen2.5-1.5B-Instruct | 1.543 M | 32.768 tokens | Apache 2.0 | safetensors y GGUF en HF | Modelo instructivo generalista de referencia en este tamano |

La comparacion con el modelo base y con Qwen2.5-1.5B-Instruct se basa en las fichas publicas de esos modelos, no en datos aportados por el autor de este repositorio. No hay evidencia de que el fine-tune mejore al base en ninguna tarea medida.

## Limitaciones y advertencias

- Ausencia total de documentacion: no hay licencia, idiomas, contexto ni datos de entrenamiento declarados, lo que impide evaluar su idoneidad para produccion.
- Riesgo de alucinacion: inherente a los modelos de 1.5B y acentuado por un fine-tune de dominio sin evaluacion publicada.
- Sesgos desconocidos: al no describirse el dataset PsyScam, no se pueden anticipar sesgos en el tratamiento de temas de fraude o psicologia.
- Restricciones de licencia: al no declararse licencia, no se puede asumir uso comercial permitido; conviene contactar con el autor antes de cualquier despliegue.
- Reproducibilidad: el modelo se distribuye solo como GGUF extraido de un almacen local de Ollama, sin pesos originales en safetensors ni receta de entrenamiento.
- Riesgo de uso dual: un modelo especializado en estafas psicologicas podria emplearse para generar contenido fraudulento; requiere controles de uso.
- Madurez: cero descargas y cero likes en el momento de la consulta indican que no ha sido validado por la comunidad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ZhiqiEliWang/deepseek-r1_1.5b_psyscam
- Modelo base DeepSeek-R1-Distill-Qwen-1.5B: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-1.5B
- Modelo Qwen2.5-1.5B-Instruct: https://huggingface.co/Qwen/Qwen2.5-1.5B-Instruct
- Paper de DeepSeek-R1: https://arxiv.org/abs/2501.12948
- Repositorio de Ollama: https://github.com/ollama/ollama
