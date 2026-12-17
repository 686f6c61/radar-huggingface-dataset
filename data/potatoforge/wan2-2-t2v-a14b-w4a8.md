# PotatoForge/Wan2.2-T2V-A14B-W4A8

## Resumen

Wan2.2-T2V-A14B-W4A8 es una cuantizacion W4A8 del modelo de generacion de video texto-a-video Wan 2.2 T2V A14B, publicado por el usuario PotatoForge. El modelo base, desarrollado por Wan-AI (Alibaba), es un modelo de difusion de 14.000 millones de parametros especializado en sintetizar video a partir de descripciones textuales. Esta version cuantizada reduce el peso de los pesos a 4 bits con activaciones de 8 bits en las capas lineales del transformer, lo que permite ejecutar el modelo en GPUs de consumo con VRAM limitada.

El paquete se distribuye en dos ficheros safetensors de 8,39 GB cada uno: uno para la fase de alto ruido (*high noise*) y otro para la de bajo ruido (*low noise*), siguiendo el esquema de muestreo en dos etapas caracteristico de Wan 2.2. La cuantizacion afecta a las 400 capas lineales de los bloques del transformer, mientras que el resto de capas mantiene la precision FP16 del modelo original. El autor indica que ambos ficheros cargan y renderizan en ComfyUI sobre una GTX 1660 Super, aunque no se ha comparado la calidad de salida frente a la version FP16.

La relevancia de esta ficha radica en que permite evaluar una alternativa de bajo coste computacional para generacion de video local, con licencia Apache 2.0 y compatibilidad directa con flujos de trabajo de ComfyUI. No obstante, la ausencia de calibracion GPTQ y de evaluaciones comparativas frente al modelo original introduce incertidumbre sobre la degradacion de calidad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion (transformer) para texto-a-video, con fase high noise y low noise |
| Parametros totales | 14B (modelo base Wan2.2-T2V-A14B) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | W4A8 (pesos 4 bits, activaciones 8 bits) en 400 capas lineales del transformer; resto en FP16 |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (dos ficheros de 8,39 GB cada uno) |

## Arquitectura y entrenamiento

El modelo base Wan2.2-T2V-A14B es un modelo de difusion de 14.000 millones de parametros disenado para generacion de video a partir de texto, estructurado en dos modelos complementarios: uno de alto ruido y otro de bajo ruido, que se aplican secuencialmente durante el proceso de muestreo. Esta version cuantizada mantiene la arquitectura del transformer original, pero sustituye la precision de las 400 capas lineales de los bloques del transformer por una representacion W4A8, dejando el resto de componentes en FP16.

El proceso de cuantizacion no empleo calibracion GPTQ, segun indica el autor. Esto implica que los factores de escala se obtuvieron sin un conjunto de calibracion supervisado, lo que puede afectar a la fidelidad numerica en comparacion con metodos calibrados. No se dispone de informacion sobre el dataset de entrenamiento del modelo base, el numero de tokens de video utilizados, ni sobre tecnicas de ajuste como RLHF o DPO, ya que la model card de esta version cuantizada no los detalla y no se ha accedido a la ficha del modelo original.

## Capacidades

- Generacion de video a partir de prompts textuales (text-to-video), con resolucion y duracion no especificadas en la informacion disponible.
- Muestreo en dos etapas mediante los modelos high noise y low noise, que permite controlar la progresion del ruido en la difusion.
- Integracion con ComfyUI mediante carga directa de los ficheros en `ComfyUI/models/diffusion_models`.
- Compatibilidad con flujos de trabajo Wan 2.2 14B T2V existentes, sustituyendo los modelos originales por las versiones cuantizadas.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso ni soporte multilingue en la informacion disponible.
- No se documentan modos especiales como thinking mode, vision o audio.

## Casos de uso

