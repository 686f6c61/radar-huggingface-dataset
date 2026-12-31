# stdlogits/drowse-web-pythia-70m-base

## Resumen

drowse-web-pythia-70m-base es un checkpoint en float16 del modelo base EleutherAI/pythia-70m-deduped, redistribuido por stdlogits para su uso en drowse.ai, una aplicacion que ejecuta el modelo en el navegador mediante WebGPU e inspecciona y dirige el modelo durante la generacion. No es un modelo afinado para una tarea concreta: es un modelo de completado de texto sin ajuste de instrucciones, pensado para interpretabilidad y experimentacion en el navegador.

El modelo conserva la arquitectura GPT-NeoX de Pythia, con 70.426.624 parametros y una ventana de contexto de 2048 tokens. El repositorio incluye los pesos, el tokenizador y un paquete de geometria (estadisticas neutras y variedades conceptuales por defecto para cada contexto), ademas de un paquete de neuronas de atencion derivadas por analisis de componentes independientes sobre 1.200 pasajes de 256 tokens.

Su relevancia es practica: permite ejecutar un transformer completo en el dispositivo del usuario a traves de WebGPU con el motor melatonin, y exponer el flujo residual para leer y modular la generacion. La licencia es mixta por componentes y no se declara un idioma soportado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT-NeoX (transformer decoder-only) |
| Parametros totales | 70.426.624 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | f16 (pesos en float16, computo en float32); no se documentan otras |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (licencia por componente, ver LICENSES.md) |
| Formato de pesos | safetensors (checkpoint Transformers en float16) |
| Modelo base | EleutherAI/pythia-70m-deduped |
| Tamano del repositorio | 0,5 GB |
| Libreria | transformers |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de la familia GPT-NeoX, heredado de EleutherAI/pythia-70m-deduped. El entrenamiento corresponde al del modelo base original de Pythia: no se documenta en esta ficha el numero de tokens, la composicion del dataset ni si hubo RLHF o DPO, por lo que esos datos quedan como no disponibles. El checkpoint redistribuido se obtiene mediante `browser-runtime/convert_f16_artifacts.py` del repositorio stdlogits/drowse.ai, que convierte el checkpoint fuente a pesos float16 con computo en float32.

La innovacion tecnica no esta en el entrenamiento sino en el entorno de ejecucion y analisis: drowse lee el flujo residual del modelo y lo dirige durante la generacion, y el motor melatonin lo ejecuta en WebGPU. El repositorio incluye un paquete de geometria con estadisticas neutras y variedades conceptuales por defecto, y un paquete `packs/attention` con neuronas de atencion: direcciones ajustadas a las claves, consultas y salidas de cada cabeza mediante analisis de componentes independientes, que suman exactamente lo que calcula la cabeza. Estas direcciones se ajustaron sobre 1.200 pasajes de 256 tokens, con atribucion de texto documentada en `packs/attention/ATTRIBUTION.md`. No hay paquetes de lentes ni de unidades.

## Capacidades

- Generacion de texto por completado: es un modelo base sin ajuste de instrucciones, por lo que funciona con prompts de continuacion y no con formato de chat.
- Razonamiento y matematicas basicas: limitadas por el tamano de 70M de parametros; no hay evaluacion publicada en esta ficha.
- Codigo: no hay datos especificos de rendimiento en programacion.
- Tool calling y function calling: no disponible; el modelo base no incorpora formato de herramientas.
- Agentes y razonamiento multi-paso: no disponible como capacidad nativa.
- Capacidades multilingues: no documentadas.
- Modo de pensamiento o etiquetas think: no disponible.
- Vision y audio: no disponible.
- Interpretabilidad: acceso al flujo residual y a neuronas de atencion por cabeza, con capacidad de leer y dirigir la generacion.
- Ejecucion en dispositivo: inferencia en navegador mediante WebGPU con el motor melatonin.
- Contexto de 2048 tokens para completados de longitud media.

## Casos de uso

