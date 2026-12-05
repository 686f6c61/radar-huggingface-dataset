# pppd/netester

## Resumen

Vader (publicado en Hugging Face como `pppd/netester`) es un ajuste fino del modelo `meta-llama/Llama-3.2-1B-Instruct` de Meta, especializado en diagnostico de redes de computadores para la asignatura CSEN 311. El autor, identificado como `pppd`, lo presenta como un agente diagnostico capaz de usar herramientas (tool calling) para investigar fallos en aplicaciones cliente-servidor TCP y UDP a lo largo de seis "tracks" de proyecto definidos en el curso (NetDoctor-AI, FileGuard-AI, ChatWatch-AI, PacketSense-AI, ServiceMedic-AI y TrafficMind-AI).

El modelo conserva la arquitectura transformer decoder-only de Llama 3.2 1B, con 1.235.814.432 parametros totales, y se distribuye principalmente como cuantizacion GGUF Q4_K_M pensada para ejecutarse en local con Ollama. El repositorio ocupa 0,8 GB y esta etiquetado como compatible con endpoints OpenAI (`endpoints_compatible`), lo que permite conectarlo a clientes Python que hablan el protocolo de la API de OpenAI.

Su relevancia es acotada pero concreta: demuestra como un modelo de 1B parametros, cuantizado a 4 bits, puede actuar como nucleo de razonamiento de un agente de diagnostico con presupuesto limitado de llamadas a herramientas (8 como maximo por investigacion) y trazabilidad obligatoria en `trace.jsonl`. No es un modelo de proposito general ni compite en benchmarks abiertos; es una pieza docente de un curso universitario de redes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Llama 3.2 1B Instruct) |
| Parametros totales | 1.235.814.432 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF Q4_K_M (unica publicada en la model card) |
| Idiomas soportados | no disponible (heredados del modelo base, sin confirmacion del autor) |
| Licencia | llama3.2 (Llama 3.2 Community License) |
| Formato de pesos | GGUF (repo de 0,8 GB); safetensors del modelo base disponibles en origen |
| Modelo base | meta-llama/Llama-3.2-1B-Instruct |
| Metodo de ajuste | fine-tuning supervisado sobre el modelo Instruct (sin detalle de dataset) |
| Compatibilidad de API | endpoints compatibles con OpenAI (via Ollama en `http://localhost:11434/v1`) |
| Descargas en Hugging Face | 114 |
| Fecha de creacion | 2026-11-11 |
| Ultima actualizacion | 2026-11-12 |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 1B Instruct: un transformer decoder-only denso con atencion por cabezas agrupadas (GQA) y normalizacion RMSNorm, preentrenado por Meta y posteriormente alineado con instrucciones. Sobre esa base, el autor ha aplicado un ajuste fino cuyo dataset, numero de tokens, composicion y posible uso de RLHF o DPO no se documentan en la model card. La unica innovacion tecnica declarada no esta en el modelo en si, sino en el protocolo de agente que lo rodea: registro de tres herramientas de diagnostico de solo lectura mediante el parametro `tools`, un presupuesto maximo de 8 llamadas por investigacion y registro obligatorio de cada paso en `trace.jsonl`.

El modelo se distribuye cuantizado en Q4_K_M, lo que reduce el peso a aproximadamente 0,8 GB y permite su ejecucion en CPU o GPU de gama baja mediante Ollama. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento extendido (thinking mode). Tampoco se especifica si el ajuste fino introdujo tokens o plantillas especiales para el formato de llamada a herramientas; el uso de la API compatible con OpenAI sugiere que se apoya en el formato estandar de function calling.

## Capacidades

- Generacion de texto conversacional multi-turno, heredada del modelo Instruct base.
- Llamada a herramientas (tool calling) mediante el parametro `tools` de la API compatible con OpenAI, con esquemas de diagnostico de solo lectura definidos por el usuario.
- Razonamiento multi-paso orientado a agentes: investigacion de fallos TCP y UDP en seis escenarios de proyecto (NetDoctor-AI, FileGuard-AI, ChatWatch-AI, PacketSense-AI, ServiceMedic-AI, TrafficMind-AI).
- Aplicacion de restricciones de agente: limite de 8 llamadas a herramientas por investigacion y registro de trazas en `trace.jsonl`.
- Interpretacion de retardos y descartes simulados en localhost como artefactos de la aplicacion, no como degradacion fisica de red (regla explicita de la model card).
- Capacidades multilingues: no disponibles de forma explicita; se asumen las del modelo base, sin garantia del autor.
- No se declaran capacidades de vision, audio ni modo de razonamiento extendido.

## Casos de uso

