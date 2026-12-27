# ukung/Spark-X2.6-4B-OpenFrontier-lora

## Resumen

Spark-X2.6-4B-OpenFrontier-lora es un adaptador LoRA de ajuste supervisado (SFT) publicado por el usuario ukung sobre el modelo base XHToken/Spark-X2.6-4B, una arquitectura personalizada denominada `spark2_5` con codigo remoto. El adaptador se entreno con Unsloth sobre un subconjunto filtrado del dataset `aimar00/OpenFrontier-10K` (4.528 filas de 2.048 tokens o menos) y esta orientado a tareas de razonamiento en ingles e indonesio.

El adaptador tiene rango 16 y alpha 32, con dropout 0, aplicado a todas las proyecciones de atencion y MLP. Los parametros entrenables son 22,1 millones sobre un total de 2.250 millones (0,98 %). El entrenamiento se realizo en 300 pasos con fp16, tasa de aprendizaje 1e-4 lineal y una perdida que descendio de 1,63 a 0,895 en unas 3 horas sobre una Tesla T4 de 15 GB (pico de 13,0 GB).

Su relevancia practica es limitada por el momento: el repositorio no registra descargas ni likes, y el propio autor advierte de una incompatibilidad critica con la cuantizacion de 4 bits (QLoRA NF4) en esta arquitectura. Aun asi, sirve como ejemplo reproducible de SFT economico sobre un modelo con codigo personalizado y como punto de partida para quien quiera adaptar Spark-X2.6-4B a tareas de razonamiento.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con arquitectura personalizada `spark2_5` (requiere `trust_remote_code`) |
| Parametros totales | 2,25 mil millones en el modelo base; adaptador LoRA de 22,1 millones entrenables |
| Parametros activos | no disponible |
| Longitud de contexto | 2.048 tokens (longitud maxima usada en el entrenamiento; la del modelo base no esta documentada) |
| Tipos de cuantizacion | 16 bits (fp16); la cuantizacion 4 bits (QLoRA NF4) no es compatible segun el autor |
| Idiomas soportados | Ingles (en) e indonesio (id) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors (adaptador PEFT/LoRA) |

## Arquitectura y entrenamiento

El adaptador se monta sobre el modelo base XHToken/Spark-X2.6-4B, cuya arquitectura `spark2_5` se distribuye con codigo remoto y no esta descrita en detalle en la informacion disponible. La capa `Spark2_5DecoderLayer.forward` incluye una conversion explicita a `mlp.gate_proj.weight.dtype`, lo que la hace incompatible con NF4 porque el tipo resultante es `uint8` y provoca `NotImplementedError: baddbmm_cuda not implemented for Byte`.

El entrenamiento es un SFT con LoRA de rango 16, alpha 32 y dropout 0 sobre todas las proyecciones de atencion y MLP. El dataset de partida es `aimar00/OpenFrontier-10K`, filtrado a secuencias de 2.048 tokens o menos, quedando 4.528 filas. Se ejecutaron 300 pasos con tamano de lote 1 y acumulacion de gradiente 16, tasa de aprendizaje 1e-4 con decaimiento lineal y precision fp16, alcanzando una perdida final de 0,895 (desde 1,63). El coste fue de 2 horas y 58 minutos en una Tesla T4 de 15 GB con un pico de memoria de 13,0 GB. El autor publica tambien los pesos fusionados en 16 bits en `ukung/Spark-X2.6-4B-OpenFrontier`.

## Capacidades

- Generacion de texto y razonamiento en ingles e indonesio, segun los idiomas declarados y el dataset de entrenamiento orientado a razonamiento.
- Ajuste especifico para datos estilo OpenFrontier (instrucciones/razonamiento), aunque el contenido exacto del dataset no esta descrito.
- Compatible con el ecosistema PEFT/Unsloth mediante `load_adapter`.
- Soporte de tool calling / function calling: no disponible.
- Capacidades de agentes o razonamiento multi-paso: no disponible mas alla de lo que aporte el modelo base, que no se documenta.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo de pensamiento (thinking): no disponible en la documentacion; el tag `reasoning` no implica una funcionalidad concreta verificada.

## Casos de uso

