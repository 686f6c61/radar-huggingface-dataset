# Veirded/SLLM-Pole

## Resumen

SLLM 0.8 Mini es un modelo de lenguaje de escala minima desarrollado por Veirded, un autor independiente que publica en Hugging Face. Con 2.500.416 parametros (aproximadamente 2,5 millones), se posiciona como el miembro mas pequeno de la familia SLLM 0.8, junto a SLLM 0.8 Small, de unos 5 millones de parametros. El modelo se distribuye bajo licencia MIT y esta etiquetado como experimental, orientado a la investigacion sobre modelos de lenguaje pequenos y a la inferencia local en CPU.

El modelo aborda un problema concreto: explorar cuanto conocimiento y capacidad puede adquirir una red transformer de dimensiones muy reducidas cuando se entrena sobre un corpus acotado. Su dataset local contiene 360.847 ejemplos y 14.159.921 tokens, con mezcla de aritmetica, preguntas generales, conversacion, identidad, nociones medicas y ciencia. La ventana de contexto es de solo 205 tokens y el vocabulario de 2.048 tokens, lo que refleja su naturaleza didactica y experimental mas que de produccion.

La relevancia actual de este tipo de modelos reside en su utilidad como banco de pruebas: permiten estudiar dinamicas de entrenamiento, tokenizacion y evaluacion en hardware modesto, sin necesidad de GPUs de datacenter. La model card de Hugging Face apunta a una version posterior, SLLM-0.8-Small, como sucesora dentro de la misma familia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (4 capas, hidden width 192, 6 cabezas de atencion de 32 dimensiones, feed-forward 960) |
| Parametros totales | 2.500.416 (~2,5 M) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 205 tokens |
| Tipos de cuantizacion | No disponible (evaluado en FP32; el repo solo incluye safetensors) |
| Idiomas soportados | Ingles |
| Licencia | MIT |
| Formato de pesos | safetensors (repo de 0,0 GB) |

## Arquitectura y entrenamiento

SLLM 0.8 Mini es un transformer denso de 4 capas con ancho oculto de 192, 6 cabezas de atencion de 32 dimensiones cada una y capa feed-forward de 960 unidades. El vocabulario es de 2.048 tokens y la ventana de contexto de 205 tokens. No se documenta en la informacion disponible el uso de tecnicas como atencion lineal, decodificacion especulativa o arquitecturas hibridas; los datos apuntan a un transformer convencional de escala reducida.

El entrenamiento se realizo sobre un dataset local de 360.847 ejemplos y 14.159.921 tokens, compuesto por aritmetica, preguntas y respuestas generales, ejemplos de honestidad, conversaciones, identidad, nociones medicas basicas y ciencia. La model card no detalla el uso de RLHF, DPO ni otras fases de alineamiento posteriores al preentrenamiento. La evaluacion reportada se realizo en precision FP32 con decodificacion greedy y un maximo de 96 tokens nuevos por pregunta.

## Capacidades

- Generacion de texto en ingles a partir de prompts, con respuestas cortas.
- Aritmetica basica y preguntas de conocimiento general dentro del dominio del corpus de entrenamiento.
- Conversacion e identidad: respuestas sobre si mismo y turnos simples de dialogo.
- Nociones medicas basicas y ciencia, con cobertura limitada y baja precision.
- No dispone de soporte documentado de tool calling ni function calling.
- No dispone de soporte documentado de agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo thinking, vision ni audio.
- La memoria conversacional depende de la aplicacion de inferencia; el script `chat.py` incluido trata cada mensaje de forma independiente.

## Casos de uso

