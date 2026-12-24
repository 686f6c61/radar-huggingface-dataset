# smjeong88/ko-toolcall-4b

## Resumen
ko-toolcall-4b es un modelo especializado en tool calling y function calling para un asistente agente de normativa interna en coreano, publicado por smjeong88. NO es un modelo nuevo entrenado desde cero: es un fine-tuning con QLoRA de Qwen3-4B-Instruct-2507 (4.000 millones de parametros, contexto 256K en el modelo base) realizado por un desarrollador individual como proyecto personal de aprendizaje. El modelo aprende comportamiento (seleccionar herramienta, extraer argumentos, citar la clausula de respaldo y rechazar consultas fuera de alcance), no conocimiento: las cifras de dietas y los articulos normativos viven en las herramientas (calculadora y motor de busqueda RAG).

El alcance es deliberadamente estrecho. Esta ajustado a dos herramientas concretas, `calculate_travel_expense` y `search_regulation`, junto con un prompt de sistema especifico incluido en el repositorio (`tools.json`). No es un modelo generalista de function calling. Su relevancia practica radica en la demostracion de que con QLoRA r=16 sobre una GPU T4 de 16 GB y 284 minutos de entrenamiento se obtienen mejoras sustanciales frente al modelo base en una tarea acotada: del 60 % al 80 % de exactitud global en un conjunto de evaluacion propio de 40 preguntas (88 % con la plantilla revisada de Ollama).

La ficha describe el modelo tal como lo publica el autor: repositorio de 2,6 GB, licencia Apache 2.0 heredada del base, pesos en `safetensors` (adaptador LoRA) y un GGUF Q4_K_M de 2,4 GB listo para Ollama y llama.cpp.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (modelo base Qwen3-4B-Instruct-2507), adaptado con QLoRA |
| Parametros totales | No disponible de forma verificada; el modelo base Qwen3-4B-Instruct-2507 tiene 4.000 millones de parametros segun su denominacion (el recuento del repositorio no esta verificado) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible en la documentacion del modelo; el modelo base declara hasta 262.144 tokens |
| Tipos de cuantizacion | GGUF Q4_K_M (archivo de 2,4 GB); adaptador LoRA entrenado con QLoRA en 4 bits nf4; no se listan otras cuantizaciones |
| Idiomas soportados | Coreano (`ko`) declarado; el base Qwen3-4B-Instruct-2507 es multilingue, aunque el fine-tuning solo cubre coreano |
| Licencia | Apache 2.0 (heredada del modelo base) |
| Formato de pesos | `safetensors` (subcarpeta `lora-adapter/`) y `GGUF` (`ko-toolcall-4b-Q4_K_M.gguf`) |

## Arquitectura y entrenamiento
El modelo parte de Qwen3-4B-Instruct-2507 y aplica un adaptador LoRA entrenado con QLoRA: base congelada en 4 bits nf4, rango r=16, alfa 32, dropout 0,05, con adaptadores en las proyecciones q/k/v/o/gate/up/down. El ajuste se limito a los tokens del asistente (se excluyeron preguntas del usuario y resultados de herramienta). Hiperparametros: 2 epocas, lr 2e-4, batch efectivo de 16 (1 x acumulacion 16), fp16 y gradient checkpointing, con entrenamiento de 284 minutos en una unica Kaggle T4 de 16 GB.

El conjunto de datos consta de 1.101 conversaciones de entrenamiento y 58 de validacion (se descartaron 22 conversaciones de mas de 4.096 tokens), generadas a partir de normativas publicadas por la Korea Industrial Complex Corporation en ALIO. De ellas, 1.020 son conversaciones de calculo de dietas de viaje, preguntas de seguimiento y rechazos generadas por script, con las cifras validadas por codigo; las 163 restantes son respuestas de busqueda normativa destiladas con Qwen3-8B y filtradas para conservar solo aquellas cuya clausula citada aparecia en los resultados reales de recuperacion. La perdida final fue de 0,0057 en entrenamiento y 0,0115 en validacion. No consta trabajo de RLHF ni de DPO: el alineado proviene del modelo base y del aprendizaje supervisado sobre datos sinteticos.

