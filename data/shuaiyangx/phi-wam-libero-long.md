# shuaiyangX/Phi-WAM-LIBERO-Long

## Resumen

Φ-WAM (LIBERO Long) es un checkpoint de política de visión-lenguaje-acción (VLA) para robótica, publicado por el usuario shuaiyangX en Hugging Face. Se trata de un modelo afinado durante 10.000 pasos sobre las demostraciones del conjunto LIBERO-10 (Long), orientado a la ejecución de tareas de manipulación de largo horizonte en el simulador LIBERO. El modelo consume imágenes RGB de cámara primaria y de muñeca, instrucciones en lenguaje natural y un vector de propiocepción de 9 dimensiones, y predice bloques de acción (*action chunks*) de 12 pasos.

El checkpoint se distribuye junto con un decodificador de acciones emparejado (`action_decoder-10000.pt`), y requiere componentes externos para su evaluación: el código de Φ-WAM, el simulador LIBERO, el modelo de acciones latentes de etapa 2 de UniVLA y el codificador DINOv2 ViT-B/14-reg. La arquitectura subyacente está construida sobre pesos derivados de Llama 2, lo que condiciona su licencia.

Su relevancia radica en que ejemplifica el paradigma actual de VLA basados en modelos de lenguaje de gran escala aplicados a control robótico, con un enfoque de acciones latentes en dos etapas. No obstante, el repositorio se encontraba en proceso de subida en el momento de la consulta (0 descargas, 0 likes), por lo que debe considerarse un artefacto de investigación en estado preliminar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer, con pesos derivados de Llama 2 y decodificador de acciones emparejado |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | Llama 2 Community License (con Acceptable Use Policy) |
| Formato de pesos | Safetensors/checkpoint de transformers en `policy/`; decodificador en `.pt` (`action_decoder-10000.pt`) |

## Arquitectura y entrenamiento

El modelo sigue un esquema de visión-lenguaje-acción en dos etapas heredado de UniVLA: un modelo de acciones latentes de etapa 2 (`lam-stage-2.ckpt`, alojado en `qwbu/univla-latent-action-model`) y una política VLA que predice acciones a partir de observaciones multimodales. La política combina dos vistas de cámara RGB (primaria y de muñeca), una instrucción en lenguaje natural y 9 dimensiones de propiocepción, y emite bloques de 12 acciones. El codificador visual es DINOv2 ViT-B/14-reg, cargado mediante `torch.hub`.

El checkpoint corresponde a un ajuste fino de 10.000 pasos sobre las demostraciones de LIBERO-10 (Long), derivadas del dataset `openvla/modified_libero_rlds`. La inicialización del VLA preentrenado y el modelo de acciones latentes provienen de UniVLA. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se emplearon técnicas de RLHF o DPO. El autor advierte de una discrepancia entre la implementación y el artículo: la opción de control `"zero"` selecciona el índice 0 del codebook (cuya embedding no es nula) en lugar de un vector cero literal, lo que debe tenerse en cuenta al comparar con las ecuaciones del paper. Además, este checkpoint usa dos vistas y 9 dimensiones de propiocepción, a diferencia de la configuración de vista única de LIBERO-Plus del artículo, por lo que los resultados no son directamente intercambiables.

## Capacidades

- Control robótico de manipulación de largo horizonte en el simulador LIBERO-10 (Long).
- Predicción de bloques de acción de 12 pasos a partir de observaciones visuales y propioceptivas.
- Condicionamiento por instrucciones en lenguaje natural (visión-lenguaje-acción).
- Fusión de dos vistas RGB (cámara primaria y de muñeca) con propiocepción de 9 dimensiones.
- Ejecución configurable: el script de evaluación ejecuta por defecto 6 acciones por bloque predicho, con horizontes alternativos soportados.
- No se documentan capacidades de tool calling, agentes multi-paso, generación de texto general ni modo de razonamiento explícito.

## Casos de uso

