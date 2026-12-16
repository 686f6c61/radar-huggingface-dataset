# reaperdoesntknow/Qwen3.5-2B-CyberSec

## Resumen

Qwen3.5-2B-CyberSec es un fine-tuning del checkpoint Qwen3.5 2B (distribuido por Unsloth) publicado por el usuario reaperdoesntknow, orientado a instrucciones y preguntas del dominio de ciberseguridad en ingles. El repositorio lo asocia al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset y se exporta en formato Transformers/Safetensors, con un total de 2.274.069.824 parametros de pesos y un tamano de repositorio de 4,6 GB.

El modelo se presenta como un checkpoint de investigacion para experimentacion local y evaluacion cualitativa, no como una autoridad validada en ciberseguridad. La model card es explicitamente conservadora: no publica benchmarks, comparaciones contra el modelo base, evaluaciones de seguridad ni hiperparametros de entrenamiento. Su relevancia actual es la de un ejemplo de adaptacion ligera (2B parametros) de un modelo multimodal Qwen3.5 a un dominio tecnico concreto, con licencia Apache-2.0 y disponibilidad publica en el Hub.

La arquitectura declarada es Qwen3.5 de generacion condicional con componentes de texto y vision, cargable mediante `AutoModelForMultimodalLM` y `AutoProcessor` en versiones recientes de Transformers.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 (generacion condicional con componentes de texto y vision) |
| Parametros totales | 2.274.069.824 (aprox. 2,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no especificados en la model card; existe un build GGUF en repositorio separado |
| Idiomas soportados | en (ingles) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (Transformers); GGUF disponible en repositorio aparte |

## Arquitectura y entrenamiento

La configuracion del repositorio identifica una arquitectura Qwen3.5 de generacion condicional con modulos de texto y vision, lo que la model card enmarca como multimodal (pipeline `image-text-to-text` en los tags del Hub, aunque el `pipeline_tag` declarado es `text-generation`). El modelo se deriva de `unsloth/Qwen3.5-2B` y se exporta en Safetensors para su uso con Transformers.

No se documentan en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset, la presencia de RLHF/DPO, hiperparametros de ajuste fino, criterios de seleccion de checkpoint ni controles de contaminacion. El unico dato de entrenamiento es la asociacion al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset registrada en los metadatos del repositorio. Tampoco se describen innovaciones tecnicas especificas del fine-tuning (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla de chat (`apply_chat_template`).
- Respuestas a instrucciones y preguntas tecnicas del dominio de ciberseguridad, segun la asociacion declarada al dataset de instrucciones.
- Procesamiento multimodal texto-imagen a nivel de arquitectura (componentes de texto y vision en la configuracion), aunque la model card no detalla tareas de vision evaluadas.
- Soporte de conversaciones multi-turno mediante el formato de mensajes del procesador.
- No se documenta soporte de tool calling, function calling, modo de razonamiento explicito (etiquetas think) ni capacidades de audio.
- Capacidad multilingue limitada al ingles segun el campo `language`.

## Casos de uso

- Investigacion sobre respuestas de modelos pequenos a prompts de ciberseguridad: permite estudiar como un modelo de 2,27 B parametros responde a instrucciones tecnicas del dominio y comparar cualitativamente con el checkpoint base Qwen3.5 2B.
- Prototipado local de asistentes tecnicos: al caber en GPU de consumo y ofrecer variantes GGUF, se puede desplegar en un portatil o estacion de trabajo para experimentar con flujos de preguntas y respuestas sobre conceptos de seguridad.
- Generacion de material formativo de apoyo: puede redactar explicaciones introductorias sobre conceptos como privilegio minimo, segmentacion de red o gestion de parches, siempre con revision humana previa.
- Experimentos de cuantizacion y conversion: el repositorio y su variante GGUF sirven como banco de pruebas para medir degradacion de calidad al cuantizar un modelo multimodal de 2 B.
- Evaluacion comparativa de fine-tunings: util como linea base en estudios que midan el efecto de un ajuste de dominio sobre capacidades generales, usando el modelo base como referencia.
- Analisis de riesgos y alineacion: adecuado para estudiar la generacion de contenido dual-use y disenar filtros o politicas de revision en pipelines de investigacion.
- Integracion en demos de chat con Transformers: la plantilla de mensajes y el ejemplo de carga permiten montar rapidamente una interfaz de demostracion en local para pruebas internas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que el repositorio no incluye informe versionado de benchmarks, comparacion con el modelo base, resultados en conjunto de test reservado ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (fp16/bf16): aproximadamente 4,5-5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, entre 6 y 8 GB para contexto moderado.
- VRAM estimada con cuantizacion de 8 bits: alrededor de 2,5-3 GB de pesos.
- VRAM estimada con cuantizacion de 4 bits (GGUF Q4): alrededor de 1,5-2 GB de pesos, lo que permite ejecucion en GPU de consumo de 4-8 GB.
- GPU recomendadas: cualquier GPU con 8 GB o mas (RTX 3060, RTX 4060, RTX 4070) para fp16 con contexto moderado; A100/H100 no son necesarias para un modelo de este tamano y solo aportarian margen de contexto y concurrencia.
- Cabe en GPU de consumo: si, tanto en fp16 en tarjetas de 8 GB o mas como en cuantizacion 4 bits en tarjetas de 4-6 GB.
- Opciones de despliegue: Transformers con `AutoModelForMultimodalLM` y `AutoProcessor` (requiere version reciente que soporte la arquitectura Qwen3.5); llama.cpp u Ollama a traves de la variante GGUF publicada en `reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF`; vLLM y TGI no estan confirmados para esta arquitectura en la informacion disponible.
- Latencia y throughput: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec | 2,27 B | no disponible | Fine-tuning de ciberseguridad en ingles | Apache-2.0 | Hugging Face (Safetensors + GGUF) |
| unsloth/Qwen3.5-2B (base) | 2,27 B (mismo linaje) | no disponible | Modelo base multimodal Qwen3.5 | Apache-2.0 (heredada) | Hugging Face |
| Modelos de ciberseguridad de 2-3 B | no disponible | no disponible | Ajustes de dominio similares | variable | no disponible |

La comparacion cuantitativa con alternativas no es posible con la informacion disponible: no hay benchmarks publicados para este checkpoint ni datos de rendimiento del modelo base en esta ficha.

## Limitaciones y advertencias

- El modelo puede generar orientacion tecnica incorrecta o insegura; la model card advierte explicitamente contra ejecutar comandos generados sin revision y aislamiento.
- Riesgo de alucinacion: no se han publicado evaluaciones de alucinacion ni de salida danina o uso indebido.
- Los datos de entrenamiento pueden contener errores, practicas obsoletas o material sensible de doble uso.
- No se documentan el preprocesado del dataset, los controles de contaminacion, los hiperparametros de entrenamiento ni los criterios de seleccion de checkpoint.
- No debe usarse como unica base para respuesta a incidentes, divulgacion de vulnerabilidades, control de accesos u otras decisiones de seguridad con consecuencias.
- La asociacion a un dataset y una exportacion correcta no demuestran mejora de rendimiento en ciberseguridad frente al modelo base.
- Idioma limitado al ingles; no hay soporte multilingue declarado.
- Longitud de contexto no disponible, lo que impide planificar cargas de trabajo con ventanas largas sin medirla empiricamente.
- Licencia Apache-2.0: permite uso comercial, pero la ausencia de evaluaciones de seguridad traslada al desplegador la responsabilidad de validar el comportamiento en produccion.
- El modelo tiene 0 likes y un historial de actualizacion reciente; conviene fijar una revision concreta del repositorio para reproducibilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Variante GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
- Modelo base inmediato: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset de instrucciones: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
