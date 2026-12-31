# Tomoali/d1-3B-ryzen-ai-npu

## Resumen

d1-3B-ryzen-ai-npu es una implementacion no oficial de LiquidAI/d1-3B adaptada para ejecutarse en las NPU (unidades de procesamiento neuronal) de los procesadores AMD Ryzen AI. El modelo original, desarrollado por LiquidAI, es un modelo de decision multimodal (image-text-to-text) de la familia LFM2, con arquitectura `lfm2_vl` y 3.000 millones de parametros, disenado para razonamiento y toma de decisiones sobre entradas que combinan texto e imagen.

Esta build concreta, publicada por el autor Tomoali, exporta el modelo a formato ONNX y lo empaqueta con `onnxruntime` y una configuracion `genai_config.json` especifica para Ryzen AI, de modo que pueda ejecutarse en inferencia local sobre portatiles y mini-PC con NPU integrada en lugar de depender exclusivamente de GPU o CPU.

La relevancia de la ficha es, sin embargo, fundamentalmente historica: el propio autor marca la release como **OBSOLETA** a fecha de 2026-12-27 y recomienda migrar a FastFlowLM, que ofrece una implementacion independiente de d1-3B para Ryzen AI con un limite de entrada configurado de 32.768 tokens frente a los 4.096 de esta version. Ademas, la licencia LFM Open License v1.0 restringe el uso comercial a entidades con ingresos anuales inferiores a 10 millones de USD.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `lfm2_vl` (familia LFM2 de LiquidAI), multimodal image-text-to-text; codigo personalizado (`custom_code`) |
| Parametros totales | 3B (segun el identificador del modelo base LiquidAI/d1-3B) |
| Parametros activos | no disponible |
| Longitud de contexto | 4.096 tokens configurados en `genai_config.json` para esta release |
| Tipos de cuantizacion | no disponible (pesos exportados en formato ONNX; el repo ocupa 3,7 GB) |
| Idiomas soportados | japones (`ja`) e ingles (`en`) |
| Licencia | LFM Open License v1.0 (`other`), con restriccion de uso comercial para entidades con ingresos anuales >= 10 millones USD |
| Formato de pesos | ONNX (runtime `onnxruntime`, con `genai_config.json` para Ryzen AI NPU) |

## Arquitectura y entrenamiento

El modelo base es LiquidAI/d1-3B, un modelo de 3B parametros de la familia LFM2 orientado a tareas de decision y pipeline `image-text-to-text`, con soporte de codigo personalizado en el repositorio original. Esta publicacion no aporta informacion sobre el dataset de entrenamiento, el numero de tokens vistos, la composicion de los datos ni sobre si se aplicaron etapas de RLHF, DPO o aprendizaje por refuerzo. Tampoco se detallan innovaciones internas de atencion ni tecnicas de decodificacion especulativa en la informacion disponible.

Lo especifico de esta release es el empaquetado: una exportacion a ONNX (`onnxruntime`) con una configuracion (`language/genai_config.json`) pensada para ejecutar el modelo en la NPU de Ryzen AI, con un limite de entrada configurado de 4.096 tokens. El autor declara explicitamente que esta build ya no se mantiene y que la implementacion de FastFlowLM para Ryzen AI, con 32.768 tokens de entrada configurados (8 veces mas), es la opcion recomendada en todos los aspectos. El repositorio de GitHub asociado aparece archivado.

## Capacidades

- Generacion de texto e inferencia multimodal a partir de imagenes y texto (`image-text-to-text`).
- Modo conversacional multi-turno.
- Orientacion a "decision-model": el modelo base esta disenado para tareas de decision y clasificacion/razonamiento sobre entradas.
- Soporte bilingue japones e ingles.
- Ejecucion en NPU de Ryzen AI mediante ONNX Runtime, con configuracion especifica de `genai_config`.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Vision y descripcion de imagenes: si, segun la etiqueta de pipeline `image-text-to-text`.
- Modo "thinking" u otras capacidades especiales: no disponible en la informacion proporcionada.

## Casos de uso

