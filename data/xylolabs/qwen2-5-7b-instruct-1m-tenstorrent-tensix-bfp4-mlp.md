# Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP

## Resumen

Este repositorio contiene una cuantizacion del modelo Qwen2.5-7B-Instruct-1M, desarrollada por Xylolabs, especificamente empaquetada y optimizada para su ejecucion en las NPU Tensix de Tenstorrent. Se trata de una variante cuantizada del modelo base de Qwen, que conserva la ventana de contexto extendida de hasta 1 millon de tokens que caracteriza a la version 1M de la familia Qwen2.5. El objetivo es permitir el despliegue eficiente de un modelo de 7.600 millones de parametros en hardware de aceleracion especifico, reduciendo el espacio de almacenamiento y los requisitos de memoria mediante formatos de coma flotante en bloque (block floating point).

La innovacion principal reside en el uso de los formatos bfloat4_b y bfloat8_b propios de Tenstorrent, aplicados de forma selectiva: en la variante BFP4 se cuantiza a 4 bits el bloque MLP mientras la atencion permanece en 8 bits, y en la variante BFP8 tanto atencion como MLP usan 8 bits, manteniendo el resto de componentes en bf16. El repositorio incluye dos carpetas independientes, una por formato, con tamanos empaquetados de 6,262 GB (BFP4) y 9,114 GB (BFP8), lo que supone una reduccion significativa frente a los aproximadamente 15 GB de pesos en bf16.