- Generacion de video local en equipos con GPU de gama media: el modelo cuantizado a W4A8 reduce la huella de VRAM lo suficiente para ejecutarse en tarjetas como la GTX 1660 Super, segun el autor, lo que permite prototipar video generativo sin acceso a GPUs de datacenter.
- Creacion de clips para redes sociales y contenido editorial: con dos ficheros de 8,39 GB, un flujo de ComfyUI puede generar tomas cortas a partir de prompts descriptivos, adecuado para equipos pequenos que necesitan material visual sin depender de servicios en la nube.
- Prototipado rapido de ideas visuales en diseno de producto: la generacion texto-a-video permite explorar conceptos de animacion o storyboards antes de pasar a produccion, con la ventaja de ejecucion local y licencia Apache 2.0.
- Investigacion en cuantizacion de modelos de difusion: al ser una cuantizacion W4A8 sin calibracion GPTQ, sirve como caso de estudio para medir el impacto de la cuantizacion en la calidad de video generado frente al modelo FP16.
- Integracion en pipelines de ComfyUI para automatizacion de contenido: los ficheros se cargan como reemplazo directo de los modelos originales en flujos Wan 2.2 14B T2V, lo que facilita migrar flujos existentes a una version mas ligera.
- Demostraciones y pruebas de concepto en entornos con VRAM limitada: la reduccion a 4 bits en pesos permite evaluar el modelo base en hardware consumer, aunque la calidad no esta comparada oficialmente con FP16.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Los dos ficheros suman 16,8 GB en disco; en inferencia, el modelo high noise y el low noise se cargan por separado o secuencialmente, por lo que la VRAM necesaria depende del flujo de ComfyUI y del overhead de activaciones, no cuantificado en la informacion.
- GPU recomendadas: no se especifican GPUs de datacenter (A100, H100) en la informacion. El autor confirma ejecucion en una GTX 1660 Super (6 GB de VRAM) dentro de ComfyUI.
- Cabe en GPU consumer: si, al menos en GTX 1660 Super segun el autor, aunque no se detallan resolucion, duracion de video ni latencia.
- Opciones de despliegue: ComfyUI con soporte W4A8; no se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un modelo de difusion de video en este formato).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wan2.2-T2V-A14B-W4A8 (este) | 14B (cuantizado W4A8) | No disponible | No disponible | Apache-2.0 | Hugging Face (PotatoForge) |
| Wan-AI/Wan2.2-T2V-A14B (base) | 14B | No disponible | No disponible | Apache-2.0 | Hugging Face (Wan-AI) |
| Otros modelos T2V de ~14B | No disponible | No disponible | No disponible | No disponible | No disponible |

La unica comparativa directa disponible es con el modelo base Wan-AI/Wan2.2-T2V-A14B, del que esta version es una cuantizacion W4A8. No se dispone de datos de rendimiento ni de calidad comparada entre ambos, ni de otros modelos texto-a-video comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La calidad de salida no ha sido comparada frente a la version FP16 del modelo base, por lo que se desconoce el grado de degradacion introducido por la cuantizacion W4A8.
- La cuantizacion no empleo calibracion GPTQ, lo que puede producir errores numericos mayores que metodos calibrados.
- Solo se cuantizaron las 400 capas lineales de los bloques del transformer; el resto permanece en FP16, por lo que el ahorro de VRAM es parcial.
- No hay informacion sobre sesgos, riesgo de alucinacion visual, limitaciones de contexto o idioma, ni sobre el dataset de entrenamiento del modelo base.
- La licencia Apache-2.0 permite uso comercial, pero se recomienda verificar las condiciones del modelo base Wan-AI/Wan2.2-T2V-A14B y de cualquier componente adicional.
- El repo tiene 0 descargas y 0 likes en el momento de la consulta, lo que indica ausencia de validacion comunitaria.
- Requiere una version de ComfyUI con soporte W4A8; versiones anteriores no cargaran los ficheros.
- No se especifican resolucion, duracion maxima de video ni requisitos de VRAM en inferencia, datos criticos para planificar produccion.

## Enlaces

- Hugging Face (este modelo): https://huggingface.co/PotatoForge/Wan2.2-T2V-A14B-W4A8
- Modelo base: https://huggingface.co/Wan-AI/Wan2.2-T2V-A14B
