# VoVanPhuc/HarmoChrono-v2

## Resumen

HarmoChrono v2 es una familia de modelos de audio en streaming desarrollada por VoVanPhuc para aislamiento de voz, mejora del habla, separacion de musica y seleccion de hablante objetivo. A diferencia de los modelos generativos de texto, se trata de redes de procesamiento de audio en tiempo real (audio-to-audio) con arquitecturas muy compactas: entre 3.2M y 25.8M de parametros segun el preset, con retardos algorítmicos de 32 a 72.67 ms sobre grafos de 10 ms.

La familia incluye diez presets que cubren tres tareas principales: aislamiento de voz y mejora del habla a 48 kHz y 16 kHz, separacion de voces y musica de fondo en estereo a 48 kHz, y bloqueo de voz (Voice Lock) para mantener o silenciar a un hablante concreto mediante una muestra de referencia. Todos los pesos se publican bajo licencia Apache 2.0, lo que permite uso comercial, y se distribuyen en ONNX (FP32 e INT8, con FP16, INT4 y grafos WebGPU en algunos presets), Core ML y PyTorch.

Su relevancia actual radica en que ofrece procesamiento de audio de baja latencia ejecutable en CPU, en navegador con WebGPU y en dispositivos Apple con Core ML, con tamanos INT8 de solo 4 a 29.3 MB. Esto lo hace adecuado para aplicaciones en tiempo real (videollamadas, karaoke, microfonos) donde no es viable desplegar modelos de audio pesados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (redes de audio en streaming, grafos de 10 ms) |
| Parametros totales | 3.2M a 25.8M segun preset (ver tabla de presets) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (procesamiento de audio en streaming por tramas de 10 ms) |
| Tipos de cuantizacion | FP32, FP16, INT8, INT4 (segun preset); grafos WebGPU |
| Idiomas soportados | en, vi, multilingual |
| Licencia | Apache 2.0 |
| Formato de pesos | PyTorch (model.pt), ONNX (FP32/INT8/FP16/INT4), Core ML, grafos WebGPU |

Detalle de presets:

| Preset | Tarea | Audio | Parametros | Retardo | Fichero INT8 |
|---|---|---|---:|---:|---:|
| `base` | Aislamiento de voz | 48 kHz mono | 12.5M | 52.67 ms | 15.5 MB |
| `pro` | Aislamiento de voz | 48 kHz mono | 22.6M | 52.67 ms | 27.6 MB |
| `base_16k` | Aislamiento de voz | 16 kHz mono | 11.5M | 50 ms | 13.1 MB |
| `pro_16k` | Aislamiento de voz | 16 kHz mono | 21.4M | 50 ms | 24.7 MB |
| `se_base_48k` | Mejora del habla | 48 kHz mono | 12.5M | 52.67 ms | 15.5 MB |
| `se_pro_48k` | Mejora del habla | 48 kHz mono | 22.6M | 52.67 ms | 26.5 MB |
| `sep_base_48k` | Voces y musica de fondo | 48 kHz estereo | 14.1M | 52.67 ms | 16.4 MB |
| `sep_pro_48k` | Voces y musica de fondo | 48 kHz estereo | 25.8M | 72.67 ms | 29.3 MB |
| `tse_16k` | Voice Lock (mantener o silenciar un hablante) | 16 kHz mono | 13.8M | 50 ms | 15.0 MB |
| `lite_16k` | Eliminacion de ruido en un hilo de CPU, muestra de voz opcional | 16 kHz mono | 3.2M | 32 ms | 4.0 MB |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna de las redes (tipo de capas, atencion o convoluciones), por lo que este dato queda como no disponible. Lo que si se especifica es que se trata de modelos de audio en streaming que operan sobre grafos de 10 ms, con retardos algorítmicos de 32 a 72.67 ms; los grafos de navegador que procesan 8 tramas por llamada anaden 70 ms adicionales.

Los pesos se entrenaron desde cero (segun la seccion de licencia) y se publican en PyTorch, ONNX y Core ML. El codificador de hablante utilizado, `speakers/campp_192.onnx`, es 3D-Speaker CAM++ de Alibaba, tambien bajo Apache 2.0, y es el componente que permite la seleccion de hablante objetivo en Voice Lock. No se dispone de informacion sobre el numero de tokens o horas de audio de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de refinamiento como RLHF o DPO (no aplicables en este tipo de modelos).

## Capacidades

- Aislamiento de voz: separa la voz del ruido de fondo en audio mono a 48 kHz y 16 kHz.
- Mejora del habla (speech enhancement): reduce ruido y artefactos en grabaciones de voz.
- Eliminacion de ruido: supresion de ruido en tiempo real, incluido el preset `lite_16k` disenado para un solo hilo de CPU.
- Separacion de musica y voces: extrae voces y musica de fondo de una mezcla estereo a 48 kHz, util para karaoke y produccion musical.
- Voice Lock / target speaker extraction: mantiene o silencia a un hablante concreto a partir de una muestra de referencia de unos 10 segundos de habla clara.
- Procesamiento en streaming con baja latencia (32 a 72.67 ms de retardo algorítmico).
- Ejecucion en CPU, en navegador con WebGPU y en dispositivos Apple con Core ML.
- Soporte multilingue (en, vi, multilingual), con comportamiento diferenciado en la tarea de silenciado segun idioma.
- No es un modelo generativo de texto: no ofrece generacion de texto, codigo, matematicas, vision ni tool calling.

