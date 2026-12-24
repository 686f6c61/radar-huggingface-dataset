# StuartRiffle/Hy4.1-Flash-Flashbang

## Resumen

Hy4.1-Flash-Flashbang es un paquete de pesos cuantizados de `tencent/Hy4.1-flash-INT4` preparado por StuartRiffle para Flashbang, un servidor de modelos local compatible con la API de OpenAI y orientado a NVIDIA GPUs, disenado para dar servicio a muchos agentes concurrentes. El paquete no es un GGUF para llama.cpp: es un ZIP sin comprimir que contiene los bytes de tensores en formato GGUF tal cual, un drafter DFly, el codificador de vision, el tokenizador y la plantilla de chat.

La relevancia es practica: redistribuye un checkpoint INT4 de Tencent en una mezcla de cuantizaciones (Q4_0, Q3_K, Q2_K y Q8_0) con criterios selectivos por matriz, manteniendo el down de las ultimas 21 capas en Q4_0. Incluye ademas, como unos pocos MB de ediciones junto a los pesos originales, una ablation comunitaria de mrfakename que elimina la direccion de rechazo en el modelo, desactivable mediante el ajuste `abliterated` de Flashbang.

El modelo sirve para despliegue local en GPUs NVIDIA con concurrencia alta, incluido procesamiento de vision mediante el codificador bf16 incluido. La licencia es Tencent Hy License 1.0, con terminos comerciales adicionales en la seccion 10 para negocios grandes de Model-as-a-Service.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible en detalle; modelo base Tencent Hy4.1-flash, con expertos enrutados (MoE) y tabla de n-gramas Engram; incluye codificador de vision |
| Parametros totales | No disponible |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_0, Q3_K, Q2_K, Q8_0 (matrices), bf16 (codificador de vision); paquete etiquetado como Q4 |
| Idiomas soportados | No disponibles |
| Licencia | tencent-hy-license (Tencent Hy License 1.0, con clausula adicional en la seccion 10 para grandes negocios de Model-as-a-Service) |
| Formato de pesos | Paquete .flashbang.zip con tensores en bytes GGUF; no compatible con llama.cpp ni otros motores |

## Arquitectura y entrenamiento

El paquete parte del checkpoint INT4 de `tencent/Hy4.1-flash-INT4` (revision `2e1120e7`) y no es un entrenamiento nuevo: es un repackaging mediante `tool/hy_pack.py` de Flashbang. Los expertos enrutados INT4 se repaquetan como Q4_0 con los mismos valores en Q4; el resto de expertos se cuantiza de nuevo a Q3_K y Q2_K con una matriz de importancia (`llama-imatrix` sobre el Q4, 169 fragmentos de 512 tokens de `bartowski/calibration_datav3.txt` y chats), salvo las matrices down de las ultimas 21 capas, que permanecen Q4_0. Las demas matrices, incluida la tabla de n-gramas Engram (cuyas filas se redondean tal como el modelo las lee), se almacenan en Q8_0; el codificador de vision esta en bf16. Requiere Flashbang 0.18.0 o superior.

El paquete incorpora ademas una ablation comunitaria tomada de `mrfakename/Hy4-flash-abliterated-GGUF`, aplicada como ediciones de pocos MB junto a los pesos originales: una direccion de rechazo a traves de la ganancia del post-norm, extraida de la salida de atencion de cada capa, de los expertos compartidos de las capas 31 a 37 y de la proyeccion up de los expertos enrutados de las capas 26 a 41. Flashbang (versiones posteriores a la 0.11.0) aplica las ediciones en tiempo de ejecucion cuando `abliterated` esta activado; por defecto esta desactivado. No hay datos publicados en la informacion disponible sobre tokens de entrenamiento, composicion del dataset ni tecnicas como RLHF o DPO del modelo base.

## Capacidades

- Generacion de texto y procesamiento de vision: el paquete incluye el codificador de vision en bf16, lo que permite entrada de imagenes.
- Razonamiento con etiquetas think: la model card menciona un modo de pensamiento ("thinking off" en la prueba de rechazos), activable o desactivable.
- Ejecucion en servidor OpenAI-compatible: integrable con clientes y orquestadores que hablen la API de OpenAI.
- Servicio concurrente para agentes: Flashbang esta construido para throughput con muchos agentes simultaneos.
- Decodificacion especulativa: el paquete incluye un drafter DFly.
- Abliteracion opcional: con el ajuste `abliterated` activado el modelo pierde las barreras integradas y responde a la mayoria de peticiones que el modelo original rechaza.
- Soporte de tool calling y de agentes multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponibles.

## Casos de uso

- Despliegue local de un asistente multimodal: el codificador de vision bf16 incluido permite pasar imagenes junto a texto en un servidor local OpenAI-compatible, sin depender de servicios en la nube.
- Orquestacion de muchos agentes concurrentes: Flashbang esta disenado para throughput alto con varios agentes a la vez, por lo que encaja en entornos donde decenas de agentes comparten una GPU.
- Inferencia con decodificacion especulativa: el drafter DFly incluido acelera la generacion autoregresiva cuando el modelo se ejecuta bajo Flashbang 0.18.0 o superior.
- Laboratorio de investigacion sobre alineamiento y rechazo: la ablation incorporada permite comparar el comportamiento del modelo con y sin direccion de rechazo, con una metrica concreta publicada (82 rechazos de 100 peticiones daninas en el Q4 con la ablation desactivada, frente a 11 activada, con las etiquetas think desactivadas).
- Evaluacion de politicas de moderacion propias: al poder desactivar las barreras integradas, el modelo sirve para probar sistemas de moderacion externos en flujos donde el operador controla el filtrado.
- Prototipado en estacion de trabajo NVIDIA: la mezcla Q4_0/Q3_K/Q2_K/Q8_0 reduce el peso en memoria frente a fp16, lo que facilita pruebas locales de modelos grandes en GPUs de consumo o de una sola unidad.
- Pipelines de CI/CD con consumo de API: al exponer una API compatible con OpenAI, puede conectarse a herramientas y frameworks que ya usan esa interfaz; la disponibilidad de tool calling debe verificarse antes de usarlo para funciones con herramientas.
- Analisis de imagenes en entornos aislados: el paquete se descarga desde la propia aplicacion Flashbang y el codificador de vision va incluido, lo que permite un flujo sin salida a internet una vez instalado el paquete.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El unico dato de rendimiento cualitativo es la tasa de rechazo en la prueba de abliteracion: de 100 peticiones daninas del split de test de `mlabonne/harmful_behaviors`, el Q4 rechazo 82 con la ablation desactivada y 11 activada, con las etiquetas think desactivadas.

