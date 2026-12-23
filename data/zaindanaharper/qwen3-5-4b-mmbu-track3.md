# zaindanaharper/qwen3.5-4b-mmbu-track3

## Resumen

`zaindanaharper/qwen3.5-4b-mmbu-track3` es un checkpoint de investigacion de tipo vision-lenguaje (image-text-to-text) derivado de `Qwen/Qwen3.5-4B` mediante ajuste fino con LoRA fusionado, publicado por Zain Dana Harper como envio a la Track 3 (Domain Adaptation and Efficient Inference) del Massive Multimodal Biomedical Understanding (MMBU) Challenge. El modelo responde preguntas visuales abiertas sobre imagenes biomedicas en el formato JSON del reto (Pass 1) y predice de forma independiente campos de metadatos de imagen biomedica (Pass 2).

El checkpoint tiene 4.539.265.536 parametros (4,54 mil millones) distribuidos en 723 tensores `bfloat16` en formato safetensors, sin codigo personalizado (`trust_remote_code=False`) y con el codificador visual congelado durante el ajuste. Se distribuye con licencia `cc-by-sa-4.0` (heredada de cuatro fuentes biomedicas con terminos CC BY-SA) junto con la licencia `Apache-2.0` del modelo base.

Su relevancia es acotada pero clara: es un ejemplo de adaptacion de dominio eficiente (LoRA de rango 16 sobre el merger multimodal y el modelo de lenguaje) con un firewall de contaminacion verificado por SHA-256 y dHash perceptual de 64 bits contra las 3.103 imagenes publicas de desarrollo del reto. No es un modelo para uso clinico ni para produccion general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-lenguaje multimodal basada en Qwen3.5-4B (transformer con merger multimodal); codificador visual congelado durante el ajuste |
| Parametros totales | 4.539.265.536 (723 tensores `bfloat16`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (checkpoint publicado en `bfloat16`; no se documentan versiones GGUF/AWQ/GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | `cc-by-sa-4.0` (adaptacion) junto con `Apache-2.0` del modelo base incluida en `LICENSE` |
| Formato de pesos | Safetensors (`bfloat16`), 18,2 GB de tamano de repositorio |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen3.5-4B` sin modificar y aplica un ajuste fino con LoRA de rango 16 fusionado sobre el merger multimodal y el modelo de lenguaje, manteniendo congelados los bloques del codificador visual. El resultado es un unico checkpoint extremo a extremo de vision-lenguaje, sin tensores de multi-token prediction (0 tensores MTP) y sin codigo personalizado, lo que permite cargarlo con `AutoModelForImageTextToText` y `AutoProcessor` de `transformers` con `trust_remote_code=False`.

Los datos de entrenamiento proceden de 66 fuentes publicas curadas de imagen biomedica mas VQA-RAD (radiologia clinica VQA, CC0). El autor documenta un firewall de contaminacion con 0 coincidencias: ninguna fila, imagen, pregunta ni respuesta de `mmbu/mmbu-public` entra en el entrenamiento, verificado con SHA-256 exacto y dHash perceptual de 64 bits con umbral Hamming > 10 sobre las 3.103 imagenes publicas de desarrollo. Tampoco se usaron filas de `REAL_COLON` (CC BY-NC-SA 4.0). No se documentan en la informacion disponible detalles sobre numero de tokens de entrenamiento, composicion exacta del dataset, ni si hubo RLHF o DPO.

## Capacidades

- Generacion de texto condicionada a imagen (image-text-to-text) con prompts de pregunta abierta en formato JSON del reto MMBU (Pass 1).
- Prediccion independiente de campos de metadatos de imagen biomedica (Pass 2).
- Visual question answering en dominio biomedico y radiologico (VQA-RAD, fuentes de imagen medica curadas).
- Conversacional multi-turno segun los tags del repositorio (`conversational`).
- Soporte de plantilla de chat con `apply_chat_template` y control explicito de modo pensamiento mediante `enable_thinking=False`.
- Compatible con endpoints de Hugging Face (`endpoints_compatible`).
- No se documentan capacidades de tool calling, function calling, agentes, razonamiento multi-paso, audio ni vision general fuera del dominio biomedico.

## Casos de uso

- Evaluacion comparativa en el MMBU Challenge Track 3: el checkpoint esta disenado para producir respuestas en el formato JSON del reto (Pass 1) y predicciones de metadatos (Pass 2), de modo que puede puntuarse directamente con el arnes incluido (`mmbu_eval.yaml`, `MMBU_EVAL.md`) frente a otros envios de la misma pista.
- Investigacion en adaptacion de dominio eficiente: sirve como referencia reproducible de ajuste con LoRA de rango 16 fusionado sobre merger y LM con codificador visual congelado, util para estudiar el coste/beneficio de adaptar un VLM general de 4,5B a un dominio especializado.
- Estudio de metodologia anti-contaminacion: el firewall SHA-256 + dHash perceptual con umbral Hamming > 10 sobre 3.103 imagenes es un caso practico para disenar protocolos de filtrado en benchmarks biomedicos.
- Analisis de licencias en datasets biomedicos: la trazabilidad documentada (exclusion de `REAL_COLON`, herencia de CC BY-SA de IXI y tres tareas de Medical Segmentation Decathlon) sirve como ejemplo de gestion de higiene de licencias en modelos derivados.
- Generacion de metadatos de imagen medica en pipelines de investigacion: la Pass 2 predice campos de metadatos de forma independiente, lo que puede usarse para anotacion asistida en conjuntos de investigacion no clinicos.
- Docencia y prototipado de VQA biomedico: el modelo cabe en una GPU de consumo en `bfloat16` (unos 9-10 GB de pesos) y se carga con la API estandar de `transformers`, lo que facilita experimentos academicos sin infraestructura dedicada.
- Auditoria de robustez multimodal: al estar entrenado sobre 66 fuentes heterogeneas de imagen biomedica, puede emplearse para medir deriva de dominio y sensibilidad a modalidades (radiologia, segmentacion, etc.) en condiciones controladas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explicitamente que, conforme a la Regla 14 (Anti-Collusion) del MMBU Challenge, las puntuaciones agregadas del conjunto de desarrollo y los analisis se retienen hasta el cierre de envios despues del 31 de diciembre de 2026.

## Requisitos de hardware

- VRAM estimada para inferencia en `bfloat16`: aproximadamente 9-10 GB solo para pesos (4,54B parametros x 2 bytes), mas overhead de activaciones y del codificador visual; en la practica, entre 12 y 16 GB para una imagen de resolucion moderada.
- GPU recomendadas: A100 40/80 GB, H100, L40S o A10G para servir con margen; tambien funciona en RTX 4090 (24 GB) y RTX 3090 (24 GB).
- Cabe en GPU de consumo: si en RTX 4090/3090 (24 GB) sin cuantizar; en GPUs de 12-16 GB (RTX 4070 Ti, RTX 4080) con margen ajustado; no se documentan versiones cuantizadas para GPUs de 8 GB.
- Opciones de despliegue: `transformers` con `AutoModelForImageTextToText` y `AutoProcessor` (metodo documentado en la model card, `device_map="cuda"`, `dtype=torch.bfloat16`); compatible con endpoints de Hugging Face. No se documentan recetas para vLLM, llama.cpp, Ollama ni TGI, y al no haber pesos GGUF publicados no hay ruta directa a llama.cpp/Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Dominio | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `zaindanaharper/qwen3.5-4b-mmbu-track3` | 4,54B | No disponible | Biomédico (VQA + metadatos) | `cc-by-sa-4.0` + `Apache-2.0` base | Hugging Face, 52 descargas |
| `Qwen/Qwen3.5-4B` (base) | No disponible en la informacion | No disponible | Generalista | `Apache-2.0` | Hugging Face |
| VQA-RAD (dataset de referencia) | No aplica (dataset) | No aplica | Radiologia clinica VQA | CC0 | Publico |

El modelo base `Qwen/Qwen3.5-4B` es la alternativa natural para tareas generales de vision-lenguaje, con licencia Apache-2.0 mas permisiva y sin las restricciones de comparticion igualitaria de CC BY-SA. Frente al checkpoint ajustado, el base no esta especializado en terminologia biomedica ni en el formato JSON del reto MMBU. No se dispone de datos de rendimiento comparativos entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- No apto para uso clinico: el autor lo declara explicitamente. No debe emplearse para leer, triage, diagnosticar ni interpretar imagenes medicas en atencion al paciente.
- Licencia `cc-by-sa-4.0` en los pesos adaptados: impone atribucion y comparticion igualitaria, lo que puede restringir su integracion en productos propietarios aunque el modelo base sea Apache-2.0.
- Solo ingles: el tag de idioma es `en`; no hay soporte multilingue documentado.
- Riesgo de alucinacion en dominio biomedico: el modelo genera respuestas abiertas sobre imagenes medicas sin mecanismo de absteccion documentado, con el riesgo asociado de afirmaciones erroneas con apariencia de precision.
- Sesgos de dominio: entrenado sobre 66 fuentes publicas curadas mas VQA-RAD; el comportamiento fuera de esas modalidades y distribuciones no esta caracterizado.
- Sin datos de rendimiento publicos: las puntuaciones del conjunto de desarrollo estan retenidas por la Regla 14 hasta el 31 de diciembre de 2026, por lo que no es posible evaluar su calidad frente a alternativas con la informacion disponible.
- Longitud de contexto no documentada: no se puede garantizar el manejo de conversaciones largas ni de prompts extensos.
- Sin cuantizaciones publicadas: no hay rutas GGUF, AWQ ni GPTQ, lo que limita el despliegue en hardware de baja VRAM.
- Repositorio de 18,2 GB para un checkpoint de 4,54B parametros: incluye ficheros adicionales de evaluacion (`mmbu_eval.yaml`, `MMBU_EVAL.md`) y posiblemente otros artefactos; conviene revisar el contenido antes de descargar.
- Naturaleza de envio de investigacion: 52 descargas y 0 likes; sin validacion de la comunidad ni mantenimiento documentado mas alla de la actualizacion del 23 de diciembre de 2026.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zaindanaharper/qwen3.5-4b-mmbu-track3
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-4B
- Dataset de referencia VQA-RAD (mencionado en la model card): no disponible como enlace en la informacion proporcionada
- Repositorio del reto MMBU (`mmbu/mmbu-public`, mencionado en la model card): no disponible como enlace en la informacion proporcionada
- Ficheros de evaluacion incluidos en el repo: `mmbu_eval.yaml` y `MMBU_EVAL.md` en la raiz del repositorio de Hugging Face
