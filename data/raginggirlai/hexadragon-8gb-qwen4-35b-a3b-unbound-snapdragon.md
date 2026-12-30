# RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Unbound-Snapdragon

## Resumen

HexaDragon-8GB-Qwen4-35B-A3B-Unbound-Snapdragon es una distribucion cuantizada del modelo Qwen4-35B-A3B-Unbound de nokeep, preparada por RagingGirlAI para ejecutarse en equipos ARM64 con Snapdragon (Snapdragon X y Hexagon NPU) y 8 GB de memoria, bajo Linux. Se trata de un modelo MoE multimodal (texto e imagen) de arquitectura Qwen4 con decodificacion especulativa (MTP), cuantizado en un formato propietario `.hd16` que no es GGUF de llama.cpp y que requiere un motor propio, llamado HexaDragon-8GB v1.1.

La relevancia del proyecto es su objetivo de llevar un modelo de la clase 35B-A3B a un ordenador personal con 8 GB de RAM y un Snapdragon de portatil, usando el almacenamiento SSD como extension de memoria: la tabla de n-gramas (11,5 GB) permanece en disco y solo alrededor de una decima parte de los expertos enrutados reside en RAM en cada momento. La cuantizacion se obtuvo mediante una receta de "recursive self improvement" (RSI), etiquetada como `RSI8-52`, aprendida sobre un modelo hermano (Qwen4-35B-A3B Chiseled).

El modelo se publica con licencia Apache 2.0 y sin salvaguardas (uncensored), con soporte declarado de ingles, chino y multilingue. Segun los metadatos del Hub, los pesos completos suman 20.480.458.752 parametros y el repositorio ocupa 26,1 GB. No hay datos publicados de benchmarks ni de descargas o interacciones en el momento de la consulta.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (Qwen4, tag `qwen4_moe`), con decodificacion especulativa MTP |
| Parametros totales | 20.480.458.752 (pesos completos segun metadatos del Hub); nomenclatura del modelo: 35B-A3B |
| Parametros activos | No disponible (el nombre comercial indica "A3B", sin desglose publicado) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Cuantizacion propietaria `hd16` (RSI8-52) para el modelo principal; `IQ4_NL` (GGUF) para la tabla de n-gramas; `Q8_0` para el proyector de vision; borrador MTP a 1.0 bit |
| Idiomas soportados | Ingles, chino y multilingue (segun tags `en`, `zh`, `multilingual`) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.hd16` (principal, 13,5 GB), GGUF (tabla de n-gramas 11,5 GB, proyector de vision 0,6 GB, borrador MTP 0,4 GB) |
| Tamano del repositorio | 26,1 GB |
| Modelo base | nokeepai/Qwen4-35B-A3B-Unbound |
| Pipeline | image-text-to-text |
| Hardware objetivo | Snapdragon X / Hexagon NPU, ARM64, Linux (Omarchy), 8 GB de memoria |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de Qwen4-35B-A3B-Unbound (release v2.0 de nokeep), una Mixture of Experts con proyeccion multimodal (etiqueta `image-text-to-text`) y mecanismo MTP empleado como modelo borrador para decodificacion especulativa. RagingGirlAI no modifico la arquitectura base: la model card afirma explicitamente que "solo la compresion es nuestra", y que los pesos proceden del original 8-bit del modelo base. La tabla de n-gramas y el proyector de vision corresponden al modelo base (Qwen4-35B-A3B Chiseled para la tabla, `Qwen4-35B-A3B` con cuantizacion Q8_0 para el proyector).

El procedimiento de cuantizacion se describe como "recursive self improvement" (RSI): un agente de IA construye una version cuantizada, mide su calidad, extrae aprendizaje y genera la siguiente iteracion. El modelo final reutiliza la receta `RSI8-52` obtenida en el modelo hermano Chiseled, pero no se le aplico un RSI propio porque, segun el autor, se trata tecnicamente del mismo modelo. Las mediciones completas, aclara la model card, se realizaron sobre Chiseled. No se describen en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si el modelo base empleo RLHF o DPO.

El diseno de inferencia mas destacable es el esquema de memoria hibrida: los expertos enrutados permanecen en SSD y solo se cargan en RAM de forma parcial (alrededor de una decima parte simultaneamente), mientras que la tabla de n-gramas (11,5 GB) tambien se mantiene en disco. El motor propietario HexaDragon-8GB v1.1 combina CPU y NPU Hexagon, y la model card incluye un borrador MTP `1.0 bits` para acelerar la generacion mediante decodificacion especulativa.

## Capacidades

- Generacion de texto: modelo de lenguaje autocorrelativo con arquitectura MoE.
- Comprension de imagenes: el repositorio incluye un proyector de vision (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`), lo que habilita entradas image-text.
- Razonamiento y codigo: propio de la familia Qwen4; la model card propone su uso conectado a agentes de programacion como OpenCode, Claude Code o Codex.
- Multilingue: ingles, chino y otros idiomas segun los tags del Hub.
- Decodificacion especulativa: soportada mediante un modelo borrador MTP incluido en el repositorio.
- Modo "uncensored": sin filtros ni salvaguardas de contenido, por diseno.
- Inferencia en dispositivo ("on-device"): pensado para ejecutarse localmente en Snapdragon X con 8 GB de RAM.
- Ejecucion hibrida CPU + NPU Hexagon: el motor usa ambos recursos en Linux ARM64.
- Compatibilidad con agentes de programacion: la propia model card proporciona un flujo de instalacion asistida por agentes.
- Tool calling: no se menciona de forma explicita en la informacion disponible.

