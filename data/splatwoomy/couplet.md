# splatwoomy/couplet

## Resumen

Couplet es un repositorio experimental que agrupa dos modelos de generacion de texto de escala minima, entrenados desde cero para completar poesia en ingles. Lo desarrolla el usuario de Hugging Face splatwoomy como un ejercicio comparativo: dos asistentes de IA distintos recibieron el mismo encargo ("escribe poesia y entrena un modelo de 600 000 parametros") y cada uno construyo su propio dataset, arquitectura y entrenamiento. El resultado son dos ramas independientes, River y Poet, cada una con su propio vocabulario y tokenizador.

River es un transformer autorregresivo a nivel de palabra con 987 tokens de vocabulario, dos capas, cinco cabezas y 600 000 parametros entrenables. Poet es un transformer a nivel de caracter con alfabeto de 60 simbolos, tres capas, cuatro cabezas y 598 400 parametros. Ambos son modelos de juguete orientados a la generacion creativa de verso, no a tareas de razonamiento, codigo o dialogo.

Su relevancia es principalmente didactica: sirve como ejemplo reproducible de pipeline completo (generacion de datos, entrenamiento, seleccion de checkpoint y evaluacion ciega) con modelos que caben en cualquier GPU de consumo y que se ejecutan en CPU. No esta pensado para uso en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer autorregresivo (River: nivel de palabra; Poet: nivel de caracter) |
| Parametros totales | River: 600 000; Poet: 598 400 |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | Poet: ventanas de 256 caracteres; River: no disponible |
| Tipos de cuantizacion | No disponible (pesos PyTorch en precision de entrenamiento) |
| Idiomas soportados | Ingles (en) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoints personalizados, no safetensors ni GGUF) |

## Arquitectura y entrenamiento

River (rama Astra) predice palabras, puntuacion y saltos de linea con un vocabulario de 987 tokens, dos capas, cinco cabezas de atencion y anchura 160. Su dataset consta de 128 poemas escritos por el asistente, con 8 reservados para validacion y 8 para test, mas 64 formas cortas variables de las que se generaban 1456 variaciones nuevas por epoca. Se aplico un sesgo en los embeddings iniciales para que palabras relacionadas quedasen proximas, con una pequena atraccion hacia la media del grupo durante el entrenamiento. La mejor perdida de validacion se dio en la epoca 13 de 22, tras usar 112 poemas y 18 928 variaciones cortas distintas. Se incluye un segundo checkpoint de una ejecucion independiente solo con poemas.

Poet (rama Opus) predice letras, espacios, puntuacion y separadores con un alfabeto de 60 caracteres, tres capas, cuatro cabezas y anchura 128. Se entreno sobre 98 poemas titulados en cuatro colecciones, con 10 reservados para validacion y 88 de entrenamiento, muestreando ventanas de 256 caracteres de un flujo de 36 205 caracteres. La perdida de validacion minima se alcanzo en el paso 1000 de 2000 (1,4912) y subio a 1,5315 al final mientras la perdida de entrenamiento seguia bajando, senal de sobreajuste; se incluyen ambos snapshots. El barajado de lotes no tenia semilla, por lo que no es posible reproducir exactamente las ventanas de entrenamiento.

## Capacidades

- Generacion de texto creativo en ingles, especificamente verso y formas poeticas cortas.
- River completa lineas a partir de un verso inicial, manteniendo estructura de estrofa y saltos de linea.
- Poet genera texto caracter a caracter, con capacidad de inventar palabras y estructuras sintacticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidad multilingue limitada al ingles.
- No dispone de modo de pensamiento ni etiquetas think.
- No tiene vision, audio ni otras modalidades.

## Casos de uso

- Experimentos educativos de entrenamiento desde cero: el repositorio incluye trainers, datasets y metricas que permiten reproducir el pipeline completo en una GPU de consumo o incluso en CPU, ideal para ensenar tokenizacion a nivel de palabra frente a nivel de caracter.
- Generacion de verso para prototipos creativos: River puede producir pareados y estrofas breves a partir de una linea inicial, util como generador de sugerencias en herramientas de escritura experimental.
- Comparacion de tokenizadores: usar ambas ramas para ilustrar empiricamente las diferencias entre modelado a nivel de palabra (vocabulario de 987 tokens, mayor coherencia lexica) y a nivel de caracter (alfabeto de 60, mayor creatividad morfologica pero peor sintaxis).
- Estudio de sobreajuste y seleccion de checkpoint: la rama Poet documenta una curva de validacion que empeora tras el paso 1000, lo que sirve como caso practico para discutir early stopping.
- Evaluacion ciega de modelos generativos: el repositorio incluye un protocolo de lectura ciega con pares anonimos y una escala 1-7, reutilizable como plantilla para evaluaciones humanas de modelos pequenos.
- Pruebas de infraestructura de inferencia: al ser modelos de 600 000 parametros en PyTorch puro, permiten validar entornos Python 3.13, dependencias de torch y scripts de muestreo sin coste de GPU.
- Demostraciones de sesgo de reutilizacion: el audit de solapamiento de lineas de River (18 de 29 lineas coinciden con el entrenamiento) sirve para ilustrar memorizacion en modelos de juguete.

