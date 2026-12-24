# ObscuroStudio/Burg-2-Nano

## Resumen

Burg-2-Nano es un modelo de generacion de texto de 4B parametros desarrollado por Obscuro Studio (2026-12-24), construido como un fine-tune del modelo base nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16. El modelo esta orientado a casos de uso agenticos y conversacionales en entornos de produccion, y se apoya en una arquitectura hibrida Mamba-2 + atencion con una ventana de contexto nativa declarada de 262K tokens.

La propuesta tecnica del autor combina un ajuste de tipo SFT sin system prompt seguido de DPO on-policy para eliminar fugas de marca y bucles de repeticion, junto con un motor de memoria SQLite de 7 niveles denominado Obscuro.Basalt y un runtime agentico en sandbox (capas de orquestacion externas al modelo, no integradas en los pesos). El modelo soporta ingles e hindi, y esta publicado en el Hub con pesos safetensors compatibles con transformers (custom_code) y una traduccion a GGUF/Ollama en un repositorio separado.

Su relevancia radica en ser un modelo compacto (aproximadamente 4B parametros) con contexto muy largo y empaquetado para despliegue agentico, aunque el ecosistema y las metricas publicas de evaluacion son minimos a fecha de creacion (0 descargas, 0 likes).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hibrida Mamba-2 + atencion (tag: nemotron_h / mamba-2) |
| Parametros totales | 3.973.556.832 |
| Parametros activos | no disponible (no se declara MoE) |
| Longitud de contexto | 262.144 tokens (262K) nativos declarados en la model card |
| Tipos de cuantizacion | GGUF disponible en repositorio separado (Burg-2-Nano-GGUF); niveles concretos no disponibles |
| Idiomas soportados | en, hi (ingles e hindi) |
| Licencia | nvidia-open-model-license (etiquetada como "other") |
| Formato de pesos | safetensors (BF16 en repo base; repo de 8,0 GB); GGUF como release alternativa |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura de NVIDIA Nemotron-3-Nano-4B, del tipo híbrido Mamba-2 + atencion (identificada en las etiquetas como nemotron_h con componentes mamba-2, familia "nemo"). Esta combinacion busca un coste de inferencia lineal en la longitud de secuencia para las capas de espacio de estados, con capas de atencion para modelado relacional, lo que permite sostener una ventana de 262K tokens con un modelo de aproximadamente 4B parametros. El cargador requiere custom_code de transformers, lo que implica que el modelo no se ejecuta con la configuracion estandar de la libreria.

El entrenamiento realizado por Obscuro Studio se describe como SFT sin system prompt ("zero-system-prompt SFT") seguido de DPO on-policy, con el objetivo declarado de conseguir identidad a nivel de pesos (evitar fugas de marca y evitar bucles de repeticion). El autor reporta 0 fugas de marca en trampas de origen EN/Hinglish y 0 bucles de repeticion; no se especifican numero de tokens de entrenamiento, composicion del dataset, ni hiperparametros. La model card asocia al modelo un motor de memoria SQLite de 7 niveles (Obscuro.Basalt) y un runtime agentico en sandbox, pero se trata de componentes de orquestacion descritos en la documentacion del autor, no de capacidades inferidas de los pesos.

## Capacidades

- Generacion de texto conversacional multi-turno, con soporte declarado en ingles e hindi (el autor menciona ademas trazas de entornos Hinglish).
- Ventana de contexto nativa de 262K tokens, adecuada para tareas de recuperacion sobre documentos extensos y conversaciones persistentes.
- Orientacion agentica: la model card presenta el modelo empaquetado con un runtime sandboxed y un motor de memoria SQLite (Obscuro.Basalt) para orquestacion de agentes.
- Identidad consistente sin system prompt (pesos ajustados para no depender de un prompt de sistema para mantener su personaje).
- Generacion de codigo, matematicas y razonamiento: la model card no describe evaluaciones especificas; la capacidad heredada del base NVIDIA Nemotron-3-Nano-4B no esta cuantificada en esta ficha.
- Tool calling / function calling: el tag "agentic" sugiere soporte, pero no se documenta el protocolo ni se publican pruebas; marcado como no verificado.
- Multilingue: limitado a ingles e hindi segun los metadatos de idioma.

## Casos de uso