- Evaluación de políticas VLA en el benchmark LIBERO-10: el checkpoint está diseñado específicamente para ejecutarse con `scripts/eval_libero_long.sh` sobre 50 episodios por tarea, lo que permite comparar el rendimiento en tareas de manipulación de largo horizonte frente a otros VLA.
- Investigación en acciones latentes: sirve como referencia reproducible para estudiar el esquema de dos etapas de UniVLA (modelo de acciones latentes + política VLA) y analizar el efecto de la discrepancia documentada en la opción `"zero"`.
- Desarrollo de pipelines de imitación robótica: el par política + decodificador permite integrar el modelo en flujos de entrenamiento y evaluación con el simulador LIBERO y datos RLDS.
- Estudio de fusión multimodal en robótica: la combinación de dos vistas RGB con propiocepción de 9 dimensiones lo hace adecuado para analizar cómo contribuye cada modalidad al control.
- Base para ajuste fino en tareas de manipulación: al estar construido sobre pesos Llama 2 y un VLA preentrenado de UniVLA, puede servir como punto de partida para afinar sobre otros conjuntos de demostraciones.
- Reproducción de experimentos académicos: el repositorio incluye notas de reproducibilidad y enlaces al paper, la página del proyecto y el código, lo que facilita la verificación de resultados por parte de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible (el tamaño de parámetros no se documenta; al estar basado en Llama 2, probablemente requiera GPU con memoria suficiente para un modelo de la familia Llama 2, pero no hay cifras confirmadas).
- GPU recomendadas: no disponible. El script de evaluación usa `CUDA_VISIBLE_DEVICES=0`, lo que indica que se ejecuta en una sola GPU, sin especificar modelo.
- Cabe en consumer GPU: no disponible.
- Opciones de despliegue: evaluación mediante el código de Φ-WAM (`scripts/eval_libero_long.sh`) con el simulador LIBERO y dependencias de renderizado; el checkpoint es compatible con `transformers` y `endpoints_compatible`. No se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Φ-WAM LIBERO Long (este) | VLA robótico | no disponible | no disponible | Llama 2 Community License | Hugging Face (subida en curso) |
| UniVLA (referencia) | VLA robótico | no disponible | no disponible | no disponible | Código en GitHub; modelo de acciones latentes en HF |
| OpenVLA | VLA robótico | no disponible | no disponible | no disponible | Hugging Face |

No se dispone de datos suficientes para una comparativa cuantitativa de rendimiento entre estos modelos; la tabla refleja únicamente la información documentada en la ficha y en las referencias enlazadas.

## Limitaciones y advertencias

- El repositorio estaba en proceso de subida en el momento de la consulta: los archivos pueden estar incompletos y los comandos de descarga y evaluación pueden no funcionar hasta que finalice la subida.
- El checkpoint no es un entorno de evaluación completo: requiere el código de Φ-WAM, el simulador LIBERO, el modelo de acciones latentes de etapa 2 y el codificador DINOv2 ViT-B/14-reg con sus pesos preentrenados.
- Discrepancia documentada entre implementación y paper en la opción de control `"zero"` (selecciona el índice 0 del codebook, no un vector cero literal).
- La configuración de entrada (dos vistas, 9 dimensiones de propiocepción) difiere de la del paper (vista única en LIBERO-Plus), por lo que los resultados no son directamente comparables.
- Licencia Llama 2 Community License y Acceptable Use Policy: existen restricciones de uso comercial y de redistribución que deben revisarse antes de un despliegue en producción; otros componentes upstream pueden tener licencias propias.
- El decodificador `.pt` debe cargarse solo desde fuentes de confianza (riesgo de ejecución de código arbitrario con `torch.load`).
- Riesgo de alucinación y sesgos: no documentados específicamente, pero aplicables al estar construido sobre un modelo de lenguaje de la familia Llama 2.
- Idiomas soportados: no disponible; el condicionamiento lingüístico se limita presumiblemente a las instrucciones del dataset LIBERO.

## Enlaces

- Hugging Face: https://huggingface.co/shuaiyangX/Phi-WAM-LIBERO-Long
- Paper: https://arxiv.org/abs/2612.06836
- Página del proyecto: https://phi-wam.netlify.app/
- Código y configuración: https://github.com/xieshuaiyang02/Phi-WAM
- Modelo de acciones latentes de etapa 2: https://huggingface.co/qwbu/univla-latent-action-model
- UniVLA (repositorio de referencia): https://github.com/OpenDriveLab/UniVLA
- Licencia Llama 2: https://ai.meta.com/llama/use-policy
