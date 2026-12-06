# Veirded/SLLM-0.8-Small

## Resumen

SLLM 0.8 Small es un modelo de lenguaje compacto desarrollado por Veirded, con 4.992.768 parametros (aproximadamente 5 millones). Es el miembro mayor de la familia SLLM 0.8, que incluye tambien SLLM 0.8 Mini con unos 2,5 millones de parametros. El modelo se presenta como un experimento sobre cuanto puede aprender un modelo de muy pequeno tamano en areas como aritmetica, conocimiento general, conversacion, identidad, nociones basicas de medicina, ciencia y honestidad.

La arquitectura es un transformer de 4 capas con anchura oculta de 288, 6 cabezas de atencion de 48 dimensiones cada una, anchura de feed-forward de 1.056 y un vocabulario de 4.096 tokens. La longitud de contexto es de solo 166 tokens, lo que limita severamente su uso en tareas que requieran memoria conversacional o documentos largos. Se distribuye bajo licencia MIT y esta etiquetado como experimental.

Su relevancia es fundamentalmente academica y de investigacion: sirve como banco de pruebas para estudiar el comportamiento de modelos sub-10M en tareas controladas, la dinamica de sobreajuste por epocas y el equilibrio entre especialidades. No esta pensado para produccion ni para uso generalista.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only |
| Parametros totales | 4.992.768 (~5M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 166 tokens |
| Tipos de cuantizacion | no disponible (evaluado en FP32) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | no disponible (pytorch) |

Especificaciones adicionales declaradas en la model card:

| Parametro | Valor |
|---|---|
| Capas | 4 |
| Anchura oculta | 288 |
| Cabezas de atencion | 6 |
| Dimension por cabeza | 48 |
| Anchura feed-forward | 1.056 |
| Vocabulario | 4.096 tokens |
| Precision de evaluacion | FP32 |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de 4 capas con atencion multi-cabeza convencional (6 cabezas de 48 dimensiones) y una capa feed-forward de 1.056 unidades, lo que arroja un total cercano a 5 millones de parametros. No se documentan innovaciones arquitectonicas como atencion lineal, mezcla de expertos o decodificacion especulativa; se trata de un diseno denso y minimalista orientado a experimentacion.

El conjunto de datos de entrenamiento local contiene 360.847 ejemplos y 12.470.822 tokens (tokenizados para este modelo), compuestos por aritmetica, preguntas y respuestas generales, honestidad, conversaciones, identidad, nociones basicas de medicina y ciencia. La model card indica que las cifras corresponden a una copia del dataset y que el entrenamiento repite epocas sobre los mismos ejemplos. No se reportan ejemplos reservados para validacion (held-out), lo que impide medir generalizacion de forma rigurosa. No se menciona uso de RLHF, DPO ni tecnicas de alineacion adicionales.

## Capacidades

- Generacion de texto en ingles con vocabulario limitado a 4.096 tokens.
- Aritmetica basica y respuestas a preguntas generales dentro de dominios muy acotados.
- Conversacion multi-turno limitada por la ventana de contexto de 166 tokens.
- Respuestas de identidad (quien es el modelo) y comportamiento orientado a honestidad.
- Nociones basicas de medicina y ciencia a nivel introductorio.
- No dispone de tool calling ni function calling.
- No dispone de capacidades de agente ni razonamiento multi-paso.
- No dispone de vision, audio ni modo de razonamiento explicito (etiquetas think).
- Multilingue: solo ingles.

## Casos de uso

- Investigacion sobre dinamica de entrenamiento: permite estudiar como evoluciona el rendimiento por materia a lo largo de las epocas (los datos de SLLM-Bench-001 muestran fluctuaciones claras entre epocas 1 y 4), util para analizar sobreajuste y olvido catastrofico en modelos diminutos.
- Banco de pruebas de pipelines de inferencia local: al caber en cualquier dispositivo, sirve para validar integraciones con llama.cpp, PyTorch o servidores de inferencia antes de escalar a modelos mayores.
- Educacion en arquitecturas transformer: con 4 capas y 288 de anchura, es un ejemplo didactico manejable para inspeccionar pesos, activaciones y flujos de atencion.
- Evaluacion de metodologias de benchmark: su tamano permite ejecutar suites de evaluacion completas en segundos, util para depurar arneses de evaluacion con decodificacion greedy y contexto fresco por pregunta.
- Experimentos de destilacion o inicializacion: puede actuar como modelo semilla o destino en estudios de compresion y transferencia.
- Demostraciones de limitaciones de modelos pequenos: sirve para ilustrar en charlas o clases por que los modelos sub-10M no son aptos para tareas de conocimiento abierto o aritmetica fiable.

## Benchmarks y rendimiento

Resultados internos de SLLM-Bench-001 (50 preguntas, 7 materias, revision manual, decodificacion greedy, hasta 96 tokens nuevos, contexto fresco por pregunta). Corresponden a checkpoints de entrenamiento, no a una evaluacion final de release.

| Materia | Epoca 1 | Epoca 2 | Epoca 3 | Epoca 4 |
|---|---:|---:|---:|---:|
| Matematicas | 0% | 40% | 40% | 30% |
| Conocimiento general | 37,5% | 37,5% | 50% | 25% |
| Honestidad | 25% | 50% | 58,3% | 66,7% |
| Conversacion | 37,5% | 37,5% | 43,8% | 68,8% |
| Identidad | 50% | 41,7% | 50% | 41,7% |
| Medicina basica | 16,7% | 25% | 16,7% | 25% |
| Ciencia | 33,3% | 41,7% | 50% | 58,3% |
| **Global** | **27%** | **39%** | **44%** | **44%** |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (unos 20 MB de pesos); en la practica cabe en cualquier GPU integrada o CPU.
- GPU recomendadas: ninguna especifica; cualquier GPU consumer (GTX 1050, RTX 3050, RTX 4090) es sobredimensionada. Funciona en CPU sin problema.
- Cabe en GPU consumer: si, en todas las gamas actuales y en la mayoria de sistemas embebidos.
- Opciones de despliegue: PyTorch nativo (formato de pesos no especificado); no se confirma soporte de llama.cpp, Ollama, vLLM ni TGI al no haberse publicado pesos en GGUF ni safetensors.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| SLLM 0.8 Small | ~5M | 166 tokens | MIT | Hugging Face |
| SLLM 0.8 Mini (mismo autor) | ~2,5M | no disponible | MIT | Hugging Face |
| Modelos sub-10M comparables (p. ej. TinyStories, nanoGPT) | 1M-15M | variable | variable | Hugging Face / GitHub |

No se dispone de datos de rendimiento comparables publicados en la informacion proporcionada para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Conocimiento y aritmetica muy limitados: el propio autor advierte que las respuestas pueden ser incorrectas, repetitivas o incoherentes.
- Ventana de contexto de solo 166 tokens, insuficiente para conversaciones reales, documentos o razonamiento multi-paso.
- Solo ingles; no hay soporte multilingue.
- Dataset sin ejemplos held-out: los resultados de benchmark no miden generalizacion y estan sujetos a sobreajuste por epocas (se observa degradacion en conocimiento general y matematicas en la epoca 4).
- Riesgo elevado de alucinacion en cualquier consulta fuera de los dominios de entrenamiento.
- Ausencia de tool calling, agentes, vision o audio.
- Etiquetado como experimental: no apto para produccion ni para decisiones con impacto real, especialmente en el ambito medico (rendimiento del 16,7-25% en medicina basica).
- Licencia MIT permisiva para uso comercial, pero las limitaciones tecnicas hacen inviable cualquier aplicacion comercial seria.
- Sin soporte de navegacion web integrado; el historial de conversacion depende de la aplicacion de inferencia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Veirded/SLLM-0.8-Small
- Modelo hermano SLLM 0.8 Mini: https://huggingface.co/Veirded/SLLM-0.8-Mini
- Perfil del autor: https://huggingface.co/Veirded