## Capacidades
- Seleccion de herramienta: distingue preguntas de importe (que activan `calculate_travel_expense`) de preguntas normativas (que activan `search_regulation`).
- Extraccion de argumentos estructurados en coreano: a partir de una frase como "3급, 광주 1박 2일, 숙소 7만원, 버스 왕복 5만 4천원" rellena `grade`, `area`, `same_day`, `days`, `nights`, `region` y el resto de campos del esquema.
- Cita de respaldo: responde en una linea final citando unicamente la clausula devuelta por la herramienta, sin inventar el contenido normativo.
- Rechazo de alcance: devuelve una frase fija predefinida ante peticiones fuera de la normativa cubierta.
- Preguntas de seguimiento: conserve los argumentos anteriores y recalcula solo lo que cambia ("¿y si son 3 noches?").
- Function calling utilizable desde Ollama (`/api/chat` con `tools`) y desde `transformers` + `peft`.
- No se documentan capacidades de vision, audio, agente autonomo multi-paso ni razonamiento extendido; el autor recomienda `"think": false`, es decir, desactivar el modo de razonamiento extendido del base.

## Casos de uso
- Asistente de dietas de viaje para personal interno: el modelo enruta las preguntas de importe a la calculadora, extrae grado, zona, noches y gastos, y devuelve el importe con la clausula aplicable. Es su caso principal y el unico para el que se declaran metricas.
- Consulta normativa con RAG: el modelo se encarga de decidir si la pregunta es normativa, construir la consulta de busqueda y redactar la respuesta citando la clausula recuperada, sin almacenar la normativa en sus pesos.
- Despliegue local en escritorio con Ollama: el GGUF Q4_K_M de 2,4 GB se ejecuta en portatiles sin GPU dedicada; el autor reporta 5,5 s de respuesta media en una GTX 1070.
- Base de un patron replicable de fine-tuning: el repositorio de codigo y el informe de entrenamiento sirven como plantilla para adaptar el mismo esquema QLoRA a otro cuerpo normativo y otro par de herramientas.
- Evaluacion de agentes con rechazo de dominio: por su tasa declarada del 100 % de rechazo de consultas fuera de alcance, es util como ejemplo de control de derivacion en agentes internos.
- Prototipos de function calling en coreano sobre `transformers` + `peft`, montando el adaptador LoRA sobre el base para investigar el efecto del ajuste sobre la extraccion de argumentos.

## Benchmarks y rendimiento

Evaluacion del autor sobre un conjunto de 40 preguntas separado del entrenamiento, con prompt de sistema corto y temperature 0. Las clausulas de referencia se excluyeron del entrenamiento.

| Metrica | Qwen3-4B-Instruct-2507 (Q4) | ko-toolcall-4b (Q4_K_M) |
|---|---|---|
| Seleccion de herramienta | 88 % | 95 % |
| Exactitud de argumentos de calculo | 50 % | 75 % |
| Exactitud del importe calculado | 75 % | 83 % |
| Respuesta normativa (clausula correcta incluida) | 60 % | 60 % |
| Rechazo fuera de alcance | 0 % | 100 % |
| Exactitud global | 60 % | 80 % |
| Respuesta media (GTX 1070) | 8,5 s | 5,5 s |

El autor indica ademas que, con la plantilla de conversacion revisada publicada el 24 de diciembre de 2026, las mismas 40 preguntas arrojan un 88 % de exactitud global y un 96 % de exactitud de argumentos de calculo. Se trata de mediciones propias sin revisar por terceros y no cubren benchmarks estandar (MMLU, HumanEval, GSM8K); para estos el resultado es no disponible.

