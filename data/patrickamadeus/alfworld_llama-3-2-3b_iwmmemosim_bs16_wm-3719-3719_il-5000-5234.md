# patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.5000.5234

## Resumen

alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.5000.5234 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento mas largo: concretamente, los pesos corresponden al paso 5.000 de un schedule de 5.234 pasos, dentro de una ejecucion identificada como srralfabmemo, brazo IWM, rama repro/srreal del repositorio github.com/patrickamadeus/imagined-experience.

El nombre del modelo sugiere que el entrenamiento se ha realizado sobre el entorno ALFWorld (tareas de agentes embodied en texto) y que incorpora alguna variante de "imagined experience" o memoria simulada, aunque la model card no proporciona detalles sobre la metodologia ni sobre el dataset utilizado. El repositorio contiene unicamente los pesos (no el estado del optimizador) y una carpeta resume/ con la configuracion exacta de entrenamiento, hashes de datasets y el commit de git.

Por su tamano (3.606.752.256 parametros reales en safetensors) y su naturaleza de checkpoint de investigacion, es un modelo orientado a experimentacion academica con agentes y planificacion, no a despliegue comercial general. La relevancia actual es limitada: cero descargas, cero likes y ausencia de benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (derivada de Llama 3.2 3B Instruct) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, sin confirmar) |
| Tipos de cuantizacion | no disponible (pesos en safetensors; compatible con cuantizacion estandar de Llama 3.2, no verificada) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la de Llama 3.2 3B Instruct: un transformer decoder-only con atencion por grupos (GQA), normalizacion RMSNorm y activacion SwiGLU, con aproximadamente 3.600 millones de parametros. El modelo ha sido ajustado mediante fine-tuning supervisado (o alguna variante de RL/IL, a juzgar por las siglas IL del nombre) sobre el entorno ALFWorld, un benchmark de tareas de agente en texto donde el modelo debe navegar habitaciones, manipular objetos y completar instrucciones de alto nivel.

El nombre del checkpoint incluye indicadores como IWM, WM.3719.3719, IL.5000.5234 y bs16, que apuntan a un entrenamiento por imitacion (IL) con batch size 16 y un componente de "world model" (WM) o memoria imaginada. No obstante, la model card no documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La carpeta resume/ del repositorio contiene la configuracion exacta, pero no se detalla en la informacion disponible.

## Capacidades

- Generacion de texto y razonamiento basico heredados de Llama 3.2 3B Instruct.
- Ejecucion de tareas de agente en entornos textuales tipo ALFWorld (navegacion, manipulacion de objetos, cumplimiento de instrucciones multi-paso).
- Posible soporte de memoria o "experiencia imaginada" durante el razonamiento, segun el nombre del checkpoint, sin documentacion que lo confirme.
- Soporte de tool calling y function calling: no confirmado en este fine-tune (el modelo base lo soporta, pero el ajuste puede haberlo degradado).
- Capacidades multilingues: no disponibles; el modelo base soporta varios idiomas, pero no hay evaluacion de este checkpoint.
- Capacidades especiales (vision, audio, thinking mode): no disponibles.

## Casos de uso

- Investigacion en agentes textuales: el modelo puede utilizarse como politica base para experimentos en ALFWorld y entornos similares, comparando su rendimiento con el de Llama 3.2 3B Instruct sin ajustar.
- Reproducibilidad de experimentos: la carpeta resume/ permite replicar el entrenamiento y auditar la configuracion, lo que lo hace util para laboratorios que estudien tecnicas de "imagined experience" o world models.
- Evaluacion de fine-tuning sobre tareas de planificacion: sirve como punto de partida para medir como un ajuste especifico afecta a la capacidad de planificar acciones multi-paso.
- Generacion de trayectorias sinteticas: puede emplearse para producir datos de interaccion agente-entorno que alimenten otros entrenamientos.
- Estudio de degradacion de capacidades generales: permite analizar si el ajuste en ALFWorld erosiona habilidades de generacion de texto o codigo del modelo base.
- Prototipado de asistentes de tareas domesticas simuladas: en un entorno de laboratorio, puede integrarse en simuladores de hogar para probar instrucciones en lenguaje natural.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (en torno a 9-11 GB en la practica).
- VRAM estimada en cuantizacion de 8 bits: ~4 GB; en 4 bits: ~2,5-3 GB.
- GPU recomendadas: A100 40 GB, H100, L40S para entrenamiento o inferencia en lote; RTX 4090, RTX 3090, RTX 4080 para inferencia en FP16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en FP16, y en tarjetas de 8 GB con cuantizacion de 8 o 4 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers (siempre que se conviertan los pesos a GGUF para llama.cpp/Ollama).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_IWMmemosim (este) | 3.606.752.256 | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint de investigacion sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | ~3.210 millones | 128k tokens (segun model card oficial) | llama3.2 | Hugging Face, ampliamente usado | Modelo base, con benchmarks publicados |
| Qwen2.5-3B-Instruct | ~3.090 millones | 32k tokens (ampliable) | Apache 2.0 | Hugging Face | Alternativa con licencia permisiva |
| Phi-3.5-mini-instruct | ~3.820 millones | 128k tokens | MIT | Hugging Face | Alternativa con licencia permisiva |

## Limitaciones y advertencias

- Modelo de investigacion sin evaluacion publica: no hay benchmarks, por lo que se desconoce su rendimiento real frente al modelo base.
- Riesgo de sobreajuste a ALFWorld: el ajuste puede degradar capacidades generales de generacion, codigo o matematicas.
- Sesgos conocidos: no documentados, pero heredados del corpus de entrenamiento de Llama 3.2.
- Riesgo de alucinacion: alto en tareas fuera del dominio de entrenamiento, dado el ajuste especifico.
- Limitaciones de contexto e idioma: no documentadas; se desconoce si el ajuste ha alterado la ventana de contexto o el soporte multilingue.
- Restricciones de licencia: la licencia llama3.2 impone condiciones de uso comercial y requiere aceptar los terminos de Meta; no es una licencia permisiva tipo Apache o MIT.
- Checkpoint intermedio: los pesos corresponden al paso 5.000 de 5.234, no al final del entrenamiento; puede no ser la version optima.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento desde este repositorio sin la maquina original.
- Cero descargas y cero likes: no hay evidencia de validacion por parte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_IWMmemosim_bs16_WM.3719.3719_IL.5000.5234
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience (rama repro/srreal)
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
