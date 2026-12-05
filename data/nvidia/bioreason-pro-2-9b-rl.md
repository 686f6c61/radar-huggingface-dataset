# nvidia/BioReason-Pro-2-9B-RL

## Resumen

BioReason-Pro 2 RL es un modelo multimodal proteina-lenguaje desarrollado por NVIDIA dentro de la familia BioReason-Pro (NVIDIA BioNeMo). Su tarea principal es predecir la funcion de una proteina a partir de su secuencia y de contexto biologico, generando una traza de razonamiento, un resumen funcional y terminos de Gene Ontology (GO). El checkpoint RL parte del modelo SFT (ajustado sobre 272.688 trazas de razonamiento) y anade un entrenamiento de refuerzo con Group Relative Policy Optimization (GRPO).

Arquitectonicamente combina cuatro piezas: un decoder Qwen3.5-9B afinado con LoRA y fusionado, un encoder de proteinas ESM3 open small congelado (1.4·10^9 parametros, descargado por separado), un proyector de proteinas entrenado por NVIDIA y un encoder de grafo GO con su proyector, tambien entrenado por NVIDIA. El checkpoint liberado contiene 8.953.803.264 parametros y el repo ocupa 18,5 GB.

Es relevante porque traslada el paradigma de razonamiento explicito (traza de pensamiento + respuesta estructurada) al dominio de anotacion funcional de proteinas, un problema historicamente resuelto con clasificadores especializados y sin justificacion textual. La ventana de contexto de texto es de 16.384 tokens y admite proteinas de hasta 2.000 residuos. Es un release inicial de investigacion: las salidas son hipotesis para revision experta, no anotaciones verificadas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal proteina-lenguaje (decoder Qwen3.5-9B + encoder ESM3 open small + proyector de proteinas + encoder de grafo GO) |
| Parametros totales | 8.953.803.264 en el checkpoint liberado; el encoder ESM3 congelado (1.4·10^9) se descarga aparte |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 16.384 tokens de texto; hasta 2.000 residuos por proteina (las secuencias mas largas se truncan) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en |
| Licencia | OpenMDW-1.1 (modelo); backbone Qwen3.5-9B bajo Apache 2.0; ESM3 open small bajo MIT; codigo bajo MIT; dataset bajo CC BY 4.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo es un transformer multimodal con cuatro componentes. El decoder es Qwen3.5-9B, afinado mediante Low-Rank Adaptation (LoRA) y posteriormente fusionado en los pesos. El encoder de proteinas es ESM3 open small, congelado y no incluido en el checkpoint. Sobre ellos, NVIDIA entrena un proyector que alinea las representaciones proteicas con el espacio del decoder y un encoder de grafo de Gene Ontology con su propio proyector, que aporta estructura ontologica al razonamiento.

El entrenamiento se realiza en dos fases. La primera es un SFT sobre 272.688 trazas de razonamiento del corpus Wang Lab (`wanglab/bioreason-pro-v2`, CC BY 4.0), que produce el checkpoint SFT. La segunda, que da lugar a este checkpoint RL, aplica Group Relative Policy Optimization (GRPO, Shao et al., arXiv:2402.03300) con el trainer SkyRL. Las entradas admiten secuencia de aminoacidos en codigo de una letra, texto con organismo y predicciones GO de GO-GPT, opcionalmente resultados de InterProScan y socios de interaccion conocidos, y estructura proteica en PDB o mmCIF como dato opcional.

## Capacidades

- Prediccion de funcion proteica a partir de secuencia y contexto biologico, con salida de traza de razonamiento, resumen funcional y terminos GO.
- Razonamiento explicito multi-paso: genera la justificacion antes de la anotacion final.
- Integracion de contexto textual heterogeneo: organismo, predicciones de GO-GPT, resultados de InterProScan y socios de interaccion.
- Uso opcional de estructura proteica en formato PDB o mmCIF como entrada tridimensional.
- Codificacion de proteinas mediante ESM3 open small para secuencias de hasta 2.000 residuos.
- Aprovechamiento de la estructura del grafo de Gene Ontology mediante un encoder dedicado.
- Capacidad multilingue limitada al ingles.
- No se documenta soporte de tool calling, function calling ni comportamiento agentico general.

## Casos de uso

