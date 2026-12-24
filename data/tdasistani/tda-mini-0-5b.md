# TDAsistani/TDA-Mini-0.5B

## Resumen

TDA Mini 0.5B es un adaptador LoRA de tipo experimental para generación de texto en turco, desarrollado por TDAsistani dentro del proyecto Türk Dünyası Asistanı (TDA). No es un modelo completo, sino un conjunto de pesos de adaptación (denominado internamente TDA_Mini_0.5B_LoRA_v1) que se monta sobre el modelo base Qwen/Qwen2.5-0.5B-Instruct mediante la librería PEFT. El objetivo declarado es ofrecer un asistente conversacional en turco para tareas de conversación, preguntas y respuestas de conocimiento general, programación básica y generación de respuestas seguras.

La relevancia del lanzamiento es acotada y de carácter experimental: se trata de un ajuste supervisado (SFT) con LoRA sobre un modelo de 0,5 mil millones de parámetros, entrenado en una única GPU NVIDIA en Kaggle con un conjunto de datos propio de 1.672 registros. El repositorio contiene únicamente los pesos del adaptador, con licencia Apache 2.0 y volumen de descargas muy bajo (58 descargas y 2 "likes" en el momento de la consulta), lo que lo sitúa como un artefacto de investigación más que como un modelo listo para producción.

El interés práctico reside en su ligereza: al heredar la arquitectura Qwen2.5-0.5B-Instruct, puede ejecutarse en hardware de consumo y servir como base para experimentos de ajuste en turco o como componente dentro del ecosistema TDA. No obstante, el propio autor indica que no existen evaluaciones oficiales de benchmark y desaconseja extraer conclusiones de rendimiento no verificadas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5-0.5B-Instruct) con adaptador LoRA sobre pesos congelados |
| Parametros totales | 0,5B en el modelo base; parametros del adaptador LoRA no disponibles |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens (longitud máxima de secuencia usada en entrenamiento) |
| Tipos de cuantizacion | No disponible en la información del repositorio; el entrenamiento no usó cuantización de 4 bits |
| Idiomas soportados | Turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA); requiere descargar por separado el modelo base |

## Arquitectura y entrenamiento

El modelo se basa en Qwen2.5-0.5B-Instruct, un transformer decoder-only de 0,5 mil millones de parámetros, y se ajusta mediante LoRA con los siguientes hiperparámetros: rank 16, alpha 32, dropout 0,05, tasa de aprendizaje 0,0002 y un máximo de 4 épocas, con longitud máxima de secuencia de 2048 tokens. Durante el entrenamiento los pesos del modelo base permanecen congelados y solo se actualizan los parámetros LoRA. El entrenamiento se realizó en una única GPU NVIDIA en la plataforma Kaggle, con un límite de tiempo aproximado de 55 minutos, por lo que el mecanismo de parada temprana puede haber reducido el número real de épocas por debajo de 4.

Los datos de entrenamiento provienen del repositorio tda-knowledge-base, fijado al commit 7bf5f9a8ccb16e4862fe1e4687931ca6ec9ad167, y suman 1.672 registros: 30 de TDA-Code.jsonl (código), 1.250 de TDA-Dataset.json (conocimiento general), 365 de TDA-Safety.json (respuestas seguras) y 27 de TDA_tarih_ve_dis_politika_SFT.json (historia y política exterior). La partición de entrenamiento y validación fue de 1.505 y 167 registros respectivamente. El autor advierte de que esta versión empleó el archivo antiguo de historia y política exterior en lugar de la versión v2 recomendada por el README del repositorio de datos, y que la verificación SHA-256 de los ficheros se realizó en el cuaderno de entrenamiento. No se documenta uso de RLHF, DPO ni técnicas de decodificación especulativa.

## Capacidades

