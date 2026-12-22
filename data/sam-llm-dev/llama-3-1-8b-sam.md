# sam-llm-dev/Llama-3.1-8B-SAM

## Resumen

Llama-3.1-8B-SAM (Small Assistant Model) es un ajuste fino mediante QLoRA de Meta Llama-3.1-8B-Instruct, desarrollado por el usuario sam-llm-dev y publicado como adaptador PEFT en Hugging Face. El objetivo declarado es ofrecer explicaciones educativas densas en hechos, rapidas y con un consumo de VRAM reducido, de modo que pueda ejecutarse en hardware de consumo modesto sin una gran sobrecarga de KV-cache en servidor.

El modelo se distribuye como adaptador PEFT (0,2 GB de repositorio) sobre la base cuantizada en 4 bits `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`, e incluye una variante GGUF publicada en un repositorio separado. Esta pensado para estudiantes y educadores que necesitan descomposiciones conceptuales claras y concisas, y no como un checkpoint generalista de proposito multiple.

Su relevancia actual reside en el nicho de modelos educativos ligeros: el autor documenta una precision del 74 % en evaluaciones de matematicas de varios pasos sin herramientas externas, y anuncia una hoja de ruta hacia la version 2.0 con un pipeline RAG y una herramienta de calculo o ejecucion de codigo en Python.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivado de Llama 3.1 8B Instruct) con adaptador QLoRA/PEFT |
| Parametros totales | 8 000 millones (modelo base); el adaptador PEFT publicado ocupa 0,2 GB |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (la base Llama 3.1 soporta hasta 128 000 tokens, pero el autor no lo especifica para este ajuste) |
| Tipos de cuantizacion | Base en 4 bits (bnb-4bit) para el entrenamiento QLoRA; variante GGUF publicada en repositorio separado |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Llama 3.1 Community License Agreement |
| Formato de pesos | Safetensors (adaptador PEFT); GGUF en repositorio aparte |

## Arquitectura y entrenamiento

El modelo parte de `unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit`, una version cuantizada en 4 bits de Llama 3.1 8B Instruct preparada por Unsloth. Sobre esa base se aplica un ajuste fino con QLoRA (Low-Rank Adaptation con cuantizacion de 4 bits), lo que permite entrenar un adaptador de bajo rango con requisitos de memoria muy inferiores a un ajuste completo. El resultado se publica como adaptador PEFT, no como pesos fusionados, de ahi que el repositorio ocupe solo 0,2 GB.

El conjunto de datos de entrenamiento es `sam-llm-dev/SAM-Family-Dataset`, propiedad del mismo autor. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal. El autor indica que el archivo `config.json` incluido sirve unicamente para llevar un registro de descargas y que no es necesario al fusionar el adaptador con el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, orientada a explicaciones educativas.
- Descomposicion de conceptos y definiciones con enfoque didactico y conciso.
- Razonamiento basico y resolucion de problemas matematicos de varios pasos, con una precision documentada del 74 % sin herramientas externas.
- Capacidad conversacional heredada de Llama 3.1 8B Instruct.
- Soporte de tool calling y function calling: no documentado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no documentado; la hoja de ruta v2.0 menciona la integracion de una herramienta de calculo o ejecucion de codigo en Python junto a un pipeline RAG.
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma del repositorio.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Tutoria academica en linea: el modelo puede generar explicaciones breves y densas en hechos sobre definiciones y conceptos, adecuadas para plataformas de aprendizaje donde el alumno necesita respuestas claras y rapidas en lugar de texto extenso.
- Asistente de estudio en portatil con GPU de gama media: al ser un adaptador sobre una base cuantizada en 4 bits, permite ejecutar un modelo de 8B en equipos con 8-12 GB de VRAM, algo util para estudiantes que no tienen acceso a servidores.
- Generacion de material didactico: resumenes, glosarios y descomposiciones de temas para profesores que preparan apuntes en ingles.
- Prototipado de chatbots educativos: el checkpoint sirve como base para experimentar con RAG o herramientas de calculo antes de pasar a la version 2.0 anunciada por el autor.
- Evaluacion de tecnicas QLoRA en docencia: por su licencia y su publicacion como adaptador PEFT, es un ejemplo practico para cursos sobre ajuste fino eficiente en memoria.
- Filtrado y clasificacion de preguntas educativas: la capacidad conversacional heredada de Llama 3.1 Instruct permite clasificar consultas de alumnos y redirigirlas a recursos adecuados.
- Base para experimentos de investigacion sobre modelos pequenos de bajo consumo: el autor lo etiqueta explicitamente como `education` y `low-vram`, lo que lo hace adecuado como punto de partida reproducible.

