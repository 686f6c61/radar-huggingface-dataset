# netprojects/Qwen-Concept-27B-LayerFit-MLX-2.5bit

## Resumen

Qwen-Concept-27B-LayerFit-MLX-2.5bit es una cuantizacion de 2,5 bits del modelo ConceptCountry/qwen-concept-27b (una edicion de pesos de Qwen3.8-27B que razona con menos tokens), empaquetada en formato MLX para Apple Silicon. La publica netprojects (Paris Michalas), un tercero no afiliado al editor del modelo original. El objetivo es claro: meter un modelo de 27.781 millones de parametros en Macs de 16 GB de memoria unificada, ocupando 11,5 GB en disco.

La innovacion central es LayerFit, una busqueda de precision mixta por capa que asigna mas bits a las partes del modelo que mas sufren con la cuantizacion (bloques MLP, atencion, atencion lineal, embeddings y cabeza de salida) y menos a las que la toleran mejor, manteniendo el mismo presupuesto de tamano que una cuantizacion uniforme. Segun el autor, esto eleva la concordancia top-1 con bf16 del 75,8% al 83,3% y reduce el error KL un 52% (de 0,3863 a 0,1841) frente a un 2,5 bits estandar.

El modelo conserva la torre de vision en bf16 y el cabezal de prediccion multi-token (MTP) de Qwen3.8-27B cuantizado a 4 bits para acelerar la decodificacion. Es un pipeline image-text-to-text multimodal, con licencia Apache-2.0, y se carga con mlx-lm, mlx-vlm y LM Studio sin modificaciones.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen3.8-27B) con atencion estandar y lineal, torre de vision y cabezal MTP; cuantizacion MLX por capas (LayerFit) |
| Parametros totales | 27.781.427.952 (27,78 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 2,5 bits mixta por capa (LayerFit); torre de vision en bf16; cabezal MTP en 4 bits. Variantes del autor: 2, 2,5, 3, 4, 6 y 8 bits |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors en formato MLX (repo de 11,5 GB) |

## Arquitectura y entrenamiento

El modelo base es ConceptCountry/qwen-concept-27b, una edicion de pesos de Qwen3.8-27B que, segun la model card, razona con menos tokens. La arquitectura combina atencion estandar y lineal (los bloques de atencion lineal aparecen explicitamente entre los medidos por LayerFit), incorpora una torre de vision para entrada de imagenes y un cabezal de prediccion multi-token (MTP) que permite decodificacion especulativa con el propio modelo como draft.

Esta build no entrena nada nuevo: es una cuantizacion post-entrenamiento. LayerFit mide la degradacion de cada bloque (MLP, atencion, atencion lineal, embeddings y cabeza de salida) a bajos bits y distribuye el presupuesto de cuantizacion donde mas ayuda, con una receta de bits calculada sobre la base Qwen3.8-27B y revalidada sobre este modelo; la receta exacta esta en `layerfit-recipe.json`. No se detallan tokens de entrenamiento, composicion del dataset ni etapas de RLHF/DPO del modelo original en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento conversacional multi-turno.
- Modo de razonamiento (thinking) con etiquetas think, verificado como funcional (2/2).
- Entrada de imagenes: pipeline image-text-to-text con torre de vision en bf16.
- Generacion de codigo (prueba de codigo 3/3 superada).
- Matematicas: GSM8K-50 con thinking desactivado, 45/50.
- Tool calling / function calling: prueba superada.
- Decodificacion especulativa mediante el cabezal MTP incluido a 4 bits.
- Capacidades multilingues: no disponible (la evaluacion menciona pasajes en ingles, otros idiomas, codigo, tool calls y matematicas, sin detallar idiomas).

## Casos de uso

- Asistente local en Mac de 16 GB: el modelo cabe en 11,5 GB y deja margen para macOS y prompts largos, permitiendo un asistente conversacional privado sin conexion.
- Analisis de imagenes en local: con la torre de vision intacta en bf16, se puede describir o interpretar fotografia y capturas mediante `mlx_vlm.generate` con el flag `--image`.
- Generacion de codigo en el portatil: supera las pruebas de codigo y tool calling, adecuado para autocompletado y refactorizacion en un flujo de desarrollo sin enviar codigo a la nube.
- Razonamiento matematico asistido: 45/50 en GSM8K-50 con thinking desactivado lo hace util para resolver problemas aritmeticos paso a paso en local.
- Agentes con llamadas a herramientas: el soporte de tool calling permite integrarlo en flujos de varios pasos que consultan APIs o ejecutan funciones.
- Prototipado rapido en LM Studio: al ser formato MLX estandar, se carga directamente en LM Studio para experimentar con prompts y comparar variantes de cuantizacion (2 a 8 bits).
- Decodificacion acelerada en produccion ligera: usar el modelo como draft con `--draft-kind mtp` reduce la latencia en generacion de texto largo.

## Benchmarks y rendimiento

Datos publicados por el autor de la cuantizacion (no del modelo base):

| Prueba | Resultado |
|---|---|
| GSM8K-50 (thinking off) | 45/50 |
| Codigo | 3/3 |
| Tool call | superado |
| Thinking | 2/2 |
| Concordancia top-1 con bf16 (LayerFit 2,5 bits) | 83,3% |
| Concordancia top-1 con bf16 (2,5 bits estandar) | 75,8% |
| Error KL (LayerFit 2,5 bits) | 0,1841 |
| Error KL (2,5 bits estandar) | 0,3863 (52% superior) |

El harness de comparacion usa solo pesos de lenguaje frente a una build bf16 del modelo base, con pasajes en ingles, otros idiomas, codigo, tool calls y matematicas. Para los benchmarks del editor original, la model card remite a la ficha de ConceptCountry/qwen-concept-27b.

## Requisitos de hardware

- VRAM/memoria unificada estimada: 11,5 GB en disco; pensado para Macs de 16 GB (deja aproximadamente un 40% de margen para el sistema y el prompt).
- GPU: Apple Silicon exclusivamente (MLX). No es compatible con CUDA.
- En consumer GPU: no aplica; el formato MLX solo corre en Macs. Para 16 GB existe ademas la variante 2-bit (9,1 GB, solo texto).
- Ajuste recomendado para 16 GB: cerrar otras aplicaciones, limitar prompts a unos miles de tokens y, opcionalmente, `sudo sysctl iogpu.wired_limit_mb=12800` (se revierte al reiniciar).
- Despliegue: mlx-lm (texto), mlx-vlm (texto e imagen), LM Studio. No soporta vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible; el cabezal MTP a 4 bits esta pensado para acelerar la decodificacion mediante especulacion.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen-Concept-27B-LayerFit-MLX-2.5bit | 27,78 mil millones | no disponible | 2,5 bits mixta MLX | Apache-2.0 | Hugging Face (77 descargas) |
| Qwen-Concept-27B-LayerFit-MLX-2bit | 27,78 mil millones | no disponible | 2 bits MLX, solo texto | Apache-2.0 | Hugging Face |
| Qwen-Concept-27B-LayerFit-MLX-4bit | 27,78 mil millones | no disponible | 4 bits MLX | Apache-2.0 | Hugging Face |
| Qwen-Concept-27B-MLX-8bit | 27,78 mil millones | no disponible | 8 bits MLX | Apache-2.0 | Hugging Face |
| ConceptCountry/qwen-concept-27b (bf16) | 27,78 mil millones | no disponible | bf16 | Apache-2.0 | Hugging Face |

Las variantes del mismo autor comparten arquitectura y difieren en presupuesto de bits y requisito de memoria; el modelo base bf16 es la referencia de calidad. No se dispone de datos de benchmarks comparables con modelos de otros editores en la informacion proporcionada.

## Limitaciones y advertencias

- Cuantizacion agresiva: 2,5 bits implica perdida de calidad respecto a bf16 (83,3% de concordancia top-1, no el 100%); para tareas sensibles conviene subir a 4 bits o mas.
- En 6 bits y superiores, segun el autor, LayerFit aporta poco; el beneficio se concentra en 2-4 bits.
- El requisito de 16 GB es "stretch": exige cerrar aplicaciones y limitar la longitud del prompt; no es un ajuste holgado.
- Solo Apple Silicon: no hay ruta de despliegue en CUDA, vLLM ni llama.cpp.
- No afiliado al editor del modelo base; los benchmarks de calidad del modelo original deben consultarse en su ficha.
- Riesgo de alucinacion inherente al modelo base; no se documentan sesgos conocidos en la informacion disponible.
- Idiomas soportados y longitud de contexto no documentados; verificar antes de usarlo en produccion multilingue o con contextos largos.
- Licencia Apache-2.0 permite uso comercial, pero se debe conservar LICENSE y NOTICE; LayerFit es marca registrada de NetProjects.

## Enlaces

- Hugging Face: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-2.5bit
- Modelo base: https://huggingface.co/ConceptCountry/qwen-concept-27b
- Variante 2-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-2bit
- Variante 3-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-3bit
- Variante 4-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-LayerFit-MLX-4bit
- Variante 6-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-6bit
- Variante 8-bit: https://huggingface.co/netprojects/Qwen-Concept-27B-MLX-8bit
- Coleccion LayerFit MLX: https://huggingface.co/collections/netprojects/layerfit-mlx-builds-6b0ad24ace6f450872d036e5
- Otros modelos del autor: https://huggingface.co/netprojects
- Web del autor: https://netprojects.com
