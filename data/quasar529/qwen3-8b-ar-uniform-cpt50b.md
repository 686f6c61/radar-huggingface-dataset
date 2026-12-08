# quasar529/qwen3-8b-ar-uniform-cpt50b

## Resumen

Qwen3-8B AR + uniform diffusion (cpt50b) es un checkpoint de investigación publicado por el usuario quasar529 en Hugging Face, derivado del modelo base Qwen/Qwen3-8B-Base mediante un preentrenamiento continuado conjunto (joint continued pretraining) que combina decodificación autorregresiva (AR) con un objetivo de difusión uniforme. El modelo parte de la arquitectura transformer densa de Qwen3-8B, con 8.190.735.360 parámetros totales, y se entrena sobre 49.998.200.832 tokens de FineWeb-Edu durante esta fase intermedia (etapa cpt50b), correspondiente a la actualización de optimizador 23.841.

El interés del checkpoint reside en su naturaleza experimental: no es un modelo final de producción, sino una instantánea intermedia preservada para estudiar la viabilidad de combinar objetivos AR y de difusión en un mismo transformer a escala de 8B parámetros. El autor distribuye tanto el checkpoint distribuido original de Megatron (con estados de optimizador y RNG por rango) como una exportación de inferencia compatible con Transformers `from_pretrained`, verificada frente al modelo Megatron TP4 original con una tolerancia de TV < 1e-4 y argmax idéntico en las posiciones probadas.

La relevancia actual es doble: por un lado, permite a investigadores reproducir y analizar el efecto del entrenamiento conjunto AR + difusión sobre un modelo base conocido; por otro, la exportación de inferencia AR funcional con `generate()` de la librería estándar facilita experimentos sin necesidad de infraestructura Megatron. La licencia Apache 2.0 heredada del modelo base Qwen3-8B-Base permite uso comercial del checkpoint, aunque el autor advierte que los datos de entrenamiento conservan sus propias licencias y no se redistribuyen.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (Qwen3) con entrenamiento conjunto AR + difusión uniforme |
| Parametros totales | 8.190.735.360 |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible en la información proporcionada |
| Tipos de cuantizacion | No disponible en la información proporcionada; exportación de inferencia en BF16 |
| Idiomas soportados | No disponible en la información proporcionada (heredado de Qwen3-8B-Base) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (exportación de inferencia); checkpoint distribuido Megatron en `training-checkpoint/` |

## Arquitectura y entrenamiento

El modelo parte de la arquitectura transformer densa de Qwen3-8B-Base y aplica un preentrenamiento continuado conjunto sobre un objetivo que combina decodificación autorregresiva con difusión uniforme. El entrenamiento se realizó con Megatron sobre 128 GPUs GH200 con paralelismo TP4 x DP32, procesando 49.998.200.832 tokens de FineWeb-Edu hasta la actualización de optimizador 23.841. El checkpoint preserva el modelo, los estados del optimizador y el estado RNG por rango, lo que permite reanudar el entrenamiento si se dispone del código Megatron y el runtime personalizados correspondientes.

La innovación técnica principal es la combinación de dos objetivos generativos en un mismo transformer: la decodificación AR estándar y un sampler de difusión que requiere un layout de atención personalizado. La exportación a Transformers permite inferencia AR con `generate()` estándar, pero la decodificación por difusión y el modo AR + difusión siguen necesitando el código personalizado. El autor documenta una verificación de paridad entre la exportación BF16 y el modelo Megatron TP4 original en FP32, con TV < 1e-4 y argmax idéntico en las posiciones probadas, además de IDs de tokens codiciosos exactos en tres prompts de hasta 32 tokens nuevos. No se han publicado detalles sobre RLHF, DPO ni composición adicional del dataset más allá de FineWeb-Edu.

## Capacidades

- Generación de texto autorregresiva mediante `generate()` estándar de Transformers, con EOS normal 151643.
- Decodificación por difusión uniforme y modo combinado AR + difusión, que requieren el layout de atención personalizado y el sampler del autor (no disponibles en la exportación estándar).
- Prompts de completación simples: el autor indica que se usen prompts de completion plano para este checkpoint Base, sin formato de chat.
- Capacidades heredadas de Qwen3-8B-Base (razonamiento, código, matemáticas, multilingüismo), aunque no se han evaluado ni reclamado para este checkpoint intermedio.
- No se documenta soporte de tool calling, function calling ni agentes multi-paso en la información proporcionada.
- No se documenta modo thinking, visión ni audio en la información proporcionada.

## Casos de uso

