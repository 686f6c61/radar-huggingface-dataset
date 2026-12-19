# tahadhiab/aradegdoc-vlm-gguf

## Resumen

AraDegDoc-VLM-2B v2.0.1 (GGUF) es la version cuantizada en formato GGUF de un modelo de vision-lenguaje (VLM) de 2.000 millones de parametros, desarrollado por Taha Mohammed Mohammed Saleh Dhiab (`tahadhiab`) y construido como un LoRA sobre el modelo base `Qwen/Qwen3.5-2B`. Su proposito es la extraccion estructurada de informacion (campos en JSON) a partir de documentos arabes degradados y bilinguies arabe-ingles, un escenario de OCR y document-extraction especialmente dificil por la variabilidad de la escritura arabe y la baja calidad de los escaneos.

El modelo destaca por incorporar una calibracion de abstencion ("abstention-calibrated extraction") que reduce drasticamente la sobre-extraccion de campos: segun la model card, la tasa de alucinacion medida en el conjunto `test_paired` baja de `0.4359` en el modelo base `Qwen/Qwen3.5-2B` a `0.0141`, una reduccion de 30,9 veces. Esta orientado a inferencia offline en escritorio y Android mediante `llama.cpp`, LM Studio y Ollama, con cuantizaciones `Q4_K_M` y `Q8_0` acompanadas de un proyector multimodal (`mmproj`) en F16.

La relevancia actual radica en que ofrece una alternativa ligera y desplegable localmente para digitalizacion de documentos arabes, con licencia Apache-2.0 y pesos abiertos, sin depender de APIs en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language model basado en `Qwen/Qwen3.5-2B` con adaptador LoRA y proyector multimodal (`mmproj`) |
| Parametros totales | 2.000 millones (segun denominacion del modelo; recuento no verificado) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | `Q4_K_M` y `Q8_0` (GGUF); proyector multimodal en F16 |
| Idiomas soportados | arabe (`ar`) e ingles (`en`) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (con archivo `mmproj` separado para la torre de vision) |

## Arquitectura y entrenamiento

El modelo es un VLM de tipo image-text-to-text construido mediante un adaptador LoRA sobre `Qwen/Qwen3.5-2B`, con una torre de vision acoplada a traves de un proyector multimodal exportado como `mmproj-aradegdoc-vlm-2b-f16.gguf`. La model card no detalla la arquitectura interna del backbone (atencion, capas, dimensiones) ni el numero de tokens de entrenamiento, la composicion del dataset o si se aplicaron tecnicas de RLHF o DPO; estos datos figuran como no disponibles.

La innovacion tecnica principal es la calibracion de abstencion para extraccion estructurada: el modelo esta entrenado para abstenerse de emitir campos cuando la evidencia en la imagen es insuficiente o el documento esta degradado, en lugar de inventar valores. Esto se refleja en la metrica de sobre-extraccion del conjunto `test_paired` (`0.0141` frente a `0.4359` del modelo base). El ajuste se realizo sobre el dataset `tahadhiab/aradegdoc-bench`, orientado a documentos arabes degradados y bilinguies.

## Capacidades

- Extraccion estructurada de campos de documentos en formato JSON (document-extraction).
- OCR sobre documentos arabes degradados y bilinguies arabe-ingles.
- Comprension de imagenes de documentos (image-text-to-text) mediante la torre de vision.
- Calibracion de abstencion: evita sobre-extraer campos cuando la evidencia es insuficiente.
- Soporte multilingue limitado a arabe e ingles.
- Inferencia offline en escritorio y Android via `llama.cpp`, LM Studio y Ollama.
- Servidor compatible con API OpenAI mediante `llama-server`.
- No se documenta soporte de tool calling, function calling, agentes ni modo de razonamiento extendido.

## Casos de uso

- Digitalizacion de formularios arabes escaneados: el modelo recibe la imagen del documento y devuelve un objeto JSON con los campos extraidos, siendo adecuado por su calibracion de abstencion que evita rellenar campos ilegibles con valores inventados.
- Procesamiento de documentos bilinguies arabe-ingles en entornos administrativos: al soportar ambos idiomas, puede extraer campos de documentos mixtos sin cambiar de modelo.
- Inferencia offline en escritorio: con la cuantizacion `Q4_K_M` (1,197 GiB) y el proyector `mmproj` F16 (0,622 GiB), puede ejecutarse en equipos sin GPU dedicada mediante `llama.cpp` o LM Studio.
- Despliegue en Android o dispositivos de borde: el tamano reducido de los GGUF permite ejecutar la extraccion localmente sin conexion a la nube, util en contextos con conectividad limitada.
- Pipeline de ingesta documental con API compatible OpenAI: usando `llama-server` en el puerto 8080, puede integrarse en flujos existentes que esperan una API estilo OpenAI.
- Validacion de calidad documental: la metrica de abstencion permite marcar automaticamente documentos que requieren revision humana cuando el modelo no emite campos con confianza suficiente.
- Prototipado rapido con demo publica: el Space `tahadhiab/aradegdoc-demo` permite evaluar la extraccion antes de desplegar localmente.

