# Riyan-786/rg-1

## Resumen

rg-1 es un adaptador LoRA (QLoRA, rango 16) publicado por Riyan-786 sobre el modelo base unsloth/Qwen3-4B-Instruct-2507-bnb-4bit, es decir, una variante cuantizada en 4 bits del Qwen3-4B-Instruct de la familia Qwen3. No se trata de un modelo entrenado desde cero, sino de un ajuste fino ligero que modifica el comportamiento del modelo base en tres dominios concretos: hacking etico y retos CTF, JavaScript/TypeScript y desarrollo frontend con React y TypeScript.

El entrenamiento se realizo en Google Colab con una GPU T4 gratuita durante dos epocas y 1.288 pasos, sobre un total de 5.147 ejemplos: 1.345 de hacking etico y CTF extraidos de conjuntos de datos publicos, 3.333 de JavaScript/TypeScript procedentes de CodeAlpaca-20k filtrado, 455 de frontend React con TypeScript y 14 pares de preguntas y respuestas de identidad para que el modelo se reconozca como rg-1.

Su relevancia es limitada y muy acotada: es un experimento personal de bajo coste, con cero descargas y cero likes en el momento de la consulta, sin licencia declarada y sin resultados de benchmarks publicados. Resulta util como ejemplo reproducible de ajuste fino QLoRA sobre Qwen3-4B para nichos especificos, pero no como modelo de proposito general ni para produccion sin una evaluacion propia previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA (QLoRA, r=16) sobre transformer decoder-only Qwen3-4B-Instruct-2507 |
| Parametros totales | No disponible (el adaptador es un conjunto de pesos LoRA; el modelo base Qwen3-4B tiene 4.000 millones aproximadamente) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada del modelo base Qwen3-4B-Instruct-2507) |
| Tipos de cuantizacion | Modelo base en 4 bits (bnb-4bit); el adaptador se carga sobre esa base |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (adaptador PEFT) |
| Libreria | peft |
| Tamano del repositorio | 0,1 GB |
| Modelo base | unsloth/Qwen3-4B-Instruct-2507-bnb-4bit |
| Fecha de creacion | 2026-12-06 |

## Arquitectura y entrenamiento

El modelo es un adaptador PEFT de tipo LoRA con rango 16 entrenado mediante QLoRA sobre el checkpoint unsloth/Qwen3-4B-Instruct-2507-bnb-4bit. El modelo base pertenece a la familia Qwen3, un transformer decoder-only de 4.000 millones de parametros en su version Instruct de julio de 2025; el adaptador anade matrices de bajo rango a las capas del transformer sin modificar los pesos originales, de modo que en inferencia se combinan ambos.

El conjunto de entrenamiento suma 5.147 ejemplos con una composicion muy desequilibrada hacia codigo JavaScript/TypeScript (3.333 ejemplos, el 65 %), seguido de hacking etico y CTF (1.345, el 26 %), frontend React con TypeScript (455, el 9 %) e identidad (14, menos del 0,3 %). El entrenamiento se ejecuto en una T4 gratuita de Google Colab durante dos epocas y 1.288 pasos. No se documentan hiperparametros mas alla del rango, ni se especifica si hubo RLHF, DPO u otra fase de alineacion adicional; el modelo base Qwen3-Instruct ya incorpora alineacion propia. No se describe ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, modos de razonamiento) mas alla del ajuste QLoRA.

## Capacidades

