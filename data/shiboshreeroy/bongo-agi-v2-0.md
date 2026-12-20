# shiboshreeroy/bongo-agi-v2.0

## Resumen

Bongo-AGI v2.0 es un modelo de lenguaje de 3.09 mil millones de parametros especializado en generacion y asistencia de codigo, desarrollado por Shiboshree Roy como un ajuste fino (QLoRA SFT) sobre Qwen/Qwen2.5-Coder-3B-Instruct. Su objetivo es ofrecer un asistente de programacion para aprendizaje y proyectos personales, con soporte para Python, PHP/Laravel, JavaScript y SQL, y con capacidad de explicar conceptos en ingles, bengali (bangla) y banglish.

El modelo se entrena con un dataset v2 equilibrado (12.341 filas de entrenamiento y 1.372 de validacion) que corrige el sesgo hacia Python del dataset v1, ampliando la cobertura de PHP/Laravel, JavaScript y SQL mediante pares generados por plantilla y verificados sintacticamente o por ejecucion. Se distribuye en formato safetensors (adaptador LoRA) y GGUF Q4_K_M (1,93 GB) listo para llama.cpp y Ollama, lo que facilita su despliegue en entornos con recursos limitados.

Su relevancia actual radica en ser un ejemplo de ajuste fino eficiente realizado en hardware modesto (Kaggle GPU T4 x2) con un modelo base pequeno, orientado a un nicho concreto (codigo y explicaciones bilingues en ingles y bengali) y con una licencia no comercial heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-3B-Instruct) |
| Parametros totales | ~3,09 mil millones (modelo base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (entrenamiento con max_length 1024; contexto nativo del base no especificado en la informacion) |
| Tipos de cuantizacion | GGUF Q4_K_M (1,93 GB), GGUF Q8_0 (~3,6 GB), LoRA en safetensors (4-bit NF4 durante entrenamiento) |
| Idiomas soportados | Ingles (en) y bengali (bn); explicaciones tambien en banglish |
| Licencia | Qwen Research License (no comercial) |
| Formato de pesos | safetensors (adaptador LoRA: `adapter_model.safetensors`, 239.536.272 bytes) y GGUF (`bongo-agi-v2.0-q4_k_m.gguf`, 1.929.911.040 bytes) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-Coder-3B-Instruct, un transformer decoder-only de aproximadamente 3,09 mil millones de parametros. Sobre esa base se aplica un ajuste fino supervisado con QLoRA: cuantizacion de 4 bits en formato NF4 con computo en fp16, adaptadores LoRA con rango 32 y alpha 64, tasa de aprendizaje 1e-4 con decaimiento coseno, 2 epocas, longitud maxima de secuencia de 1024 tokens y filas limitadas a 3.500 caracteres. El entrenamiento se ejecuto en Kaggle con GPU T4 x2 en una unica ejecucion registrada el 17 de diciembre de 2026, con 3.086 pasos, una duracion total de 4 horas y 49 minutos (4 horas y 17 minutos de entrenamiento), y se obtuvieron una perdida de entrenamiento de 0,2830, una perdida de validacion de 0,2528 y una precision media de token del 92,74%.

El dataset v2 se construye a partir del dataset v1 (pares semilla escritos a mano, pares extraidos de proyectos Laravel del autor y el conjunto publico `iamtarun/python_code_instructions_18k_alpaca`, con licencia Apache-2.0 segun su ficha) mas pares nuevos generados por plantilla. El conjunto v2 equilibra las categorias limitando Python a unas 6.000 filas de entrenamiento y ampliando PHP/Laravel (~2.500), JavaScript (~1.500), SQL (~1.000) y explicaciones en bangla/banglish, con pares de depuracion y refactorizacion verificados programaticamente. La verificacion incluye compilacion de Python, comprobacion sintactica de JavaScript con Node, ejecucion de SQL contra SQLite y comprobacion estructural de PHP. No se menciona el uso de RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de codigo en Python, PHP/Laravel, JavaScript y SQL.
- Explicacion de conceptos de programacion en ingles, bengali (bangla) y banglish.
- Depuracion y refactorizacion de fragmentos de codigo.
- Conversacion multi-turno orientada a tareas de programacion (etiqueta `conversational`).
- Generacion de respuestas directas con codigo completo funcional segun el prompt de sistema de entrenamiento.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion.
- Capacidades de vision o audio: no disponibles.
- Modo de pensamiento (thinking): no disponible.

## Casos de uso

- Asistencia en aprendizaje de programacion: el modelo responde preguntas de Python, PHP/Laravel, JavaScript y SQL con codigo completo y explicaciones en ingles o bengali, lo que lo hace util para estudiantes que necesitan aclaraciones en su idioma materno.
- Generacion de controladores y modelos Laravel: puede producir controladores con validacion, migraciones y consultas Eloquent a partir de una descripcion en lenguaje natural, aprovechando el entrenamiento especifico en PHP/Laravel.
- Depuracion de fragmentos de codigo: el modelo identifica errores en funciones cortas y propone versiones corregidas, adecuado para tareas acotadas donde la ventana de 1024 tokens de entrenamiento es suficiente.
- Refactorizacion de funciones: puede reescribir funciones para mejorar legibilidad o estructura, util en proyectos personales y ejercicios de aprendizaje.
- Consultas SQL y explicacion de esquemas: genera consultas SQL y explica su funcionamiento, con verificacion contra SQLite durante el entrenamiento.
- Traduccion y explicacion tecnica entre ingles y bengali: explica conceptos de programacion en bangla o banglish cuando el usuario lo solicita, util para comunidades de habla bengali.
- Prototipado rapido en entornos con recursos limitados: al caber en 8 GB de RAM o VRAM en cuantizacion Q4_K_M, puede ejecutarse en portatiles o servicios modestos para generar borradores de codigo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks publicos en la informacion disponible. El autor reporta unicamente metricas de entrenamiento y evaluaciones internas:

| Metrica | Valor |
|---|---|
| Perdida de entrenamiento | 0,2830 |
| Perdida de validacion | 0,2528 |
| Precision media de token | 92,74% |
| Smoke test | 5 / 5 prompts superados |
| Evaluacion interna de 20 tareas | 20 / 20 superadas (puntuacion 1,000; conjunto interno pequeno, no es un benchmark publico) |

El autor indica explicitamente que no reclama ninguna puntuacion de benchmark publico para v2.0. Como referencia, v1.0 (base de 1,5B, licencia Apache-2.0) reporto 6.516 pasos, perdida de entrenamiento 0,4625, perdida de validacion 0,5601 y precision media de token del 85,30%, pero esas cifras corresponden a v1.0 y no a v2.0.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: Q4_K_M ocupa 1,93 GB en disco y cabe comodamente en 8 GB de GPU; Q8_0 ocupa ~3,6 GB y tambien cabe en 8 GB de GPU.
- CPU-only con 8 GB de RAM: ejecuta Q4_K_M y Q8_0 con llama.cpp u Ollama, con mayor latencia.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (el autor cita 8 GB GPU como configuracion comoda para Q4_K_M); no se especifican modelos concretos como A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, en GPU con 8 GB o mas de VRAM.
- Opciones de despliegue: llama.cpp (`llama-cli -m bongo-agi-v2.0-q4_k_m.gguf`), Ollama (`ollama create bongo-agi-v2 -f Modelfile`), y despliegue en servicios con al menos 4 GB de RAM en modo CPU (lento). No cabe en una VM de 2 GB de RAM como la gratuita de Railway.
- Latencia y throughput estimados: no disponibles en la informacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Bongo-AGI v2.0 | ~3,09B | No disponible (entrenado con max_length 1024) | Qwen Research License (no comercial) | Hugging Face (safetensors + GGUF) | Ajuste QLoRA sobre Qwen2.5-Coder-3B-Instruct; enfocado en codigo y bengali |
| Qwen2.5-Coder-3B-Instruct | ~3,09B | No disponible en la informacion | Qwen Research License | Hugging Face | Modelo base sin ajuste; cobertura general de codigo |
| Bongo-AGI v1.0 | ~1,5B | No disponible en la informacion | Apache-2.0 (base) | Hugging Face | Version anterior, mas pequena, licencia permisiva para uso comercial |
| `iamtarun/python_code_instructions_18k_alpaca` | No aplica (dataset) | No aplica | Apache-2.0 | Hugging Face | Conjunto de datos usado parcialmente en el entrenamiento |

No se dispone de datos de benchmarks publicos que permitan comparar el rendimiento de Bongo-AGI v2.0 frente a estas alternativas.

## Limitaciones y advertencias

- Modelo pequeno (3B): rinde peor que modelos de codigo de mayor tamano en problemas dificiles, archivos largos y frameworks poco comunes; es mas fuerte en tareas cortas y habituales.
- Entrenado con ejemplos cortos (max_length 1024): los contextos largos pueden degradar la calidad de las respuestas.
- Las filas generadas por plantilla, aunque verificadas, son mas estrechas que el codigo del mundo real; pueden aparecer patrones genericos en algunas respuestas.
- Riesgo de alucinacion de APIs y errores de codigo: el autor recomienda verificar el codigo generado antes de ejecutarlo en entornos importantes y tratarlo como un borrador de un desarrollador junior.
- Licencia no comercial (Qwen Research License): no permite uso comercial; para uso comercial el autor sugiere la linea de Bongo-AGI v1.0 con licencia Apache-2.0.
- La licencia del dataset no modifica la licencia del modelo: los pesos ajustados se rigen por la Qwen Research License del modelo base.
- No se garantiza correccion, seguridad ni idoneidad para ningun proposito.
- No debe usarse para crear malware ni atacar sistemas.
- Sesgos conocidos: no se detallan sesgos especificos en la informacion disponible.
- Soporte limitado de idiomas: solo ingles y bengali/banglish; no se garantiza calidad en otros idiomas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/shiboshreeroy/bongo-agi-v2.0
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct/blob/main/LICENSE
- Dataset publico utilizado: `iamtarun/python_code_instructions_18k_alpaca` (en Hugging Face)
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la informacion disponible.
