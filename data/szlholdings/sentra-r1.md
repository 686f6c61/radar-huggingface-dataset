# SZLHOLDINGS/sentra-r1

## Resumen

Sentra-r1 es un adaptador LoRA de tipo PEFT desarrollado por SZL Holdings (dentro de su línea "a11oy estate") sobre el modelo base unsloth/Qwen3.5-0.8B. Se presenta como una "vertical de gobernanza y politica" orientada a integridad de kernel de denegacion, autoridad y honestidad en la revision: el modelo esta disenado para que su confianza nunca anule un kernel de denegacion por defecto y para que las decisiones gobernadas lleven estados de verdad explicitos. No es un modelo de proposito general, sino un ajuste fino muy acotado (120 pasos, 51 filas de datos) pensado para tareas de politica y cumplimiento dentro del ecosistema del autor.

El adaptador emplea el patron QLoRA de Unsloth con rango r=8 y alpha=16, y se distribuye como pesos PEFT en safetensors sobre el modelo base Qwen3.5-0.8B (aproximadamente 0,8 mil millones de parametros). El repositorio tiene un tamano practicamente nulo (0,0 GB), coherente con un adaptador LoRA de baja dimension. La licencia declarada es Apache 2.0 y el pipeline es text-generation.

Su relevancia es limitada fuera del contexto del autor: se trata de un ajuste de doctrina sobre un modelo pequeno, con datos de entrenamiento escasos y sin evaluaciones de rendimiento publicadas mas alla de la perdida de entrenamiento. Resulta interesante como ejemplo de integracion de politicas "fail-closed" en un modelo de lenguaje, pero no como modelo de uso general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre transformer decoder-only (base Qwen3.5-0.8B); r=8, alpha=16 |
| Parametros totales | Adaptador LoRA de baja dimension; modelo base de ~0,8B (parametros del adaptador no disponibles) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (heredada del modelo base Qwen3.5-0.8B) |
| Tipos de cuantizacion | No disponible (formato PEFT en safetensors; el modelo base admite cuantizacion, no especificada) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se construye sobre unsloth/Qwen3.5-0.8B, un transformer decoder-only de aproximadamente 0,8 mil millones de parametros. El ajuste emplea el patron QLoRA de Unsloth con rango r=8 y alpha=16, entrenado durante 120 pasos sobre el dataset SZLHOLDINGS/szl-1-doctrine-sft (revision 091bf9a5), que contiene 51 filas. La perdida de entrenamiento registrada es de 1,6853. El entrenamiento se documento con un recibo (training_receipt.json) que verifica el estado TRAINED y MEASURED.

La innovacion declarada no es arquitectonica sino de doctrina: el modelo opera bajo un principio "fail-closed", donde las decisiones gobernadas llevan estados de verdad explicitos y los efectos quedan en espera (HOLD) hasta que se completa la vinculacion humana. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni RLHF/DPO; el ajuste es un SFT supervisado de muy pocos pasos.

## Capacidades

- Generacion de texto conversacional (pipeline text-generation).
- Razonamiento sobre politicas de gobernanza y cumplimiento dentro de la doctrina SZL.
- Aplicacion de un kernel de denegacion por defecto (deny-by-default) con estados de verdad explicitos.
- Gestion de decisiones gobernadas con efectos en estado HOLD hasta vinculacion humana.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: no disponibles (idiomas no declarados).
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Revision de politicas de acceso: el modelo puede evaluar solicitudes contra un conjunto de reglas de denegacion por defecto y devolver un estado de verdad explicito, adecuado por su doctrina fail-closed.
- Clasificacion de decisiones gobernadas: util para etiquetar acciones como permitidas, denegadas o en HOLD antes de la aprobacion humana, gracias a su enfoque en estados explicitos.
- Asistencia en flujos de cumplimiento normativo: puede redactar justificaciones de denegacion o retencion de efectos dentro de un pipeline de gobernanza, aunque con supervision humana obligatoria.
- Prototipado de agentes con kernel de seguridad: sirve como capa de politica en un sistema mayor donde la confianza del modelo nunca debe anular una regla dura.
- Documentacion de auditoria: puede generar resumenes de decisiones con trazabilidad de estados, apoyandose en su entrenamiento sobre doctrina SFT.
- Entorno de investigacion sobre alineamiento y politicas: util como caso de estudio de un ajuste LoRA de bajo coste sobre un modelo de 0,8B para imponer restricciones de comportamiento.
- Demo educativa de "fail-closed" en LLM: apropiado para mostrar como un modelo pequeno puede integrarse en un sistema de control con efectos diferidos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica registrada es la perdida de entrenamiento.

| Metrica | Valor medido |
|---|---|
| Run | sentra-r1-20261125T032025Z |
| Perdida de entrenamiento | 1,6854 |
| Filas de dataset | 51 |
| Pasos | 120 |

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de ~0,8B ocupa aproximadamente 1,6 GB en fp16; el adaptador LoRA anade unos pocos MB. En cuantizacion de 4 bits cabria en torno a 0,5-0,8 GB, aunque no se especifican cuantizaciones oficiales.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4060, RTX 4090) es suficiente; tambien A100/H100 para despliegues por lotes.
- Cabe en GPU consumer: si, practicamente en cualquier GPU con 4 GB o mas de VRAM.
- Opciones de despliegue: vLLM, llama.cpp, Ollama o TGI tras fusionar el adaptador con el modelo base; el formato PEFT requiere cargar el adaptador junto al base (por ejemplo con PEFT o Unsloth).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Sentra-r1 (adaptador) | ~0,8B (base) | No disponible | Apache 2.0 | Hugging Face |
| Qwen3.5-0.8B (base) | ~0,8B | No disponible | No disponible | Hugging Face |
| Adaptadores LoRA de dominio publico | Variable | Variable | Variable | Hugging Face |

No se dispone de datos de rendimiento comparables para establecer una comparativa cuantitativa con alternativas de la misma categoria.

## Limitaciones y advertencias

- Entrenado con solo 51 filas y 120 pasos: riesgo alto de sobreajuste y de generalizacion pobre fuera de la doctrina SZL.
- Sin benchmarks publicados: no hay evidencia de rendimiento en tareas estandar (MMLU, HumanEval, GSM8K).
- Idiomas no declarados: no se garantiza soporte multilingue ni calidad en castellano.
- Riesgo de alucinacion inherente a un modelo base de 0,8B, agravado por el ajuste escaso.
- Sesgos conocidos: no documentados, pero heredados del modelo base y del dataset de doctrina del autor.
- Licencia Apache 2.0 permite uso comercial, pero la doctrina "fail-closed" y los estados de verdad deben implementarse en el sistema anfitrion; el modelo por si solo no garantiza cumplimiento.
- No apto como modelo de proposito general: su rol es una vertical de gobernanza y politica.
- Requiere cargar el adaptador junto al modelo base; no es un modelo autonomo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/SZLHOLDINGS/sentra-r1
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-0.8B
- Organizacion: https://huggingface.co/SZLHOLDINGS
- GitHub del autor: https://github.com/szl-holdings
- Recibo de entrenamiento: https://huggingface.co/SZLHOLDINGS/sentra-r1/blob/3e306eeebbc98570fa5fefd56fe1bc57aa251016/training_receipt.json
- Evaluacion smoke: https://huggingface.co/SZLHOLDINGS/sentra-r1/blob/3e306eeebbc98570fa5fefd56fe1bc57aa251016/smoke_eval.json
