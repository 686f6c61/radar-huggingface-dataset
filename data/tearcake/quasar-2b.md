# TearCake/quasar-2b

## Resumen

Quasar 2B es un ajuste fino (LoRA) del modelo Qwen/Qwen3.5-2B, desarrollado por el usuario TearCake, orientado a un dominio muy concreto: asistencia y divulgacion astronomica para principiantes. El modelo esta entrenado para responder preguntas de astronomia fundamentadas en pasajes citables (RAG), citar dichos pasajes y ejecutar llamadas a herramientas deterministicas relacionadas con el cielo nocturno y la observacion astronomica.

Se distribuye principalmente en formato GGUF cuantizado (Q4_K_M y Q8_0), lo que lo hace apto para inferencia local en hardware modesto mediante llama.cpp o llama-server, ademas de incluir el adaptador LoRA PEFT en 16 bits para fusion o reentrenamiento. Con 1.942.653.248 parametros reales (aproximadamente 1,94 mil millones), se situa en la categoria de modelos pequenos de generacion de texto.

Su relevancia radica en su especializacion vertical: en lugar de competir en capacidades generales, ofrece un comportamiento controlado en un nicho (astronomia divulgativa) con soporte explicito de tool calling y citacion de fuentes, un patron util para asistentes de dominio acotado donde la trazabilidad y la precision factual importan mas que la amplitud de conocimiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-2B), ajuste fino mediante LoRA |
| Parametros totales | 1.942.653.248 (~1,94 B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 4096 tokens en el ejemplo de despliegue; max_seq_length de entrenamiento 2048 |
| Tipos de cuantizacion | Q4_K_M, Q8_0 (GGUF); adaptador LoRA en 16 bits (bf16) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (quasar-2b-Q4_K_M.gguf, quasar-2b-Q8_0.gguf) y adaptador PEFT LoRA (final_adapter/) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3.5-2B, un transformer decoder-only de aproximadamente 1,94 mil millones de parametros, sobre el que se aplica un ajuste fino supervisado mediante LoRA en precision bf16 con rango r=16, lora_alpha=16 y lora_dropout=0. El entrenamiento se realizo con Unsloth y TRL usando la opcion train_on_responses_only, con programacion coseno, tasa de aprendizaje 2e-4, tamano de lote efectivo 16, longitud maxima de secuencia 2048, 2 epocas y 854 pasos.

El conjunto de datos es AryanKulkarni1104/quasar-sft (version v1/), con 6.818 ejemplos de entrenamiento y 359 de validacion. Las metricas finales reportadas son train_loss=0.4444 y eval_loss=0.4971. El adaptador resultante queda listo para fusionarse con el modelo base. No se documenta en la informacion disponible el uso de RLHF, DPO ni tecnicas de decodificacion especulativa o atencion lineal especificas del ajuste.

## Capacidades

- Generacion de texto conversacional en ingles orientada a preguntas y respuestas de astronomia para principiantes.
- Citacion de pasajes RAG con marcadores de referencia (formato `[1]`) para fundamentar las respuestas.
- Tool calling deterministico con cuatro herramientas definidas: `sky_now`, `scope_calc`, `catalog` e `identify`.
- Razonamiento multi-paso orientado a la seleccion y encadenamiento de herramientas dentro del dominio astronomico.
- Soporte de modo de razonamiento configurable en el servidor (`--reasoning off` en el ejemplo de llama-server), con etiquetas think gestionadas por la plantilla.
- Capacidades multilingues limitadas al ingles segun la model card.
- No se documentan capacidades de vision, audio ni matematicas avanzadas fuera del dominio.

## Casos de uso

- Asistente de astronomia para principiantes: el modelo responde preguntas introductorias sobre objetos celestes, fenomenos y equipo, apoyandose en pasajes RAG citados para mantener la fundamentacion factual.
- Consulta del cielo en tiempo real: mediante la herramienta `sky_now`, un cliente puede pedir que objetos son visibles en una ubicacion y momento dados, y el modelo estructura la respuesta a partir del resultado de la herramienta.
- Calculo de observacion con telescopio: la herramienta `scope_calc` permite resolver calculos de aumentos, campo de vision o limites de magnitud, con el modelo interpretando los parametros y presentando el resultado de forma comprensible.
- Busqueda en catalogos astronomicos: a traves de `catalog`, el modelo puede consultar y describir entradas de catalogos (Messier, NGC u otros integrados en el backend) y explicar al usuario que esta viendo.
- Identificacion de objetos: con `identify`, el modelo puede orquestar la identificacion de un objeto a partir de datos aportados por el usuario o por otra herramienta, encadenando pasos de razonamiento.
- Despliegue local en entornos educativos: gracias a su tamano (~1,94 B) y a las cuantizaciones GGUF Q4_K_M y Q8_0, puede ejecutarse en portatiles o equipos de laboratorio con llama.cpp o llama-server, sin dependencia de la nube.
- Base para ajustes de dominio adicionales: el adaptador LoRA en 16 bits incluido en `final_adapter/` permite fusionarlo, reentrenarlo o adaptarlo a otros dominios cientificos con coste reducido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento: train_loss=0.4444 y eval_loss=0.4971 sobre el conjunto de validacion de AryanKulkarni1104/quasar-sft (359 ejemplos).

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,5-2 GB en Q4_K_M y 2,5-3 GB en Q8_0, considerando pesos y overhead de contexto.
- GPU recomendadas: cualquier GPU consumer con 4 GB o mas de VRAM es suficiente; RTX 3060, RTX 4060, RTX 4090 o superiores ofrecen margen amplio. En entornos profesionales, A100 o H100 no son necesarias para este tamano.
- Cabe en GPU consumer: si, practicamente en cualquier GPU moderna con 4 GB o mas; tambien es viable en CPU mediante llama.cpp.
- Opciones de despliegue: llama.cpp y llama-server (soporte nativo GGUF, con `--jinja` para plantillas de chat y `--reasoning off`), Ollama (a partir del GGUF), y despliegue del adaptador LoRA fusionado mediante frameworks compatibles con transformers.
- Latencia y throughput estimados: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Especializacion |
|---|---|---|---|---|---|
| Quasar 2B | ~1,94 B | 4096 (despliegue) / 2048 (entrenamiento) | Apache 2.0 | GGUF, LoRA PEFT | Astronomia, RAG, tool calling |
| Qwen3.5-2B (base) | ~1,94 B | no disponible | no disponible en la informacion | safetensors | Proposito general |
| Alternativas de ~2 B de proposito general | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparacion con modelos de la misma categoria queda limitada a la relacion con su modelo base Qwen3.5-2B, del que hereda arquitectura y parametros y al que anade especializacion de dominio y herramientas. No se dispone de datos de rendimiento comparativo con otros modelos de ~2 B en la informacion proporcionada.

## Limitaciones y advertencias

- Dominio muy restringido: el ajuste esta orientado a astronomia divulgativa; su rendimiento fuera de ese ambito puede degradarse respecto al modelo base.
- Solo ingles: la model card declara unicamente el idioma en; no hay evidencia de soporte multilingue.
- Riesgo de alucinacion: aunque el modelo esta disenado para citar pasajes RAG, no se garantiza que todas las afirmaciones esten fundamentadas; conviene validar las respuestas en contextos criticos.
- Dependencia de herramientas externas: el tool calling (`sky_now`, `scope_calc`, `catalog`, `identify`) requiere que el cliente implemente y exponga dichas herramientas; sin ellas el modelo puede generar llamadas no resolubles.
- Metricas limitadas: solo se reportan perdidas de entrenamiento y validacion, sin benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de fidelidad RAG.
- Contexto de entrenamiento de 2048 tokens: aunque el ejemplo de despliegue usa 4096, el modelo fue entrenado con secuencias de hasta 2048, lo que puede afectar a la calidad en contextos mas largos.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias sobre exactitud cientifica; para aplicaciones educativas o de divulgacion conviene incluir avisos y revision humana.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema de validacion practicamente inexistente, sin reportes de terceros sobre su comportamiento en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/TearCake/quasar-2b
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B
- Dataset de entrenamiento: https://huggingface.co/datasets/AryanKulkarni1104/quasar-sft
- Repositorio de llama.cpp (despliegue GGUF): https://github.com/ggml-org/llama.cpp
- Unsloth (entrenamiento): https://github.com/unslothai/unsloth
- TRL (entrenamiento): https://github.com/huggingface/trl