## Casos de uso

- Asistente de programacion local en un portatil Snapdragon de 8 GB: el modelo puede ejecutarse en local bajo Linux ARM64 y conectarse a agentes como OpenCode, Claude Code o Codex, evitando enviar codigo a un servicio en la nube; el motor expone la API en `http://127.0.0.1:8080`.
- Generacion aumentada por recuperacion (RAG) con contexto extenso: la tabla de n-gramas y el modulo de expertos viven en SSD, lo que permite trabajar con un modelo de ~20B de parametros en un equipo con poca RAM; util para asistentes documentales en local.
- Analisis de imagenes y documentos escaneados: gracias al proyector de vision incluido (`mmproj-Qwen4-35B-A3B-Q8_0.gguf`), se puede pasar una imagen junto al prompt para tareas de OCR descriptivo, extraccion de datos de formularios o resumen de capturas.
- Desarrollo de agentes autonomos con bucle multi-paso: el modelo base (Qwen4) esta orientado a razonamiento y codigo, y la model card describe explicitamente su integracion en flujos de agentes de programacion; el borrador MTP acelera la generacion en bucles largos.
- Evaluacion y auditoria de contenido sin moderacion: al tratarse de un modelo uncensored, resulta util para estudiar sesgos y respuestas de modelos sin filtrado, siempre con las precauciones eticas oportunas.
- Prototipado de aplicaciones edge/embebidas: el objetivo del proyecto es ofrecer un LLM de clase 35B-A3B a prototipos que corren sobre Snapdragon X (portatiles Arm), lo que abre la puerta a demos de procesos de datos sin conexion.
- Benchmarks de infraestructura de cuantizacion en NPU: el motor `HexaDragon-8GB v1.1` incluye codigo fuente y un directorio `engine-omarchy-v1`, util para equipos que investigan despliegue hibrido CPU/NPU en plataformas Qualcomm.
- Entrenamiento/evaluacion de tecnicas RSI: la receta `RSI8-52` documentada en la model card sirve como caso practico para investigar optimizacion automatica de cuantizacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

La model card indica que "las mediciones completas se realizaron con Chiseled" y enlaza a la ficha del modelo hermano, pero no se concretan cifras en la informacion proporcionada para este repositorio.

## Requisitos de hardware

- VRAM/RAM estimada: 8 GB de memoria del sistema (el nombre y la model card indican "8 GB version"); existen variantes de 16 GB y 32 GB publicadas por el mismo autor.
- Almacenamiento: se descargan 26,1 GB; el modelo debe mantenerse en SSD porque la tabla de n-gramas (11,5 GB) y los expertos enrutados no caben completos en RAM.
- GPU/NPU objetivo: Snapdragon X con NPU Hexagon, bajo Linux ARM64 (probado en Omarchy). No hay soporte publicado para CUDA, Apple Silicon ni GPU de escritorio.
- Compatibilidad con GPU de consumo: no disponible; el formato `.hd16` no es cursor-compatible con llama.cpp, y no se indica soporte de otras GPU.
- Motor de despliegue: HexaDragon-8GB v1.1 (binario y codigo fuente incluidos en `engine-omarchy-v1/`), con API HTTP en `127.0.0.1:8080`. Se menciona ToRc como motor alternativo recomendado por el autor. No es compatible con vLLM, llama.cpp, Ollama ni TGI para el archivo principal `.hd16`.
- Latencia y throughput: no disponible.
- Estado del soporte de plataformas: el autor busca a alguien que porte el motor a Windows (Rust); por ahora solo se ha ejecutado en Linux.
- RAM/almacenamiento para cuantizacion a 16 GB: existe modelo hermano `HexaDragon-16GB` del mismo autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| HexaDragon-8GB-Qwen4-35B-A3B-Unbound-Snapdragon | 20.480.458.752 (pesos completos segun Hub) | No disponible | No disponible | Apache 2.0 | Hub, formato `.hd16` + GGUF auxiliares, solo motor propietario en Linux ARM64 |
| nokeepai/Qwen4-35B-A3B-Unbound (modelo base) | "35B-A3B" (no desglosado en la informacion) | No disponible | No disponible | No disponible en la informacion | Hub, pesos originales (el autor indica que era 8-bit) |
| RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon | No disponible | No disponible | Mediciones completas ahi, sin cifras en la informacion | Apache 2.0 (presumiblemente) | Hub; version hermana usada para aprender la receta RSI |
| RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon | No disponible | No disponible | No disponible | Apache 2.0 (presumiblemente) | Hub; variante para equipos con 16 GB |