## Casos de uso

- Videollamadas y conferencias en tiempo real: el preset `tse_16k` (Voice Lock) permite mantener la voz del usuario y silenciar a otros hablantes usando una muestra de referencia, con 50 ms de retardo, adecuado para procesar audio de microfono en directo.
- Limpieza de grabaciones de voz: `se_base_48k` o `se_pro_48k` eliminan ruido de fondo en grabaciones mono a 48 kHz, utiles para podcasts, entrevistas o notas de voz antes de su publicacion.
- Karaoke y separacion de pistas: `sep_base_48k` y `sep_pro_48k` extraen voces y musica de fondo de mezclas estereo a 48 kHz, permitiendo generar pistas instrumentales o vocales por separado.
- Aplicaciones web en el navegador: los grafos WebGPU permiten ejecutar la eliminacion de ruido directamente en el cliente sin servidor, con un coste adicional de 70 ms cuando se procesan 8 tramas por llamada.
- Aplicaciones moviles y de escritorio en Apple: los paquetes Core ML (presentes en todos los presets excepto `lite_16k`) permiten integrar el aislamiento de voz en apps nativas de macOS/iOS.
- Eliminacion de ruido en dispositivos con recursos limitados: `lite_16k` (3.2M de parametros, 4.0 MB en INT8, 32 ms de retardo) esta pensado para ejecutarse en un solo hilo de CPU, por ejemplo en microfonos o sistemas embebidos.
- Transcripcion y ASR como preprocesado: el aislamiento de voz y la mejora del habla pueden aplicarse antes de un sistema de reconocimiento de voz para reducir errores en entornos ruidosos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card enlaza a una pagina de resultados y limites (`docs/BENCHMARKS.md#harmochrono-lite`) en el repositorio de GitHub, pero no se incluyen cifras en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en sentido estricto, ya que los modelos estan disenados para ejecutarse en CPU, navegador (WebGPU) y dispositivos Apple (Core ML). Los tamanos de fichero INT8 van de 4.0 MB (`lite_16k`) a 29.3 MB (`sep_pro_48k`), lo que implica huellas de memoria muy reducidas.
- GPU recomendadas: no se especifican GPU concretas; se menciona ejecucion en CPU, WebGPU (navegador) y Core ML (Apple). No hay datos sobre A100, H100 o RTX 4090.
- Cabe en GPU consumer: si, por el reducido tamano de los modelos (hasta 25.8M de parametros), aunque la model card no detalla requisitos especificos por GPU.
- Opciones de despliegue: SDK de Python (`harmochrono>=1.3.0`), ONNX Runtime, Core ML, WebGPU en navegador. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a este tipo de modelo).
- Latencia y throughput estimados: retardo algoritmico de 32 ms (`lite_16k`), 50 ms (presets de 16 kHz) y 52.67 a 72.67 ms (presets de 48 kHz); los grafos de navegador que procesan 8 tramas por llamada anaden 70 ms. No se proporcionan cifras de throughput.

## Comparativa con modelos similares

No se han proporcionado datos de benchmarks ni comparativas con otros modelos de separacion de fuentes o aislamiento de voz en la informacion disponible. Como referencia estructural, la familia HarmoChrono v2 se compara internamente con los pesos anteriores de `VoVanPhuc/HarmoChrono`, que mantienen su propia licencia no comercial; no se dispone de datos para comparar con alternativas externas como Demucs, DeepFilterNet o similares.

## Limitaciones y advertencias

- Los modelos de aislamiento de voz y mejora del habla pueden dejar respiraciones, bebes llorando, perros ladrando y personas hablando de fondo; en ruido fuerte pueden danar palabras. Se recomienda probarlos con grabaciones propias antes de confiar en ellos.
- Voice Lock necesita unos 10 segundos de habla clara de una persona; aun asi puede filtrar otras voces o perder palabras del hablante inscrito. El modo de silenciado elimina menos en ingles que en vietnamita. No debe usarse para autenticacion de hablante.
- `lite_16k` sin muestra de voz elimina ruido, no otras personas; con muestra puede silenciar por error a su propietario.
- Los modelos de musica funcionan mejor en mezclas completas; canciones muy dispersas y grabaciones en directo pueden dejar restos de voz en la pista de acompanamiento.
- Los pesos anteriores en `VoVanPhuc/HarmoChrono` conservan su licencia no comercial, distinta de la Apache 2.0 de esta version.
- El autor planea actualizar los pesos de este repositorio, por lo que se recomienda fijar `revision=` en produccion.
- No se dispone de informacion sobre sesgos ni sobre el riesgo de alucinacion, ya que no es un modelo generativo de texto.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/VoVanPhuc/HarmoChrono-v2
- Codigo fuente y SDK: https://github.com/vovanphuc/HarmoChrono
- Guia de Python: https://github.com/vovanphuc/HarmoChrono/blob/main/docs/USAGE.md
- Guia de Core ML: https://github.com/vovanphuc/HarmoChrono/tree/main/integrations/coreml
- Resultados y limites: https://github.com/vovanphuc/HarmoChrono/blob/main/docs/BENCHMARKS.md#harmochrono-lite
- Pesos anteriores (licencia no comercial): https://huggingface.co/VoVanPhuc/HarmoChrono
- 3D-Speaker CAM++ (codificador de hablante): https://github.com/modelscope/3D-Speaker