## Benchmarks y rendimiento

La model card incluye una evaluacion ciega de diez pares anonimos puntuados en una escala de 1 a 7 por una sesion separada del asistente Astra en esfuerzo medio.

| Modelo | Media de diez notas | Rondas ganadas | Lineas posteriores que coinciden con entrenamiento |
|---|---:|---:|---:|
| River | 5,1 / 7 | 10 | 18 de 29 |
| Poet | 1,4 / 7 | 0 | 0 de 30 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en ambos modelos; los checkpoints de 600 000 parametros ocupan unos pocos megabytes en float32.
- GPU recomendadas: cualquier GPU, incluida la AMD Radeon RX 7600 usada durante el desarrollo; tambien funciona en CPU.
- Cabe en cualquier GPU de consumo, incluso integradas, y en Raspberry Pi.
- Opciones de despliegue: no hay soporte para vLLM, llama.cpp, Ollama ni TGI, ya que las arquitecturas son personalizadas y los pesos no estan en GGUF ni safetensors. La ejecucion se realiza con el sampler incluido en el repositorio, usando Python 3.13 en Linux y torch 2.10.0+cpu.
- Latencia y throughput estimados: no disponibles; al tratarse de modelos de 600 000 parametros, la generacion es practicamente instantanea en CPU.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (transformers de juguete de 600 000 parametros entrenados desde cero para poesia en ingles).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados explicitamente, pero el corpus de entrenamiento fue generado por asistentes de IA, lo que puede introducir estilos y sesgos propios de esos modelos.
- Riesgo de alucinacion: alto en el sentido de invencion de palabras (Poet inventa terminos y pierde el sujeto gramatical) y de memorizacion (River reutiliza lineas del entrenamiento en 18 de 29 casos).
- Limitaciones de contexto e idioma: solo ingles; Poet trabaja con ventanas de 256 caracteres; River no documenta longitud de contexto.
- Restricciones de licencia: MIT, permite uso comercial sin restricciones, aunque el modelo no es apto para produccion.
- Caveats para produccion: no estan entrenados para dialogo ni para respuestas factuales; el barajado de Poet no es reproducible; la evaluacion la realizo el mismo asistente que construyo River, con esfuerzos distintos, por lo que no permite conclusiones generales sobre que asistente es mejor.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y su tamano es de 0,0 GB, lo que sugiere un proyecto recien publicado y sin validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/splatwoomy/couplet
- Repositorio GitHub: https://github.com/skysplatwoomy/couplet
- Decisiones de entrenamiento y graficas: https://github.com/skysplatwoomy/couplet/blob/main/experiment/decisions.md
- Muestras de generacion: https://github.com/skysplatwoomy/couplet/tree/main/experiment
- Pesos de River: https://huggingface.co/splatwoomy/couplet/tree/main/astra
- Poemas fuente de River: https://huggingface.co/splatwoomy/couplet/blob/main/astra/tidebook.txt
- Splits de entrenamiento de River: https://huggingface.co/splatwoomy/couplet/tree/main/astra/data
- Trainer de River: https://huggingface.co/splatwoomy/couplet/blob/main/astra/train.py
- Historial de entrenamiento de River: https://huggingface.co/splatwoomy/couplet/blob/main/astra/metrics.json
- Pesos de Poet: https://huggingface.co/splatwoomy/couplet/tree/main/opus
- Poemas originales de Poet: https://huggingface.co/splatwoomy/couplet/tree/main/opus/poems
- Split de entrenamiento de Poet: https://huggingface.co/splatwoomy/couplet/blob/main/opus/data/poems.jsonl
- Trainer de Poet: https://huggingface.co/splatwoomy/couplet/blob/main/opus/train.py
- Historial de entrenamiento de Poet: https://huggingface.co/splatwoomy/couplet/blob/main/opus/poet_history.json
- Lectura ciega: https://github.com/skysplatwoomy/couplet/blob/main/experiment/blind.md
- Audit de solapamiento de lineas: https://huggingface.co/splatwoomy/couplet/blob/main/experiment/line-overlap.json
- Pares ciegos de evaluacion: https://huggingface.co/splatwoomy/couplet/blob/main/duel/eval/blind.json
- Informe completo: https://huggingface.co/splatwoomy/couplet/blob/main/duel/public/results.json
- Codigo fuente: https://huggingface.co/splatwoomy/couplet/tree/main
