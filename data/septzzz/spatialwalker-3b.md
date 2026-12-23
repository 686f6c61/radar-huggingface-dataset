# Septzzz/SpatialWalker-3B

## Resumen

SpatialWalker-3B es un modelo multimodal de tipo image-text-to-text derivado de Qwen/Qwen2.5-VL-3B-Instruct, desarrollado por el usuario Septzzz y ajustado mediante el currículo de tres etapas denominado MentalGrid (SSP SFT, seguido de FSP+DPT SFT y finalmente DPT GRPO). El objetivo declarado es reforzar el razonamiento espacial sobre imagenes, un dominio en el que los modelos de vision-lenguaje genericos suelen fallar en tareas de orientacion, perspectiva y seguimiento de trayectorias.

El modelo conserva la arquitectura Qwen2.5-VL (transformer multimodal con encoder de vision y decoder de lenguaje) y el tamano de su base, con 4.065.787.904 parametros totales segun los metadatos del Hub. Se publica bajo licencia Apache 2.0 en formato safetensors y es compatible con transformers y text-generation-inference, lo que facilita su despliegue en pipelines existentes de Qwen2.5-VL.

Su relevancia radica en que aplica un esquema de ajuste supervisado combinado con aprendizaje por refuerzo (GRPO) especificamente orientado a razonamiento espacial, un area poco cubierta por los modelos generalistas de 3B. No obstante, el repositorio no incluye resultados de benchmarks, datos de entrenamiento detallados ni informacion sobre idiomas soportados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL: encoder de vision + decoder de lenguaje) |
| Parametros totales | 4.065.787.904 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-VL-3B-Instruct y se ajusta con un currículo de tres etapas denominado MentalGrid: primero SSP SFT, despues FSP+DPT SFT y finalmente DPT GRPO. Esta combinacion de ajuste supervisado en dos fases y aprendizaje por refuerzo con GRPO (Group Relative Policy Optimization) sugiere un entrenamiento orientado a mejorar la precision en tareas de razonamiento espacial mediante recompensas especificas del dominio.

No se proporcionan en la informacion disponible detalles sobre el numero de tokens de entrenamiento, la composicion del dataset, la longitud de contexto nativa ni innovaciones tecnicas adicionales (como decodificacion especulativa o atencion lineal). El modelo hereda las caracteristicas arquitectonicas de Qwen2.5-VL-3B-Instruct, pero la model card no las detalla.

## Capacidades

- Generacion de texto e interaccion conversacional multimodal (imagen y texto).
- Razonamiento espacial sobre imagenes, segun el objetivo declarado del ajuste MentalGrid.
- Soporte de cadenas de razonamiento (el script de evaluacion usa prompt_type cot).
- Capacidades de vision-lenguaje heredadas de Qwen2.5-VL-3B-Instruct.
- Compatibilidad con text-generation-inference y endpoints.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agentes y multi-step reasoning: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.

## Casos de uso

- Razonamiento espacial sobre planos y mapas: el modelo puede analizar imagenes de planos o mapas y responder preguntas sobre orientacion, posiciones relativas y rutas, aprovechando el ajuste especifico en MentalGrid.
- Navegacion asistida en entornos simulados: integrado en un pipeline que alimenta capturas o renders de un entorno, el modelo puede responder consultas de perspectiva y seguimiento de trayectorias.
- Evaluacion automatizada de tareas de razonamiento espacial: el script run_eval.sh con la tarea MentalGrid permite reproducir la evaluacion del modelo como referencia en investigacion.
- Analisis de imagenes tecnicas con consultas de orientacion: en escenarios de inspeccion visual donde se requiere determinar direcciones, alineaciones o relaciones entre objetos.
- Prototipado de asistentes visuales conversacionales: al ser compatible con transformers y TGI, puede desplegarse como endpoint para conversaciones multi-turno sobre imagenes.
- Investigacion en aprendizaje por refuerzo multimodal: el modelo sirve como referencia reproducible del currículo MentalGrid (SFT + GRPO) para experimentos academicos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 4.065.787.904 parametros, en fp16 requeriria aproximadamente 8 GB de pesos mas el overhead del encoder de vision y del cache KV, aunque el dato no esta confirmado en la model card.
- GPU recomendadas: no disponible en la informacion proporcionada.
- Compatibilidad con GPU de consumo: no disponible; por tamano (3B) es probable que quepa en GPU de consumo con cuantizacion, pero no hay datos oficiales.
- Opciones de despliegue: vLLM, transformers y text-generation-inference (TGI), segun los tags y la model card.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Razonamiento espacial | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SpatialWalker-3B | 4.065.787.904 | no disponible | Ajuste especifico MentalGrid | Apache 2.0 | Hugging Face (0 descargas, 0 likes) |
| Qwen/Qwen2.5-VL-3B-Instruct | ~3B (base) | no disponible | Generico | Apache 2.0 | Hugging Face |
| Otros modelos de razonamiento espacial de ~3B | no disponible | no disponible | no disponible | no disponible | no disponible |

La unica comparacion directa posible es con su modelo base Qwen2.5-VL-3B-Instruct, del que hereda arquitectura y tamano. No se dispone de datos de rendimiento para establecer una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- No se han publicado benchmarks, por lo que el rendimiento real frente a su modelo base no esta verificado.
- El repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion por parte de la comunidad.
- No se especifican los idiomas soportados; el comportamiento multilingue no esta documentado.
- No se detalla la longitud de contexto nativa ni la composicion del dataset de entrenamiento.
- Riesgo de alucinacion: no evaluado en la informacion disponible; es un riesgo inherente a los modelos de vision-lenguaje.
- Sesgos conocidos: no documentados.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del modelo base Qwen2.5-VL-3B-Instruct.
- Para produccion, la falta de datos de evaluacion y de cuantizaciones publicadas supone un caveat importante antes de adoptarlo.

## Enlaces

- Hugging Face: https://huggingface.co/Septzzz/SpatialWalker-3B
- Paper (arXiv): https://arxiv.org/abs/2611.22541
- Codigo (MentalGrid): https://github.com/BugMakerzzz/MentalGrid
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