## Benchmarks y rendimiento

La model card solo reporta una metrica comparativa de sobre-extraccion (alucinacion) en el conjunto `test_paired`:

| Metrica | AraDegDoc-VLM-2B | Qwen/Qwen3.5-2B (base) |
|---|---|---|
| Tasa de sobre-extraccion (`test_paired`) | 0.0141 | 0.4359 |
| Reduccion relativa | 30,9x menor | referencia |

No se han publicado resultados de benchmarks adicionales (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2 GiB para `Q4_K_M` y 1,9 GiB para `Q8_0`, mas 0,62 GiB del proyector multimodal en F16 (en torno a 1,8-2,5 GiB en total segun cuantizacion y overhead).
- GPU recomendadas: no se especifican; por tamano, cualquier GPU consumer con 4 GB o mas de VRAM es suficiente.
- Cabe en GPU consumer: si, incluidas GTX 1650, RTX 3050, RTX 4060 y superiores; tambien en CPU.
- Opciones de despliegue: `llama-mtmd-cli` (CLI multimodal), `llama-server` (API compatible OpenAI), LM Studio (recomendado para multimodal), Ollama (con caveat de compatibilidad de `mmproj` segun version).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AraDegDoc-VLM-2B (GGUF) | 2B | no disponible | OCR y extraccion JSON en arabe/ingles | Apache-2.0 | GGUF en HF, demo en Space |
| Qwen/Qwen3.5-2B (base) | 2B | no disponible | VLM generalista | no disponible en la informacion | HF |
| Otros VLM de 2B para OCR | no disponible | no disponible | no disponible | no disponible | no disponible |

La comparativa directa con el modelo base `Qwen/Qwen3.5-2B` muestra la mejora en calibracion de abstencion (0.0141 frente a 0.4359 en `test_paired`). No se dispone de datos de otros modelos comparables en la informacion proporcionada.

## Limitaciones y advertencias

- El recuento de parametros de 2B proviene de la denominacion del modelo y no ha sido verificado; no debe inferirse VRAM exacta a partir de el.
- La model card no documenta sesgos conocidos, aunque al estar especializado en arabe e ingles su cobertura linguistica es limitada a esos dos idiomas.
- Riesgo de alucinacion reducido pero no nulo: la metrica de sobre-extraccion es 0.0141, no cero; conviene validar en produccion.
- La compatibilidad de Ollama con `mmproj` depende de la version; se recomienda `llama-server`, `llama-mtmd-cli` o LM Studio para soporte multimodal garantizado.
- No se documentan datos de entrenamiento, contexto maximo ni tecnicas de alineacion (RLHF/DPO), lo que dificulta evaluar su robustez fuera del dominio de documentos arabes.
- Licencia Apache-2.0 permite uso comercial, pero el modelo base `Qwen/Qwen3.5-2B` tiene su propia licencia que debe verificarse por separado.
- El modelo esta orientado a extraccion de documentos; su rendimiento en tareas generales de vision o razonamiento no esta documentado.

## Enlaces

- Modelo GGUF en Hugging Face: https://huggingface.co/tahadhiab/aradegdoc-vlm-gguf
- Modelo base LoRA: https://huggingface.co/tahadhiab/aradegdoc-vlm
- Dataset de benchmark: https://huggingface.co/datasets/tahadhiab/aradegdoc-bench
- Demo en vivo (Space): https://huggingface.co/spaces/tahadhiab/aradegdoc-demo
- GitHub y evaluacion congelada: https://github.com/tahadeab-ai/aradegdoc-bench
- Registro OTA centralizado: https://github.com/tahadeab-ai/edge-modelops-registry
- Perfil GitHub del autor: https://github.com/tahadeab-ai
- Perfil LinkedIn del autor: https://www.linkedin.com/in/taha-dhiab
- Perfil Kaggle del autor: https://www.kaggle.com/tahadhiab