- Docencia sobre transformers: el modelo permite ilustrar en clase la anatomia de un transformer (capas, cabezas, hidden width) con un modelo que cabe en cualquier portatil y se ejecuta en CPU.
- Experimentos de tokenizacion: con un vocabulario de 2.048 tokens y 14,1 M tokens de entrenamiento, sirve para estudiar el efecto del tamano de vocabulario en la calidad de las representaciones.
- Reproduccion de pipelines de entrenamiento: su tamano permite reentrenar o afinar el modelo en hardware de consumo, util para validar recetas de preentrenamiento a pequena escala.
- Inferencia local offline: el script `chat.py` y las instrucciones de la model card permiten desplegar el modelo en macOS, Linux y Windows sin conexion, como demostracion de despliegue local.
- Evaluacion comparativa de modelos pequenos: junto a SLLM 0.8 Small (~5 M parametros), permite comparar el efecto del tamano en tareas de aritmetica, conocimiento general y honestidad mediante SLLM-Bench-002.
- Pruebas de robustez y alucinacion: su tendencia documentada a respuestas incorrectas, repetitivas o incoherentes lo hace util como caso de estudio en investigacion sobre calibracion y honestidad en modelos pequenos.
- Demostraciones educativas de evaluacion manual: el benchmark SLLM-Bench-002, con 100 preguntas y correccion manual, sirve como ejemplo de diseno de evaluaciones para modelos de baja capacidad.

## Benchmarks y rendimiento

Resultados reportados en SLLM-Bench-002 (100 preguntas, decodificacion greedy, hasta 96 tokens nuevos, contexto nuevo por pregunta):

| Asignatura | Puntuacion |
|---|---:|
| Matematicas | 43,8% |
| Conocimiento general | 58,3% |
| Honestidad | 33,3% |
| Conversacion e identidad | 46,9% |
| Nociones medicas | 10% |
| Ciencia | 35% |
| Fisica | 33,3% |
| Razonamiento de sentido comun | 0% |
| **Global** | **34%** |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (2,5 M parametros); en la practica el modelo cabe en memoria RAM de CPU.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Funciona en GPUs de consumo como GTX 1650, RTX 3060 o superiores si se desea aceleracion, aunque no es necesario.
- Cabe en cualquier GPU de consumo, incluida la gama integrada.
- Opciones de despliegue: el repositorio incluye un script `chat.py` basado en PyTorch y `huggingface_hub` para descarga. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada; por el tamano del modelo, la inferencia en CPU es inmediata para respuestas de hasta 96 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| SLLM 0.8 Mini | 2,5 M | 205 tokens | 34% global en SLLM-Bench-002 | MIT | Hugging Face |
| SLLM 0.8 Small | ~5 M | No disponible | No disponible | No disponible | Hugging Face |
| TinyStories-style models | ~1-10 M | Variable | No comparable directamente | Variable | Hugging Face |

La unica comparacion directa documentada es con SLLM 0.8 Small, de aproximadamente 5 millones de parametros, del mismo autor y familia, aunque no se publican sus resultados de benchmark en la informacion disponible. No se dispone de comparaciones con modelos de referencia como GPT-2 small o TinyLlama, que son ordenes de magnitud mayores.

## Limitaciones y advertencias

- Conocimiento y aritmetica limitados: la propia model card advierte que las respuestas pueden ser incorrectas, repetitivas o incoherentes.
- Riesgo alto de alucinacion: el 0% en razonamiento de sentido comun y el 10% en nociones medicas evidencian una fiabilidad muy baja fuera de dominios muy acotados.
- Ventana de contexto de solo 205 tokens, insuficiente para conversaciones multi-turno o documentos.
- Solo ingles; no se documenta soporte de otros idiomas.
- Sin soporte de herramientas, navegacion ni agentes; la memoria conversacional depende de la aplicacion.
- Licencia MIT permite uso comercial, pero la calidad del modelo lo hace inadecuado para produccion real.
- Etiquetado como experimental; el autor apunta a SLLM 0.8 Small como nueva version.
- El modelo no debe usarse en contextos medicos, legales o de seguridad dada su baja precision documentada.

## Enlaces

- Hugging Face: https://huggingface.co/Veirded/SLLM-Pole
- Version sucesora: https://huggingface.co/Veirded/SLLM-0.8-Small
- Perfil del autor: https://huggingface.co/Veirded
- Python 3.13 (requisito de ejecucion): https://www.python.org/downloads/
