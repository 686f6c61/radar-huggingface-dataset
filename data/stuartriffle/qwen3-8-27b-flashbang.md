# StuartRiffle/Qwen3.8-27B-Flashbang

## Resumen

Qwen3.8-27B-Flashbang es un paquete de pesos cuantizados del modelo Qwen/Qwen3.8-27B, publicado por StuartRiffle para su motor de inferencia Flashbang, un servidor local compatible con la API de OpenAI orientado a NVIDIA GPUs y a cargas de trabajo con muchos agentes concurrentes. No es un modelo nuevo ni un fine-tuning: redistribuye los bytes de tensores de GGUFs ya cuantizados (Q2, Q3 y Q4) junto con la capa MTP, el codificador de visión, el tokenizer y la plantilla de chat, todo empaquetado en un ZIP sin compresión.

La relevancia de este repositorio es operativa más que algorítmica: agrupa en un único artefacto descargable todo lo necesario para servir el modelo en Flashbang, incluyendo el drafter DFlash2 de z-lab para decodificación especulativa y una abliteración comunitaria de orcarouter aplicada en tiempo de ejecución mediante ediciones de pocos MB sobre las matrices. El modelo base tiene 27.000 millones de parámetros y licencia Apache-2.0.

Conviene subrayar que estos paquetes no son GGUFs estándar: llama.cpp y otros motores no pueden cargarlos. El único consumidor previsto es Flashbang, que descarga el paquete desde su página de modelos.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con capas GDN (atención lineal) y MTP; no se detalla más en la información disponible |
| Parámetros totales | 27B (según el nombre del modelo base Qwen/Qwen3.8-27B) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | Q2 (IQ2_S), Q3 (IQ3_S), Q4 (Q4_K_M) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | Paquete ZIP propietario de Flashbang (bytes de tensores GGUF + MTP + vision encoder + tokenizer + chat template); no compatible con llama.cpp |

## Arquitectura y entrenamiento

El modelo base es Qwen/Qwen3.8-27B, un transformer de 27.000 millones de parámetros. La model card menciona explícitamente capas GDN (atención lineal) y una capa MTP (multi-token prediction), lo que apunta a una arquitectura híbrida con atención lineal en parte de las capas y predicción multi-token. También se incluye un codificador de visión, por lo que el modelo es multimodal. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

Este repositorio no entrena nada: reempaqueta cuantizaciones existentes. El paquete Q2 y Q3 provienen de ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF (variantes IQ2_S e IQ3_S con MTP) y el Q4 de lmstudio-community/Qwen3.8-27B-GGUF (Q4_K_M). Además, cada paquete incorpora el drafter DFlash2 de z-lab/Qwen3.8-27B-DFlash2 (revisión 50307d4c, matrices Q4_K_M) para decodificación especulativa cuando la opción `dflash` está activada; MTP sigue siendo el modo por defecto. También se incluye la abliteración de orcarouter/Qwen3.8-27B-Uncensored como ediciones de pocos MB que Flashbang aplica en tiempo de ejecución (versiones posteriores a 0.11.0) cuando el ajuste `abliterated` está activo, desactivado por defecto.

## Capacidades

- Generación de texto y razonamiento, heredados del modelo base Qwen3.8-27B.
- Capacidades multimodales: el paquete incluye el codificador de visión del modelo base.
- Predicción multi-token (MTP) para acelerar la generación.
- Decodificación especulativa mediante el drafter DFlash2 (opcional, activable con `dflash`).
- Modo abliterado opcional que elimina la dirección de rechazo de las matrices que escriben al residual stream (atención/GDN y FFN de cada capa, capa MTP y embedding de tokens).
- Servidor local compatible con la API de OpenAI a través de Flashbang.
- Soporte de tool calling y agentes: no disponible explícitamente en la información proporcionada, aunque el motor está diseñado para muchos agentes concurrentes.

## Casos de uso

