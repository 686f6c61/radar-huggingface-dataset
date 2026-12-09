# patrickamadeus/Llama-3.2-3B-imagine-alf-1ep-r0

## Resumen

Llama-3.2-3B-imagine-alf-1ep-r0 es un ajuste fino completo (full fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. El modelo está especializado en tareas de agente sobre ALFWorld, un entorno de tareas domésticas basado en TextWorld donde el modelo debe interpretar observaciones en lenguaje natural y emitir acciones válidas para completar objetivos. El nombre del repositorio codifica la receta de entrenamiento: benchmark `alfworld`, modelo base Llama-3.2-3B, aprendizaje por imitación (IL) sobre filas de experto, batch efectivo de 4 y una única etapa de 5.334 pasos completada.

Se trata, por tanto, de un modelo de investigación orientado a la ejecución de políticas de agente, no a un uso conversacional general. Conserva la arquitectura transformer decoder-only del Llama-3.2-3B-Instruct original, con 3.212.749.824 parámetros, y se distribuye en formato safetensors bajo la licencia Llama 3.2. Su relevancia es acotada: sirve como referencia reproducible de un baseline de imitación sobre ALFWorld con un modelo de 3B, con tasas de éxito reportadas del 71,0 % en valid_seen y del 61,7 % en valid_unseen.

El contexto de entrenamiento se fijó en 4.096 tokens, coherente con el máximo de la familia Llama 3.2 de 3B. No se documentan idiomas soportados más allá del inglés implícito del benchmark ni se publican resultados en benchmarks estándar de conocimiento o código.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2), ajuste fino completo |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 4.096 tokens (longitud máxima usada en entrenamiento) |
| Tipos de cuantizacion | no disponible (el repo solo contiene safetensors en bf16) |
| Idiomas soportados | no disponible (entrenado sobre ALFWorld, en inglés) |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con 3.212.749.824 parámetros, y se somete a un ajuste fino completo mediante LlamaFactory SFT. La receta concreta es: learning rate 1e-5, scheduler coseno con un 3 % de warmup por etapa, precisión bf16, optimizador paged AdamW de 8 bits, longitud máxima de 4.096 tokens y semilla 0. El batch efectivo es de 4 filas por paso de optimizador, lo que da 5.334 pasos para cubrir una época sobre 21.335 filas de experto.

El entrenamiento es de aprendizaje por imitación (IL) sobre pares estado-acción generados por un experto en ALFWorld, no se emplea RLHF ni DPO. La etapa única `IL.5334.5334` está completa (los dos números coinciden), por lo que los pesos publicados corresponden al final del schedule y no a una instantánea intermedia. No se documentan innovaciones arquitectónicas adicionales: el modelo conserva la atención causal estándar de Llama 3.2 y no incorpora decodificación especulativa ni mecanismos híbridos.

## Capacidades

- Ejecución de políticas de agente en ALFWorld: interpreta observaciones textuales del entorno doméstico y emite acciones válidas (ir a, coger, examinar, abrir, etc.).
- Razonamiento de múltiples pasos dentro de un episodio, con hasta 512 tokens de respuesta por turno.
- Generación de texto y conversación heredadas del modelo base Llama-3.2-3B-Instruct, aunque no evaluadas en esta ficha.
- Capacidad multilingüe heredada del modelo base, no verificada ni documentada para este ajuste.
- No se documenta soporte de tool calling, function calling, visión ni audio en este ajuste.
- No se documenta modo de razonamiento explícito (etiquetas think) en la model card.

## Casos de uso

