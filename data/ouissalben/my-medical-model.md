# ouissalben/my-medical-model

## Resumen

`ouissalben/my-medical-model` es un modelo de lenguaje publicado en Hugging Face por el usuario ouissalben bajo el identificador `ouissalben/my-medical-model`. Por el nombre se infiere una orientacion al dominio medico, aunque la model card no aporta ninguna descripcion funcional: es una plantilla autogenerada por la plataforma en la que todos los campos relevantes (desarrollador, tipo de modelo, idiomas, licencia, datos de entrenamiento) aparecen como "[More Information Needed]".

El unico dato tecnico verificable procede de los metadatos del repositorio: el tag `qwen2` indica que la arquitectura base es la familia Qwen2 de Alibaba, y el recuento real de parametros en safetensors es de 494.032.768 (aproximadamente 494 millones). Esto lo situa en la gama de modelos pequenos, compatible con inferencia en GPU de consumo, pero muy por debajo de los Qwen2 de referencia (0.5B, 1.5B, 7B, etc.), lo que sugiere un fine-tuning o una configuracion reducida no documentada.

La relevancia practica es limitada en su estado actual: no hay informacion sobre el dataset de entrenamiento, el proceso de ajuste, los idiomas cubiertos ni la licencia, y el repositorio registra 0 descargas y 0 likes en el momento de la consulta. Cualquier evaluacion seria requiere inspeccionar los pesos directamente o contactar con el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, familia Qwen2 (segun tag) |
| Parametros totales | 494.032.768 (~494 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors, presumiblemente fp16/bf16) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Tamano del repositorio | 1.0 GB |
| Libreria | transformers |
| Pipeline | text-generation |
| Compatibilidad | text-generation-inference, endpoints_compatible |

## Arquitectura y entrenamiento

El tag `qwen2` y la libreria `transformers` apuntan a una arquitectura transformer decoder-only con atencion causal, tokenizador BPE y las innovaciones propias de Qwen2 (RMSNorm, SwiGLU, RoPE, atencion con query/key/value bias). El recuento de 494 M de parametros no coincide exactamente con ninguno de los tamanos oficiales publicados de Qwen2 (0.5B, 1.5B, 7B, 72B), por lo que probablemente se trate de un fine-tuning sobre Qwen2-0.5B con alguna capa eliminada o de una configuracion personalizada.

No hay informacion sobre el volumen de tokens de entrenamiento, la composicion del dataset, la existencia de RLHF/DPO ni hiperparametros. La model card no documenta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, etc.). El unico paper citado en los tags (`arxiv:1910.09700`, Lacoste et al.) corresponde a la calculadora de impacto medioambiental de ML, no al modelo.

## Capacidades

- Generacion de texto autoregresiva en el pipeline `text-generation`.
- Conversacion multi-turno declarada mediante el tag `conversational`.
- Compatibilidad con text-generation-inference y endpoints compatibles, lo que permite desplegarlo como API.
- Capacidad especifica en dominio medico: no verificable; el nombre lo sugiere pero la model card no lo documenta.
- Tool calling / function calling: no disponible.
- Razonamiento multi-paso o modo thinking: no disponible.
- Capacidades multilingues: no disponible.
- Vision, audio u otras modalidades: no disponible.

## Casos de uso

- Experimentacion academica con modelos pequenos en dominio sanitario: util como banco de pruebas para tecnicas de fine-tuning sobre Qwen2 en un entorno de recursos limitados (menos de 1 GB de pesos).
- Prototipado rapido de asistentes conversacionales: al ser un modelo pequeno y compatible con `transformers` y TGI, permite levantar un endpoint de chat en minutos para validar flujos de producto antes de invertir en un modelo mayor.
- Generacion de texto en dispositivos con GPU de consumo: con ~494 M de parametros cabe en GPUs de 8 GB en fp16 y en CPU con cuantizacion GGUF, lo que habilita demos locales.
- Clasificacion y extraccion de informacion sobre textos clinicos: previo fine-tuning adicional, el modelo puede adaptarse a tareas de NER medica o resumen de historiales, aunque requiere validacion exhaustiva.
- Educacion y divulgacion sanitaria: como generador de borradores de material divulgativo, siempre con supervision humana y sin uso clinico directo.
- Base para investigacion sobre sesgos en modelos medicos: su tamano reducido facilita analisis de interpretabilidad y estudios comparativos frente a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada en fp16: ~1 GB para los pesos, mas overhead de activaciones y cache KV (tipicamente 2-4 GB en total segun longitud de contexto).
- VRAM estimada en int8: ~0.5 GB; en int4 (GGUF Q4_K_M): ~0.3 GB.
- GPU recomendadas: cualquier GPU con al menos 4 GB de VRAM; RTX 3060, RTX 4060, RTX 4090, A100 y H100 son sobredimensionadas para este tamano.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU moderna e incluso en CPU con llama.cpp.
- Opciones de despliegue: transformers (nativo), text-generation-inference (declarado compatible), vLLM (compatible con arquitectura Qwen2), llama.cpp/Ollama si se convierte a GGUF (no hay GGUF publicado).
- Latencia y throughput estimados: no disponibles; por tamano se espera un throughput alto (cientos de tokens/s en GPU moderna), pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| ouissalben/my-medical-model | ~494 M | no disponible | no disponible | Hugging Face (0 descargas) |
| Qwen2-0.5B | ~494 M | 32.768 tokens | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen2.5-0.5B | ~494 M | 32.768 tokens | Apache 2.0 | Hugging Face |
| SmolLM2-360M | ~360 M | 8.192 tokens | Apache 2.0 | Hugging Face |

La comparativa es aproximada: al no disponer de datos de entrenamiento ni evaluacion del modelo, solo se puede contrastar el recuento de parametros y la familia arquitectonica. Frente a Qwen2-0.5B oficial, este checkpoint no documenta contexto, licencia ni calidad, por lo que en la practica resulta menos fiable para produccion.

## Limitaciones y advertencias

- Model card practicamente vacia: no hay informacion sobre datos, entrenamiento, evaluacion ni limitaciones declaradas por el autor.
- Licencia no especificada: no se puede asumir uso comercial; hay que contactar con el autor antes de cualquier despliegue productivo.
- Riesgo elevado de alucinacion y de respuestas inexactas en dominio medico, especialmente por el tamano reducido y la ausencia de evaluacion clinica.
- Posibles sesgos desconocidos al no documentarse la composicion del dataset.
- Contexto maximo no documentado; no se debe asumir la ventana de 32.768 tokens de Qwen2 estandar sin verificacion.
- Idiomas soportados sin confirmar; el rendimiento en castellano es incierto.
- Cero descargas y cero likes: no hay evidencia de uso comunitario ni de validacion externa.
- No apto para diagnostico, tratamiento ni decisiones clinicas sin supervision medica y validacion regulatoria.
- El nombre "medical" no garantiza especializacion real en medicina; puede tratarse de un experimento sin ajuste efectivo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ouissalben/my-medical-model
- Paper citado en tags (Lacoste et al., 2019, impacto medioambiental): https://arxiv.org/abs/1910.09700
- Calculadora de impacto ML: https://mlco2.github.io/impact
- Familia Qwen2 (referencia arquitectonica): https://huggingface.co/Qwen/Qwen2-0.5B
