# Sandeephfboy/shabdarth-1.5b-gguf

## Resumen
Shabdarth 1.5B GGUF es un modelo de lenguaje pequeno (SLM) bilingue ingles-hindi desarrollado por Sandeephfboy, especializado en traduccion y funciones de diccionario (significados, traducciones y ejemplos de uso). Se obtiene mediante ajuste fino con QLoRA de 4 bits sobre el modelo base `unsloth/Qwen2.5-1.5B-Instruct` (arquitectura transformer de tipo decoder-only, 1.543.714.304 parametros) y se distribuye cuantizado en GGUF Q4_K_M para ejecucion local y sin conexion.

La propuesta de valor del modelo es su ligereza: al estar cuantizado en Q4_K_M y contar con 1,5B de parametros, puede ejecutarse con una huella de memoria reducida en moviles, portatiles y ordenadores de placa unica como Raspberry Pi, asi como en entornos de escritorio con LM Studio u Ollama. La ventana de contexto durante el entrenamiento se limito a 1024 tokens, lo que orienta el modelo a intercambios cortos y consultas puntuales mas que a conversaciones extensas.

El modelo emplea el corpus paralelo ingles-hindi del IIT Bombay (`cfilt/iitb-english-hindi`) junto con muestras personalizadas de diccionario. Su relevancia actual se basa en resolver de forma economica tareas de traduccion y consulta lexica en entornos con recursos limitados o sin conexion a internet.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen2.5-1.5B-Instruct) |
| Parametros totales | 1.543.714.304 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | 1024 tokens (longitud maxima en entrenamiento; no se indica contexto nativo adicional) |
| Tipos de cuantizacion | GGUF Q4_K_M (variante distribuida) |
| Idiomas soportados | Hindi (hi) e ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (repo: 2.0 GB) |

## Arquitectura y entrenamiento
El modelo deriva de `unsloth/Qwen2.5-1.5B-Instruct`, una arquitectura transformer decoder-only de 1.543.714.304 parametros, por lo que hereda el formato de conversacion de chat de Qwen2.5 (etiquetas `im_start`/`im_end`) y la capacidad de generacion de texto conversacional. No se trata de un modelo de mezcla de expertos (MoE): todos los parametros participan en cada paso de inferencia.

El ajuste fino se realizo con QLoRA de 4 bits utilizando Unsloth, sobre el corpus paralelo IIT Bombay English-Hindi (`cfilt/iitb-english-hindi`) combinado con muestras personalizadas de diccionario ingles-hindi. La longitud maxima de secuencia en entrenamiento fue de 1024 tokens. La model card no informa del numero de tokens de entrenamiento, de la composicion detallada del dataset ni de etapas de RLHF o DPO posteriores. Los pesos resultantes se cuantizaron y empaquetaron en GGUF Q4_K_M (library_name: unsloth, library_version: 2026.12.14, transformers_version: 4.56.2).

## Capacidades
- Generacion de texto conversacional en ingles y hindi.
- Traduccion bidireccional ingles-hindi y hindi-ingles.
- Salida estructurada con formato de diccionario: significado de palabras, traduccion al hindi y ejemplos de uso.
- Dependencia de un system prompt especifico del autor para activar el comportamiento de diccionario/traduccion.
- Soporte de plantilla de chat Qwen2.5 (Buena compatibilidad con interfaces conversacionales).
- Ejecucion offline en dispositivos de baja memoria gracias a la cuantizacion Q4_K_M.
- No se documentan capacidades de tool calling, function calling, razonamiento multi-paso, agentes, vision, audio ni modo de razonamiento (etiquetas think).

