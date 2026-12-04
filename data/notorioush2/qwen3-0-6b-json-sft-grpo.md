# NotoriousH2/Qwen3-0.6B-JSON-SFT-GRPO

## Resumen

Qwen3-0.6B-JSON-SFT-GRPO es un ajuste fino (fine-tuning) del modelo Qwen3-0.6B de Alibaba, publicado por el usuario NotoriousH2 en Hugging Face. El nombre del repositorio indica dos etapas de entrenamiento: un ajuste supervisado (SFT) orientado a la generacion de JSON y un posterior entrenamiento con GRPO (Group Relative Policy Optimization), una tecnica de aprendizaje por refuerzo. El modelo base declarado en la propia model card es el mismo identificador del repositorio, lo que apunta a una publicacion de tipo "finetuned" sin trazabilidad completa hasta el checkpoint original de Qwen3.

Se trata de un modelo de lenguaje de aproximadamente 596 millones de parametros (596.049.920 segun los pesos en safetensors), lo que lo situa en la gama ultra-ligera. Su interes practico reside en la especializacion: al derivar de Qwen3 y aplicar SFT mas GRPO, el autor persigue mejorar el cumplimiento de formato estructurado (JSON) en un modelo que quepa en cualquier GPU de consumo e incluso en CPU. Es relevante para quienes necesitan salidas estructuradas fiables en entornos con recursos muy limitados.

