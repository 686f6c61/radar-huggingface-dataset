# qualcomm/SmolLM2-1.7B-Instruct

## Resumen

SmolLM2-1.7B-Instruct es la variante instruction-tuned del modelo SmolLM2 desarrollado por Hugging Face, empaquetada y optimizada por Qualcomm para inferencia en dispositivo (on-device) sobre plataformas Snapdragon. El modelo original es un transformer decoder-only de 1.700 millones de parametros, entrenado para tareas conversacionales y de seguimiento de instrucciones, y esta publicado bajo licencia Apache 2.0.

Este repositorio concreto no contiene los pesos en formato PyTorch estandar, sino artefactos pre-exportados y compilados con Qualcomm AI Hub Workbench (QAIRT 2.50) para su despliegue mediante los runtimes Genie y GenieX en chipsets moviles y de PC. La cuantizacion aplicada es w4a16 (pesos a 4 bits, activaciones a 16 bits), orientada a reducir el consumo de memoria y energia en NPU/CPU de Qualcomm.

Su relevancia actual radica en que permite ejecutar un LLM de 1,7B parametros de forma local en telefonos y portatiles con Snapdragon, sin depender de la nube, con las ventajas de privacidad y latencia que ello implica. Es, por tanto, una pieza de infraestructura de despliegue mas que un modelo nuevo: la innovacion esta en el proceso de exportacion y compilacion para hardware especifico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (SmolLM2) |
| Parametros totales | 1.700 millones (1,7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | w4a16 (pesos 4 bits, activaciones 16 bits) en los artefactos pre-exportados |
| Idiomas soportados | no disponible en la informacion proporcionada |
| Licencia | Apache 2.0 |
| Formato de pesos | Artefactos compilados para Genie / GenieX (QAIRT 2.50); no safetensors ni GGUF en este repositorio |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de SmolLM2-1.7B-Instruct de Hugging Face: un transformer decoder-only denso de 1,7B parametros, ajustado por instrucciones sobre el modelo base SmolLM2. La model card de este repositorio no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO; esos datos corresponden a la model card original de Hugging Face, no incluida aqui.

La contribucion tecnica de este repositorio es el pipeline de exportacion: Qualcomm AI Hub Models compila el grafo del modelo, aplica cuantizacion w4a16 y genera binarios especificos por chipset y runtime (Genie y GenieX). Se ofrece tanto la descarga de artefactos precompilados para chipsets concretos como la posibilidad de reexportar con pesos personalizados, formas de entrada a medida y configuraciones de dispositivo y runtime propias mediante la libreria de Python de AI Hub Models.

## Capacidades

- Generacion de texto conversacional y seguimiento de instrucciones (variante Instruct).
- Razonamiento basico y respuesta a preguntas en formato multi-turno.
- Generacion de codigo y tareas de transformacion de texto, dentro de las limitaciones de un modelo de 1,7B.
- Inferencia local en dispositivo sobre chipsets Snapdragon, sin conexion a la nube.
- Despliegue mediante los runtimes Genie y GenieX (este ultimo con soporte QAIRT).
- Soporte de tool calling, agentes o modo thinking: no disponible en la informacion proporcionada.
- Capacidades multimodales (vision, audio): no disponibles; el pipeline declarado es text-generation.

## Casos de uso

- Asistentes conversacionales offline en aplicaciones moviles: el modelo se integra mediante GenieX en telefonos con Snapdragon 8 Elite, permitiendo respuestas locales sin enviar datos del usuario a servidores externos.
- Autocompletado y redaccion asistida en teclados y apps de productividad: la cuantizacion w4a16 reduce el consumo de memoria lo suficiente para convivir con el resto de procesos del sistema en un dispositivo movil.
- Clasificacion y resumen de texto en el borde (edge): suitable para procesar notas, correos o mensajes localmente en portatiles Snapdragon X Elite, preservando la privacidad del contenido.
- Prototipado de funciones de IA generativa en PC con Windows on Snapdragon: el desarrollador puede descargar el artefacto GenieX precompilado y validar la experiencia de usuario antes de invertir en infraestructura cloud.
- Filtrado y moderacion de contenido en dispositivo: un modelo pequeno y rapido puede preclasificar texto en el propio terminal y reducir el trafico hacia servicios centrales.
- Demos y evaluaciones de hardware: Qualcomm AI Hub permite perfilar el modelo en dispositivos alojados para medir latencia y throughput antes de comprometerse con un chipset objetivo.
- Fine-tuning y reexportacion: equipos con un checkpoint ajustado pueden usar la libreria de AI Hub Models para compilar su propia variante con formas de entrada y configuracion de dispositivo personalizadas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la pagina de Qualcomm AI Hub para consultar metricas de rendimiento por dispositivo, pero no incluye cifras concretas en el texto proporcionado.

## Requisitos de hardware

- VRAM/memoria estimada: con cuantizacion w4a16, los pesos de un modelo de 1,7B ocupan del orden de 1 GB o menos; el consumo real depende del runtime y de la longitud de contexto, dato no disponible.
- Chipsets soportados en los artefactos precompilados: Snapdragon 8 Elite Gen 5 for Galaxy, Snapdragon 8 Elite for Galaxy, Snapdragon X2 Elite, Snapdragon X Elite, Qualcomm Dragonwing IQ-8275, Qualcomm SA8775P y Qualcomm Dragonwing IQ-9075.
- GPU de escritorio (A100, H100, RTX 4090): no aplica a estos artefactos; estan pensados para NPU/CPU de Qualcomm. Para ejecutar el modelo original en GPU convencional habria que usar el repositorio de Hugging Face con formatos estandar.
- Despliegue: GenieX (recomendado), Genie (soporte previsto para deprecarse), Qualcomm AI Hub Workbench y la libreria ai-hub-models para exportacion personalizada.
- Latencia y throughput: no disponibles en la informacion proporcionada; se remite a la pagina de AI Hub del modelo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque de despliegue |
|---|---|---|---|---|
| SmolLM2-1.7B-Instruct (Qualcomm) | 1,7B | no disponible | Apache 2.0 | On-device Snapdragon, w4a16, Genie/GenieX |
| SmolLM2-1.7B-Instruct (Hugging Face) | 1,7B | no disponible | Apache 2.0 | Pesos PyTorch/safetensors, GPU y CPU genericas |
| Otros modelos pequenos comparables | no disponible | no disponible | no disponible | no disponible |

La comparacion relevante es contra el checkpoint original de Hugging Face: mismos parametros y licencia, pero distinto formato y objetivo de hardware. No se dispone de datos de benchmarks para comparar rendimiento numerico entre ambos.

## Limitaciones y advertencias

- Modelo de 1,7B parametros: capacidad de razonamiento y conocimiento factual limitada en comparacion con modelos de mayor tamano; riesgo de alucinacion en preguntas abiertas o especializadas.
- Sesgos: no se documentan en la informacion proporcionada; cabe esperar los sesgos heredados de los datos de entrenamiento del modelo original.
- Idiomas: no se especifican los idiomas soportados en este repositorio.
- Contexto: la longitud de contexto no se indica en la model card de Qualcomm; debe consultarse la del modelo original antes de disenar aplicaciones con entradas largas.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar los terminos del modelo original y de los runtimes de Qualcomm (Genie/GenieX) por separado.
- Genie tiene soporte previsto para deprecarse; las integraciones nuevas deberian usar GenieX.
- Los artefactos estan atados a chipsets y versiones de SDK concretos (QAIRT 2.50); cambios de firmware o de SDK pueden requerir reexportacion.
- No hay datos publicados de benchmarks ni de latencia en este repositorio, lo que dificulta estimar el rendimiento antes de probar en dispositivo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/qualcomm/SmolLM2-1.7B-Instruct
- Modelo original: https://huggingface.co/HuggingFaceTB/SmolLM2-1.7B-Instruct
- Pagina del modelo en Qualcomm AI Hub: https://aihub.qualcomm.com/models/smollm2_1_7b_it
- Libreria AI Hub Models (GitHub): https://github.com/qualcomm/ai-hub-models/blob/v0.66.0/src/qai_hub_models/models/smollm2_1_7b_it
- Quickstart de GenieX: https://geniex.aihub.qualcomm.com/en/get-started/quickstart
- Tutorial LLM-on-Genie: https://github.com/qualcomm/ai-hub-apps/tree/main/tutorials/llm_on_genie
- Qualcomm AI Hub Workbench: https://workbench.aihub.qualcomm.com
- Paper de referencia (arxiv:2502.02737): https://arxiv.org/abs/2502.02737
- Sitio corporativo de Qualcomm: https://www.qualcomm.com/