El modelo es relevante para desarrolladores e investigadores que trabajen con hardware de Tenstorrent y necesiten ejecutar un modelo instructivo con contexto muy largo sin recurrir a GPUs de gran memoria. La licencia Apache 2.0 del modelo base se mantiene, lo que facilita su uso comercial, aunque el modelo esta etiquetado unicamente para ingles en la metadata de Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5), cuantizado en formatos block floating point para Tensix |
| Parametros totales | 7.615.616.512 (7,6 B) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 1.000.000 tokens (heredado del modelo base Qwen2.5-7B-Instruct-1M) |
| Tipos de cuantizacion | BFP4 (MLP bfloat4_b, atencion bfloat8_b, resto bf16); BFP8 (atencion y MLP bfloat8_b, resto bf16) |
| Idiomas soportados | Ingles (segun metadata; el modelo base Qwen2.5 es multilingue, pero la model card solo declara en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors, con packing especifico para ttnn (TILE_LAYOUT, DRAM_MEMORY_CONFIG) |

## Arquitectura y entrenamiento

El modelo base Qwen2.5-7B-Instruct-1M es un transformer decoder-only denso de 7.600 millones de parametros, entrenado por el equipo Qwen y ajustado con instrucciones. La version 1M extiende la ventana de contexto hasta 1 millon de tokens mediante tecnicas de entrenamiento con contexto largo descritas en el informe tecnico Qwen2.5-1M (arXiv:2501.15383). No se dispone en la informacion proporcionada de detalles sobre el numero exacto de tokens de entrenamiento, la composicion del dataset ni las etapas de RLHF o DPO aplicadas al modelo base.

La contribucion de Xylolabs consiste en la cuantizacion post-entrenamiento a formatos block floating point de Tenstorrent. Segun la model card, la variante BFP4 alcanza una divergencia KL media de 0,03451 respecto a bf16, mientras que BFP8 la reduce a 0,00154; ambas metricas se calculan sobre 16.184 posiciones de texto en ingles y coreano (WikiText-2 test y Wikipedia en coreano). El repositorio incluye scripts (`pack_tensix.py` y `verify_grid.py`) para empaquetar las matrices en tensores ttnn con el layout TILE y verificar la ida y vuelta de los valores empaquetados. No se documenta en la informacion disponible si hubo entrenamiento adicional, destilacion o calibracion especifica mas alla del proceso de cuantizacion.

## Capacidades

- Generacion de texto instructivo y conversacional en ingles, heredada del modelo base Qwen2.5-7B-Instruct.
- Razonamiento de multiples pasos y respuesta a instrucciones complejas.
- Generacion de codigo y matematicas, capacidades propias de la familia Qwen2.5-Instruct.
- Procesamiento de contextos muy largos de hasta 1 millon de tokens, adecuado para documentos extensos y conversaciones de muchos turnos.
- Soporte de plantillas de chat mediante `apply_chat_template` del tokenizer de Qwen.
- No se documenta en la informacion disponible soporte explicito de tool calling, function calling, agentes, vision, audio ni modo de razonamiento con etiquetas think para esta variante cuantizada.
- Capacidades multilingues: la metadata declara solo ingles, aunque el modelo base es multilingue; la evaluacion KL incluye texto en coreano.

## Casos de uso

- Analisis de documentos largos en hardware Tenstorrent: el modelo puede procesar contratos, informes o libros completos de hasta 1 millon de tokens en una sola pasada, aprovechando la ventana extendida del modelo base y el reducido espacio de memoria de la variante BFP4.
- Despliegue en entornos con NPU Tensix: equipos que ya dispongan de aceleradores Tenstorrent pueden ejecutar un modelo instructivo de 7,6 B sin depender de GPUs, usando la carpeta BFP4 para minimizar el uso de DRAM.
- Asistentes conversacionales de dominio especifico: con contexto largo se pueden mantener historiales extensos de atencion al cliente o soporte tecnico sin truncar informacion, usando la variante BFP8 cuando la fidelidad respecto a bf16 sea prioritaria.
- Generacion asistida de codigo en pipelines internos: el modelo puede integrarse en herramientas de desarrollo para autocompletar, explicar o refactorizar codigo, siempre que el flujo de trabajo se ejecute sobre hardware Tensix compatible.
- Investigacion en cuantizacion: los scripts de packing y verificacion permiten estudiar el impacto de BFP4 y BFP8 en la calidad del modelo, comparando la divergencia KL publicada con otros esquemas de cuantizacion.
- Prototipado de aplicaciones de contexto largo en ingles: resumen de corpus extensos, busqueda semantica sobre documentos largos o generacion de respuestas basadas en multiples fuentes, con la ventaja de un footprint de 6,262 GB en BFP4.
- Evaluacion comparativa de hardware: sirve como banco de pruebas para medir latencia y throughput de un modelo de 7,6 B en NPU Tensix frente a despliegues en GPU.

## Benchmarks y rendimiento

| Metrica | BFP4 | BFP8 |
|---|---|---|
| Tamano empaquetado (GB) | 6,262 | 9,114 |
| Divergencia KL media vs bf16 | 0,03451 | 0,00154 |
| Posiciones evaluadas para KL | 16.184 (WikiText-2 test y Wikipedia en coreano) | 16.184 (WikiText-2 test y Wikipedia en coreano) |

No se han publicado resultados de benchmarks de tareas (MMLU, HumanEval, GSM8K, etc.) en la informacion disponible. La model card remite a un archivo BENCHMARKS.md del repositorio para la comparacion completa, pero su contenido no se incluye en la informacion proporcionada.

## Requisitos de hardware

- Hardware objetivo: NPU Tensix de Tenstorrent, con soporte de las librerias tt-metal, ttnn y tt-forge.
- VRAM/memoria: la variante BFP4 ocupa 6,262 GB empaquetada y la BFP8 9,114 GB; a esto hay que anadir la memoria para el estado de inferencia y el contexto, que crece con la longitud de secuencia y puede ser muy elevada con contextos cercanos a 1 millon de tokens.
- GPU: no es el destino principal; el modelo esta empaquetado para Tensix. La model card muestra un ejemplo de carga con transformers y `device_map="auto"`, pero no se especifican GPUs recomendadas ni se garantiza un rendimiento optimo fuera de Tensix.
- Consumer GPU: no se documenta compatibilidad ni rendimiento en GPUs de consumo como RTX 4090; el formato de pesos esta pensado para ttnn.
- Opciones de despliegue: ttnn (con `ttnn.as_tensor`, TILE_LAYOUT y DRAM_MEMORY_CONFIG), scripts `pack_tensix.py` y `verify_grid.py` incluidos en el repositorio, y carga mediante transformers para inspeccion o uso fuera de Tensix.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP | 7,6 B | 1 M tokens | BFP4/BFP8 para Tensix | Apache 2.0 | Hugging Face (172 descargas) |
| Qwen/Qwen2.5-7B-Instruct-1M (base) | 7,6 B | 1 M tokens | bf16 | Apache 2.0 | Hugging Face |
| Qwen/Qwen2.5-7B-Instruct | 7,6 B | 32.768 tokens (tipico de la familia 2.5) | bf16 y cuantizaciones de la comunidad | Apache 2.0 | Hugging Face |

No se dispone de datos de rendimiento en tareas que permitan comparar la calidad de esta variante cuantizada con las alternativas mas alla de la divergencia KL frente a bf16. La comparativa se limita, por tanto, a parametros, contexto, licencia y formato.

## Limitaciones y advertencias

- La cuantizacion BFP4 introduce una divergencia KL media de 0,03451 frente a bf16, sensiblemente mayor que la de BFP8 (0,00154); para tareas sensibles a la fidelidad conviene usar la variante BFP8.
- El modelo esta empaquetado para Tensix; su uso fuera de ese hardware no esta optimizado y puede requerir conversion o rendir de forma deficiente.
- La metadata declara solo ingles como idioma soportado, aunque el modelo base es multilingue y la evaluacion KL incluye coreano; el rendimiento en otros idiomas no esta garantizado.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, vision o modo de razonamiento; no deben asumirse para esta variante.
- Riesgo de alucinacion inherente a los modelos de lenguaje de 7,6 B, no mitigado especificamente en esta cuantizacion.
- El contexto de 1 millon de tokens implica un coste de memoria y computo muy elevado; en la practica, la longitud efectiva dependera de la memoria disponible en el dispositivo Tensix.
- La licencia Apache 2.0 permite uso comercial, pero se recomienda revisar el archivo NOTICE del repositorio para conocer los cambios introducidos respecto al modelo base.
- Sesgos conocidos del modelo base Qwen2.5 no documentados en la informacion proporcionada; se recomienda evaluar antes de desplegar en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen2.5-7B-Instruct-1M-Tenstorrent-Tensix-BFP4-MLP
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct-1M
- Repositorio de codigo tensix-bfp-gptq: https://github.com/XylolabsInc/tensix-bfp-gptq
- Documentacion de Tenstorrent: https://docs.tenstorrent.com
- Blog Qwen2.5-1M: https://qwenlm.github.io/blog/qwen2.5-1m/
- Informe tecnico Qwen2.5-1M: https://arxiv.org/abs/2501.15383
