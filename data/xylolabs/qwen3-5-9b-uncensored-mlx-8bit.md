# Xylolabs/Qwen3.5-9B-Uncensored-MLX-8bit

## Resumen

Xylolabs/Qwen3.5-9B-Uncensored-MLX-8bit es una version cuantizada a 8 bits en formato MLX del modelo Qwen3.5-9B de Alibaba Qwen, con las capas de rechazo ("abliterated") eliminadas mediante tecnicas de abliteration y orientada a generacion de texto sin restricciones de contenido. La publica Xylolabs, un tercero independiente, no el equipo original de Qwen, y esta distribuida bajo licencia Apache 2.0 con acceso restringido (gated) en Hugging Face.

El modelo deriva directamente de Qwen/Qwen3.5-9B, con lo que hereda su arquitectura transformer, su ventana de contexto y su rendimiento base, pero modificado para reducir el comportamiento de rechazo ante peticiones sensibles. La cuantizacion a 8 bits en MLX reduce el peso del repositorio a 9,5 GB, lo que permite ejecutarlo en Apple Silicon con memoria unificada, un nicho concreto frente a las versiones GGUF o safetensors en bf16.

Su relevancia ahora es acotada: se trata de un fine-tune de terceros con solo 954 descargas y 1 like en el momento de la consulta, orientado a un caso de uso muy especifico (inferencia local en Mac sin filtros de contenido) y no a un despliegue general en produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen3.5, derivada del modelo base Qwen/Qwen3.5-9B) |
| Parametros totales | Modelo base de ~9B (etiqueta "9B"); recuento exacto no disponible |
| Parametros activos | No disponible (no consta que sea MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | 8-bit (formato MLX); otras cuantizaciones no disponibles |
| Idiomas soportados | Ingles (tag "en") |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors en formato MLX (8-bit); libreria mlx |

## Arquitectura y entrenamiento

El modelo es un transformer denso derivado de Qwen/Qwen3.5-9B, sobre el que Xylolabs aplica un proceso de abliteration para suprimir las direcciones de activacion asociadas al rechazo de contenido. No se dispone de detalles sobre el metodo exacto de abliteration (capas intervenidas, coeficientes, dataset de calibracion) ni sobre el post-entrenamiento adicional.

Los datos de entrenamiento del modelo base (numero de tokens, composicion del dataset, uso de RLHF/DPO) no estan disponibles en la informacion proporcionada. La cuantizacion a 8 bits en MLX es una transformacion post-entrenamiento que reduce la precision numerica de los pesos sin reentrenar la red. No consta ninguna innovacion tecnica adicional (decodificacion especulativa, atencion lineal, modo thinking) en la ficha disponible.

## Capacidades

- Generacion de texto y conversacion multi-turno (pipeline text-generation, tag conversational).
- Razonamiento y codigo tal como los herede del modelo base Qwen3.5-9B; no se documentan capacidades especificas del derivado.
- Ausencia (o reduccion) de rechazos ante peticiones sensibles por el proceso de abliteration, que es el proposito declarado del modelo.
- Capacidades multilingues limitadas al ingles segun los tags declarados.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- Modo thinking: no disponible en la informacion proporcionada.

## Casos de uso

- Inferencia local en Apple Silicon: el formato MLX con cuantizacion 8-bit y un repositorio de 9,5 GB permite ejecutar el modelo en macOS sobre memoria unificada de 16 GB o mas, sin GPU dedicada ni servidor Linux.
- Investigacion sobre alineacion y abliteration: el modelo sirve como material de estudio de como se propaga el comportamiento de rechazo en transformers Qwen3.5 y de la eficacia del metodo aplicado sobre un 9B.
- Generacion creativa sin filtros: escritura de ficcion, guiones o contenido editorial donde los rechazos del modelo base son un obstaculo, con la ventaja de ejecucion local y privada.
- Red teaming de guardrails: uso del modelo como generador de prompts y respuestas adversariales para evaluar clasificadores de seguridad externos en un entorno aislado.
- Prototipado de asistentes conversacionales: aplicaciones de chat multi-turno en ingles ejecutadas en portatiles Mac, sin depender de API externa.
- Evaluacion comparativa de cuantizaciones: banco de pruebas para medir degradacion de perplejidad y calidad a 8 bits MLX frente a bf16 y GGUF del mismo modelo base.
- Asistencia de codigo en local: si el modelo base conserva las capacidades de codigo de Qwen3.5, puede integrarse en editores sobre macOS mediante el stack MLX.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. No hay datos de MMLU, HumanEval, GSM8K ni de evaluaciones comparativas del derivado abliterated cuantizado, y tampoco se proporcionan metricas del modelo base.

## Requisitos de hardware

- VRAM/memoria estimada: el repositorio pesa 9,5 GB en 8 bits; con overhead de contexto y runtime, se recomienda al menos 12-16 GB de memoria unificada en Apple Silicon.
- GPU recomendadas: Apple Silicon (M1/M2/M3/M4 con memoria unificada de 16 GB o superior). El formato MLX no esta pensado para GPU NVIDIA o AMD.
- Cabe en GPU consumer: si, en Mac con silicio Apple; no en el ecosistema CUDA con este formato.
- Opciones de despliegue: libreria MLX y mlx-lm en macOS. Otros runtimes (vLLM, llama.cpp, Ollama, TGI) no leen pesos MLX; para esos entornos habria que usar una conversion GGUF o safetensors del modelo base.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.5-9B-Uncensored-MLX-8bit | ~9B (base), 8-bit MLX | No disponible | No publicado | Apache 2.0 | Gated, MLX/macOS |
| Qwen/Qwen3.5-9B (base) | ~9B | No disponible | No disponible en la informacion | No disponible en la informacion | HF oficial |
| Fine-tunes abliterated del mismo tamano en GGUF | ~9B | No disponible | No disponible en la informacion | Depende del autor | Fuera de esta informacion |

La comparativa con alternativas concretas no esta respaldada por datos disponibles: no hay metricas del derivado ni de sus comparables en la informacion proporcionada.

## Limitaciones y advertencias

- Uso etico y legal: la abliteration elimina los mecanismos de rechazo; el responsable del despliegue debe aplicar filtros o politicas propias, especialmente en entornos de cara al publico.
- Riesgo de alucinacion: no hay evaluaciones de veracidad del derivado; la cuantizacion a 8 bits puede introducir degradacion adicional respecto a bf16.
- Idiomas: solo se declara ingles; el rendimiento en castellano no esta garantizado ni documentado.
- Acceso restringido: el repositorio es gated y requiere aceptar condiciones en Hugging Face.
- Origen de terceros: no es un modelo oficial de Qwen; no hay garantias de mantenimiento, soporte ni actualizaciones por parte del equipo original.
- Sin datos de contexto: no se conoce la ventana maxima soportada en esta conversion, lo que impide planificar cargas de contexto largo.
- Trazabilidad de la publicacion: 954 descargas y 1 like sugieren una validacion comunitaria escasa; conviene auditar el modelo antes de usarlo en produccion.
- Licencia: Apache 2.0 es permisiva para uso comercial, pero el cumplimiento debe verificarse tambien frente a las condiciones del modelo base y a la normativa aplicable al contenido generado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Xylolabs/Qwen3.5-9B-Uncensored-MLX-8bit
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-9B
- Libreria MLX: no disponible en la informacion proporcionada
- Papers, blogs, repositorios y demos adicionales: no disponibles en la informacion proporcionada
