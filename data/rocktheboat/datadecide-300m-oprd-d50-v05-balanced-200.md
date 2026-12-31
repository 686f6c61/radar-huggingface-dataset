# RockTheBoat/DataDecide-300M-OPRD-D50-v05-balanced-200

## Resumen

DataDecide-300M-OPRD-D50-v05-balanced-200 es un checkpoint experimental de destilacion de conocimiento (OPRD, On-Policy Representation Distillation) publicado por el usuario RockTheBoat sobre el modelo base allenai/DataDecide-dolma1_7-300M. Se trata de un modelo de lenguaje de arquitectura Llama con 371.491.840 parametros totales, entrenado a partir del paso 42500 del modelo base (semilla por defecto) usando como profesor el paso 45787 del mismo linaje.

El experimento evalua si la destilacion on-policy con normalizacion de cabeza y un balanceo de datos v05 puede mejorar la likelihood en datos de validacion de Dolma frente al modelo de partida. El resultado es marginal: la NLL final en held-out Dolma es 2,3605956 frente a 2,3606719 del modelo inicial, una mejora de aproximadamente 7,6e-5. Esto lo convierte en un artefacto de investigacion mas que en un modelo listo para produccion.

Su relevancia es metodologica: sirve como punto de referencia reproducible para estudiar tecnicas de destilacion on-policy en modelos pequenos (~300M) y su efecto sobre la perdida de validacion, con codigo de entrenamiento publico en el repositorio OPRD-Link.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only; pesos convertidos a arquitectura Llama) |
| Parametros totales | 371.491.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamano del repo: 0,7 GB) |

## Arquitectura y entrenamiento

El modelo emplea una arquitectura Llama estandar, con los pesos convertidos desde el checkpoint original de DataDecide a dicho formato. El entrenamiento parte del paso 42500 del modelo allenai/DataDecide-dolma1_7-300M (semilla por defecto) y utiliza como profesor el paso 45787 (semilla por defecto) del mismo linaje, mediante destilacion de conocimiento on-policy (OPRD) con la variante datadecide_white_v05-balanced_head_norm.

Los hiperparametros publicados son batch de 64 y pico de learning rate de 2e-05. El checkpoint corresponde al paso 200 del proceso de destilacion. La metrica reportada es la NLL en held-out Dolma: 2,3605956 frente a los 2,3606719 del modelo de partida. No se especifican el numero de tokens de entrenamiento, la composicion exacta del dataset ni si se emplearon fases de RLHF o DPO; por las caracteristicas del linaje DataDecide, se trata de un modelo base sin ajuste de instrucciones.

## Capacidades

- Generacion de texto autoregresiva como modelo base (no ajustado a instrucciones).
- Modelado de lenguaje y evaluacion de likelihood sobre corpus tipo Dolma.
- Uso como punto de partida para fine-tuning o para experimentos de destilacion.
- No dispone de soporte documentado de tool calling ni de function calling.
- No dispone de capacidades de agente ni de razonamiento multi-paso entrenadas.
- Capacidades multilingues no documentadas.
- Sin modo de razonamiento (no se mencionan etiquetas think) ni capacidades de vision o audio.

## Casos de uso

- Investigacion en destilacion on-policy: el checkpoint permite reproducir el experimento D50-v05-balanced y comparar la curva de NLL frente al modelo base en validacion de Dolma.
- Estudio de tecnicas de normalizacion de cabeza en destilacion: el sufijo head_norm identifica una variante concreta que puede aislarse frente a otras configuraciones del mismo repositorio.
- Baseline para modelos de ~300M en benchmarks de modelado de lenguaje: su tamano y formato llama permiten cargarlo con frameworks estandar y medir perplejidad.
- Punto de partida para fine-tuning academico: al ser un modelo base de 371M parametros, cabe en una unica GPU consumer y sirve para experimentos de instruccion o dominio.
- Validacion de pipelines de conversion de pesos: los pesos se han convertido a arquitectura Llama, por lo que puede usarse para probar cargadores y utilidades de conversion de DataDecide a Llama.
- Analisis de sensibilidad al profesor: permite estudiar el efecto de destilar desde el paso 45787 sobre el paso 42500 con un presupuesto de 200 pasos y batch 64.

## Benchmarks y rendimiento

| Metrica | DataDecide-300M-OPRD-D50-v05-balanced-200 | Modelo de partida (paso 42500) |
|---|---|---|
| NLL held-out Dolma | 2,3605956 | 2,3606719 |

No se han publicado resultados de benchmarks en la informacion disponible (MMLU, HumanEval, GSM8K u otros).

## Requisitos de hardware

- VRAM estimada para inferencia en fp32: aproximadamente 1,5 GB para pesos (371,5M x 4 bytes), mas overhead de activaciones.
- VRAM estimada en bf16/fp16: aproximadamente 0,75 GB para pesos.
- Cabe en cualquier GPU consumer con 4 GB o mas (GTX 1650, RTX 3050, RTX 4060, RTX 4090) y tambien en CPU.
- GPU recomendadas para entrenamiento o destilacion: A100, H100 o RTX 4090; el tamano reducido permite entrenar en una sola GPU consumer de gama media-alta.
- Opciones de despliegue: llama.cpp, Ollama, vLLM y TGI son compatibles en principio con el formato Llama; no hay configuraciones publicadas especificas para este checkpoint.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DataDecide-300M-OPRD-D50-v05-balanced-200 | 371,5M | no disponible | NLL Dolma 2,3605956 | no disponible | Hugging Face (0 descargas) |
| allenai/DataDecide-dolma1_7-300M | ~300M (no confirmado en la informacion) | no disponible | NLL Dolma 2,3606719 en paso 42500 | no disponible | Hugging Face |
| Otros checkpoints OPRD del mismo autor | no disponible | no disponible | no disponible | no disponible | Hugging Face |

La comparativa se limita al linaje DataDecide; no se dispone de datos de modelos equivalentes de otros autores en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental sin ajuste de instrucciones: no debe usarse como asistente conversacional sin fine-tuning previo.
- Mejora marginal en NLL (7,6e-5) frente al modelo de partida, dentro del ruido esperable en evaluaciones de este tipo; no hay evidencia de mejora en tareas downstream.
- Riesgo de alucinacion propio de un modelo base de ~300M sin alineamiento.
- Licencia no disponible: no puede asumirse uso comercial sin verificar los terminos del modelo base allenai/DataDecide-dolma1_7-300M y del repositorio de entrenamiento.
- Idiomas soportados no documentados; el entrenamiento se asocia al corpus Dolma, predominantemente en ingles.
- Longitud de contexto no disponible; conviene consultar la configuracion del modelo base antes de usarlo en tareas de contexto largo.
- Cero descargas y cero likes en el Hub: no hay validacion comunitaria ni soporte.
- La model card no documenta el dataset de destilacion ni el numero de tokens, lo que dificulta la reproducibilidad completa.

## Enlaces

- Hugging Face: https://huggingface.co/RockTheBoat/DataDecide-300M-OPRD-D50-v05-balanced-200
- Modelo base: https://huggingface.co/allenai/DataDecide-dolma1_7-300M
- Codigo de entrenamiento (OPRD-Link): https://github.com/adamo1139/OPRD-Link/tree/62fa848/olmicro
