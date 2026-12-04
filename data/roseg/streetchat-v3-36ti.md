# RoseG/StreetChat-v3.36ti

## Resumen
StreetChat-v3.36ti es un ajuste fino (fine-tuning) supervisado del modelo base Qwen/Qwen3.5-9B-Base, desarrollado por RoseG bajo la iniciativa TRiADiC Intelligence Labs. Se trata de un modelo multimodal de tipo image-text-to-text orientado a la conversacion, disenado especificamente para ofrecer apoyo, informacion de recursos, almacenamiento de documentacion, acompanamiento y defensa (advocacy) a personas en situacion de sinhogarismo en el condado de Orange, California.

El modelo parte de una arquitectura Qwen3.5 con aproximadamente 9.400 millones de parametros (9.409.813.744 segun los pesos en safetensors) y se distribuye bajo licencia Apache 2.0. Su interes radica en ser un caso de especializacion vertical: un modelo generalista de 9B reentrenado sobre practicas de Housing First, reduccion de danos (Harm Reduction), atencion informada por el trauma (Trauma Informed Care) y practicas basadas en la evidencia, ademas de terminologia especifica de sistemas como HMIS y CES.

El modelo se publica como un checkpoint de transformers con soporte para espanol e ingles, y se integra en un sistema hibrido con RAG sobre Neon para la gestion de recursos. Su relevancia actual reside en demostrar como modelos de tamano medio pueden adaptarse a dominios sociales de alta sensibilidad con requisitos de precision terminologica y trato etico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5), multimodal image-text-to-text |
| Parametros totales | 9.409.813.744 (~9,4B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | ingles (en), espanol (es) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento
El modelo hereda la arquitectura del Qwen3.5-9B-Base, un transformer multimodal capaz de procesar entradas de imagen y texto (pipeline image-text-to-text). El ajuste fino se realizo mediante entrenamiento supervisado (SFT) sobre un dataset creado con la herramienta SFT Studio Pro, segun indica el autor. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, ni si se aplicaron tecnicas de RLHF o DPO.

La especializacion del modelo se apoya en la incorporacion de marcos de trabajo del ambito de servicios sociales: Housing First, Harm Reduction, Trauma Informed Care y Evidence Based Practices. Ademas, el autor menciona fluidez en HMIS (Homeless Management Information System), CES (Coordinated Entry System) y gestion de recursos en hibridacion con un sistema RAG sobre Neon. No se detallan innovaciones tecnicas adicionales como decodificacion especulativa o attention lineal.

## Capacidades
- Generacion de texto conversacional multi-turno en ingles y espanol.
- Procesamiento de entradas de imagen junto con texto (image-text-to-text), segun el pipeline declarado.
- Razonamiento orientado a informacion de recursos sociales y derivacion a servicios.
- Soporte de terminologia especifica de sistemas de gestion de casos (HMIS, CES).
- Integracion con sistemas RAG (recuperacion aumentada sobre Neon) para acceso a recursos.
- Acompanamiento y advocacy en conversaciones de apoyo a personas sin hogar.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidad especial de thinking mode, vision o audio: solo se confirma procesamiento image-text-to-text; el resto no disponible.

## Casos de uso
- Atencion a personas sin hogar: el modelo puede mantener conversaciones de apoyo y derivacion a recursos del condado de Orange, usando su entrenamiento en Trauma Informed Care para un trato respetuoso y no revictimizante.
- Informacion de recursos sociales: consultas sobre albergues, servicios de salud y programas de vivienda, apoyadas por el sistema RAG sobre Neon para recuperar informacion actualizada de recursos.
- Gestion documental asistida: el modelo puede ayudar a almacenar y organizar documentacion personal (identificaciones, cartas de servicios) gracias a su capacidad image-text-to-text para procesar imagenes de documentos.
- Formacion de personal de servicios sociales: uso como simulador de conversaciones para entrenar a trabajadores en Housing First y Harm Reduction.
- Orientacion en sistemas HMIS y CES: asistencia a operadores para interpretar terminologia y flujos de los sistemas de gestion de casos y entrada coordinada.
- Defensa y acompanamiento (advocacy): apoyo en la preparacion de comunicaciones con administraciones o servicios, manteniendo un tono empatico y basado en evidencia.
- Piloto de asistencia en contexto real: el autor ofrece un piloto desplegado en https://streetchat.onrender.com, lo que permite evaluar el modelo en un entorno de servicio real.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia orientativa para un modelo de ~9,4B en precision completa (fp16) se requeririan aproximadamente 19 GB de VRAM; en cuantizaciones de 8 bits o 4 bits el requisito se reduce, pero el autor no publica cuantizaciones.
- GPU recomendadas: no especificadas por el autor. Para fp16 seria necesario al menos una GPU con 24 GB (RTX 4090, A10G, L4 con cuantizacion) o superiores (A100, H100) para mayor throughput.
- Cabe en GPU de consumo: si, en tarjetas con 24 GB o mas (por ejemplo RTX 3090/4090) en fp16; en GPUs con menos VRAM requeriria cuantizacion, no publicada por el autor.
- Opciones de despliegue: transformers (libreria declarada), transformers.js (mencionado en la model card) y endpoints compatibles (tag endpoints_compatible). No se confirma soporte de vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| StreetChat-v3.36ti | ~9,4B | no disponible | Apache 2.0 | Hugging Face (15 descargas) | Fine-tuning especializado en servicios sociales |
| Qwen/Qwen3.5-9B-Base | ~9B | no disponible | no disponible en esta ficha | Hugging Face | Modelo base del que deriva |
| Modelos generalistas ~9B (p. ej. familia Llama 3.1 8B) | ~8B | no disponible en esta ficha | licencia propia | amplia | Alternativa generalista, sin especializacion en servicios sociales |

No se dispone de datos de rendimiento comparativo en la informacion proporcionada.

## Limitaciones y advertencias
- Sesgos conocidos: al estar especializado en un contexto geografico y social concreto (condado de Orange, California), puede ofrecer informacion poco adecuada fuera de ese ambito.
- Riesgo de alucinacion: como todo modelo de lenguaje, puede generar informacion incorrecta sobre recursos, plazos o requisitos; el uso de RAG mitiga pero no elimina este riesgo.
- Limitaciones de contexto e idioma: solo se declaran ingles y espanol; la longitud de contexto no esta documentada.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el ambito de aplicacion (poblacion vulnerable) exige supervision humana y cumplimiento de normativa de proteccion de datos.
- Caveats para produccion: el modelo tiene muy pocas descargas (15) y ningun "like", lo que indica escasa validacion externa; no se publican cuantizaciones ni benchmarks, y el despliegue en produccion requeriria evaluacion clinica y etica independiente.
- El modelo no sustituye la atencion profesional de trabajadores sociales, sanitarios o legales.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/RoseG/StreetChat-v3.36ti
- Piloto: https://streetchat.onrender.com
- TRiADiC Intelligence Labs / TRiAD Ai: https://triadai.tech
- SFT Studio Pro: https://sftstudio.pro
- Agente de codigo: https://kreativekoding.live
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B-Base