- Clasificacion y triaje documental en local: dado que el modelo acepta imagen y texto y esta orientado a decision, puede aplicarse a la revision preliminar de documentos escaneados (tickets, formularios, facturas) en un portatil Ryzen AI sin enviar datos a la nube.
- Asistentes de escritorio con privacidad: la ejecucion en NPU permite integrar un modelo conversacional japones/ingles en aplicaciones de escritorio con datos que no abandonan el equipo, util en entornos con requisitos de cumplimiento.
- Automatizacion de atencion visual: descripcion y pregunta-respuesta sobre capturas de pantalla o imagenes de interfaz, con ventana de 4.096 tokens limitando la operacion a entradas cortas.
- Investigacion del ecosistema Ryzen AI: util como referencia tecnica para estudiar el empaquetado ONNX para NPU, aunque el autor recomienda FastFlowLM para cualquier uso real.
- Prototipos de vision por computador con requisitos de baja latencia en cliente: la NPU integrada permite inferencia sin GPU dedicada, adecuada para demos en ferias o entornos de perfil bajo.
- Inferencia offline en dispositivos aislados: despliegue sobre hardware Ryzen AI sin conectividad, con la salvedad de la restriccion de licencia para uso comercial en grandes empresas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Requiere hardware AMD Ryzen AI con NPU (la build esta especifica para el backend `ryzen-ai` de ONNX Runtime).
- El repositorio ocupa 3,7 GB, lo que fija el espacio en disco necesario para los pesos ONNX.
- No se especifica VRAM ni consumo de memoria por parte de la NPU en la informacion disponible.
- No cabe en una GPU convencional sin reexportar el modelo: esta build esta pensada para NPU, no para CUDA o ROCm.
- Opciones de despliegue: `onnxruntime` con la configuracion `genai_config.json` incluida. El autor recomienda FastFlowLM como alternativa mantenida.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Backend | Licencia | Estado |
|---|---|---|---|---|---|
| Tomoali/d1-3B-ryzen-ai-npu (esta ficha) | 3B | 4.096 tokens configurados | ONNX + Ryzen AI NPU | LFM Open License v1.0 (otros) | Obsoleto, no mantenido |
| d1-3B via FastFlowLM | 3B (mismo modelo base) | 32.768 tokens configurados | Ryzen AI NPU | LFM Open License v1.0 (otros) | Recomendado por el autor |
| LiquidAI/d1-3B (modelo base) | 3B | no disponible | transformers / otros | LFM Open License v1.0 (otros) | Modelo original |

La diferencia operativa principal que reporta el autor es el limite de entrada configurado: 4.096 tokens en esta release frente a 32.768 tokens en FastFlowLM, ocho veces mas contexto.

## Limitaciones y advertencias

- **Obsoleta:** el autor declara explicitamente que esta implementacion ya no se mantiene y que FastFlowLM es mejor en todos los aspectos. No se recomienda su uso en produccion.
- El repositorio de GitHub asociado aparece archivado.
- Contexto efectivo muy reducido: 4.096 tokens configurados, insuficientes para tareas con documentos largos o conversaciones extensas.
- Cobertura linguistica limitada a japones e ingles; el rendimiento en castellano no esta documentado.
- Riesgo de alucinacion: no hay evaluaciones publicadas que permitan acotarlo; los modelos de 3B en tareas de decision requieren verificacion humana en aplicaciones criticas.
- Licencia LFM Open License v1.0: se prohibe el uso comercial a entidades con ingresos anuales de 10 millones de USD o superiores.
- Sesgos conocidos: no disponible.
- La release depende de un backend de hardware especifico (Ryzen AI NPU); no es portable a otros aceleradores sin reexportacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Tomoali/d1-3B-ryzen-ai-npu
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Implementacion recomendada (FastFlowLM, documentacion de d1-3B): https://github.com/ROCm/FastFlowLM/blob/main/docs/docs/models/d1.md
- Repositorio archivado de esta release: https://github.com/tomhda/d1-3b-ryzen-ai-npu
- Configuracion de generacion incluida (`genai_config.json`): https://huggingface.co/Tomoali/d1-3B-ryzen-ai-npu/blob/main/language/genai_config.json
- Licencia: https://huggingface.co/Tomoali/d1-3B-ryzen-ai-npu/blob/main/LICENSE
