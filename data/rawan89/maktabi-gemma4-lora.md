# Rawan89/maktabi-gemma4-lora

## Resumen

maktabi-gemma4-lora (en arabe, "mi oficina") es un adaptador LoRA de tipo PEFT entrenado sobre el modelo base `unsloth/gemma-4-E2B-it-unsloth-bnb-4bit`, una variante cuantizada en 4 bits de Gemma 4 E2B en su version instructiva. Lo desarrolla Rawan89 como proyecto experimental dentro de un master en medios digitales, y su proposito es generar borradores de evaluacion diagnostica de matematicas para docentes palestinos: una hoja de trabajo diagnostica para cuarto curso y un examen diagnostico para quinto curso.

El adaptador no modifica la arquitectura del modelo base; ensena un formato de salida muy concreto (seis preguntas graduadas segun la taxonomia de Bloom, con puntuaciones, clave de respuestas y escala de calificacion escolar). Es un ejemplo tipico de ajuste fino de bajo rango con un dataset minimo (30 ejemplos) orientado a estructura mas que a contenido.

Su relevancia es doble: por un lado, ilustra el flujo de trabajo Unsloth + LoRA sobre una GPU gratuita de Kaggle; por otro, documenta de forma honesta las limitaciones de un ajuste con tan pocos datos, incluyendo el deterioro del contenido factual tras el entrenamiento. La licencia declarada es Apache 2.0 y el unico idioma soportado es el arabe.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only Gemma 4 E2B instructivo |
| Parametros totales | no disponible (adaptador LoRA; el modelo base no publica cifra en la informacion disponible) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | modelo base en 4 bits (bnb-4bit); el adaptador se distribuye en safetensors |
| Idiomas soportados | arabe (ar) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se entrena con LoRA sobre Gemma 4 E2B instructivo, cargado en cuantizacion de 4 bits mediante bitsandbytes y el framework Unsloth. Los hiperparametros declarados son rango r=8, ocho epocas y tasa de aprendizaje 2e-4, ejecutados en una GPU gratuita de Kaggle. El repositorio ocupa 0,1 GB, coherente con un adaptador de bajo rango y no con pesos completos.

El dataset consta de 30 ejemplos (15 para cuarto curso y 15 para quinto), basados en los libros de matematicas palestinos (parte primera). Cada ejemplo contiene seis preguntas graduadas por niveles de Bloom, marcado y clave de respuestas. Los borradores se redactaron con ayuda de un asistente de IA (Claude) y fueron revisados manualmente por la autora. No se menciona uso de RLHF, DPO ni datos adicionales. La propia model card senala un problema de ingenieria: una discrepancia en el token de inicio de texto entre entrenamiento e inferencia hizo fallar el primer intento, corregido posteriormente.

## Capacidades

- Generacion de texto en arabe con un formato de salida fijo: seis preguntas, puntuaciones, clave de respuestas y escala de calificacion.
- Generacion de borradores de evaluacion diagnostica de matematicas para primaria (cuarto y quinto curso).
- Uso de numeracion hindi-arabe (١، ٢، ٣...) en la salida, aprendida durante el ajuste.
- Estructuracion de preguntas segun niveles de la taxonomia de Bloom.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad de vision, audio ni modo de razonamiento explicito.
- Capacidad multilingue limitada: solo se declara arabe.

## Casos de uso

- Borrador de hojas de trabajo diagnosticas: un docente de cuarto curso puede pedir una hoja con seis preguntas graduadas y el adaptador devuelve la estructura con marcado y clave de respuestas, que el profesor revisa antes de usar.
- Borrador de examenes diagnosticos de quinto curso: el modelo genera el esqueleto del examen con la escala de calificacion escolar, reduciendo el tiempo inicial de redaccion.
- Prototipo de asistente docente en arabe: sirve como base para una interfaz que ayude a profesores a partir de una plantilla estructurada en lugar de una pagina en blanco.
- Investigacion sobre ajuste fino con datos escasos: el repositorio documenta de forma explicita el efecto de 30 ejemplos sobre la estructura frente al contenido, util como caso de estudio metodologico.
- Experimentacion con Unsloth en hardware gratuito: demuestra un flujo completo de entrenamiento LoRA en una GPU de Kaggle, replicable por estudiantes.
- Generacion de variantes de ejercicios por niveles de Bloom: el modelo puede producir preguntas de dificultad creciente dentro de un mismo tema, siempre con revision humana.
- Pruebas de evaluacion de calidad de salidas educativas: util para medir hasta que punto un modelo pequeno mantiene coherencia aritmetica en contenido generado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye una comparacion cualitativa antes y despues del ajuste sobre dos lecciones no presentes en el dataset:

| Aspecto | Antes del ajuste | Despues del ajuste |
|---|---|---|
| Formato | Largo y variable | Seis preguntas con la estructura pedida |
| Numeracion | Cifras occidentales | Cifras hindi-arabes |
| Suma y calificacion | Inconsistente | Sobre 10 con escala escolar |
| Contenido | Mas cercano al tema de la leccion | Mas debil: desviacion del tema y errores aritmeticos |

## Requisitos de hardware

- El adaptador pesa 0,1 GB y se aplica sobre el modelo base cuantizado en 4 bits; el modelo base completo no se detalla en la informacion disponible.
- El entrenamiento se realizo en una GPU gratuita de Kaggle, lo que sugiere que la VRAM necesaria es moderada (entorno a 16 GB), aunque no se especifica la GPU exacta.
- Para inferencia con el modelo base en 4 bits, se puede ejecutar en GPUs de consumo como RTX 3060, RTX 4060 Ti o superiores; no se confirma una cifra exacta de VRAM.
- Opciones de despliegue: transformers con PEFT, Unsloth, llama.cpp u Ollama si se fusiona y convierte el adaptador; vLLM requiere conversion previa a pesos completos.
- No se dispone de datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. No se han encontrado en la informacion proporcionada modelos comparables de la misma categoria (adaptadores LoRA educativos en arabe sobre Gemma 4 E2B) ni datos de rendimiento que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- El contenido generado presenta errores aritmeticos y desviaciones del tema de la leccion, segun reconoce la propia model card; el ajuste enseno la estructura pero no garantizo la correccion del contenido.
- Entrenado con solo 30 ejemplos, lo que limita la generalizacion a otros cursos, temas o formatos.
- Solo soporta arabe; no se declara capacidad en otros idiomas.
- No esta aprobado por ninguna entidad oficial educativa; cualquier uso con estudiantes requiere revision docente previa.
- Riesgo de alucinacion en operaciones matematicas y en la clave de respuestas.
- La licencia Apache 2.0 se declara sobre el adaptador, pero el uso comercial debe verificarse tambien respecto a la licencia del modelo base Gemma, que puede tener condiciones adicionales.
- El repositorio no registra descargas ni interacciones, por lo que no hay evidencia externa de validacion.
- No se documentan sesgos especificos, pero el dataset se limita al curriculo palestino de matematicas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rawan89/maktabi-gemma4-lora
- Modelo base: https://huggingface.co/unsloth/gemma-4-E2B-it-unsloth-bnb-4bit
- Framework Unsloth: https://github.com/unslothai/unsloth
- PEFT (Hugging Face): https://github.com/huggingface/peft
- No se han encontrado papers, blogs ni demos adicionales en la informacion disponible.
