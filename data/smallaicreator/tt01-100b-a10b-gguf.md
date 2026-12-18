# SmallAICreator/TT01-100B-A10B-GGUF

## Resumen

TT01-100B-A10B es un modelo de lenguaje de tipo mixture-of-experts (MoE) desarrollado por UltraLabs (bajo el usuario SmallAICreator) y publicado en formato GGUF para llama.cpp. Se construye a partir de Qwen3.5-122B-A10B mediante GRAFT, un metodo de seleccion de expertos de UltraLabs que reduce la red de 256 a 208 expertos por capa, seguido de un proceso de "healing" contra el modelo original y un ajuste fino conversacional corto. El resultado conserva aproximadamente el 82 % de los parametros del original (100B frente a 122B) manteniendo los mismos ~10B parametros activos por token.

La relevancia de este modelo radica en su eficiencia de despliegue: al reducir el numero de expertos y publicarse en cuantizaciones agresivas (hasta IQ2_XXS de 28,5 GB), permite ejecutar un modelo de escala 100B en hardware de consumo o en configuraciones multi-GPU economicas, como dos Tesla T4 de 16 GB, con un rendimiento de ~21,5 tokens/s. La model card reporta que la version IQ2_XXS obtiene 88,1 en MMLU-285, frente a 82,5 de la cuantizacion equivalente sin podar del modelo base y 89,1 del original a precision completa.

El modelo esta orientado a generacion de texto en ingles, soporta modo de razonamiento híbrido (etiquetas think) y tool calling con el formato de Qwen3.5. Se distribuye bajo licencia Apache-2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (derivada de Qwen3.5-122B-A10B, podada con GRAFT a 208/256 expertos por capa) |
| Parametros totales | ~100B |
| Parametros activos | ~10B por token |
| Longitud de contexto | No disponible en la informacion proporcionada (el ejemplo de llama-server usa -c 16384) |
| Tipos de cuantizacion | Q4_K_M, IQ4_XS, Q3_K_M, IQ3_XXS, IQ2_M, IQ2_XXS (GGUF divididos) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (split GGUFs para llama.cpp) |

## Arquitectura y entrenamiento

TT01-100B-A10B parte de Qwen3.5-122B-A10B, un transformer MoE con 256 expertos por capa y ~10B parametros activos. UltraLabs aplica GRAFT, un metodo de seleccion de expertos que elimina 48 de los 256 expertos por capa (208 restantes), reduciendo el total de parametros de 122B a ~100B sin alterar el numero de parametros activos por token. Posteriormente, el modelo podado se somete a un proceso de "healing" contra el modelo original para recuperar capacidad, seguido de un ajuste fino conversacional corto.

Los datos de healing y del ajuste fino incluyen conjuntos abiertos: NVIDIA Nemotron-Post-Training-Dataset-v1, Nemotron-Agentic-v1, Nemotron-SWE-v1, Nemotron-Instruction-Following-Chat-v1 y OpenCodeInstruct (CC-BY-4.0, © NVIDIA), ademas de FineWeb-Edu, FineWeb-2, FineMath, SmolTalk, Wikipedia, Common Pile, Stack-Edu, Toucan-1.5M, NuminaMath-CoT, OpenAssistant oasst2, CodeFeedback y chats propios de UltraLabs. No se especifica el numero total de tokens de entrenamiento ni si se emplearon tecnicas de RLHF o DPO.

Una innovacion destacable es la preservacion de precision: en todos los archivos GGUF, los pesos de atencion, router y expertos compartidos se mantienen a mayor precision (Q8_0, o Q5_0 en los dos archivos de 2 bits), mientras que los pesos de expertos usan cuantizaciones imatrix de mradermacher del modelo base. La model card reporta que la cuantizacion IQ2_XXS iguala el rendimiento del setup de entrenamiento (expertos en 4 bits, resto en 16 bits) en MMLU-285 (88,1 en ambos casos).

## Capacidades

- Generacion de texto en ingles con modo de razonamiento híbrido: piensa por defecto y permite desactivar el razonamiento mediante `enable_thinking: false` en el chat template.
- Tool calling / function calling con el mismo formato que Qwen3.5.
- Razonamiento multi-paso y soporte para agentes (los datos de entrenamiento incluyen Nemotron-Agentic-v1 y Nemotron-SWE-v1).
- Generacion de codigo y tareas de ingenieria de software (Stack-Edu, OpenCodeInstruct, CodeFeedback).
- Matematicas y razonamiento cuantitativo (FineMath, NuminaMath-CoT).
- Capacidad conversacional multi-turno con identidad definida en el chat template ("You are TT01, an AI assistant made by UltraLabs").
- Solo texto: no incluye proyector de vision.

## Casos de uso

- Asistente conversacional en produccion: el modelo gestiona dialogos multi-turno con modo de razonamiento activable o desactivable segun la tarea, y su ventana de contexto configurable (el ejemplo oficial usa 16384 tokens) permite mantener historial extenso en atencion al cliente.
- Agentes autonomos con tool calling: al compartir el formato de function calling de Qwen3.5, puede integrarse en frameworks de agentes que ya soporten ese esquema, ejecutando cadenas de llamadas a herramientas para automatizacion de tareas.
- Generacion y revision de codigo en pipelines de CI/CD: los datos de entrenamiento incluyen Stack-Edu, OpenCodeInstruct y CodeFeedback; el modelo puede usarse para sugerencias de codigo, generacion de tests o revision automatizada en entornos con presupuesto de GPU limitado.
- Despliegue en hardware economico: la cuantizacion IQ2_XXS (28,5 GB) cabe en 2x Tesla T4 de 16 GB con ~21,5 tokens/s, lo que habilita servir un modelo de 100B en infraestructura de bajo coste o entornos de investigacion con GPUs antiguas.
- Razonamiento matematico asistido: con el modo thinking activado, el modelo aborda problemas de varios pasos; los datos de FineMath y NuminaMath-CoT respaldan este uso.
- Evaluacion de tecnicas de poda y cuantizacion: como caso de investigacion, TT01 sirve para estudiar el impacto de GRAFT y de cuantizaciones de 2 bits frente al modelo base sin podar (88,1 vs. 82,5 en MMLU-285).
- Prototipado local en estaciones de trabajo de 64 GB: las cuantizaciones Q3_K_M (50,9 GB) e IQ4_XS (56,1 GB) permiten ejecutar el modelo completo en RAM/VRAM de 64 GB para tareas de generacion de texto en ingles.