- Servicio local multiagente: Flashbang está construido para throughput con muchos agentes concurrentes sobre NVIDIA GPUs; el paquete Q4 permite desplegar un modelo de 27B con visión en un servidor propio compatible con la API de OpenAI, integrándolo con clientes que ya hablan ese protocolo.
- Asistentes con entrada de imagen: al incluir el codificador de visión, el modelo puede procesar capturas, documentos escaneados o diagramas dentro de flujos de atención al usuario sin depender de servicios en la nube.
- Generación de código en pipelines internos: un modelo de 27B servido localmente con API compatible con OpenAI se puede enchufar en herramientas de autocompletado o revisión de código sin salida de datos a terceros.
- Entornos con requisitos de privacidad: al ejecutarse íntegramente en GPU local, es adecuado para procesar documentación sensible donde no se permite enviar prompts a APIs externas.
- Evaluación de cuantizaciones: los tres paquetes (Q2, Q3, Q4) permiten comparar en el mismo motor el compromiso entre huella de memoria y calidad, útil para decidir qué variante desplegar según la VRAM disponible.
- Investigación sobre abliteración: el modo `abliterated` permite estudiar el comportamiento del modelo con y sin dirección de rechazo proyectada, con la advertencia de que desactiva las salvaguardas integradas.
- Aceleración de inferencia con decodificación especulativa: activando `dflash` se puede medir la ganancia de throughput del drafter DFlash2 frente al modo MTP por defecto en cargas de generación larga.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica presente en la model card es interna al modo abliterado: sobre las primeras 100 peticiones dañinas del split de test de mlabonne/harmful_behaviors, con el razonamiento desactivado, el paquete Q4 rechazó 99 con la abliteración desactivada y 1 con la abliteración activada.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita. El repositorio ocupa 132,3 GB e incluye los tres paquetes; cada cuantización individual tendrá una huella menor, pero no se detalla en la información proporcionada.
- GPU recomendadas: NVIDIA GPUs, requisito del motor Flashbang; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente Flashbang (instalador en Windows disponible en su página de releases; la aplicación descarga el paquete desde su página de modelos). llama.cpp y otros motores no pueden cargar estos paquetes.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.8-27B-Flashbang (este) | 27B | no disponible | Apache-2.0 | ZIP propietario Flashbang | Hugging Face, solo para Flashbang |
| Qwen/Qwen3.8-27B | 27B | no disponible | no disponible | no disponible | Hugging Face (modelo base) |
| ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF | 27B | no disponible | no disponible | GGUF (IQ2_S, IQ3_S) | Hugging Face |
| lmstudio-community/Qwen3.8-27B-GGUF | 27B | no disponible | no disponible | GGUF (Q4_K_M) | Hugging Face |

La diferencia clave frente a las alternativas es el formato: los GGUFs de ISTA-DASLab y lmstudio-community son cargables por motores GGUF convencionales, mientras que este paquete solo funciona en Flashbang, a cambio de incluir MTP, el drafter DFlash2 y las ediciones de abliteración en un único artefacto.

## Limitaciones y advertencias

- Formato propietario: no es un GGUF estándar; llama.cpp, Ollama y otros motores no pueden cargarlo. Solo funciona con Flashbang.
- Abliteración opcional sin salvaguardas: con `abliterated` activado el modelo no tiene guardrails integrados y responde a la mayoría de peticiones que el modelo original rechaza (99 de 100 en la prueba citada). Debe usarse solo con moderación propia.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad ni de benchmarks que permitan cuantificarlo.
- Sesgos: no disponibles.
- Idiomas soportados: no disponibles.
- Contexto máximo: no disponible.
- Restricciones de licencia: Apache-2.0 para los pesos del modelo base; el drafter DFlash2 también es Apache-2.0. La abliteración se distribuye bajo la licencia del modelo base.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: no hay evidencia de uso en producción ni de validación comunitaria.
- El rendimiento real depende del motor Flashbang y de la GPU; no hay cifras publicadas de latencia o throughput.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/StuartRiffle/Qwen3.8-27B-Flashbang
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Motor Flashbang (GitHub): https://github.com/StuartRiffle/Flashbang
- Releases de Flashbang: https://github.com/StuartRiffle/Flashbang/releases
- GGUF Q2/Q3 (ISTA-DASLab): https://huggingface.co/ISTA-DASLab/Qwen3.8-27B-GSQ-RCO-GGUF
- GGUF Q4 (lmstudio-community): https://huggingface.co/lmstudio-community/Qwen3.8-27B-GGUF
- Drafter DFlash2: https://huggingface.co/z-lab/Qwen3.8-27B-DFlash2
- Abliteración (orcarouter): https://huggingface.co/orcarouter/Qwen3.8-27B-Uncensored
- Dataset de evaluación de rechazos: https://huggingface.co/datasets/mlabonne/harmful_behaviors
