# shuaiyangX/Phi-WAM-LIBERO-Long

## Resumen

Φ-WAM (LIBERO Long) es un checkpoint de política *vision-language-action* (VLA) desarrollado por shuaiyangX, afinado durante 10.000 pasos sobre las demostraciones del conjunto LIBERO-10 (Long). El modelo combina observaciones visuales (imagen RGB primaria y de muñeca), instrucciones en lenguaje natural y un vector de propiocepción de 9 dimensiones para predecir un *chunk* de 12 acciones consecutivas, que se ejecutan en el simulador LIBERO mediante un decodificador de acciones emparejado.

El repositorio incluye la política VLA fusionada (formato `transformers`/safetensors), el tokenizador, la configuración de preprocesado, las estadísticas de normalización del dataset y el decodificador `action_decoder-10000.pt`. No es un modelo de propósito general: está diseñado exclusivamente para evaluación en robótica simulada con LIBERO, y requiere componentes externos (código Φ-WAM, simulador LIBERO, modelo de acciones latentes de etapa 2 de UniVLA y el codificador DINOv2 ViT-B/14-reg) para funcionar.

Su relevancia radica en que forma parte de una línea de investigación reciente sobre modelos VLA con acciones latentes (paper arXiv:2612.06836), y el autor publica notas de reproducibilidad que señalan discrepancias entre la implementación liberada y las ecuaciones del paper, algo poco habitual y útil para quien quiera replicar resultados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Vision-language-action (VLA) basada en transformer; inicialización derivada de UniVLA y Llama 2 |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; decodificador en `.pt`) |
| Idiomas soportados | no disponible (instrucciones en lenguaje natural; idioma no especificado) |
| Licencia | Llama 2 Community License (con Acceptable Use Policy) |
| Formato de pesos | safetensors (política) y PyTorch `.pt` (decodificador de acciones) |

## Arquitectura y entrenamiento

La política es un modelo VLA que recibe dos vistas RGB (cámara primaria y de muñeca), una instrucción en lenguaje y 9 dimensiones de propiocepción, y produce un *chunk* de 12 acciones. El checkpoint corresponde a un ajuste fino de 10.000 pasos sobre las demostraciones de LIBERO-10 (Long) del dataset `openvla/modified_libero_rlds`. La inicialización VLA preentrenada y el modelo de acciones latentes de etapa 2 provienen de UniVLA (OpenDriveLab), y el pipeline de evaluación emplea el codificador DINOv2 ViT-B/14-reg con pesos preentrenados.

Una innovación destacable es el uso de acciones latentes en dos etapas: la política predice representaciones latentes que un decodificador emparejado (`action_decoder-10000.pt`) traduce a acciones ejecutables. El autor advierte de que, en la implementación liberada, el ajuste `"zero"` (supuestamente control-irrelevante) selecciona el índice 0 del codebook, cuyo embedding no es nulo, por lo que no coincide con la descripción del paper. También señala que este checkpoint usa dos cámaras y 9 dimensiones de propiocepción, a diferencia de la configuración de vista única de LIBERO-Plus del paper, por lo que los resultados no son directamente intercambiables.

## Capacidades

- Predicción de acciones robóticas en *chunks* de 12 pasos a partir de observaciones visuales, lenguaje y propiocepción.
- Procesamiento de dos vistas RGB simultáneas (primaria y de muñeca).
- Condicionamiento por instrucciones en lenguaje natural.
- Integración con el simulador LIBERO para tareas de manipulación de horizonte largo (suite LIBERO-10 Long).
- Acoplamiento con un decodificador de acciones latentes externo y con el modelo de acciones latentes de etapa 2 de UniVLA.
- No dispone de capacidades de generación de texto libre, tool calling, agentes ni visión general fuera del dominio robótico.

## Casos de uso

