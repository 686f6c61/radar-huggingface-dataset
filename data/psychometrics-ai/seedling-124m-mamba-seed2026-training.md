# psychometrics-ai/seedling-124m-mamba-seed2026-training

## Resumen

Seedling-124m-mamba-seed2026-training es un modelo de generacion de texto de 124 millones de parametros, publicado bajo el identificador `psychometrics-ai/seedling-124m-mamba-seed2026-training` en Hugging Face. Forma parte de la suite Seedling del autor psychometrics-ai, un conjunto de modelos pequenos orientados, a tenor del nombre y la tematica del proyecto, a tareas de evaluacion psicometrica o de generacion de texto controlada.

El nombre del repositorio indica que se trata de un modelo de arquitectura Mamba (modelo de espacio de estados) con una semilla de entrenamiento concreta (seed2026). El modelo se distribuye bajo licencia MIT, con la libreria `transformers` y la etiqueta de pipeline `text-generation`. Actualmente el modelo no ha publicado benchmarks ni documentacion tecnica detallada: la model card indica explicitamente que el entrenamiento sigue en curso y que la documentacion se completara al finalizar.

Su relevancia practica reside en que permite estudiar e integrar modelos Mamba de tamano reducido (124M parametros) en entornos con recursos limitados, con una licencia permisiva (MIT) que facilita su uso comercial y su estudio comparativo frente a transformers densos del mismo orden de magnitud.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mamba (modelo de espacio de estados), segun el nombre del modelo |
| Parametros totales | 124M (segun el nombre del modelo) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en formato original; compatible con transformaciones estandar a 8/4 bits via herramientas de terceros) |
| Idiomas soportados | Ingles (etiqueta `language: en`) |
| Licencia | MIT |
| Formato de pesos | Pesos de Hugging Face (libreria `transformers`); tamano del repo 1.6 GB |

## Arquitectura y entrenamiento

La arquitectura, segun el nombre del repositorio, es un modelo Mamba de 124 millones de parametros. Los modelos Mamba son modelos de espacio de estados (SSM) de tipo selectivo que reemplazan la atencion de los transformers por una recurrencia linealmente escalable en la longitud de la secuencia. Esta caracteristica reduce el coste computacional de inferencia de secuencias largas frente a la atencion cuadratica clasica.

El repositorio incluye una semilla especifica (`seed2026`) en el identificador, lo que sugiere que forma parte de un experimento de replicabilidad o de barrido de semillas dentro de la suite Seedling. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, si se aplico RLHF/DPO o ajuste por preferencias, ni sobre innovaciones tecnicas adicionales. La model card advierte de que el entrenamiento esta en curso y que la informacion detallada se publicara al finalizar.

## Capacidades

- Generacion de texto autoregresiva en ingles.
- Base para experimentos de arquitectura SSM de tamano reducido (124M).
- Compatibilidad con la libreria `transformers` y, por tanto, con el ecosistema de pipelines de generacion de texto.
- Soporte de tool calling / function calling: no disponible (no declarado en la model card).
- Soporte de agentes y razonamiento multi-paso: no disponible (no declarado).
- Capacidades multilingues: solo ingles declarado.
- Capacidades especiales (modo de razonamiento, vision, audio): no disponible.
- Posibilidad de ajuste fino (fine-tuning) en tareas concretas dado su tamano reducido y su licencia MIT.

## Casos de uso

- **Experimentacion academica con arquitecturas SSM**: uso de un modelo Mamba de 124M como caso de estudio para comparar curvas de aprendizaje y estabilidad de entrenamiento frente a transformers densos del mismo tamano, gracias a que el identificador incluye la semilla usada.
- **Prototipado rapido de pipelines de generacion de texto**: el modelo cabe en memoria de consumer GPU y puede integrarse en scripts de evaluacion mediante `transformers` sin infraestructura dedicada.
- **Generacion de texto en ingles para tareas de baja latencia**: al tratarse de un SSM linealmente escalable, es adecuado para experimentos de generacion de secuencias medianas o largas con presupuesto computacional reducido.
- **Ajuste fino especifico de dominio**: la licencia MIT permite adaptar el modelo con LoRA o ajuste completo en un dataset propio de un dominio concreto (por ejemplo, texturizacion de formularios o generacion de texto tecnico en ingles) en una unica GPU.
- **Banco de pruebas de cuantizacion**: por su tamano, es idoneo para testear pipelines de cuantizacion (8 bits, 4 bits) y medir degradacion de perplejidad o calidad de generacion antes de aplicar esas tecnicas a modelos mayores.
- **Evaluacion de metodologia psicometrica**: dado el perfil del autor (`psychometrics-ai`), el modelo puede emplearse como sujeto de pruebas en estudios de medicion de sesgos, consistencia o variabilidad de respuestas generadas en ingles.
- **Base para ablaciones de semilla**: el nombre del repositorio sugiere que puede combinarse con otras semillas de la suite para estudiar varianza de entrenamiento en modelos de 124M parametros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica que el entrenamiento esta en curso y que la documentacion se anadira al finalizar.