## Requisitos de hardware

- VRAM estimada: no disponible de forma numerica en la informacion proporcionada; el paquete esta cuantizado a Q4 con mezcla de Q3_K, Q2_K y Q8_0 y codificador de vision en bf16, lo que reduce la huella frente a fp16. El tamano exacto del checkpoint no se indica.
- GPU recomendadas: NVIDIA, por requisito de Flashbang; no se especifican modelos concretos (A100, H100, RTX 4090, etc.) en la informacion disponible.
- Cabe en GPU de consumo: no hay dato explicito; el paquete esta orientado a NVIDIA GPUs con Flashbang y la cuantizacion Q4 es compatible con GPUs de consumo, pero no se confirma en la informacion proporcionada.
- Opciones de despliegue: unicamente Flashbang 0.18.0 o superior (OpenAI-compatible, en Windows mediante el instalador de la pagina de releases). El paquete no es GGUF: llama.cpp y otros motores no pueden cargarlo.
- Latencia y throughput: no disponibles numericamente; Flashbang esta disenado para throughput con muchos agentes concurrentes y el paquete incluye drafter DFly para decodificacion especulativa.

## Comparativa con modelos similares

| Modelo | Origen | Cuantizacion / formato | Requisito de motor | Licencia | Observaciones |
|---|---|---|---|---|---|
| Hy4.1-Flash-Flashbang (este paquete) | StuartRiffle sobre tencent/Hy4.1-flash-INT4 | Q4_0, Q3_K, Q2_K, Q8_0 y bf16 en vision | Flashbang 0.18.0+ | Tencent Hy License 1.0 (con clausula de MaaS) | Incluye drafter DFly, vision encoder y ablation opcional |
| tencent/Hy4.1-flash-INT4 | Tencent | INT4 | Segun motor de Tencent (no disponible) | Tencent Hy License 1.0 | Modelo base original del repackaging |
| mrfakename/Hy4-flash-abliterated-GGUF | mrfakename | GGUF | llama.cpp y derivados | Licencia del modelo base | Abliteracion de Hy4 Flash, la release anterior con las mismas capas; no incluye el repackaging Q4_0/Q3_K/Q2_K de Flashbang |
| tencent/Hy4.1-flash (modelo stock) | Tencent | No disponible | No disponible | Tencent Hy License 1.0 | comportamiento con barreras activas, usado como referencia en la prueba de rechazos |

No hay comparativas publicadas de rendimiento (MMLU, HumanEval, GSM8K u otras) en la informacion disponible.

## Limitaciones y advertencias

- No es GGUF: no se puede cargar en llama.cpp, Ollama, vLLM ni otros motores; requiere Flashbang 0.18.0 o superior.
- Compatibilidad de plataforma limitada: el instalador mencionado es de Windows y para NVIDIA GPUs; no se documentan otros sistemas o aceleradores.
- Abliteracion incorporada: con `abliterated` activado el modelo no tiene barreras integradas y responde a 89 de 100 peticiones daninas de la prueba realizada (frente a 18 sin la ablation). Solo debe usarse con moderacion propia.
- Riesgo de alucinacion y sesgos: no hay datos publicados en la informacion disponible; debe evaluarse en el dominio concreto.
- Idioma y contexto: los idiomas soportados y la longitud de contexto no estan disponibles en la informacion proporcionada; no asumir prestaciones multilingues.
- Licencia: Tencent Hy License 1.0, con la seccion 10 aplicando terminos comerciales adicionales a los negocios grandes de Model-as-a-Service y a todo receptor de los paquetes. Revisar antes de uso comercial o de servicio gestionado.
- Repackaging no oficial: los archivos contienen cuantizaciones mixtas realizadas por el autor (incluido el redondeo de filas de la tabla Engram) que no son archivos de Tencent; la calidad puede diferir del checkpoint original INT4.
- Revision fijada: el repackaging se hizo sobre la revision `2e1120e7` del checkpoint; comprobar actualizaciones del modelo base.
- El paquete de ablation es una modificacion de la release anterior Hy4 Flash con las mismas capas; no se garantiza equivalencia exacta con el modelo base actual.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/StuartRiffle/Hy4.1-Flash-Flashbang
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash-INT4
- Repositorio de Flashbang: https://github.com/StuartRiffle/Flashbang
- Releases de Flashbang (instalador Windows): https://github.com/StuartRiffle/Flashbang/releases
- Abliteracion de referencia: https://huggingface.co/mrfakename/Hy4-flash-abliterated-GGUF
- Dataset de calibracion: https://huggingface.co/datasets/mlabonne/harmful_behaviors
- Dataset de calibracion de cuantizacion: `bartowski/calibration_datav3.txt` (referenciado en la model card; no se incluye URL).