- Demostraciones de interpretabilidad en el navegador: drowse.ai carga los pesos y el paquete de geometria para visualizar y modular el flujo residual durante la generacion, sin necesidad de servidor ni GPU dedicada, gracias a la ejecucion en WebGPU.
- Experimentos educativos sobre mecanismos de atencion: el paquete `packs/attention` permite inspeccionar las direcciones de claves, consultas y salidas de cada cabeza y comprobar como contribuyen a la salida, lo que resulta util en docencia e investigacion de circuitos.
- Pruebas de direccion de conceptos: las variedades conceptuales por defecto del paquete de geometria permiten intervenir en la generacion para estudiar como cambia el texto al modular una direccion concreta.
- Prototipado de interfaces de completado en cliente: al ser un modelo de 70M en float16 y con 0,5 GB de repositorio, puede integrarse en una aplicacion web que ofrezca autocompletado o continuacion de texto local sin enviar datos a un servidor.
- Validacion de pipelines de despliegue WebGPU: sirve como banco de pruebas para medir latencia y consumo de memoria del motor melatonin antes de portar modelos mayores.
- Investigacion reproducible de artefactos: el repositorio fija revisiones inmutables y verificacion SHA-256 de cada archivo, lo que facilita replicar experimentos con los mismos pesos y paquetes.
- Generacion de texto sin conexion en entornos restringidos: al ejecutarse en el dispositivo, es adecuado para escenarios donde no se permite enviar prompts a servicios externos, siempre que la tarea tolere la calidad de un modelo base pequeno.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 140 MB para los pesos en float16 (70,4M de parametros), mas el estado de la cache KV y las activaciones; el computo en float32 anade overhead temporal.
- GPU recomendadas: cualquier GPU con soporte WebGPU para la ejecucion en navegador; en servidor, GPU consumer o profesionales sin requisitos especiales por el tamano.
- Cabe en GPU consumer: si, en practicamente cualquier GPU moderna, incluida grafica integrada con WebGPU.
- Opciones de despliegue: motor melatonin (WebGPU, drowse.ai), transformers, text-generation-inference y endpoints compatibles segun los tags del Hub; llama.cpp u Ollama no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drowse-web-pythia-70m-base | 70,4M | 2048 | Base + interpretabilidad en WebGPU | mixed-artifact-licenses | Hugging Face y drowse.ai |
| EleutherAI/pythia-70m-deduped | 70M | 2048 | Base de investigacion | Apache 2.0 (modelo original) | Hugging Face |
| Modelos base de ~70M de otras familias | no disponible | no disponible | Base | variable | Hugging Face |

La comparativa directa con el modelo fuente es la mas relevante: comparten arquitectura y pesos de origen, pero este repositorio anade conversion a float16, paquetes de geometria y neuronas de atencion, y un formato de licencia mixta por componente. No se dispone de datos de rendimiento comparado en la informacion proporcionada.

## Limitaciones y advertencias

- Es un modelo base sin ajuste de instrucciones: no sigue ordenes ni mantiene formato de chat de forma fiable.
- Tamano de 70M de parametros: calidad de generacion limitada, con alta probabilidad de incoherencias y alucinaciones en tareas complejas.
- Sesgos conocidos: no documentados en esta ficha; al provenir de un corpus web, es esperable que herede sesgos del entrenamiento original.
- Contexto maximo de 2048 tokens: no admite conversaciones ni documentos largos.
- Idiomas soportados no declarados: no hay garantia de un rendimiento multilingue.
- Licencia mixta por componentes: es necesario revisar LICENSES.md antes de cualquier uso comercial, ya que las condiciones pueden variar entre pesos, tokenizador y paquetes.
- La ejecucion en navegador depende de WebGPU y del motor melatonin; no hay datos publicados de latencia ni de consumo en dispositivos concretos.
- Los paquetes de interpretabilidad se descargan por separado y el modelo puede usarse antes de tenerlos completos.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-pythia-70m-base
- Modelo base: https://huggingface.co/EleutherAI/pythia-70m-deduped
- Revision fuente citada: https://huggingface.co/EleutherAI/pythia-70m-deduped/tree/e93a9faa9c77e5d09219f6c868bfc7a1bd65593c
- Aplicacion drowse.ai: https://drowse.ai
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Motor melatonin: https://github.com/stdlogits/melatonin
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-pythia-70m-base/blob/main/LICENSES.md