- Generación de texto conversacional en turco, con formato de chat compatible con la plantilla de Qwen (`apply_chat_template`).
- Respuesta a preguntas de conocimiento general, orientada a los 1.250 registros del conjunto TDA-Dataset.
- Programación y código a nivel básico, con solo 30 ejemplos de código en el conjunto de entrenamiento.
- Generación de respuestas seguras ante entradas potencialmente sensibles, apoyada en 365 ejemplos de seguridad.
- Contenido de historia y política exterior en turco, con únicamente 27 ejemplos de entrenamiento.
- Integración directa en el ecosistema TDA y uso como adaptador cargable con PEFT sobre el modelo base.
- No se documenta soporte de tool calling, function calling, razonamiento multi-paso, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Experimentación académica en ajuste de modelos pequeños en turco: el adaptador permite reproducir el pipeline completo (SFT + LoRA sobre Qwen2.5-0.5B-Instruct) en una sola GPU, lo que resulta adecuado para laboratorios con recursos limitados que quieran estudiar el efecto de LoRA en idiomas de menor representación.
- Prototipado de asistentes conversacionales en turco: sirve para validar interfaces de chat y plantillas de mensajes antes de invertir en un modelo de mayor tamaño, dado que el coste de inferencia es mínimo.
- Evaluación de generación segura de respuestas: los 365 ejemplos de TDA-Safety permiten comprobar si el ajuste mejora el rechazo de peticiones problemáticas en turco frente al modelo base.
- Integración en el ecosistema TDA: el adaptador está diseñado para incorporarse a las aplicaciones del proyecto Türk Dünyası Asistanı, de modo que puede actuar como componente de un asistente mayor con un coste de cómputo reducido.
- Docencia y formación: al poder ejecutarse en una GPU de consumo y requerir solo Transformers, PEFT y PyTorch, es útil para ilustrar conceptos de fine-tuning eficiente con LoRA y validación de datos mediante SHA-256.
- Respuestas informativas sobre historia y política exterior turca: aunque con un conjunto de entrenamiento muy reducido (27 registros), puede emplearse en demostraciones sobre ese dominio concreto, siempre con verificación humana.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor declara explícitamente que no existe evaluación oficial publicada y que no se formulan afirmaciones verificadas de rendimiento o superioridad.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0,5B parámetros en FP16 ocupa aproximadamente 1 GB de pesos, con lo que la inferencia en FP16 o BF16 cabe holgadamente en 2-3 GB de VRAM; en cuantización de 4 bits cabría por debajo de 1 GB, aunque el repositorio no publica versiones cuantizadas.
- Se necesita además descargar el modelo base Qwen/Qwen2.5-0.5B-Instruct de forma separada, ya que el repositorio solo contiene los pesos LoRA.
- GPU recomendadas: cualquier GPU de consumo sirve, incluidas RTX 3060, RTX 4090 y tarjetas con 4 GB o más; en el entorno profesional, A100 o H100 son innecesarias para este tamaño.
- Cabe en GPU de consumo y probablemente incluso en CPU con llama.cpp, aunque el adaptador no se distribuye en formato GGUF.
- Opciones de despliegue: el flujo soportado por el autor es PyTorch con Transformers, PEFT y Accelerate (con `device_map="auto"`). No se documenta compatibilidad con vLLM, TGI, Ollama ni llama.cpp, y la fusión del adaptador en el modelo base para exportarlo a GGUF no está descrita en la información disponible.
- Latencia y throughput: no disponibles; el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idiomas | Licencia | Rendimiento publicado | Disponibilidad |
|---|---|---|---|---|---|---|
| TDAsistani/TDA-Mini-0.5B | 0,5B base + LoRA | 2048 tokens (entrenamiento) | Turco | Apache 2.0 | Sin benchmark oficial | Hugging Face, 58 descargas |
| Qwen/Qwen2.5-0.5B-Instruct | 0,5B | 32K tokens | Multilingüe | Apache 2.0 | Sí, en la model card del modelo base | Ampliamente disponible |
| Modelos turcos de tamaño pequeño | No disponible | No disponible | Turco | No disponible | No disponible | No disponible |

El modelo base Qwen2.5-0.5B-Instruct ofrece un contexto declarado de 32.768 tokens y soporte multilingüe, frente a los 2048 tokens empleados en el entrenamiento de TDA Mini y su enfoque monolingüe en turco. No se han identificado alternativas equivalentes de adaptadores LoRA en turco para esta escala en la información proporcionada.

## Limitaciones y advertencias

- El autor advierte de que el modelo puede generar información incorrecta o incompleta, y que no siempre dispone de datos sobre acontecimientos actuales.
- El tamaño de 0,5B limita el rendimiento en tareas complejas de razonamiento y matemáticas.
- El conjunto de entrenamiento es muy reducido (1.672 registros), lo que puede degradar la capacidad de generalización, especialmente en código (30 ejemplos) e historia y política exterior (27 ejemplos).
- Existe riesgo de reflejar sesgos presentes en los datos de entrenamiento; no se documentan análisis de sesgo.
- Idioma limitado al turco: no hay garantía de calidad en otros idiomas pese al origen multilingüe del modelo base.
- La versión publicada usó el fichero antiguo de historia y política exterior en lugar de la versión v2 recomendada por el repositorio de datos, por lo que esa parte podría estar desactualizada.
- El entrenamiento se limitó a unos 55 minutos con parada temprana, con lo que no se garantiza completar las 4 épocas.
- Uso comercial permitido por la licencia Apache 2.0, pero la ausencia de benchmarks y el carácter experimental del adaptador desaconsejan su empleo en producción sin validación previa.
- Los pesos del adaptador requieren el modelo base descargado por separado; no es un repositorio autónomo.

## Enlaces

- Hugging Face: https://huggingface.co/TDAsistani/TDA-Mini-0.5B
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Repositorio de datos de entrenamiento: https://github.com/tdaresmi/tda-knowledge-base
- Organización en GitHub: https://github.com/tdaresmi
- Web del proyecto TDA: https://tdasistan.com.tr
- Logo del proyecto: https://raw.githubusercontent.com/tdaresmi/tda-releases/b9a1b89a00d2e0c56de45189d0e1132264708b54/Logo.png
