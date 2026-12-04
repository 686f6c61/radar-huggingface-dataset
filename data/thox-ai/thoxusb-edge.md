# Thox-ai/ThoxUSB-Edge

## Resumen

ThoxUSB-Edge es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.5-0.8B desarrollado por THOX.ai para su programa de dispositivos de borde (edge). Se distribuye en dos formatos: pesos completos en safetensors (1,5 GB) y una cuantizacion GGUF Q4_K_M de 529 MB, pensada para ejecutarse en hardware con tan solo 1 GB de RAM. El modelo esta orientado a tareas de asistente en dispositivo y enrutamiento de herramientas (tool-routing) dentro del ecosistema THOX.

El modelo declara 873M parametros en su model card, aunque el recuento real de tensores en safetensors es de 752.393.024 parametros. Esta discrepancia no esta explicada en la documentacion publicada. La arquitectura subyacente es la del modelo base Qwen3.5, identificada en los tags como `qwen3_5_text`, es decir, una variante de texto puro de la familia Qwen 3.5.

La relevancia de este modelo radica en su enfoque local-first: pesos abiertos bajo licencia Apache-2.0, formato GGUF listo para llama.cpp y Ollama, y un tamano que permite inferencia en dispositivos con recursos muy limitados. No obstante, el propio autor lo marca como EXPERIMENTAL y no publica resultados de benchmarks ni validacion en dispositivo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (variante de texto de Qwen3.5, tag `qwen3_5_text`) |
| Parametros totales | 752.393.024 (segun safetensors); la model card declara 873M |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos completos en safetensors |
| Idiomas soportados | Ingles (declarado); calidad inferior en otros idiomas segun el autor |
| Licencia | Apache-2.0 |
| Formato de pesos | Safetensors (1.504.827.608 bytes) y GGUF Q4_K_M (529.288.992 bytes) |

## Arquitectura y entrenamiento

El modelo se basa en Qwen/Qwen3.5-0.8B, un transformer de la familia Qwen 3.5 en su variante de texto. THOX.ai ha aplicado un ajuste fino supervisado (SFT, segun los tags) sobre corpus propios de chat y de uso de agentes/herramientas. No se especifica el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO. La model card indica explicitamente que no se publica registro de entrenamiento alguno para esta build.

No se documentan innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, arquitecturas hibridas) mas alla de las inherentes al modelo base Qwen3.5. El repositorio incluye tokenizer completo, plantilla de chat en Jinja, `config.json`, `generation_config.json` y un `Modelfile` para Ollama.

## Capacidades

- Generacion de texto conversacional en ingles.
- Enrutamiento de herramientas y soporte de agentes (el fine-tune se entreno sobre corpus de agent/tool-use, segun el autor).
- Ejecucion local en dispositivo con huella de memoria reducida (formato GGUF Q4_K_M de 529 MB).
- Compatibilidad con llama.cpp y Ollama (requiere una build que soporte esta arquitectura).
- Capacidad multilingue limitada: el entrenamiento es mayoritariamente en ingles y el autor advierte de menor calidad en otros idiomas.
- No se documentan capacidades de vision, audio ni modo de razonamiento extendido (thinking mode).

## Casos de uso

- Asistente en dispositivo de borde: el modelo cabe en hosts con 1 GB de RAM en su formato Q4_K_M, lo que permite desplegar un asistente conversacional basico en hardware embebido o dispositivos de gama baja del programa THOX.
- Enrutamiento de herramientas en local: al haberse ajustado sobre corpus de tool-use, puede emplearse para decidir que funcion o accion invocar en un pipeline de agente sin depender de la nube.
- Prototipado rapido con Ollama: el comando `ollama run hf.co/Thox-ai/ThoxUSB-Edge:Q4_K_M` permite levantar el modelo en minutos para pruebas de concepto de asistentes locales.
- Chat de bajo consumo en equipos sin GPU: al ser un modelo de menos de mil millones de parametros, la inferencia en CPU es viable, lo que lo hace adecuado para entornos sin acelerador.
- Filtrado y clasificacion de intenciones: por su tamano reducido y baja latencia potencial, puede usarse como primera etapa de clasificacion de consultas antes de derivar a un modelo mayor.
- Educacion y experimentacion: sirve como banco de pruebas para estudiar el comportamiento de fine-tunes pequenos sobre Qwen3.5 y para validar pipelines de cuantizacion GGUF.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no existe ningun resultado de THOX GATE49 ni benchmark publicado para este modelo, y que debe tratarse como experimental.

## Requisitos de hardware

- VRAM/RAM estimada: el GGUF Q4_K_M ocupa 529 MB en disco; se recomienda un host con al menos 1 GB de RAM para inferencia.
- Pesos completos en safetensors: 1,5 GB, requieren mas memoria que la version cuantizada.
- GPU recomendadas: no especificadas por el autor; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) puede alojar el modelo, aunque no se han publicado mediciones.
- Cabe en GPU consumer: si, por el reducido numero de parametros; tambien es viable en CPU.
- Opciones de despliegue: llama.cpp (`llama-cli`), Ollama (via `hf.co/Thox-ai/ThoxUSB-Edge:Q4_K_M`) y cualquier runtime compatible con GGUF o safetensors.
- Latencia y throughput: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formatos | Notas |
|---|---|---|---|---|---|
| ThoxUSB-Edge | 752M (declara 873M) | No disponible | Apache-2.0 | Safetensors, GGUF Q4_K_M | Fine-tune de Qwen3.5-0.8B, experimental |
| Qwen/Qwen3.5-0.8B (base) | ~0,8B | No disponible | No disponible | Safetensors | Modelo base del que deriva |
| Otros fine-tunes pequenos de la familia Qwen | ~0,5-1B | Variable | Variable | Safetensors, GGUF | No se dispone de datos comparativos publicados |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Build no validada: el autor declara que el comportamiento en dispositivo no se ha medido y recomienda verificar las salidas antes de confiar en ellas.
- Riesgo de alucinacion: los modelos pequenos cometen errores factuales y pueden producir respuestas seguras pero incorrectas.
- Sesgos: el comportamiento y los sesgos reflejan los datos de entrenamiento, mayoritariamente en ingles.
- Idioma: calidad inferior en lenguas distintas del ingles.
- Cuantizacion: el formato Q4_K_M intercambia precision por tamano, con la consiguiente perdida de calidad.
- Uso comercial: la licencia Apache-2.0 permite uso comercial, pero el autor excluye explicitamente decisiones criticas de seguridad, medicas o legales sin supervision humana, asi como el control no atendido de dispositivos fisicos sin paso de confirmacion.
- Estado experimental: no hay benchmarks ni validacion publicada, por lo que no es recomendable para produccion sin evaluacion propia.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxUSB-Edge
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catalogo de modelos THOX: https://www.thox.ai/models
- Sitio de THOX.ai: https://www.thox.ai