- Investigación sobre objetivos generativos híbridos: el checkpoint permite estudiar cómo evoluciona la pérdida AR y de difusión a lo largo del preentrenamiento continuado, comparando la actualización 23.841 con checkpoints posteriores (SFT35B, CPT60B) del mismo autor.
- Reproducción de experimentos de difusión en transformers: investigadores que trabajen en modelos de difusión de texto pueden cargar el estado distribuido de Megatron y reanudar el entrenamiento con el código y runtime adecuados.
- Análisis de paridad entre implementaciones: los artefactos `provenance/export-parity.json` y `verification.json` permiten auditar la equivalencia entre la exportación BF16 y el modelo Megatron TP4 en FP32.
- Experimentos de inferencia AR con Transformers: la exportación permite ejecutar `generate()` en GPUs GH200 o equivalentes sin infraestructura Megatron, útil para validar prompts de completación y comparar salidas.
- Estudio de la degradación o transferencia de capacidades: al partir de Qwen3-8B-Base, se puede medir cómo el entrenamiento conjunto AR + difusión afecta a tareas de lenguaje estándar antes del SFT posterior.
- Docencia y formación en entrenamiento distribuido: el checkpoint incluye estados de optimizador y RNG por rango, lo que lo convierte en material didáctico para estudiar sharding TP/DP y reanudación de entrenamientos a gran escala.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que la evaluación de benchmarks no se ha realizado ni se reclama para esta release.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 16,4 GB solo para pesos (8,19B parámetros x 2 bytes), más overhead de activaciones y caché KV; se recomienda al menos 24 GB para comodidad.
- GPU recomendadas: el autor validó la exportación en GH200; para inferencia AR en BF16 son adecuadas A100 40/80 GB, H100 y GH200. En consumer, una RTX 4090 (24 GB) puede alojar los pesos en BF16 con margen ajustado, o en cuantización de 8 bits si se generan versiones GGUF/AWQ (no publicadas).
- Cabe en GPU consumer: sí, en RTX 4090 (24 GB) en BF16 con contexto moderado; en GPUs de 16 GB requeriría cuantización, no disponible en el repo.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM.from_pretrained` y `device_map="auto"` (soporte oficial documentado); vLLM, llama.cpp, Ollama y TGI no se mencionan ni se han validado en la información proporcionada.
- Latencia y throughput: no disponibles; no se han publicado mediciones.
- Para reanudar entrenamiento se requiere el checkpoint distribuido Megatron completo (repo de 131,1 GB) y el código/runtime personalizados del autor.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Objetivo | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| quasar529/qwen3-8b-ar-uniform-cpt50b | 8,19B | No disponible | AR + difusion uniforme (CPT) | Apache 2.0 | Hugging Face, 45 descargas |
| Qwen/Qwen3-8B-Base | 8,19B | No disponible en la informacion | AR estandar | Apache 2.0 | Hugging Face, ampliamente usado |
| Qwen/Qwen3-8B | 8,19B | No disponible en la informacion | AR + post-entrenamiento (SFT/RLHF) | Apache 2.0 | Hugging Face, modelo de produccion |

La comparación con alternativas de difusión de texto de tamaño comparable no está disponible en la información proporcionada. Frente a Qwen3-8B-Base, este checkpoint comparte arquitectura y tamaño pero difiere en el objetivo de entrenamiento y en el estado (intermedio, sin SFT). Frente a Qwen3-8B, carece del post-entrenamiento que habilita el formato chat y las capacidades de instrucción.

## Limitaciones y advertencias

- Checkpoint intermedio de investigación: no es un modelo final; el autor lo describe como una instantánea preservada antes de las etapas SFT35B y CPT60B, no como el peso final.
- Sin evaluación de benchmarks: no se han realizado ni reclamado pruebas de rendimiento, por lo que se desconoce su calidad en tareas estándar.
- Sin prueba de reanudación en servidor limpio: la integridad de los ficheros no garantiza que el entrenamiento se pueda reanudar en una máquina nueva; se requiere el código Megatron y el runtime personalizados.
- Difusión no disponible en la exportación estándar: `generate()` solo hace decodificación AR; el modo de difusión y AR + difusión necesitan el layout de atención y el sampler personalizados.
- Formato de prompt: al ser un checkpoint Base, requiere prompts de completación planos; no se debe esperar formato de chat ni instrucciones.
- Riesgo de alucinación y sesgos: heredados de Qwen3-8B-Base y de FineWeb-Edu; no se documentan evaluaciones específicas de sesgo o alucinación para este checkpoint.
- Licencia: Apache 2.0 para los pesos, pero los datos de entrenamiento conservan sus propias licencias y no se redistribuyen; el uso comercial debe verificar las condiciones de FineWeb-Edu.
- Seguridad de ficheros: el checkpoint distribuido contiene estados basados en pickle; el autor advierte que solo deben cargarse desde fuentes de confianza.
- Contexto e idiomas: no se especifican en la información proporcionada; deben consultarse en la model card de Qwen3-8B-Base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/quasar529/qwen3-8b-ar-uniform-cpt50b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B-Base
- Artefactos de procedencia y verificación citados en la model card: `provenance/export-parity.json`, `source-manifest.json`, `verification.json`, `hf-source-manifest.json`, `hf-verification.json` (disponibles en el repositorio del modelo)
- No se han encontrado papers, blogs, repositorios de código ni demos adicionales en la información proporcionada.