- Anotacion de proteinas poco caracterizadas: el modelo recibe la secuencia y el organismo y devuelve terminos GO acompanados de una traza de razonamiento que el biologo puede auditar antes de aceptar la anotacion.
- Generacion de hipotesis para guiar experimentos: a partir de una proteina sin funcion conocida, produce un resumen funcional y una justificacion que orienta el diseno de ensayos de validacion.
- Triaje de grandes conjuntos de proteinas: al procesar lotes con contexto de hasta 16.384 tokens y secuencias de hasta 2.000 residuos, permite priorizar que proteinas requieren caracterizacion experimental.
- Enriquecimiento de pipelines de anotacion existentes: se puede encadenar tras GO-GPT e InterProScan, usando sus salidas como contexto textual de entrada para refinar la prediccion.
- Analisis de relaciones entre estructura y funcion: cuando se dispone de estructura en PDB o mmCIF, el modelo la incorpora como entrada opcional para contrastar la hipotesis funcional derivada de la secuencia.
- Investigacion en prediccion de funcion proteica: sirve como sistema de referencia para estudiar el efecto del RL con GRPO sobre la calidad de las trazas de razonamiento en dominios cientificos.
- Exploracion de interacciones proteicas: incorporando socios de interaccion conocidos como contexto, permite generar hipotesis sobre el papel funcional de complejos proteicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma oficial. Como referencia de orden de magnitud, un checkpoint de ~9·10^9 parametros en bf16/fp16 requiere del orden de 18 GB solo para pesos, a los que se suman el encoder ESM3 (1.4·10^9) descargado aparte, el encoder de grafo GO y las activaciones; el repo ocupa 18,5 GB.
- GPU recomendadas: no disponible en la informacion proporcionada. Por tamano, el modelo encaja en GPUs de centro de datos tipo A100 o H100; no hay datos oficiales sobre RTX 4090 u otras consumer.
- Ajuste en GPU consumer: no confirmado por el autor; la viabilidad depende de la cuantizacion, que no esta documentada.
- Opciones de despliegue: el autor remite al repositorio de GitHub `NVIDIA-BioNeMo/BioReason-Pro-2` para inferencia, evaluacion y entrenamiento; la libreria declarada es `bionemo`. No se documentan integraciones con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| BioReason-Pro 2 RL (este) | 8,95·10^9 (checkpoint) + 1.4·10^9 ESM3 aparte | 16.384 tokens; 2.000 residuos | Prediccion de funcion proteica con traza de razonamiento y terminos GO | OpenMDW-1.1 | Hugging Face (nvidia) |
| BioReason-Pro 2 SFT | 8,95·10^9 (checkpoint) + 1.4·10^9 ESM3 aparte | 16.384 tokens; 2.000 residuos | Igual, sin fase RL | OpenMDW-1.1 | Hugging Face (nvidia) |
| GO-GPT (`wanglab/gogpt-v2`) | no disponible | no disponible | Prediccion de terminos GO | no disponible | Hugging Face (wanglab) |
| Qwen3.5-9B | ~9·10^9 | no disponible | Modelo de lenguaje general | Apache 2.0 | Hugging Face (Qwen) |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Release inicial de investigacion: las salidas son hipotesis para revision experta y validacion experimental, no anotaciones verificadas.
- El modelo no esta destinado a decisiones clinicas, diagnosticas ni de atencion al paciente.
- Solo soporta ingles.
- Las proteinas de mas de 2.000 residuos se truncan, lo que puede degradar la prediccion en proteinas largas.
- La ventana de contexto de texto esta limitada a 16.384 tokens.
- Riesgo de alucinacion inherente a un modelo generativo: la traza de razonamiento puede contener justificaciones plausibles pero incorrectas, por lo que requiere auditoria.
- Sesgos conocidos: no documentados en la informacion disponible.
- El encoder ESM3 open small no se incluye en el checkpoint y debe descargarse por separado, con su propia licencia MIT.
- La licencia OpenMDW-1.1 permite uso comercial, pero conviene revisar los terceros listados en THIRD_PARTY_NOTICES.md y las condiciones del corpus de datos (CC BY 4.0) antes de desplegar en produccion.
- El proyecto no acepta contribuciones externas en la actualidad.
- No hay paper publicado: el articulo que describe BioReason-Pro 2 esta en preparacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/nvidia/BioReason-Pro-2-9B-RL
- Checkpoint SFT: https://huggingface.co/nvidia/BioReason-Pro-2-9B-SFT
- Repositorio de codigo: https://github.com/NVIDIA-BioNeMo/BioReason-Pro-2
- Dataset de entrenamiento: https://huggingface.co/datasets/wanglab/bioreason-pro-v2
- Licencia OpenMDW-1.1: https://openmdw.ai/license/1.1/
- Modelo base Qwen3.5-9B: https://huggingface.co/Qwen/Qwen3.5-9B
- Encoder ESM3 open small: https://huggingface.co/biohub/esm3-sm-open-v1
- GO-GPT: https://huggingface.co/wanglab/gogpt-v2
- Paper de GRPO: https://arxiv.org/abs/2402.03300
- Trainer SkyRL: https://github.com/NovaSky-AI/SkyRL
- Avisos de terceros: https://github.com/NVIDIA-BioNeMo/BioReason-Pro-2/blob/main/THIRD_PARTY_NOTICES.md
- Licencia del codigo (MIT): https://github.com/NVIDIA-BioNeMo/BioReason-Pro-2/blob/main/LICENSE