- Evaluación de políticas VLA en manipulación simulada: ejecutar `scripts/eval_libero_long.sh` sobre la suite LIBERO-10 con 50 episodios por tarea para medir la tasa de éxito de la política en tareas de horizonte largo.
- Investigación en acciones latentes: usar el checkpoint como referencia para estudiar el efecto de la etapa 2 latente y comparar con variantes de vista única o con otras inicializaciones VLA.
- Reproducción de resultados del paper: servir de base para replicar los experimentos de Φ-WAM, teniendo en cuenta las notas de reproducibilidad sobre el ajuste `"zero"` y la configuración de dos cámaras.
- Desarrollo de pipelines de control robótico simulado: integrar la política y el decodificador en un bucle de control que ejecute 1 acción por *chunk* predicho (horizonte por defecto del script de evaluación) o explore horizontes alternativos.
- Benchmarking comparativo de VLA: emplear el checkpoint como línea base frente a otras políticas entrenadas sobre LIBERO-10 para medir el impacto de arquitecturas, datos y estrategias de decodificación.
- Estudio de robustez y generalización: analizar el comportamiento de la política ante variaciones de instrucciones, vistas o propiocepción dentro del simulador LIBERO.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card no incluye tasas de éxito ni métricas numéricas de evaluación; únicamente describe el procedimiento de evaluación (suite LIBERO-10, 50 episodios por tarea, 1 acción ejecutada por *chunk*).

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el repositorio ocupa 15,2 GB, lo que da una cota inferior aproximada para cargar los pesos en precisión completa.
- GPU recomendadas: no disponible; el script de evaluación usa `CUDA_VISIBLE_DEVICES=0` y requiere GPU con soporte CUDA.
- Cabe en GPU de consumo: no disponible; depende del tamaño real de la política (no publicado) y del renderizado del simulador.
- Opciones de despliegue: no se mencionan vLLM, llama.cpp, Ollama ni TGI; el despliegue previsto es el script de evaluación de Φ-WAM con el simulador LIBERO y las dependencias de renderizado.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Φ-WAM LIBERO Long (este) | VLA con acciones latentes, 2 vistas + propiocepción 9D | no disponible | Llama 2 Community License | Hugging Face (shuaiyangX) |
| UniVLA (inicialización) | VLA con acciones latentes | no disponible | no disponible | Hugging Face (qwbu) y GitHub OpenDriveLab |
| Políticas LIBERO-10 de referencia | VLA sobre LIBERO | no disponible | variable | no disponible |

No se dispone de datos comparativos de rendimiento entre estos modelos en la información proporcionada.

## Limitaciones y advertencias

- El checkpoint no es un entorno de evaluación completo: requiere código Φ-WAM, simulador LIBERO, modelo de acciones latentes de etapa 2 y DINOv2 ViT-B/14-reg con sus pesos.
- Discrepancia documentada entre implementación y paper: el ajuste `"zero"` no produce un vector nulo real, sino el embedding del índice 0 del codebook.
- Configuración distinta a la del paper: dos cámaras y 9 dimensiones de propiocepción frente a la vista única de LIBERO-Plus, por lo que los resultados no son directamente comparables.
- Licencia Llama 2 Community License con Acceptable Use Policy; el uso comercial está sujeto a dichos términos y a los de los componentes upstream (UniVLA, DINOv2, datos).
- El decodificador `.pt` debe cargarse solo desde fuentes de confianza (riesgo de ejecución de código arbitrario con `torch.load`).
- Dominio muy restringido: solo robótica simulada LIBERO; no es apto para generación de texto, visión general ni agentes.
- No se han publicado métricas de rendimiento ni detalles de sesgos o alucinación para este checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/shuaiyangX/Phi-WAM-LIBERO-Long
- Paper: https://arxiv.org/abs/2612.06836
- Página del proyecto: https://phi-wam.netlify.app/
- Código y configuración: https://github.com/xieshuaiyang02/Phi-WAM
- Modelo de acciones latentes de etapa 2 (UniVLA): https://huggingface.co/qwbu/univla-latent-action-model
- Repositorio UniVLA: https://github.com/OpenDriveLab/UniVLA
- Licencia Llama 2: https://ai.meta.com/llama/use-policy
