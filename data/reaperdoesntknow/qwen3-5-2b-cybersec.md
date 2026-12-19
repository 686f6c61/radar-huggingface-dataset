# reaperdoesntknow/Qwen3.5-2B-CyberSec

## Resumen

Qwen3.5-2B-CyberSec es un ajuste fino (fine-tune) del checkpoint Qwen3.5 2B de la familia Qwen, publicado por el usuario reaperdoesntknow en Hugging Face. El modelo se presenta como un checkpoint en ingles orientado a instrucciones de ciberseguridad, asociado en sus metadatos al dataset Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset, y exportado en formato Transformers/Safetensors.

Con 2.274.069.824 parametros (aproximadamente 2,27 mil millones) y un tamano de repositorio de 4,6 GB, se trata de un modelo pequeno, disenado para experimentacion local e investigacion mas que para produccion. La configuracion identifica una arquitectura Qwen3.5 de generacion condicional con componentes de texto y vision (pipeline image-text-to-text), aunque la model card solo documenta uso conversacional en texto.

Su relevancia actual es limitada pero practica: ofrece un punto de partida ligero para prototipar respuestas a prompts de ciberseguridad en entornos con recursos modestos, y permite comparar directamente contra el checkpoint base sin ajustar. El propio autor advierte de que no se han publicado benchmarks ni evaluaciones de seguridad, por lo que no debe considerarse una autoridad validada en ciberseguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Qwen3.5 de generacion condicional (transformer) con componentes de texto y vision |
| Parametros totales | 2.274.069.824 (~2,27 B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible en el repositorio principal; existe una build GGUF separada |
| Idiomas soportados | ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (Transformers) |

## Arquitectura y entrenamiento

La model card describe el modelo como un checkpoint Qwen3.5 2B asociado al dataset Trendyol de instrucciones de ciberseguridad, exportado en formato Transformers/Safetensors. La configuracion identifica una arquitectura de generacion condicional con modulos de texto y vision, lo que sugiere que el modelo base Qwen3.5 2B es multimodal; sin embargo, la ficha no documenta el detalle de la arquitectura interna (numero de capas, dimensiones, mecanismo de atencion ni componente de vision).

No se publican datos sobre el proceso de entrenamiento: no hay informacion sobre numero de tokens, composicion del dataset, uso de RLHF/DPO, hiperparametros, criterios de seleccion de checkpoint ni controles de contaminacion. La model card senala explicitamente que la asociacion con el dataset y una exportacion correcta no demuestran una mejora en rendimiento de ciberseguridad. Tampoco se documentan innovaciones tecnicas propias (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto conversacional en ingles, con soporte de plantilla de chat (chat template) via `apply_chat_template`.
- Respuestas a instrucciones y preguntas tecnicas, presumiblemente orientadas a temas de ciberseguridad por el dataset asociado, aunque sin evaluacion publicada que lo confirme.
- Capacidad multimodal potencial (texto y vision) segun la configuracion y el pipeline image-text-to-text, aunque la model card solo muestra ejemplos de texto.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun los metadatos de idioma.
- Capacidades especiales (modo thinking, audio, etc.): no disponible en la informacion proporcionada.

## Casos de uso

- Prototipado local de asistentes de ciberseguridad: el modelo puede usarse para generar respuestas a preguntas tecnicas (por ejemplo, explicar el principio de minimo privilegio) en entornos de desarrollo con GPU de gama media, gracias a su tamano de ~2,27 B parametros.
- Investigacion sobre respuestas de modelos pequenos a prompts de ciberseguridad: sirve como sujeto de estudio para comparar cualitativamente sus salidas frente al checkpoint base Qwen3.5 2B sin ajustar.
- Evaluacion comparativa de fine-tunes: al estar disponible en safetensors y con licencia Apache-2.0, permite montar harnesses de evaluacion reproducibles contra el modelo base.
- Experimentos de cuantizacion y conversion: la existencia de una build GGUF separada facilita probar cuantizaciones (por ejemplo, para ejecucion en CPU o GPU consumer) y medir el impacto en calidad.
- Generacion de material didactico de seguridad: puede asistir en la redaccion de explicaciones introductorias sobre conceptos de seguridad, siempre con revision humana.
- Integracion en pipelines de pruebas de concepto con Transformers: el ejemplo de carga con `AutoModelForMultimodalLM` y `AutoProcessor` permite incorporarlo rapidamente en notebooks y scripts de experimentacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe un informe versionado de benchmarks, comparacion con baseline, resultado en test held-out ni evaluacion de seguridad.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial; con ~2,27 B parametros en precision completa (fp32) se situaria en torno a 9 GB, en fp16/bf16 alrededor de 4,5 GB, y en cuantizaciones de 4 bits del orden de 1,5-2 GB (estimaciones orientativas, no publicadas por el autor).
- GPU recomendadas: no especificadas; por tamano, cabria en GPU consumer como RTX 3060 12 GB, RTX 4070, RTX 4090, y en GPU de datacenter como A100 o H100.
- Cabe en GPU consumer: si, previsiblemente en la mayoria de GPU con 8 GB o mas en cuantizacion, y en 16 GB en fp16 (no confirmado por el autor).
- Opciones de despliegue: Transformers (segun el ejemplo de la model card); existe una build GGUF en reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF para llama.cpp/Ollama; vLLM y TGI no estan documentados.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen3.5-2B-CyberSec | ~2,27 B | no disponible | sin benchmarks publicados | Apache-2.0 | Hugging Face (safetensors + GGUF) |
| unsloth/Qwen3.5-2B (base) | ~2,27 B | no disponible | no disponible en la informacion | no disponible en la informacion | Hugging Face |
| Trendyol Cybersecurity Instruction Tuning Dataset (dataset, no modelo) | no aplica | no aplica | no aplica | no disponible en la informacion | Hugging Face Datasets |

No se dispone de datos suficientes en la informacion proporcionada para comparar con otros modelos de ciberseguridad de tamano similar.

## Limitaciones y advertencias

- El modelo puede generar guia tecnica incorrecta o insegura; no debe usarse como unica base para respuesta a incidentes, divulgacion de vulnerabilidades o decisiones de control de acceso.
- Los datos de entrenamiento pueden contener errores, practicas obsoletas o material sensible de doble uso.
- No se documentan sesgos conocidos, pero al estar entrenado solo en ingles y sobre un dataset especifico, es previsible un sesgo hacia ese dominio y idioma.
- Riesgo de alucinacion: no evaluado; la model card no publica pruebas de alucinacion ni de salidas daninas.
- Limitaciones de contexto e idioma: solo ingles; longitud de contexto no disponible.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero el autor recomienda restringir su uso a investigacion y experimentacion local.
- Caveats para produccion: no hay evaluaciones de seguridad, ni hiperparametros, ni controles de contaminacion documentados; no ejecutar comandos generados sin revision y aislamiento.
- La asociacion con el dataset no garantiza mejora de rendimiento frente al modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec
- Build GGUF: https://huggingface.co/reaperdoesntknow/Qwen3.5-2B-CyberSec-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3.5-2B
- Dataset asociado: https://huggingface.co/datasets/Trendyol/Trendyol-Cybersecurity-Instruction-Tuning-Dataset
- Coleccion CIx cybersecurity models: https://huggingface.co/collections/reaperdoesntknow/cix-cybersecurity-models