## Benchmarks y rendimiento

| Benchmark | Resultado | Notas |
|---|---|---|
| Matematicas multi-paso (sin herramientas) | 74 % | Dato proporcionado por el autor en la model card; no se especifica el conjunto de evaluacion |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. El autor advierte explicitamente de que no se debe confiar en este checkpoint aislado para calculos numericos sin verificar.

## Requisitos de hardware

- VRAM estimada para inferencia: al tratarse de un adaptador sobre una base de 8B cuantizada en 4 bits, se estima un consumo en torno a 6-8 GB de VRAM en inferencia, aunque el autor no publica cifras exactas.
- GPU recomendadas: el autor no especifica modelos concretos; el enfasis en `low-vram` sugiere GPU de consumo como RTX 3060 12 GB, RTX 4060 Ti 16 GB o RTX 4070.
- Cabe en GPU de consumo: si, segun la orientacion del autor hacia hardware modesto; no se detallan modelos concretos.
- Opciones de despliegue: al publicarse como adaptador PEFT, requiere fusion con la base o carga mediante la libreria `peft`; existe una variante GGUF en `sam-llm-dev/Llama-3.1-8B-SAM-GGUF` compatible con llama.cpp y Ollama. No se documenta compatibilidad con vLLM o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Llama-3.1-8B-SAM | 8B (adaptador PEFT sobre base 4-bit) | No disponible | Explicaciones educativas, bajo VRAM | Llama 3.1 Community License | Hugging Face, adaptador PEFT y GGUF |
| Llama-3.1-8B-Instruct | 8B | 128 000 tokens | Asistente generalista | Llama 3.1 Community License | Hugging Face, pesos completos |
| Qwen2.5-7B-Instruct | 7B | 128 000 tokens | Asistente generalista multilingue | Apache 2.0 | Hugging Face, pesos completos |
| Mistral-7B-Instruct-v0.3 | 7B | 32 000 tokens | Asistente generalista | Apache 2.0 | Hugging Face, pesos completos |

Los modelos alternativos son generalistas; Llama-3.1-8B-SAM se diferencia por su especializacion educativa y su empaquetado como adaptador ligero. No se dispone de datos de benchmarks comparativos directos en la informacion proporcionada.

## Limitaciones y advertencias

- Precision matematica limitada: el 74 % en evaluaciones de matematicas multi-paso sin herramientas implica que no debe usarse para calculos numericos sin verificacion.
- Solo ingles: la etiqueta de idioma del repositorio es `en`; no hay soporte declarado para castellano ni otros idiomas.
- Licencia Llama 3.1: el uso comercial esta sujeto a la Llama 3.1 Community License y a la politica de uso aceptable de Meta; es necesario revisar ambas antes de desplegar en produccion.
- Adaptador PEFT, no modelo completo: requiere fusionar con la base o cargar mediante `peft`; no es un checkpoint autonomo listo para servir sin pasos adicionales.
- Riesgo de alucinacion: como cualquier modelo de 8B ajustado, puede generar afirmaciones incorrectas con tono seguro, especialmente en dominios tecnicos.
- Contexto no documentado: el autor no especifica la longitud de contexto efectiva tras el ajuste.
- Versionado confuso: el autor indica que la version 1.1 equivale a la 1.4 en la variante GGUF, lo que puede complicar la trazabilidad de versiones.
- Poca adopcion: 293 descargas y 0 likes en el momento de la consulta; no hay evidencia de validacion comunitaria extensa.
- Hoja de ruta incompleta: la v2.0 con RAG y herramienta de calculo esta "en desarrollo", no disponible.

## Enlaces

- Repositorio principal en Hugging Face: https://huggingface.co/sam-llm-dev/Llama-3.1-8B-SAM
- Variante GGUF: https://huggingface.co/sam-llm-dev/Llama-3.1-8B-SAM-GGUF
- Dataset de entrenamiento: https://huggingface.co/datasets/sam-llm-dev/SAM-Family-Dataset
- Modelo base: https://huggingface.co/unsloth/Meta-Llama-3.1-8B-Instruct-bnb-4bit
- Politica de uso aceptable de Llama 3.1: https://llama.meta.com/llama3_1/use-policy
- Contacto del autor: samllmdev@gmail.com