## Benchmarks y rendimiento

MMLU-285 (primeras 5 preguntas de cada una de las 57 materias de MMLU, zero-shot, thinking off):

| Modelo | MMLU-285 |
|---|---|
| Qwen3.5-122B-A10B (original, precision completa) | 89,1 |
| TT01-100B-A10B (setup de entrenamiento: expertos 4 bits, resto 16 bits) | 88,1 |
| TT01-100B-A10B IQ2_XXS (este repo) | 88,1 |
| Qwen3.5-122B-A10B i1-IQ2_XXS (misma cuantizacion 2 bits, sin podar) | 82,5 |

Rendimiento de generacion: ~21,5 tokens/s en 2x Tesla T4 (Kaggle gratuito) con IQ2_XXS y el modelo completo en las GPUs.

No se han publicado otros resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM/RAM estimada segun cuantizacion (tamanos de archivo reportados en la model card):
  - Q4_K_M: 63,1 GB (64 GB+ de RAM/VRAM, mejor calidad).
  - IQ4_XS: 56,1 GB (maquinas de 64 GB).
  - Q3_K_M: 50,9 GB (maquinas de 64 GB).
  - IQ3_XXS: 41,9 GB (maquinas de 48 GB).
  - IQ2_M: 34,5 GB (2x 24 GB GPUs o 48 GB de RAM).
  - IQ2_XXS: 28,5 GB (2x 16 GB GPUs, p. ej. 2x T4).
- GPUs recomendadas: no se especifican modelos concretos mas alla de 2x Tesla T4 para IQ2_XXS; por tamano, las cuantizaciones de 2 bits caben en configuraciones de 2x 16-24 GB y las de 3-4 bits requieren 48-64 GB.
- Cabe en GPU de consumo: si, con cuantizaciones de 2 bits en configuraciones multi-GPU (2x 16 GB) o en GPUs de 24 GB combinadas; las cuantizaciones de mayor calidad requieren 48-64 GB.
- Opciones de despliegue: llama.cpp / llama-server (requiere build con soporte Qwen3.5 MoE, `qwen35moe`). Los archivos son split GGUFs: hay que descargar la carpeta completa de la cuantizacion y apuntar llama.cpp al archivo `-00001-of-0000N.gguf`.
- Latencia y throughput: ~21,5 tokens/s de generacion en 2x Tesla T4 con IQ2_XXS. No se reportan otras cifras.
- Parametros de muestreo sugeridos en el ejemplo oficial: `--temp 0.7 --top-p 0.8 --top-k 20`, `-c 16384`, `-fa on`, `--jinja`.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | MMLU-285 | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| TT01-100B-A10B (este) | ~100B totales, ~10B activos | No disponible | 88,1 (IQ2_XXS) | Apache-2.0 | GGUF en HF |
| Qwen3.5-122B-A10B (base) | 122B totales, ~10B activos | No disponible | 89,1 (precision completa) / 82,5 (i1-IQ2_XXS) | Apache-2.0 | HF |
| Qwen3.5-122B-A10B i1-IQ2_XXS (mradermacher) | 122B totales, ~10B activos | No disponible | 82,5 | Apache-2.0 | GGUF en HF |

No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La identidad "TT01 / UltraLabs" proviene del chat template, no del entrenamiento: el ajuste fino conversacional fue corto. Si se reemplaza el chat template, el modelo puede presentarse como su modelo base.
- Los archivos de 2 bits son notablemente mas debiles en idiomas poco comunes (la model card cita el hebreo como ejemplo); para esos casos se recomienda Q3_K_M o superior.
- Con el razonamiento desactivado, las respuestas comienzan con un bloque de etiquetas think vacio, igual que en Qwen3.5; la mayoria de aplicaciones de chat lo ocultan.
- El modelo es solo de texto: no incluye proyector de vision.
- El soporte de idiomas declarado es unicamente ingles.
- Requiere una build de llama.cpp con soporte `qwen35moe`; versiones antiguas no podran cargar el modelo.
- Los archivos son split GGUFs: descargar un unico archivo produce errores de carga.
- La cuantizacion IQ2_XXS reduce la calidad en tareas fuera del ingles y en dominios poco representados; para produccion en ingles se recomienda valorar Q3_K_M o IQ4_XS si el hardware lo permite.
- Riesgo de alucinacion: no se reportan evaluaciones especificas de factualidad o tasas de alucinacion en la informacion disponible.
- Sesgos conocidos: no se documentan sesgos especificos en la model card.
- Uso comercial: la licencia Apache-2.0 lo permite, pero conviene verificar las licencias de los datasets de entrenamiento citados (algunos con atribucion CC-BY-4.0 a NVIDIA).

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/SmallAICreator/TT01-100B-A10B-GGUF
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-122B-A10B
- Cuantizaciones imatrix de referencia: https://huggingface.co/mradermacher/Qwen3.5-122B-A10B-i1-GGUF
- Perfil del autor: https://huggingface.co/SmallAICreator