## Casos de uso
- Consulta lexica offline: un usuario pregunta por el significado y ejemplo de uso de una palabra inglesa y el modelo responde en formato de diccionario, gracias al ajuste especifico sobre muestras de diccionario ingles-hindi.
- Traduccion de frases cotidianas en entornos sin internet: al distribuirse en GGUF Q4_K_M, puede ejecutarse en un portatil o Raspberry Pi para traducir frases cortas entre hindi e ingles sin depender de servicios en la nube.
- Aplicaciones educativas de idiomas: integrable en una app de escritorio o movil que muestre definiciones, traducciones y ejemplos, usando el system prompt recomendado por el autor.
- Asistente de traduccion embebido en herramientas de escritorio: mediante LM Studio u Ollama se puede desplegar localmente para tareas de apoyo en traduccion de correos, mensajes o notas breves.
- Prototipos de investigacion en NLP bilingue: sirve como referencia de bajo coste para comparar ajustes QLoRA con Unsloth sobre corpus paralelos IIT Bombay.
- Generacion de material de vocabulario para tarjetas de estudio: el modelo produce definiciones y ejemplos que alimenten bancos de tarjetas de repeticion espaciada para estudiantes.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: el repo ocupa 2,0 GB y la variante distribuida es Q4_K_M; con 4 bits por peso, el modelo cabe en torno a 1,0-1,5 GB de memoria efectiva, mas la sobrecarga de contexto (contexto de 1024 tokens). La model card lo orienta a dispositivos de baja RAM como moviles, portatiles y Raspberry Pi.
- GPU recomendadas: no se documentan; por tamano y cuantizacion, seria ejecutable incluso en GPUs de gama media o consumer (por ejemplo, RTX 3060, RTX 4090), aunque no hay recomendaciones del autor.
- Cabe en GPU consumer: si, el uso de GGUF Q4_K_M y su tamano hacen que sea viable en tarjetas consumer actuales; tambien en CPU.
- Opciones de despliegue: LM Studio, Ollama (la model card menciona ambos) y, por el tag `endpoints_compatible`, deberia ser compatible con Inference Endpoints; otras herramientas (llama.cpp, vLLM, TGI) no estan confirmadas en la model card, aunque el formato GGUF es compatible con llama.cpp y sus derivados.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Shabdarth 1.5B GGUF | 1.543.714.304 | 1024 tokens (entrenamiento) | hi, en | Apache-2.0 | Hugging Face (GGUF) |
| Qwen2.5-1.5B-Instruct (modelo base) | ~1,5B | 32.768 tokens segun el modelo base (no confirmado en la info) | multilingue | Apache-2.0 | Hugging Face |
| Modelos LLM de traduccion hi-en | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos publicados en la informacion proporcionada sobre modelos alternativos especificos de diccionario o traduccion ingles-hindi para comparar de forma cuantitativa.

## Limitaciones y advertencias
- Riesgo de alucinacion: al ser un modelo de 1,5B ajustado sobre un corpus paralelo, puede generar traducciones o definiciones incorrectas, especialmente en palabras poco frecuentes o frases ambiguas; no se reportan evaluaciones que cuantifiquen esta tasa.
- Contexto limitado: la longitud maxima de entrenamiento es de 1024 tokens, por lo que no se recomienda para documentos largos ni conversaciones extensas.
- Idiomas restringidos: soporta unicamente hindi e ingles; no hay capacidades documentadas para otras lenguas.
- Dependencia de formato: requiere el system prompt y la plantilla de chat Qwen2.5 recomendados por el autor para un comportamiento correcto de diccionario.
- Sesgos: no se han publicado analisis de sesgos; un corpus paralelo institucional presenta la distribucion idiomatica de ese corpus y puede arrastrar sesgos de dominio.
- Datos no disponibles: no hay informacion sobre benchmarks, composicion exacta del dataset, numero de tokens de entrenamiento ni procesos de alineacion (RLHF/DPO).
- Licencia Apache-2.0: permite uso comercial y modificaciones; aun asi, el modelo base y los datasets subyacentes pueden tener atribuciones y condiciones que deben verificarse antes de produccion.
- Calidad de cuantizacion: la distribucion es solo Q4_K_M; no se ofrecen variantes Q5, Q8 ni pesos sin cuantizar en la informacion disponible.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/Sandeephfboy/shabdarth-1.5b-gguf
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-1.5B-Instruct
- Dataset: https://huggingface.co/datasets/cfilt/iitb-english-hindi