No se dispone de datos para comparar con modelos alternativos de igual categoria (por ejemplo, otros MoE de la familia Qwen) sin fabricar cifras. La comparacion se limita a las variantes del propio proyecto y al modelo base.

## Limitaciones y advertencias

- Modelo sin salvaguardas ("uncensored"): puede producir respuestas incorrectas, ofensivas o daninas, segun advierte la propia model card; no es apto para exposicion directa a usuarios sin moderacion adicional.
- Formato propietario no estandar: el archivo principal `.hd16` no es compatible con llama.cpp, Ollama, vLLM ni TGI; requiere el motor HexaDragon-8GB v1.1 publicado en el repositorio o, alternativamente, ToRc.
- Plataforma muy restringida: solo se ha ejecutado en Linux ARM64 sobre Snapdragon X; no hay port a Windows, macos ni x86-64. El autor esta buscando voluntarios para portarlo a Windows.
- Rendimiento dependiente del SSD: expertos enrutados y tabla de n-gramas (11,5 GB) permanecen en disco; en SSD lentos la latencia de generacion puede degradarse mucho.
- Sin benchmarks publicados para este repositorio: la model card remite a las mediciones del modelo hermano Chiseled, pero no se ofrecen cifras en este repositorio.
- Dependencia de un tercero pequeno: el autor (RagingGirlAI) no es el creador del modelo base; la licencia del modelo base y los terminos derivados deben comunicarse con cuidado. La licencia declarada del repositorio es Apache 2.0, pero no se detallan restricciones adicionales en la informacion.
- Longitud de contexto no especificada: no se puede planificar un caso de uso que dependa de una ventana concreta.
- Soporte multilingue declarado pero no medido: los tags `en`, `zh`, `multilingual` no van acompanados de evaluaciones publicadas.
- Riesgo de alucinacion y sesgos propio de la familia de modelos, agravado por la ausencia de salvaguardas y de una evaluacion de calidad en este repositorio.
- El nombre comercial "35B-A3B" no coincide literalmente con los parametros publicados en el Hub (20.480.458.752); puede tratarse de un desglose no publicado o de un cambio de metadatos (por ejemplo, pesos cuantizados). No se aclara en la informacion.
- El aviso de la model card sobre la tabla de n-gramas ("se queda en el SSD, no en RAM") es critico para el exito del despliegue; incumplirlo degrada rendimiento o provoca fallos de memoria.
- No se garantiza soporte de tool calling ni de function calling en la informacion disponible, aunque la model card lo sugiera para agentes.

## Enlaces

- Ficha en Hugging Face: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Unbound-Snapdragon
- Modelo base: https://huggingface.co/nokeepai/Qwen4-35B-A3B-Unbound
- Página del autor nokeep: https://nokeep.ai
- Modelo hermano Chiseled (mediciones y aprendizaje RSI): https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Chiseled-Snapdragon
- Modelo hermano de 16 GB: https://huggingface.co/RagingGirlAI/HexaDragon-16GB-Qwen4-35B-A3B-Unbound-Snapdragon
- Repositorio del motor alternativo ToRc: https://github.com/Rendeverance/ToRc
- Omarchy (distribucion Linux usada en las pruebas): https://omarchy.org
- Motor HexaDragon-8GB v1.1 en el repositorio: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Unbound-Snapdragon/tree/main/engine-omarchy-v1
- Documentacion del motor: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Unbound-Snapdragon/blob/main/engine-omarchy-v1/README.md
- Licencia: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Unbound-Snapdragon/blob/main/LICENSE
- Creditos (NOTICE): https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Unbound-Snapdragon/blob/main/NOTICE
- Foro de la comunidad: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Unbound-Snapdragon/discussions
- Archivo principal: https://huggingface.co/RagingGirlAI/HexaDragon-8GB-Qwen4-35B-A3B-Unbound-Snapdragon/blob/main/HexaDragon-Qwen4-35B-A3B-Unbound-RSI8-52.hd16