- Atencion al cliente automatizada: con 262K tokens de contexto nativo, el modelo puede mantener historiales largos y consultar politicas extensas en una sola ventana, reduciendo el troceado de documentos. Es adecuado por su tamano compacto, que abarata el despliegue en escenarios de alto volumen.
- Agente conversacional con memoria persistente: usando el runtime y el motor de memoria SQLite descritos por el autor, se puede construir un asistente que guarde hechos y estado entre sesiones sin reenviar todo el historial.
- Asistentes en ingles e hindi (Hinglish): para mercados o comunidades bilingues donde se mezclan ambos idiomas en la misma conversacion; el ajuste SFT sin system prompt favorece un registro estable sin exponer el origen del modelo.
- Procesado de documentos largos (resumen, extraccion, preguntas y respuestas): la ventana de 262K permite ingestas de manuales, contratos o bases de codigo medianas en una pasada, con un modelo de 4B ejecutable en una unica GPU consumer en cuantizacion baja.
- Despliegue local/edge para prototipos agenticos: el modelo cabe en GPUs de 16-24 GB en BF16 o menos en GGUF cuantizado, lo que facilita entornos de Demo y pruebas sin infraestructura de cluster.
- Orquestacion de tareas multi-paso en sandbox: combinado con el sandbox del runtime del autor, sirve para prototipos de agentes que ejecutan herramientas y mantienen estado, con la cautela de validar el soporte real de tool calling antes de produccion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye metricas comparativas (MMLU, HumanEval, GSM8K, etc.) ni el repositorio adjunta evaluaciones verificables. Los unicos datos reportados por el autor son internos al proceso de ajuste: 0 fugas de marca en pruebas de origen EN/Hinglish y 0 bucles de repeticion, sin metodologia publicada.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8 GB de pesos (3.973.556.832 parametros x 2 bytes) mas KV caché y buffers; con contexto de 262K el coste del estado puede crecer de forma notable segun se mida sobre pesos o en runtime de Mamba-2 + atencion.
- VRAM estimada en cuantizacion: GGUF en 4 bits puede situarse en torno a 2,5-3 GB de pesos, y en 8 bits en torno a 4,5-5 GB; los niveles concretos no estan documentados en el repo.
- GPU recomendadas: una RTX 4090 (24 GB) o RTX 3090 (24 GB) es suficiente para inferencia en BF16 y para contexto razonable; para ventanas completas de 262K conviene una GPU de datacenter (A100 40/80 GB, H100) o segmentar contexto.
- Cabe en GPU consumer: si, en tarjetas de 16-24 GB en BF16 y en GPUs de 8-12 GB con GGUF cuantizado (sin poder aprovechar contexto maximo).
- Opciones de despliegue: transformers con custom_code, llama.cpp/GGUF y Ollama (repositorio ObscuroStudio/Burg-2-Nano-GGUF), vLLM y TGI (sujeto a soporte del modelo hibrido Mamba-2 + atencion; el autor no lo confirma).
- Latencia y throughput estimados: no disponibles. La arquitectura hibrida Mamba-2 tiende a mejorar el coste por token en secuencias largas frente a un transformer puro, pero no hay mediciones publicadas para esta variante.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Burg-2-Nano | 3,97B | 262K nativos | No disponible (benchmarks no publicados) | nvidia-open-model-license | safetensors en HF + GGUF/Ollama |
| NVIDIA Nemotron-3-Nano-4B-BF16 (base) | ~4B | no disponible en esta ficha | no disponible en esta ficha | nvidia-open-model-license | HF (modelo base) |
| Otros 4B agenticos (p. ej. familias Qwen/Llama de 3-4B) | 3-4B | variable (hasta 32K-128K segun variante) | existen evaluaciones publicas del fabricante | licencias abiertas | HF, GGUF, Ollama |

No hay datos de rendimiento comparativos disponibles en la informacion proporcionada, por lo que la comparativa se limita a parametros, contexto, licencia y disponibilidad. El antecesor directo es NVIDIA Nemotron-3-Nano-4B-BF16 y cualquier comparacion de calidad frente a el queda pendiente de evaluaciones independientes.

## Limitaciones y advertencias

- Ausencia total de benchmarks publicos: no es posible evaluar calidad frente al base ni frente a modelos de tamano similar; obliga a realizar una evaluacion propia antes de adoptarlo.
- Reputacion y traccion del creador: el repositorio presenta 0 descargas y 0 likes en el momento de la ficha, publicado el 2026-12-24; el ecosistema de terceros y el soporte son minimos.
- Idiomas: solo ingles e hindi; no hay declaracion de rendimiento en castellano ni en otros idiomas habituales de Europa y Latinoamerica.
- Riesgo de alucinacion: como cualquier modelo de 4B sin evaluacion publicada, el riesgo es no cuantificado; el ajuste SFT sin system prompt incide en identidad y estilo, no garantiza fidelidad factual.
- Dependencia de custom_code: la carga con transformers requiere codigo personalizado y el runtime de proximidad (SQLite de memoria, sandbox) se documenta en la documentacion externa del autor; su codigo de inferencia puede quedar acoplado a esa dependencia.
- Restricciones de licencia: la nvidia-open-model-license impone condiciones de atribucion comercial; la model card remite a NOTICE para el detalle de attribucion. Conviene revisar los terminos completos antes de uso comercial en produccion.
- Soporte de tool calling y agentes: se anuncia empaquetado agentico pero no se especifica el formato de herramientas ni se acompaña de evaluaciones; cualquier integracion con function calling real debe validarse.
- Contexto de 262K: el contexto nativo no implica calidad de recuperacion garantizada en todo el rango; las capacidades efectivas a 262K son desconocidas sin pruebas publicadas.
- Cuantizaciones: la model card no detalla los niveles GGUF publicados ni avisa de degradacion por cuantizacion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ObscuroStudio/Burg-2-Nano
- Release GGUF / Ollama: https://huggingface.co/ObscuroStudio/Burg-2-Nano-GGUF
- Modelo base: https://huggingface.co/nvidia/NVIDIA-Nemotron-3-Nano-4B-BF16
- Detalle de atribucion comercial: NOTICE en el repositorio del modelo
- Otros enlaces (papers, blog, repos, demos): no disponibles en la informacion proporcionada
