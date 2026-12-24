# tetiai/euphon-backchannel-r-mlx

## Resumen
Euphon Backchannel-R MLX es la conversión a MLX (Apple Silicon) del clasificador de texto Euphon Backchannel-R, desarrollado por tetiai. Su función es recibir el texto que el usuario ha dicho hasta el momento en una conversación y devolver la reacción de escucha (backchannel) adecuada entre 14 categorías posibles, útil para agentes de voz y sistemas de gestión de turnos. Se distribuye en cuantizaciones de 4 y 8 bits y en precisión de 16 bits, con 60.963.086 parámetros de pesos.

El modelo es un fine-tuning del clasificador base tetiai/euphon-backchannel-r, que a su vez se apoya en mmBERT-small (licencia MIT), y soporta 98 idiomas según el autor. Con un tamaño de repositorio de 0,2 GB y archivos de 38,2 MB (4 bits) a 121,9 MB (16 bits), está orientado a ejecutarse localmente en Apple Silicon con latencias de entre 10 y 42 ms por texto.

Es relevante porque expone una tarea de conversación muy específica (devolver un backchannel como "empatía", "asentimiento" o "aclaración") empaquetada como paquete Python para MLX, lo que facilita integrarla en pipelines de voz sin depender de infraestructura GPU.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | clasificador transformer (base mmBERT-small) |
| Parametros totales | 60.963.086 (pesos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | 4 bits, 8 bits, 16 bits |
| Idiomas soportados | multilingual (98 idiomas según el autor) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (librería mlx) |

Tamaños por archivo:

| Archivo | Tamano | Coincidencia con el original |
|---|---|---|
| model.safetensors (16 bit) | 121,9 MB | 100% |
| model-8bit.safetensors | 68,7 MB | 100% |
| model-4bit.safetensors | 38,2 MB | 100% |

## Arquitectura y entrenamiento
El modelo deriva de mmBERT-small (licencia MIT), un clasificador de texto de tipo transformer codificador. La model card no proporciona detalles sobre el número de tokens de entrenamiento, la composición del dataset, ni si se empleó RLHF o DPO; esa información, según el autor, está en la model card del modelo original tetiai/euphon-backchannel-r.

La innovación práctica es la conversión a MLX del network de inferencia: el manejo de texto, la regla "careful" y la reacción tardía ("late") se mantienen iguales a las del paquete PyPI euphon-backchannel-r, mientras que solo la red se ejecuta en MLX. Se ofrecen tres precisiones (4, 8 y 16 bits) con verificación de coincidencia (100% en 16 y 8 bits; 89% en 4 bits sobre 65 textos públicos en Apple Silicon).

## Capacidades
- Clasificación de texto en 14 categorías de reacción de escucha (backchannel / listener-response).
- Gestión de turnos (turn-taking) en conversaciones de voz: decidir qué reacción encaja con lo que el usuario ha dicho.
- Procesamiento incremental: interfaz `start` / `push` / `react` para alimentar texto de forma progresiva.
- Capacidad multilingüe (98 idiomas según el autor).
- Uso de la regla "careful" y de la reacción "late" heredadas del paquete euphon-backchannel-r.
- No soporta generación de texto, razonamiento, código, tool calling ni visión; es un clasificador.

## Casos de uso
- Atención al cliente por voz: clasificar en tiempo real qué backchannel emitir mientras el usuario habla (por ejemplo, empatía ante un problema), integrándolo en un agente telefónico o de chat de voz.
- Asistentes de voz locales en Apple Silicon: ejecutar el clasificador en un Mac con MLX, con 10-42 ms por texto, sin enviar audio ni texto a la nube.
- Sistemas de gestión de turnos: usar `start`/`push`/`react` para monitorizar la intervención del usuario y disparar reacciones de escucha en el momento adecuado.
- Prototipado de conversacional AI multilingüe: validar reacciones de escucha en 98 idiomas sobre textos de prueba con `verify.py` y `reference.json`.
- Investigación en interacción conversacional: generar datasets etiquetados de backchannels a partir de transcripciones, con las 14 categorías del modelo.
- Integración en plataformas de voz (IVR, call centers): añadir una capa de escucha activa (anotaciones de escucha) sobre transcripciones existentes sin reentrenar modelos generativos.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta coincidencia con el modelo original y latencias:

| Metrica | Resultado |
|---|---|
| Coincidencia 16 bits (60 textos, Linux) | 100% |
| Coincidencia 8 bits (60 textos, Linux) | 100% |
| Coincidencia 4 bits (60 textos, Linux) | 100% |
| Coincidencia 16/8 bits (65 textos, macOS 15) | 100% |
| Coincidencia 4 bits (65 textos, macOS 15) | 89% |
| Latencia por texto (macOS, 16/8/4 bits) | 42 / 25 / 10 ms |

## Requisitos de hardware
- VRAM estimada: no aplica estrictamente a MLX en Apple Silicon; el modelo requiere memoria unificada del orden del tamaño del archivo (38,2 MB en 4 bits, 68,7 MB en 8 bits, 121,9 MB en 16 bits) más los buffers de la red.
- GPU recomendadas: Apple Silicon (probado en macOS 15 con MLX); no se documentan resultados en GPUs NVIDIA ni AMD.
- Cabe en cualquier Mac con Apple Silicon actual (incluso en la memoria unificada mínima de MacBooks recientes); en Linux con MLX también se verificó (los porcentajes del 100% se midieron con MLX en Linux).
- Opciones de despliegue: paquete Python `mlx`, `huggingface_hub`, `euphon-backchannel-r`; script `euphon_backchannel_mlx.py`; verificación con `python verify.py . reference.json`.
- Latencia: 42 ms/texto (16 bits), 25 ms/texto (8 bits) y 10 ms/texto (4 bits) en macOS 15; throughput no disponible.

## Comparativa con modelos similares
No disponible. La model card no lista modelos comparables de la misma tarea (clasificadores de backchannel o gestión de turnos).

## Limitaciones y advertencias
- Es un clasificador cerrado de 14 categorías: no genera texto ni mantiene una conversación por sí mismo.
- En 4 bits se observó un 89% de coincidencia con el modelo original sobre 65 textos públicos, por lo que puede haber degradación frente a 8 y 16 bits.
- No hay datos sobre sesgos conocidos, riesgo de alucinación (limitado al estar restringido a 14 etiquetas) ni sobre la cobertura real por idioma.
- La longitud de contexto no está documentada; los textos de entrada son cortos según el uso previsto.
- Licencia Apache 2.0, pero el modelo base mmBERT-small es MIT; consultar `THIRD_PARTY_NOTICES.md` para obligaciones de atribución.
- Los resultados de latencia son de macOS 15 y MLX en Linux; pueden variar en otros entornos.
- El modelo es una adaptación a MLX: el comportamiento depende del paquete euphon-backchannel-r para el preprocesado.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/tetiai/euphon-backchannel-r-mlx
- Modelo base: https://huggingface.co/tetiai/euphon-backchannel-r
- Paquete PyPI euphon-backchannel-r: https://pypi.org/project/euphon-backchannel-r/
- Repositorio/script de verificación: no disponible (se descarga `euphon_backchannel_mlx.py` con `hf download`)