- Fine-tuning transferible de Spark-X2.6-4B a un dominio concreto: el adaptador sirve como plantilla para aplicar SFT de bajo coste (menos de 3 horas en T4) sobre un dataset pequeno y filtrado por longitud.
- Prototipado en entornos con poco presupuesto: el hecho de que el entrenamiento completo quepa en una GPU T4 de 15 GB permite experimentar con ajustes LoRA sin GPUs de gama alta.
- Investigacion sobre compatibilidad de PEFT en arquitecturas personalizadas: documenta un caso real de fallo con NF4 y la solucion (`load_in_4bit=False`), util para depurar pipelines similares.
- Generacion de datos en indonesio e ingles: el modelo puede proponerse para tareas de reescritura, resumen o instrucciones en esos dos idiomas, evaluando primero su calidad con prompts controlados.
- Base para experimentos de razonamiento supervisado: al haberse entrenado sobre un dataset orientado a razonamiento, es un punto de partida para estudiar curvas de perdida y efectos del rango LoRA en modelos de 2,25 mil millones de parametros.
- Integracion en prototipos educativos o demostraciones: por su tamano y licencia Apache 2.0, se puede desplegar localmente en entornos de laboratorio, siempre con precision 16 bits.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor solo reporta la perdida de entrenamiento (1,63 a 0,895) y metricas de coste de entrenamiento; no hay evaluaciones estandar como MMLU, HumanEval o GSM8K.

## Requisitos de hardware

- Modelo base de 2,25 mil millones de parametros: en fp16 requiere aproximadamente 4,5 GB solo de pesos, mas overhead de activaciones y KV; el autor confirma que el entrenamiento LoRA cupo en una Tesla T4 de 15 GB con un pico de 13,0 GB.
- La cuantizacion de 4 bits NF4 no es compatible segun el autor; debe cargarse con `load_in_4bit=False`.
- GPU consumer: cabe en GPUs con al menos 8-12 GB de VRAM en fp16, como una RTX 3060 de 12 GB, RTX 4070, RTX 4080 o RTX 4090; el dato exacto de inferencia no esta reportado.
- GPUs de centro de datos: A100, H100 y L4/L40S pueden ejecutar el modelo sin problemas; no hay cifras de latencia ni throughput.
- Opciones de despliegue: Unsloth con `FastModel.from_pretrained` y `load_adapter` es la via documentada; para vLLM, llama.cpp, Ollama o TGI no hay soporte confirmado, especialmente por el codigo remoto `spark2_5`.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Spark-X2.6-4B-OpenFrontier-lora | 2,25 mil millones (adaptador de 22,1 M) | 2.048 tokens de entrenamiento | Sin benchmarks publicados | Apache 2.0 | Hugging Face (PEFT safetensors) |
| Spark-X2.6-4B (base) | 2,25 mil millones | no disponible | Sin benchmarks en la informacion disponible | no disponible | Hugging Face (codigo remoto) |
| Spark-X2.6-4B-OpenFrontier (fusionado) | 2,25 mil millones | 2.048 tokens de entrenamiento | Sin benchmarks publicados | Apache 2.0 | Hugging Face (pesos 16 bits) |
| Alternativas generalistas de ~2-3 B | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de modelos comparables de la misma categoria con datos verificados en la informacion proporcionada; la comparativa se limita a las variantes del mismo linaje.

## Limitaciones y advertencias

- Incompatibilidad con cuantizacion de 4 bits NF4: el autor indica que QLoRA falla en esta arquitectura y recomienda `load_in_4bit=False`.
- Requiere `trust_remote_code=True`, lo que implica ejecutar codigo remoto del modelo base con riesgos de seguridad y reproducibilidad.
- Sin benchmarks publicados: no hay evidencia cuantitativa de mejora frente al modelo base; la perdida de entrenamiento no garantiza mejor rendimiento en tareas reales.
- Dataset pequeno y filtrado: 4.528 filas de 2.048 tokens o menos, lo que puede limitar la generalizacion y el rendimiento en contextos largos.
- Idiomas limitados a ingles e indonesio; no se declara soporte para espanol ni otros idiomas.
- Riesgo de alucinacion no evaluado; al ser un ajuste SFT sin datos de seguridad ni RLHF documentados, no hay mitigaciones conocidas.
- Sesgos desconocidos: no hay informacion sobre la composicion de `aimar00/OpenFrontier-10K` ni sobre filtrado de contenido.
- Licencia Apache 2.0: permite uso comercial segun la licencia, pero debe verificarse la licencia real del modelo base y sus terminos de codigo remoto.
- Repositorio con cero descargas y cero likes y creado/actualizado el mismo dia: madurez y mantenimiento no verificados.
- Etiquetas del pipeline no disponibles, lo que dificulta su integracion automatica en herramientas como Transformers.

## Enlaces

- Hugging Face (adaptador LoRA): https://huggingface.co/ukung/Spark-X2.6-4B-OpenFrontier-lora
- Modelo base: https://huggingface.co/XHToken/Spark-X2.6-4B
- Pesos fusionados en 16 bits: https://huggingface.co/ukung/Spark-X2.6-4B-OpenFrontier
- Dataset (referenciado en la model card): `aimar00/OpenFrontier-10K`