- Generacion de texto y conversacion multi-turno heredadas del modelo base Qwen3-4B-Instruct-2507.
- Generacion y explicacion de codigo JavaScript y TypeScript, reforzada por el ajuste fino sobre CodeAlpaca-20k filtrado.
- Desarrollo frontend con React y TypeScript, incluyendo componentes y patrones de interfaz.
- Asistencia en hacking etico y retos CTF: reconocimiento, explotacion guiada y resolucion de desafios, limitada a los conjuntos de datos publicos usados en el entrenamiento.
- Identidad propia: responde como rg-1 gracias a los 14 pares de preguntas y respuestas de identidad.
- Soporte de tool calling y function calling: no documentado en la informacion proporcionada (depende del modelo base).
- Capacidades de agente y razonamiento multi-paso: no documentadas; el modelo base Qwen3-Instruct soporta modos de razonamiento, pero el adaptador no declara cambios en ese aspecto.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Asistente de programacion en JavaScript y TypeScript: el modelo puede generar funciones, explicar fragmentos y proponer refactorizaciones, aprovechando los 3.333 ejemplos de codigo del ajuste; adecuado para prototipado rapido en entornos de desarrollo.
- Generacion de componentes React con TypeScript: dado el conjunto de 455 ejemplos de frontend, sirve para esbozar componentes, hooks y tipados en proyectos de interfaz, siempre con revision humana del resultado.
- Formacion en hacking etico: puede guiar ejercicios en plataformas legales como HackTheBox, TryHackMe o DVWA, explicando tecnicas de reconocimiento y explotacion sobre entornos controlados.
- Resolucion de retos CTF: util como apoyo para interpretar enunciados y proponer enfoques en competiciones de seguridad, con la advertencia de que solo debe emplearse en sistemas propios o plataformas autorizadas.
- Chatbot de identidad de marca: los 14 ejemplos de identidad permiten que el modelo se presente como rg-1 en demos y prototipos personales, aunque el volumen es demasiado bajo para un asistente de marca en produccion.
- Banco de pruebas de ajuste fino QLoRA: el repositorio sirve como referencia reproducible para quien quiera replicar un pipeline de QLoRA con Unsloth en una T4 gratuita, incluyendo la carga del adaptador con PEFT.
- Prototipado de bajo coste en local: al ser un adaptador de 0,1 GB sobre una base de 4 bits, puede desplegarse en hardware modesto para experimentar con asistencia de codigo sin infraestructura dedicada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al cargar el modelo base en 4 bits (bnb-4bit) y un adaptador de 0,1 GB, la huella se situa en el orden de pocos gigabytes, pero no se proporciona una cifra concreta.
- GPU recomendadas: el autor entreno en una NVIDIA T4 de Google Colab, lo que indica que la inferencia cabe en GPUs de gama media; no se documentan recomendaciones para A100 o H100.
- GPU de consumo: probablemente cabe en tarjetas consumer con suficiente VRAM para una base de 4.000 millones de parametros en 4 bits (por ejemplo, RTX 3060 de 12 GB o superiores), aunque no se confirma en la informacion disponible.
- Opciones de despliegue: carga mediante transformers y peft segun el ejemplo de la model card; no se documenta soporte para vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| rg-1 | Adaptador LoRA sobre Qwen3-4B (4.000 M aprox.) | No disponible | Hacking etico, JS/TS y React | No disponible | Hugging Face, 0 descargas |
| Qwen3-4B-Instruct-2507 | 4.000 M aprox. | No disponible en esta ficha | Proposito general, instruct | No disponible en esta ficha | Hugging Face (modelo base) |
| CodeLlama-7B-Instruct | 7.000 M | 16.384 tokens (version estandar) | Codigo | Llama 2 Community License | Hugging Face, ampliamente desplegado |

La comparativa con CodeLlama-7B-Instruct se ofrece solo como referencia de categoria (asistencia de codigo de tamano pequeno); no hay datos de rendimiento de rg-1 que permitan una comparacion cuantitativa. No se dispone de informacion suficiente para comparar con otras alternativas de hacking etico o frontend.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Qwen3-4B-Instruct, hereda los sesgos del modelo base, no evaluados en esta ficha.
- Riesgo de alucinacion: elevado en dominios fuera de JavaScript/TypeScript, React y hacking etico basico, dado el ajuste fino estrecho sobre 5.147 ejemplos.
- Limitaciones de contexto e idioma: no se especifican; el comportamiento multilingue depende del modelo base y no ha sido evaluado tras el ajuste.
- Restricciones de licencia: la licencia no esta declarada en el repositorio, lo que impide confirmar si se permite uso comercial; ademas, el uso esta condicionado por la licencia del modelo base Qwen3-4B-Instruct-2507 y por los terminos de los conjuntos de datos empleados (CodeAlpaca-20k y datasets publicos de CTF).
- Uso de seguridad: el autor restringe explicitamente el uso a sistemas propios o plataformas legales (HackTheBox, TryHackMe, DVWA); emplearlo para atacar sistemas sin autorizacion es ilegal.
- Madurez del proyecto: cero descargas, cero likes, un solo autor y un entrenamiento de dos epocas en una T4 gratuita; no hay evidencia de evaluacion independiente ni de mantenimiento.
- Produccion: sin benchmarks, sin licencia clara y sin soporte de despliegue documentado, no es recomendable para entornos productivos sin una evaluacion exhaustiva previa.
- Etiquetas think: la model card no menciona modos de razonamiento ni etiquetas think; no se puede confirmar su comportamiento en ese aspecto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Riyan-786/rg-1
- Modelo base: https://huggingface.co/unsloth/Qwen3-4B-Instruct-2507-bnb-4bit
- Repositorio de Unsloth: https://github.com/unslothai/unsloth
- Libreria PEFT: https://github.com/huggingface/peft
- CodeAlpaca-20k: https://huggingface.co/datasets/sahil2801/CodeAlpaca-20k
- HackTheBox: https://www.hackthebox.com
- TryHackMe: https://tryhackme.com
- DVWA: https://github.com/digininja/DVWA