## Requisitos de hardware

- **VRAM estimada para inferencia**: un modelo de 124M parametros en precision completa (FP32) ocupa aproximadamente 0,5 GB de pesos; en FP16/BF16, unos 0,25 GB. El tamano de repositorio de 1,6 GB sugiere que puede incluir pesos en FP32 junto con el estado del optimizador u otros artefactos de entrenamiento.
- **GPU recomendadas**: cualquier GPU con al menos 2 GB de VRAM es suficiente para inferencia en precision media; para ajuste fino completo se recomienda al menos 8 GB (por ejemplo, RTX 3060/4060 o superior). No es necesario recurrir a A100, H100 ni a GPU de datacenter.
- **Cabe en consumer GPU**: si, en practicamente cualquier GPU consumer moderna (RTX 2060 en adelante) y tambien en CPU para generacion de baja velocidad.
- **Opciones de despliegue**: `transformers` (libreria declarada). No se declara soporte explicito para vLLM, llama.cpp, Ollama ni TGI; al ser un modelo Mamba, el soporte en runtimes como llama.cpp depende del backend de SSM disponible en la version utilizada.
- **Latencia y throughput estimados**: no disponibles. Al tratarse de 124M parametros, la latencia esperada es baja en GPU consumer, pero no se han publicado mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Arquitectura | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| seedling-124m-mamba-seed2026-training | 124M | No disponible | Mamba (SSM) | MIT | Hugging Face |
| GPT-2 (base) | 124M | 1.024 tokens | Transformer denso | MIT | Hugging Face |
| Mamba-130M | 130M | No especificado en este repositorio | Mamba | Apache 2.0 | Hugging Face / GitHub |
| Pythia-160M | 160M | 2.048 tokens | Transformer denso | Apache 2.0 | Hugging Face |

La comparativa es estructural: ninguno de los modelos de la tabla comparte el mismo dataset de entrenamiento ni el mismo procedimiento de evaluacion. No hay datos de rendimiento publicados para el modelo principal que permitan una comparacion numerica fiable.

## Limitaciones y advertencias

- **Modelo en entrenamiento**: la model card advierte de que el entrenamiento sigue en curso. Los pesos actuales pueden estar incompletos o no representar el rendimiento final.
- **Sin documentacion tecnica**: no hay informacion publicada sobre datos de entrenamiento, procedimiento de alineamiento (RLHF/DPO) ni metodos de evaluacion, por lo que no es posible caracterizar sesgos, comportamiento en produccion ni calidad de generacion.
- **Solo ingles**: el modelo esta etiquetado unicamente para ingles; no se espera un rendimiento adecuado en castellano u otros idiomas.
- **Riesgo de alucinacion**: como cualquier modelo autoregresivo de generacion de texto de 124M parametros, es propenso a generar contenido plausible pero incorrecto, especialmente en dominios especializados.
- **Contexto no documentado**: no se conoce la longitud de contexto efectiva, lo que impide garantizar el comportamiento en tareas de contexto largo pese a la arquitectura SSM.
- **Licencia MIT**: permite uso comercial sin restricciones adicionales, pero no incluye garantia alguna sobre calidad o idoneidad; el autor no asume responsabilidad por el uso.
- **Soporte de herramientas no declarado**: no consta soporte de tool calling, agentes ni modos de razonamiento estructurado, por lo que no debe asumirse su disponibilidad en produccion sin validacion previa.
- **Ecosistema de inferencia**: el soporte de Mamba en herramientas como vLLM, TGI o llama.cpp puede requerir versiones concretas o no estar disponible, lo que limita las opciones de despliegue en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/psychometrics-ai/seedling-124m-mamba-seed2026-training
- Perfil del autor en Hugging Face: https://huggingface.co/psychometrics-ai
- Repositorio de referencia de Mamba (State Space Models): https://github.com/state-spaces/mamba
- Libreria `transformers`: https://huggingface.co/docs/transformers
