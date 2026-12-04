# weldonl/melody-transformer

## Resumen

Melody Transformer es un conjunto de cuatro checkpoints de modelos transformer decoder-only de pequeno tamano disenados para generar melodias simbolicas nota a nota. Lo desarrolla Leah Weldon como continuacion de su proyecto final de la asignatura CSU44061 Machine Learning en el Trinity College Dublin (curso 2024-25), partiendo del codigo de la clase de GPT de Andrej Karpathy. El modelo resuelve un problema acotado: modelar secuencias de clases de altura (pitch classes) y silencios en una unica octava, representadas como caracteres de texto, para producir melodias nuevas con una estructura de repeticion similar a la de las melodias reales.

La relevancia es mas educativa y de investigacion que de produccion: se trata de un GPT minimo (10,7 M y 25,4 M de parametros) entrenado en una Kaggle T4 sobre un corpus de 365 melodias derivado de BiMMuDa. La innovacion principal es metodologica: transponer cada melodia de entrenamiento a las 12 tonalidades reduce la perdida de validacion de 1,137 a 1,077 y evita el sobreajuste, que en el modelo original hacia subir la perdida hasta 1,53 y 1,44.

El repositorio incluye cuatro variantes (baseline y extended, cada una con 5 o 12 tonalidades), pesos en safetensors float16, configuracion con vocabulario y estadisticas de entrenamiento, y un paquete Python para muestrear y exportar a MIDI. El contexto es de 256 tokens y el vocabulario de solo 14 simbolos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (estilo GPT, adaptado del codigo de Karpathy) |
| Parametros totales | 25.353.230 (extended) / 10.749.710 (baseline) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | No disponible (pesos publicados en float16; no se documentan cuantizaciones GGUF/INT8) |
| Idiomas soportados | No disponible (el modelo opera sobre un vocabulario musical de 14 simbolos, no lenguaje natural) |
| Licencia | research-and-education (codigo GitHub MIT; pesos solo para investigacion y educacion) |
| Formato de pesos | safetensors (float16) + config.json |

## Arquitectura y entrenamiento

Ambos tamanos son transformers decoder-only con atencion causal y contexto de 256 tokens. El baseline usa 6 capas x 6 cabezas, embedding de 384, activacion ReLU y dropout 0,2. El extended usa 8 capas x 8 cabezas, embedding de 512, activacion GELU y dropout 0,3. La tokenizacion es a nivel de caracter: cada simbolo es una clase de altura en una octava (`C c D d E F f G g A a B`, minusculas para sostenidos) o `R` para silencio, con salto de linea como separador entre melodias, lo que da un vocabulario de 14 tokens. La generacion arranca desde un salto de linea y muestrea token a token hasta cerrar con otro salto de linea.

El entrenamiento fue de 5.000 pasos con AdamW sobre ventanas aleatorias de 256 tokens, lotes de 64, en una unica GPU Kaggle T4. El corpus son 365 melodias procedentes de BiMMuDa con el preprocesado del profesorado del curso, cada una escrita en 5 tonalidades; la variante de 12 tonalidades transpone cada melodia a las 12. Se guardan los pesos del paso con menor perdida de validacion. No se documenta RLHF, DPO ni ajuste por preferencias. La validacion usa 36 melodias completas en todas sus tonalidades, nunca vistas en entrenamiento.

## Capacidades

- Generacion de melodias simbolicas: produce secuencias de clases de altura y silencios en una unica octava, un simbolo por paso.
- Modelado de estructura musical: a temperatura 1,0 las repeticiones de frases se aproximan a las de melodias reales.
- Control por temperatura: temperaturas bajas producen bucles cortos; temperaturas altas divagan.
- Exportacion a MIDI mediante la funcion `write_midi` del paquete `melody_transformer`.
- Inferencia en CPU: el muestreo funciona comodamente sin GPU.
- No soporta tool calling, function calling, agentes, vision, audio ni capacidades multilingues de lenguaje natural.
- No modela ritmo, duracion de notas ni saltos de octava.

## Casos de uso