## Requisitos de hardware
- Inferencia en cuantizacion Q4_K_M: peso de 2,4 GB; el repositorio GGUF requiere aproximadamente 3 a 4 GB de memoria disponible. No se publican cifras oficiales de VRAM.
- GPU recomendadas por el autor: GPU de 16 GB (T4) para entrenamiento; GTX 1070 para inferencia medida (5,5 s de respuesta media). Cabe con holgura en GPU de consumo como RTX 3060 12 GB, RTX 4060 8 GB o RTX 4090, y en CPU mediante llama.cpp.
- Despliegue: Ollama (`ollama pull hf.co/smjeong88/ko-toolcall-4b:Q4_K_M`), llama.cpp, y `transformers` + `peft` con el adaptador LoRA sobre Qwen3-4B-Instruct-2507. No se mencionan vLLM ni TGI como soportados o probados.
- Latencia de entrada publicada: 5,5 s de media por respuesta en GTX 1070. No se aportan datos de throughput ni de latencia por token.
- Profundidad de contexto efectiva: no medida; mensajes de mas de 4.096 tokens se descartaron del entrenamiento, por lo que no conviene asumir el contexto largo del modelo base.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ko-toolcall-4b | 4B (base Qwen3-4B-Instruct-2507) | No disponible en el modelo; base con 262K | Tool calling en coreano para normativa interna con dos herramientas fijas | Apache 2.0 | Hugging Face, GGUF para Ollama |
| Qwen3-4B-Instruct-2507 | 4B | 262.144 tokens | Modelo generalista instruct, multilingue | Apache 2.0 | Hugging Face |
| Modelos de function calling multilingues de proposito general | No disponible | No disponible | Function calling general sin dominio fijo | No disponible | No disponible |

La comparativa con otros fine-tunings coreanos de tool calling no es posible con la informacion disponible. Frente al modelo base, la ganancia medida se concentra en argumentos de calculo (+25 puntos) y rechazo fuera de alcance (+100 puntos); en la metrica de respuesta normativa no hay mejora (60 % en ambos).

## Limitaciones y advertencias
- Especializacion extrema: disenado para las dos herramientas de `tools.json` y su prompt de sistema; no es un modelo general de tool calling y su rendimiento fuera de ese esquema no esta evaluado.
- Dependencia del formato: las descripciones de las herramientas estan incrustadas tal cual en la plantilla de conversacion; modificar las descripciones de `tools.json` no surte efecto con la plantilla de Ollama. Si se descargo el modelo antes del 2026-12-24, la plantilla era incorrecta y las llamadas salian como texto o sin argumentos.
- Fallos conocidos declarados: clasifica como metropolis grandes ciudades que no lo son (Changwon, Pohang), pierde los argumentos previos en seguimiento muy breves como "¿y si es coche compartido?" y rechaza en exceso algunas consultas laborales legitimas (baja por enfermedad, reconocimiento medico).
- Riesgo de alucinacion: no medido de forma independiente; el diseno traslada el conocimiento a las herramientas, pero es un modelo de 4B y el autor advierte que puede equivocarse. El uso en liquidaciones reales de dietas o decisiones de personal exige contrastar la normativa original.
- Sesgo y cobertura: entrenado exclusivamente con normativa de una institucion publica surcoreana y limita a preguntas en coreano; no se cubren otros idiomas.
- Contexto: el entrenamiento excluyo conversaciones de mas de 4.096 tokens y no hay medicion de rendimiento con contexto largo.
- Conflicto de interes y procedencia: proyecto personal de aprendizaje, no afiliado ni respaldado por la Korea Industrial Complex Corporation; los datos de entrenamiento y las normativas originales no se redistribuyen, por lo que la reproducibilidad completa del conjunto de datos no es posible.
- Licencia: Apache 2.0, igual que el base, por lo que permite uso comercial; aun asi, el autor no ofrece garantias de idoneidad para produccion.

## Enlaces
- Hugging Face: https://huggingface.co/smjeong88/ko-toolcall-4b
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Repositorio de codigo de entrenamiento y evaluacion: https://github.com/smvtr123123-cyber/regulation-agent
- Informe de entrenamiento: https://github.com/smvtr123123-cyber/regulation-agent/blob/main/docs/week4-training.md
- Fuente de los datos publicos (ALIO): https://www.alio.go.kr