- Diagnostico de fallos en aplicaciones TCP: el agente recibe un sintoma (por ejemplo, conexiones que se cierran a mitad de transferencia) y encadena hasta 8 llamadas a herramientas de lectura para inspeccionar sockets, logs y contadores, produciendo un informe con la causa raiz.
- Diagnostico de fallos en aplicaciones UDP: analisis de perdidas, duplicados y reordenamientos en un servidor de datagramas, distinguiendo entre descartes simulados por la aplicacion y problemas reales de red.
- Asistente de laboratorio para estudiantes de CSEN 311: el alumno describe el comportamiento anomalo de su proyecto y el modelo propone que herramientas consultar y en que orden, actuando como guia de depuracion.
- Validacion de pipelines de agente: gracias al limite de 8 llamadas y al log en `trace.jsonl`, sirve para probar frameworks de orquestacion de agentes con un modelo pequeno y determinista en coste.
- Integracion en herramientas de monitorizacion locales: conectado via Ollama a un cliente Python compatible con OpenAI, puede desplegarse en un portatil de estudiante sin GPU dedicada para analizar trazas de red capturadas.
- Prototipado de function calling en entornos docentes: al ser un modelo de 1B cuantizado, permite iterar rapidamente sobre esquemas de herramientas y prompts sin coste de API.
- Demostracion de agentes con presupuesto acotado: util como caso de estudio de como restringir llamadas a herramientas y auditar decisiones en un contexto educativo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,8-1,2 GB para la cuantizacion Q4_K_M, incluyendo overhead de contexto; cabe holgadamente en cualquier GPU consumer con 4 GB o mas.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU. En GPU, cualquier modelo con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, etc.) es suficiente. A100 y H100 no aportan ventaja practica para este tamano.
- Cabe en GPU consumer: si, en practicamente todas las GPU consumer modernas e incluso en Raspberry Pi con suficiente RAM.
- Opciones de despliegue: Ollama es la via documentada (`ollama pull hf.co/pppd/netester`); al ser GGUF, tambien es compatible con llama.cpp. No se documenta soporte de vLLM ni TGI.
- Latencia y throughput: no disponibles. Con 1B parametros en Q4_K_M sobre CPU moderna se espera una generacion interactiva de decenas de tokens por segundo, pero el autor no publica mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pppd/netester (Vader) | 1,23 B | no disponible | Agente de diagnostico de redes (fine-tune) | llama3.2 | GGUF en HF, Ollama |
| meta-llama/Llama-3.2-1B-Instruct | 1,23 B | 128 K (segun model card de Meta) | Instruct generalista | llama3.2 | Safetensors y GGUF en HF |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K (segun model card de Meta) | Instruct generalista | llama3.2 | Safetensors y GGUF en HF |
| Qwen2.5-1.5B-Instruct | 1,54 B | 32 K (segun model card de Qwen) | Instruct generalista con soporte de tool calling | Apache 2.0 | Safetensors y GGUF en HF |

La comparativa es orientativa: Vader es un fine-tune docente sin benchmarks publicados, por lo que no puede afirmarse que supere a los modelos generalistas en ninguna tarea medible. Su ventaja es la especializacion en el protocolo de agente de CSEN 311 y su tamano minimo de despliegue.

## Limitaciones y advertencias

- No hay benchmarks publicados: se desconoce su rendimiento real frente al modelo base en tareas de diagnostico o en evaluaciones generales.
- Riesgo de alucinacion: con solo 1B parametros y un ajuste fino no documentado, es probable que invente nombres de herramientas, campos de respuesta o causas raiz cuando la evidencia sea ambigua.
- Ambito muy restringido: esta disenado para los seis tracks de CSEN 311; fuera de ese contexto su utilidad es limitada y su comportamiento no esta validado.
- Sesgos conocidos: no documentados por el autor; hereda los del modelo base de Meta, sin analisis adicional.
- Idiomas: no se declara soporte multilingue; el material esta en ingles.
- Licencia llama3.2: impone restricciones de la Llama 3.2 Community License (uso comercial permitido con condiciones, obligaciones de atribucion y clausulas de escala); debe revisarse antes de cualquier despliegue en produccion.
- Dependencia de Ollama y del formato de API compatible con OpenAI: no se documenta soporte nativo en vLLM, TGI u otros servidores.
- El aviso de la model card sobre no interpretar retardos simulados en localhost como degradacion fisica indica que el modelo puede confundir artefactos de laboratorio con fallos reales si el prompt no lo restringe.
- La fecha de creacion (2026-11-11) y el reducido numero de descargas (114) sugieren un proyecto reciente y poco validado por la comunidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/pppd/netester
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-1B-Instruct
- Ollama: https://ollama.com
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
- No se han encontrado papers, blogs, repositorios ni demos adicionales en la informacion disponible.