- Baseline de investigación en ALFWorld: utilizar el modelo como referencia de imitación para comparar nuevas recetas de RL o de IL sobre el mismo entorno y el mismo modelo base de 3B.
- Reproducción de experimentos de agentes con LlamaFactory: la receta completa (lr, batch, pasos, semilla) permite reentrenar y verificar las tasas de éxito reportadas.
- Evaluación de robustez ante generalización: el desglose valid_seen frente a valid_unseen (71,0 % frente a 61,7 %) sirve para estudiar la brecha de generalización de políticas de imitación en entornos TextWorld.
- Generación de trayectorias sintéticas: el modelo puede producir secuencias de acciones que se usen como datos de arranque para entrenamientos posteriores o para análisis de errores.
- Estudio de sensibilidad a hiperparámetros de decodificación: la model card fija temperatura 0,4 y top_p 0,9, lo que permite analizar cómo varía la tasa de éxito con distintos ajustes de muestreo.
- Prototipado de agentes domésticos en texto: integrable en pipelines de evaluación de entornos tipo TextWorld para validar rápidamente una política antes de escalar a modelos mayores.

## Benchmarks y rendimiento

Tasa de éxito (%) en ALFWorld, 3 episodios por partida, temperatura 0,4, top_p 0,9, máximo 512 tokens de respuesta:

| Split | Media de 3 muestras | Rango |
|---|---|---|
| valid_seen (140 partidas) | 71,0 | 64,8-77,1 |
| valid_unseen (134 partidas) | 61,7 | 55,0-68,2 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en bf16: en torno a 6,5 GB solo para pesos, más overhead de activaciones y caché KV; con 4.096 tokens de contexto conviene reservar al menos 8-10 GB.
- GPU recomendadas: A100, H100 o L40S para despliegues concurrentes; una RTX 4090 (24 GB) es suficiente para inferencia en bf16 o fp16.
- Cabe en GPU de consumo: sí, en RTX 3090, RTX 4090, RTX 4080 y tarjetas con 12 GB o más en cuantización de 8 bits; en 4 bits cabría en 8 GB, aunque el repo no publica versiones cuantizadas.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles al ser una arquitectura Llama estándar; para evaluación de ALFWorld conviene un servidor con API compatible con OpenAI.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Especialización | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.2-3B-imagine-alf-1ep-r0 | 3,21 B | 4.096 | Agente ALFWorld (IL) | llama3.2 | Hugging Face |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128.000 | Instrucciones generales | llama3.2 | Hugging Face |
| Meta Llama-3.1-8B-Instruct | 8,03 B | 128.000 | Instrucciones generales | llama3.1 | Hugging Face |

La comparación con el modelo base es la más directa: comparten arquitectura y licencia, pero el ajuste reduce el contexto efectivo a 4.096 tokens y lo especializa en ALFWorld. No se dispone de datos de benchmarks comparables de otros ajustes de 3B sobre ALFWorld en la información proporcionada.

## Limitaciones y advertencias

- Especialización estrecha: el modelo está entrenado solo sobre ALFWorld y no se ha evaluado su calidad conversacional tras el ajuste; el uso como modelo de chat general no está validado.
- Brecha de generalización: la tasa de éxito cae del 71,0 % en valid_seen al 61,7 % en valid_unseen, lo que indica sobreajuste parcial al conjunto de entrenamiento.
- Varianza alta: los rangos reportados (64,8-77,1 y 55,0-68,2) muestran una dispersión considerable con solo 3 muestras por partida.
- Riesgo de alucinación: como política de imitación, puede emitir acciones no válidas en estados no vistos durante el entrenamiento.
- Idiomas: no se documenta soporte multilingüe para este ajuste; el benchmark es en inglés.
- Licencia Llama 3.2: el uso comercial está sujeto a los términos de la licencia de Meta, incluida la política de nombres y la cláusula de usuarios con más de 700 millones de usuarios mensuales.
- Reproducibilidad: el repo no incluye datos de entrenamiento, scripts ni configuración de LlamaFactory, solo los pesos finales.
- Sin cuantizaciones publicadas: no hay versiones GGUF ni AWQ en el repositorio, por lo que el despliegue en hardware limitado requiere conversión manual.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/patrickamadeus/Llama-3.2-3B-imagine-alf-1ep-r0
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- LlamaFactory (framework de entrenamiento): https://github.com/hiyouga/LLaMA-Factory
- ALFWorld (benchmark): https://alfworld.github.io/
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
