# patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.3500.5214

## Resumen

alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.3500.5214 es un ajuste fino (fine-tune) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de un checkpoint intermedio de un entrenamiento orientado a entornos ALFWorld, un conjunto de tareas de agentes embodied basadas en texto donde el modelo debe navegar por habitaciones, manipular objetos y completar instrucciones de alto nivel. El nombre del repositorio codifica la configuracion experimental: arm SRmemo, batch size 16, inicializacion ILSR y el paso 3.500 de un total de 5.214.

El modelo conserva la arquitectura original de Llama 3.2 3B Instruct (transformer decoder-only denso con 3.606.752.256 parametros reales segun los safetensors) y solo se publican los pesos, no el estado del optimizador. La relevancia de esta publicacion es acotada: no es un modelo de proposito general ni un lanzamiento oficial, sino un artefacto de investigacion reproducible que documenta una variante concreta de entrenamiento con memoria (SRmemo) sobre tareas de agente. Resulta util para quienes replican experimentos de aprendizaje por refuerzo o de experiencia imaginada en agentes, no como sustituto de un modelo instructivo general.

Al estar entrenado sobre un modelo base con licencia Llama 3.2, hereda sus restricciones de uso. No hay informacion publicada sobre idiomas soportados, benchmarks ni pipeline de inferencia, por lo que cualquier evaluacion debe hacerse de forma empirica por parte del usuario.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only denso (Llama 3.2) |
| Parametros totales | 3.606.752.256 |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | no disponible (heredada del base Llama 3.2 3B Instruct, 128k tokens, no verificada en este checkpoint) |
| Tipos de cuantizacion | no disponible (solo safetensors publicados; compatible con cuantizacion estandar de Llama, no verificada) |
| Idiomas soportados | no disponible |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de meta-llama/Llama-3.2-3B-Instruct, un transformer decoder-only denso con atencion por grupos (GQA) y RoPE, y se ajusta mediante un esquema de entrenamiento identificado en el nombre como SRmemo (arm SRmemo) dentro del repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal. El checkpoint corresponde al paso 3.500 de un total de 5.214, con batch size 16 e inicializacion ILSR. El autor indica que el estado del optimizador se mantiene en la maquina de entrenamiento y que el directorio resume/ contiene la configuracion exacta, los hashes del dataset y el commit de git, lo que apunta a un experimento de reproducibilidad mas que a un modelo listo para produccion.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO. El contexto de ALFWorld sugiere entrenamiento sobre trayectorias de agente en entornos textuales, probablemente con senal de recompensa o experiencia imaginada, pero no hay detalle publico sobre el algoritmo exacto ni sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, etc.).

## Capacidades

- Generacion de texto y seguimiento de instrucciones heredados del base Llama 3.2 3B Instruct.
- Razonamiento multi-paso orientado a tareas de agente en entornos textuales tipo ALFWorld.
- Manipulacion de objetos y navegacion descritas en lenguaje natural (capacidad inferida del dominio de entrenamiento, no verificada).
- Soporte de tool calling y function calling: no disponible de forma explicita en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: es el eje del ajuste, aunque sin evaluacion publica.
- Capacidades multilingues: no disponibles; el base soporta varios idiomas, pero no se ha verificado el efecto del ajuste.
- Capacidades especiales (modo thinking, vision, audio): no disponible.

## Casos de uso

- Investigacion en agentes embodied textuales: el checkpoint sirve para reproducir el experimento SRmemo del repositorio imagined-experience y comparar curvas de aprendizaje en el paso 3.500 frente a otros brazos.
- Replicacion de experimentos de aprendizaje por refuerzo: al incluir configuracion, hashes de dataset y commit en resume/, permite auditar y repetir el entrenamiento en otra maquina.
- Evaluacion de politicas de agente en ALFWorld: se puede desplegar el modelo como politica para tareas de navegacion y manipulacion de objetos en el simulador, midiendo tasa de exito por tarea.
- Estudio de olvido catastrofico: comparar este checkpoint con el base Instruct en tareas generales permite cuantificar cuanto conocimiento general se pierde tras el ajuste especifico.
- Punto de partida para ajustes posteriores: util como inicializacion para nuevos experimentos de agente con memoria, dado que ya incorpora el sesgo del dominio ALFWorld.
- Analisis de checkpoints intermedios: al ser el paso 3.500 de 5.214, permite estudiar la evolucion de la politica antes de la convergencia y detectar sobreajuste temprano.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 7,2 GB solo para pesos, mas overhead de activaciones y cache KV (del orden de 9-11 GB en total con contexto moderado).
- VRAM estimada en cuantizacion 8 bits: alrededor de 3,6-4 GB para pesos.
- VRAM estimada en cuantizacion 4 bits: alrededor de 2-2,5 GB para pesos.
- GPU recomendadas: A100, H100 o L40S para entrenamiento y evaluacion a gran escala; RTX 4090, RTX 3090 o RTX 4080 suficientes para inferencia en fp16.
- Cabe en GPU de consumo: si, en tarjetas con 12 GB o mas en fp16, y en tarjetas de 8 GB con cuantizacion 4 u 8 bits.
- Opciones de despliegue: vLLM, TGI, llama.cpp y Ollama son compatibles con arquitectura Llama; no hay configuracion especifica publicada para este checkpoint.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.3500.5214 | 3,6B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigacion |
| meta-llama/Llama-3.2-3B-Instruct | 3,2B | 128k | llama3.2 | Hugging Face, ampliamente usado | Base oficial, proposito general |
| Qwen2.5-3B-Instruct | 3,1B | 32k | Apache 2.0 | Hugging Face, muy usado | Alternativa permisiva para agentes |
| Phi-3.5-mini-instruct | 3,8B | 128k | MIT | Hugging Face, muy usado | Buen rendimiento en razonamiento y codigo |

La comparacion es orientativa: este checkpoint no compite en benchmarks generales, sino que documenta un experimento concreto de agente. Frente al base Llama 3.2 3B Instruct, la diferencia esperada es un sesgo hacia el dominio ALFWorld y una posible perdida de capacidades generales, no documentada.

## Limitaciones y advertencias

- Checkpoint intermedio (paso 3.500 de 5.214): no representa el modelo final del entrenamiento y puede estar infraentrenado o sobreajustado a las tareas del dominio.
- Sin benchmarks ni evaluacion publicada: no hay evidencia cuantitativa de rendimiento en tareas generales ni en ALFWorld.
- Riesgo de alucinacion y de degradacion del seguimiento de instrucciones generales tras el ajuste especifico, no medido.
- Idiomas soportados no documentados; el ajuste puede haber reducido la competencia multilingue del base.
- Licencia llama3.2: uso comercial sujeto a los terminos de Meta para Llama 3.2, incluida la politica de uso aceptable y las obligaciones de atribucion.
- Estado del optimizador no incluido: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la maquina original.
- Sin pipeline declarado ni configuracion de inferencia: el usuario debe aportar el tokenizer y la configuracion del base.
- Repositorio con 0 descargas y 0 likes: no hay validacion de la comunidad ni issues que documenten problemas conocidos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/patrickamadeus/alfworld_Llama-3.2-3B_SRmemo_bs16_ILSR.3500.5214
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio de entrenamiento: https://github.com/patrickamadeus/imagined-experience
- Licencia Llama 3.2: https://www.llama.com/llama3_2/license/