La model card es extremadamente escueta: no documenta el dataset de entrenamiento, los hiperparametros, el numero de pasos ni resultados de evaluacion. Toda la informacion tecnica disponible proviene de los metadatos del repositorio y de las caracteristicas conocidas de la familia Qwen3, no de una descripcion detallada del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Qwen3) |
| Parametros totales | 596.049.920 (~0,6 B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (el modelo base Qwen3 soporta contextos largos, pero el autor no lo especifica para este ajuste) |
| Tipos de cuantizacion | no disponible en la model card; al ser safetensors en transformers es cuantizable a GGUF/AWQ/GPTQ por herramientas externas |
| Idiomas soportados | en (segun metadatos) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3 en su variante de 0,6 B de parametros, un modelo denso con atencion causal estandar. Sobre esa base, el autor aplica dos fases de entrenamiento segun refleja el nombre del repositorio: primero un ajuste supervisado (SFT) orientado a tareas de generacion de JSON, y despues un entrenamiento con GRPO, un algoritmo de optimizacion por refuerzo que compara grupos de respuestas para mejorar la calidad de las salidas sin necesidad de un modelo recompensador separado.

El entrenamiento se realizo con Unsloth y la libreria TRL de Hugging Face, segun indica la propia model card, lo que sugiere un flujo de fine-tuning eficiente en memoria. No se documentan el numero de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO adicional ni hiperparametros del GRPO. Tampoco se especifican innovaciones tecnicas propias mas alla del uso de estas herramientas.

## Capacidades

- Generacion de texto conversacional en ingles, con enfasis declarado en la produccion de salidas en formato JSON.
- Generacion de estructuras JSON para extraccion de datos, APIs y respuestas parseables.
- Razonamiento basico y respuesta a instrucciones heredado del modelo Qwen3 subyacente.
- Soporte de tool calling / function calling: no documentado explicitamente en la model card; debe validarse empiricamente.
- Soporte de agentes y razonamiento multi-paso: no documentado; previsiblemente limitado por el tamano del modelo.
- Capacidades multilingues: la model card solo declara ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Extraccion de datos estructurados: dado un texto libre, generar un JSON con campos definidos, aprovechando el ajuste SFT/GRPO orientado a formato. Adecuado por su bajo coste de inferencia.
- Relleno de formularios y APIs: convertir lenguaje natural en payloads JSON para integraciones ligeras donde no se justifica un modelo grande.
- Preprocesado en pipelines de datos: clasificar o etiquetar registros en lote con salida JSON parseable en entornos con CPU o GPU modesta.
- Prototipado rapido en local: validar flujos de agentes o wrappers de parsing JSON antes de escalar a modelos mayores, gracias a que cabe en cualquier GPU de consumo.
- Asistentes embebidos de bajo consumo: despliegue en dispositivos con recursos limitados donde un modelo de 0,6 B es viable y uno de 7 B no.
- Generacion de respuestas JSON en tests automatizados: usar el modelo como generador de fixtures o datos sinteticos con estructura fija en CI.
- Educacion y experimentacion con RLHF/GRPO: servir de ejemplo reproducible de un pipeline SFT + GRPO sobre un modelo pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas de MMLU, HumanEval, GSM8K ni evaluaciones especificas de calidad de JSON (por ejemplo, tasa de parseo correcto o exactitud de esquema).

## Requisitos de hardware

- VRAM estimada para inferencia: en FP16, aproximadamente 1,2 GB para los pesos (596 M parametros x 2 bytes); en cuantizacion de 8 bits, en torno a 0,6 GB; en 4 bits, alrededor de 0,3-0,4 GB, mas overhead de activaciones y cache KV.
- GPU recomendadas: cualquier GPU moderna con al menos 2-4 GB de VRAM es suficiente; tambien es viable en CPU.
- Cabe en GPU de consumo: si, en practicamente todas las GPU consumer actuales (RTX 3060, 4060, 4090, e incluso integradas con suficiente memoria compartida).
- Opciones de despliegue: transformers, text-generation-inference (segun tags), llama.cpp/Ollama tras conversion a GGUF, y vLLM si se convierte el checkpoint.
- Latencia y throughput: no disponibles; por el tamano, se espera latencia muy baja en GPU y aceptable en CPU, aunque no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Qwen3-0.6B-JSON-SFT-GRPO | ~0,6 B | no disponible | apache-2.0 | Ajuste especializado en JSON con SFT + GRPO |
| Qwen3-0.6B (base) | ~0,6 B | no disponible en esta ficha | apache-2.0 | Modelo original de Alibaba sin especializacion JSON |
| SmolLM2-360M / 1.7B | 0,36 B / 1,7 B | variable | apache-2.0 | Alternativas ligeras de Hugging Face para generacion de texto |
| TinyLlama-1.1B | 1,1 B | 2 K tokens | apache-2.0 | Modelo pequeno ampliamente usado en fine-tuning |

No se dispone de datos de rendimiento comparativo del modelo ajustado frente a estas alternativas; la comparacion es estructural (tamano, licencia y disponibilidad).

## Limitaciones y advertencias

- Model card practicamente vacia: no se documentan dataset, hiperparametros ni evaluacion, lo que dificulta reproducir o auditar el entrenamiento.
- Trazabilidad del modelo base confusa: el campo base_model apunta al propio repositorio, sin enlace claro al checkpoint original de Qwen3.
- Riesgo de alucinacion alto por el reducido tamano (0,6 B), especialmente en tareas de razonamiento complejo.
- Capacidad multilingue limitada: solo se declara ingles.
- Posible sobreajuste al formato JSON: puede degradar la calidad en generacion de texto libre.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base.
- Licencia apache-2.0 permite uso comercial, pero conviene verificar la licencia del modelo Qwen3 subyacente y las condiciones de los datos de entrenamiento, no documentadas.
- En produccion, validar siempre el JSON de salida con un parser y esquema antes de consumirlo.

## Enlaces

- Hugging Face: https://huggingface.co/NotoriousH2/Qwen3-0.6B-JSON-SFT-GRPO
- Unsloth (herramienta de entrenamiento): https://github.com/unslothai/unsloth
- TRL de Hugging Face: https://github.com/huggingface/trl
- Modelo base Qwen3 (referencia de la familia): https://huggingface.co/Qwen/Qwen3-0.6B