- Generacion de ideas melodicas para composicion: el modelo produce lineas de clases de altura que el compositor puede rearmonizar y desarrollar, util por su bajo coste computacional y su capacidad de generar variantes rapidas.
- Docencia en machine learning: sirve como ejemplo completo y reproducible de un GPT minimo (tokenizacion, entrenamiento, muestreo, evaluacion), con codigo, notebooks y tests publicos.
- Experimentos de aumento de datos musicales: la tecnica de transposicion a 12 tonalidades documentada en la model card puede replicarse para estudiar su efecto en otros corpus pequenos.
- Generacion de melodias en el navegador: la demo publica permite escuchar muestras sin instalar nada, util para evaluacion cualitativa rapida.
- Estudio de repeticion y estructura: las estadisticas de repeticion de frases (4% o menos de frases de 16 notas presentes en entrenamiento) permiten analizar similitud con el corpus original.
- Prototipado de pipelines MIDI: el paquete Python y la exportacion a MIDI facilitan integrar la generacion en flujos de trabajo de DAW o scripts de analisis.
- Investigacion sobre sobreajuste en corpus musicales pequenos: la comparacion entre variantes de 5 y 12 tonalidades ofrece un caso controlado de regularizacion por transposicion.

## Benchmarks y rendimiento

Datos declarados por el autor (no verificados) sobre 36 melodias retenidas de BiMMuDa:

| Metrica | Modelo | Valor |
|---|---|---:|
| Validation loss, 12 tonalidades | Extended | 1,077 |
| Validation loss, 12 tonalidades | Baseline | 1,086 |
| Validation loss, tonalidades originales | Extended | 1,116 |
| Validation loss, tonalidades originales | Baseline | 1,137 |

No se han publicado otros resultados de benchmarks (MMLU, HumanEval, GSM8K u otros) en la informacion disponible, ya que el modelo no opera sobre tareas de lenguaje natural.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en float16 para el modelo extended (25,4 M de parametros, ~50 MB de pesos); el baseline ronda los 21 MB.
- GPU recomendadas: no requiere GPU; cualquier CPU moderna es suficiente. Una T4 basta para entrenamiento (fue la usada originalmente).
- Cabe en cualquier GPU consumer, incluida una GTX 1050 o una iGPU, y en CPU.
- Opciones de despliegue: PyTorch con safetensors y el paquete `melody_transformer`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles de forma numerica; el autor indica que el muestreo "funciona comodamente en CPU" con contexto de 256 tokens.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---:|---:|---|---|---|
| Melody Transformer (extended) | 25,4 M | 256 | Generacion de melodias simbolicas | research-and-education | Hugging Face + GitHub |
| Melody Transformer (baseline) | 10,7 M | 256 | Generacion de melodias simbolicas | research-and-education | Hugging Face + GitHub |
| Modelos de musica simbolica de mayor escala (p. ej. Music Transformer, MuseNet) | No disponible en la informacion proporcionada | No disponible | Generacion musical | No disponible | No disponible |

No se dispone de datos comparativos verificados con alternativas de la misma categoria en la informacion proporcionada; la comparativa con modelos como Music Transformer o MuseNet requeriria consultar sus fichas respectivas.

## Limitaciones y advertencias

- Una sola octava y sin ritmo: no modela saltos de octava ni duraciones de nota; cada paso es una clase de altura o silencio.
- Corpus muy pequeno (365 melodias): el estilo generado sigue de cerca esa coleccion y no generaliza a otros estilos.
- Estadisticas de muestreo con pocas muestras: los datos de repeticion provienen de seis melodias por modelo y temperatura; deben tratarse como tendencias, no como resultados robustos.
- Riesgo de bucles: a temperaturas bajas el modelo se queda en frases cortas repetidas; a temperaturas altas pierde coherencia.
- Licencia restrictiva: los pesos solo se comparten para investigacion y educacion; el corpus deriva de BiMMuDa, que no declara licencia, por lo que el autor no puede conceder derechos mas amplios. El codigo de GitHub es MIT.
- Sin soporte de lenguaje natural ni de tool calling: no es adecuado para tareas de texto, codigo o agentes.
- Sesgos: no documentados, pero el estilo esta condicionado por el corpus de entrenamiento y su preprocesado docente.
- No hay pipeline declarado en Hugging Face ni idiomas soportados, lo que limita su integracion automatica en plataformas de inferencia estandar.

## Enlaces

- Hugging Face: https://huggingface.co/weldonl/melody-transformer
- Codigo, notebooks y tests: https://github.com/leahweldon/melody-transformer
- Demo en navegador: https://leahweldon.github.io/melody-transformer/
- Dataset BiMMuDa: https://github.com/madelinehamilton/BiMMuDa
- Codigo base de la clase de GPT de Karpathy: https://github.com/karpathy/ng-video-lecture
