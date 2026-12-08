# uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd3520-lora

## Resumen

Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd3520-lora es un adaptador LoRA desarrollado por Uygar Kurt sobre el modelo base Qwen2.5-0.5B-Instruct de Alibaba. Su objetivo es especializar un modelo pequeno (0.5 mil millones de parametros) en tool calling estructurado, incluyendo la capacidad de abstenerse cuando las herramientas ofrecidas no son relevantes para la consulta. El adaptador se entrena en dos fases: primero 8.400 actualizaciones de supervised fine-tuning (SFT) y despues 3.520 actualizaciones de on-policy distillation (OPD) usando Qwen2.5-3B-Instruct como profesor congelado.

El modelo resuelve un problema concreto: hacer que modelos de muy bajo parametraje sean fiables en la generacion de llamadas a funciones con formato correcto y en la deteccion de irrelevancia de herramientas. Es relevante para quienes necesitan desplegar agentes de tool calling en entornos con recursos muy limitados, como GPUs de consumo o incluso CPU. El repositorio contiene unicamente los pesos del adaptador, no el modelo completo, y ocupa 0.0 GB segun los metadatos de Hugging Face.

La ficha se basa exclusivamente en la model card y los metadatos publicados por el autor. No hay informacion sobre la licencia del adaptador ni sobre el numero total de tokens de entrenamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2.5) con adaptador LoRA |
| Parametros totales | 0.5 mil millones (modelo base Qwen2.5-0.5B-Instruct) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (el modelo base Qwen2.5 soporta hasta 32.768 tokens, pero la model card no lo confirma para este adaptador) |
| Tipos de cuantizacion | no disponible (el repositorio contiene pesos LoRA en safetensors; las cuantizaciones dependen del modelo base) |
| Idiomas soportados | en (ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors (adaptador LoRA, libreria peft) |

## Arquitectura y entrenamiento

El adaptador se aplica sobre Qwen2.5-0.5B-Instruct, un transformer decoder-only denso de 0.5 mil millones de parametros. El entrenamiento se realizo con Post-Training Lab, una herramienta del autor, en dos etapas secuenciales sobre el dataset uygarkurt/xlam-tool-calling-mixed. La primera etapa consistio en 8.400 actualizaciones de SFT (1.3 horas de entrenamiento). La segunda etapa continuo desde ese adaptador SFT con 3.520 actualizaciones de on-policy distillation (1.2 horas), donde el estudiante aprende de las probabilidades por token del profesor Qwen2.5-3B-Instruct sobre sus propias respuestas generadas. El tiempo total de entrenamiento fue de 2.5 horas, excluyendo carga de modelo, preparacion de datos y evaluacion externa.

La innovacion tecnica principal es la combinacion de SFT con OPD para tool calling en un modelo de 0.5B, un regimen poco habitual en modelos tan pequenos. El dataset mezcla ejemplos de tool calling con ejemplos de abstencion ante herramientas irrelevantes, lo que explica el comportamiento dual del adaptador. No se especifica el numero de tokens de entrenamiento ni la composicion detallada del dataset mas alla de su nombre y proposito.

## Capacidades

- Generacion de texto conversacional en ingles sobre el modelo base Qwen2.5-0.5B-Instruct.
- Tool calling estructurado: generacion de llamadas a funciones con formato correcto (exact tool-call accuracy del 69,32% en el split de test del dataset mixto).
- Identificacion correcta del nombre de funcion (function-name accuracy del 87,75%).
- Abstencion ante herramientas irrelevantes: el adaptador alcanza 100% en el subset de relevancia y 12,12% en el de irrelevancia segun la model card, lo que indica un comportamiento muy conservador (tiende a declarar relevancia incluso cuando no la hay).
- Razonamiento de un solo turno en function calling (BFCL single-turn FC: 58,40%).
- Capacidades generales limitadas por el tamano: MMLU 38,55%, MATH-500 16,80%, IFEval 28,47%.
- No se documentan capacidades de vision, audio, agentes multi-paso ni modo thinking.

## Casos de uso

- Clasificacion y enrutado de intenciones en asistentes ligeros: el adaptador puede decidir si una consulta requiere una herramienta y cual, con un coste computacional minimo, adecuado para desplegar en GPUs de consumo o CPU.
- Extraccion de parametros estructurados en pipelines de datos: dado un esquema de funciones, el modelo genera llamadas con nombres y argumentos, util para normalizar entradas de formularios o APIs.
- Prototipado rapido de agentes de tool calling: sirve como baseline barato antes de escalar a modelos mayores, gracias a su bajo requisito de VRAM y a su entrenamiento especifico en formato de llamadas.
- Filtrado de consultas fuera de dominio: aunque su tasa de irrelevancia es baja (12,12%), puede usarse como primera capa de descarte en sistemas donde el coste de una llamada erronea sea bajo.
- Educacion e investigacion: ejemplo reproducible de SFT + OPD sobre un modelo de 0.5B con tiempos de entrenamiento de 2.5 horas, util para estudiar destilacion on-policy en modelos pequenos.
- Despliegue en entornos con restricciones de memoria: al ser un adaptador LoRA sobre un modelo de 0.5B, cabe en GPUs de gama baja y permite experimentar con tool calling sin infraestructura dedicada.
- Generacion de texto general en ingles: tareas de resumen o respuesta conversacional simple, aunque con calidad limitada por el tamano del modelo base.

## Benchmarks y rendimiento

Resultados publicados en la model card (porcentajes). La primera fila es el adaptador SFT inicial; la segunda es el adaptador SFT + OPD objeto de esta ficha.

| Checkpoint | Step | MMLU | MATH-500 | IFEval | xLAM ETC | xLAM FNA | BFCL Single-turn FC | Relevance | Irrelevance | Tiempo (h) |
|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| SFT inicial | SFT 8.400 | 37,91% | 18,00% | 29,21% | 74,51% | 88,18% | 46,24% | 55,56% | 88,59% | 1,3 |
| SFT + OPD (este adaptador) | OPD 3.520 | 38,55% | 16,80% | 28,47% | 69,32% | 87,75% | 58,40% | 100,00% | 12,12% | 2,5 |

Notas de la model card: xLAM ETC es exact tool-call accuracy y xLAM FNA es function-name accuracy, evaluados sobre el split de test del dataset mixto con 2.546 ejemplos evaluados y 743 omitidos por el limite de 640 tokens de prompt. BFCL Single-turn FC agrega subsets seleccionados de BFCL-v3 de un solo turno. Relevance e Irrelevance corresponden a subsets seleccionados de relevancia. IFEval usa prompt-level strict accuracy. Las evaluaciones xLAM se realizaron con scripts propios de Post-Training Lab.

## Requisitos de hardware

- VRAM estimada para inferencia: el modelo base de 0.5B en FP16 requiere aproximadamente 1 GB de pesos; en cuantizacion de 4 bits puede bajar de 0.5 GB. El adaptador LoRA anade una cantidad despreciable de memoria. No se dispone de cifras oficiales del autor.
- GPU recomendadas: cualquier GPU con al menos 2-4 GB de VRAM libre, incluidas RTX 3060, RTX 4060, RTX 4090, A100 o H100. Tambien es viable en CPU para inferencia de baja concurrencia.
- Cabe en GPU de consumo: si, practicamente en cualquier GPU consumer moderna e incluso en iGPU con suficiente memoria compartida.
- Opciones de despliegue: transformers con peft para cargar el adaptador, llama.cpp u Ollama si se fusiona el adaptador con el modelo base y se convierte a GGUF, y vLLM o TGI si se fusionan los pesos y se sirve el modelo completo. La model card solo menciona transformers y peft.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada, por lo que la comparativa cuantitativa no esta disponible. A continuacion se comparan caracteristicas estructurales con alternativas de la misma categoria (modelos pequenos para tool calling), usando solo datos conocidos de sus model cards publicas cuando aplica.

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Este adaptador (Qwen2.5-0.5B + LoRA) | 0.5B | no disponible | SFT + OPD para tool calling | no disponible | Hugging Face (adaptador) |
| Qwen2.5-0.5B-Instruct (base) | 0.5B | 32.768 tokens (segun model card del base) | Instruct generalista | Apache 2.0 (segun model card del base) | Hugging Face |
| Qwen2.5-3B-Instruct (profesor) | 3B | 32.768 tokens (segun model card del base) | Instruct generalista | Apache 2.0 (segun model card del base) | Hugging Face |

No se han publicado comparaciones directas con otros adaptadores de tool calling en la informacion disponible.

## Limitaciones y advertencias

- El adaptador solo esta entrenado y evaluado en ingles; no se documenta soporte multilingue.
- La tasa de irrelevancia baja del 12,12% (frente al 88,59% del SFT inicial) indica que el modelo tiende a declarar relevante una herramienta aunque no lo sea; es un riesgo serio en produccion si se usa para decidir si invocar funciones.
- El rendimiento en tareas generales es bajo: MMLU 38,55%, MATH-500 16,80%, IFEval 28,47%. No es adecuado para razonamiento complejo ni matematicas.
- Riesgo de alucinacion inherente a un modelo de 0.5B; la model card no documenta mitigaciones especificas.
- La licencia no esta disponible en la informacion proporcionada, por lo que no se puede confirmar el uso comercial del adaptador. La licencia del modelo base debe verificarse por separado.
- El repositorio contiene solo los pesos del adaptador; es necesario cargarlo sobre Qwen2.5-0.5B-Instruct y no sobre el adaptador SFT previo.
- Los benchmarks xLAM se evaluaron con scripts propios del autor y un limite de 640 tokens de prompt, con 743 ejemplos omitidos; los resultados no son directamente comparables con otras evaluaciones publicas.
- No se documentan sesgos conocidos, pero el modelo hereda los del base y del dataset de entrenamiento.
- El contexto efectivo no esta confirmado en la model card; no asumir los 32.768 tokens del base sin verificacion.

## Enlaces

- Hugging Face del adaptador: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-opd3520-lora
- Adaptador SFT previo: https://huggingface.co/uygarkurt/Qwen2.5-0.5B-Instruct-xlam-mixed-sft8400-lora
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B-Instruct
- Profesor congelado: https://huggingface.co/Qwen/Qwen2.5-3B-Instruct
- Dataset de entrenamiento: https://huggingface.co/datasets/uygarkurt/xlam-tool-calling-mixed
- Repositorio Post-Training Lab: https://github.com/uygarkurt/post-training-lab
- Paper citado (Research Square): https://doi.org/10.21203/rs.3.rs-11540864/v1
