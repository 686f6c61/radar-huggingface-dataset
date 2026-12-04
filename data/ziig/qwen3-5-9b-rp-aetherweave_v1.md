# ziig/Qwen3.5-9B-RP-Aetherweave_V1

## Resumen

Aetherweave V1 es un ajuste fino mediante LoRA del modelo DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP, un derivado no oficial de la familia Qwen3.5 de 9.000 millones de parametros. Lo desarrolla el usuario ziig y esta orientado especificamente a roleplay, interaccion con personajes y escritura creativa de ficcion. El autor lo describe como experimental y reconoce que el volumen de ejemplos de entrenamiento es reducido, por lo que la diferencia de comportamiento respecto al modelo base puede ser limitada.

El modelo se distribuye principalmente en formato GGUF (el repositorio ocupa 38,5 GB) para su uso en runtimes de inferencia local, y existe una version paralela en safetensors publicada en un repositorio aparte. Se apoya en la arquitectura Qwen3.5 con 9B parametros y un contexto de entrenamiento de 64K tokens, lo que lo hace adecuado para conversaciones de rol de larga duracion y narrativa ramificada.

Su relevancia es acotada: se trata de un fine-tune comunitario de nicho, con 305 descargas y ningun "like" en el momento de la consulta, sin dataset publicado ni benchmarks. Resulta interesante para quienes buscan un modelo pequeno de roleplay ejecutable en hardware modesto, pero no como modelo de proposito general ni para uso en produccion critica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (transformer decoder-only) |
| Parametros totales | 9B |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 64K tokens (contexto de entrenamiento; contexto maximo del base no disponible) |
| Tipos de cuantizacion | GGUF (el repo incluye unicamente GGUF; niveles concretos no disponibles) |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo principal) y safetensors (repo separado) |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura Qwen3.5, un transformer decoder-only de 9.000 millones de parametros. Sobre esa base se aplico un ajuste fino LoRA en precision FP16 con contexto de entrenamiento principalmente de 64K tokens, usando Unsloth sobre PyTorch. El entrenamiento se realizo en dos fases: aproximadamente 15 horas en un portatil con una GTX 1050 Mobile de 3 GB de VRAM (unas 20 epocas) y unas 7 horas adicionales en Google Colab (alrededor de 80 epocas). El dataset de entrenamiento no esta publicado, por lo que no puede evaluarse su composicion, su tamano ni el equilibrio de estilos.

No se documenta el uso de RLHF, DPO ni ninguna tecnica de alineacion adicional en esta etapa; el linaje del modelo base incluye ya modificaciones comunitarias orientadas a eliminar restricciones de contenido ("uncensored", "heretic"), heredadas del trabajo de DavidAU. No se mencionan innovaciones tecnicas propias como decodificacion especulativa o atencion lineal. La model card indica que el modo de razonamiento o cadena de pensamiento no esta previsto para este modelo, aunque puede aumentar el seguimiento de personaje.

## Capacidades

- Generacion de texto conversacional orientada a roleplay multi-turno y mantenimiento de personaje.
- Escritura creativa y narrativa de ficcion, incluyendo relatos largos y dialogos.
- Interacciones de personaje a largo plazo, apoyadas en el contexto de 64K tokens.
- Compatibilidad con plantillas conversacionales tipo ChatML y, segun el autor, potencialmente con plantillas basadas en persona.
- Ejecucion en llama.cpp, Ollama, LM Studio, vLLM y otros runtimes que soporten la arquitectura Qwen3.5.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues explicitas.
- El modo de razonamiento (etiquetas think) no esta previsto para este modelo.

## Casos de uso

- Roleplay conversacional local: el modelo puede sostener dialogos de personaje multi-turno con coherencia gracias a los 64K tokens de contexto, ejecutandose en un portatil mediante Ollama o LM Studio con cuantizaciones GGUF.
- Escritura de ficcion asistida: generacion de escenas, dialogos y tramas en un entorno de escritura creativa, aprovechando el ajuste especifico sobre narrativa.
- Prototipado de chatbots de personaje: util para validar mecanicas de persona y plantillas conversacionales antes de invertir en modelos mayores.
- Simulacion de interlocutores para escritores: el modelo puede interpretar a un personaje concreto mientras el usuario desarrolla una escena, sin coste de API al ejecutarse en local.
- Juegos de rol de mesa asistidos: generacion de respuestas de PNJ y descripciones de escenario en tiempo real en un equipo de sobremesa con GPU de consumo.
- Experimentacion e investigacion de fine-tunes: sirve como caso de estudio de un LoRA comunitario sobre Qwen3.5, con trazabilidad del proceso de entrenamiento documentada por el autor.
- Generacion creativa por lotes en local: produccion de variantes de texto narrativo sin dependencia de servicios en la nube, aprovechando la licencia Apache 2.0.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: para 9B parametros, en torno a 6-7 GB en cuantizacion Q4_K_M, 10-12 GB en Q8_0 y 18 GB en FP16 (estimaciones generales para modelos de este tamano; no verificadas para este modelo concreto).
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para cuantizaciones altas; A100 o H100 para FP16 y despliegue con vLLM.
- Cabe en GPU de consumo: si, en tarjetas con 8 GB o mas usando cuantizaciones Q4; el autor entreno en una GTX 1050 Mobile de 3 GB, lo que sugiere que las cuantizaciones mas agresivas podrian ejecutarse en hardware muy modesto.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, vLLM y otros runtimes compatibles con Qwen3.5.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Aetherweave V1 | 9B | 64K (entrenamiento) | Roleplay / escritura creativa | Apache 2.0 | GGUF en HF, 305 descargas |
| DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP (base) | 9B | no disponible | Roleplay sin restricciones | no disponible | HF |
| Qwen3.5 9B (modelo original de Qwen) | 9B | no disponible | Proposito general | no disponible | HF |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental: el propio autor advierte que el numero de ejemplos de entrenamiento es reducido y que la salida puede no diferir mucho del modelo base.
- Dataset de entrenamiento no publicado, lo que impide auditar sesgos, composicion o calidad de los datos.
- Riesgo de alucinacion inherente a los modelos generativos de 9B, especialmente en contextos de ficcion donde la coherencia factual no esta garantizada.
- Idioma: no se documentan los idiomas soportados; el comportamiento en castellano no esta verificado.
- Contenido sin restricciones heredado del linaje del modelo base ("uncensored", "heretic"), con implicaciones legales y eticas para el despliegue.
- Ausencia de benchmarks y de evaluaciones independientes; no recomendable para produccion critica sin validacion previa.
- El modo de razonamiento no esta previsto; forzarlo puede degradar la calidad del roleplay.
- Licencia Apache 2.0 declarada, lo que en principio permite uso comercial, pero debe verificarse la cadena de licencias del modelo base y de los derivados intermedios.
- Repositorio de 38,5 GB con solo GGUF; la version safetensors esta en un repositorio separado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ziig/Qwen3.5-9B-RP-Aetherweave_V1
- Version safetensors: https://huggingface.co/ziig/aetherweave-v1-safetensors
- Modelo base: https://huggingface.co/DavidAU/Qwen3.5-9B-The-Defiant-Fable-Uncensored-Heretic-NEO-IMATRIX-MAX-MTP
- Perfil de YouTube del autor (no verificado como relacionado): https://www.youtube.com/@Ziig
- Perfil de SoundCloud del autor (no verificado como relacionado): https://soundcloud.com/ziig-2
