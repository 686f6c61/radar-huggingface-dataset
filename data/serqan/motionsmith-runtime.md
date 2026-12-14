# Serqan/MotionSmith-Runtime

## Resumen

MotionSmith Runtime es un paquete de ejecución externo (runtime) distribuido a través de Hugging Face por el usuario Serqan, destinado a dar soporte al plugin **MotionSmith - AI Animation Studio** para Unreal Engine. No se trata de un modelo de lenguaje al uso, sino de un entorno completo que empaqueta el intérprete de Python 3.12, una build de PyTorch con soporte CUDA, los componentes de NVIDIA Kimodo, el modelo de generación de movimiento Kimodo-SOMA-RP-v1.1, los adaptadores LLM2Vec (MNTP y supervisado), los workers de backend y las dependencias de terceros necesarias para que el plugin funcione.

El propósito del paquete es proporcionar generación, continuación y edición de movimiento humano asistida por IA dentro del editor de Unreal Engine, junto con flujos de trabajo de autoría de poses, timeline y retargeting. La codificación de texto se realiza mediante LLM2Vec sobre **Meta Llama 3 8B Instruct**, cuyos pesos no se incluyen en el repositorio y deben obtenerse por separado aceptando la licencia de Meta.

La relevancia de esta ficha es acotada: el repositorio tiene 0 descargas y 1 like en el momento de la consulta, un tamaño de 7,9 GB y una licencia agregada de múltiples componentes de terceros, lo que lo convierte en un artefacto de distribución más que en un modelo evaluable de forma aislada. La versión actual es la 1.0.0 para Win64, orientada a Unreal Engine 5.8 y a GPUs NVIDIA con CUDA.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (paquete runtime; incluye modelo de movimiento Kimodo-SOMA-RP-v1.1 y codificador de texto LLM2Vec sobre Llama 3 8B Instruct) |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No disponible |
| Licencia | `motionsmith-runtime-multiple-third-party-licenses` (múltiples licencias de terceros; ver `Licenses/`) |
| Formato de pesos | No disponible (el paquete se distribuye como `MotionSmithRuntime-1.0.0-Win64.zip`) |

## Arquitectura y entrenamiento

La información proporcionada no describe la arquitectura interna del modelo de generación de movimiento Kimodo-SOMA-RP-v1.1 ni detalla su proceso de entrenamiento, número de tokens, composición del dataset o técnicas de ajuste como RLHF o DPO. Lo que sí se documenta es la composición del runtime: un entorno Python 3.12 con PyTorch habilitado para CUDA, los componentes de NVIDIA Kimodo, el modelo de movimiento, los adaptadores LLM2Vec (MNTP y supervisado), los ficheros de tokenizer y soporte del codificador de texto, recursos de diagnóstico y validación, y las dependencias Python de terceros.

El único componente de lenguaje identificable es Meta Llama 3 8B Instruct, empleado junto con LLM2Vec para la codificación de texto que condiciona la generación de movimiento. Los pesos de Llama 3 no forman parte del repositorio ni del paquete runtime; el usuario debe obtenerlos de forma independiente desde el repositorio oficial de Meta tras aceptar sus términos, y MotionSmith puede descargarlos y configurarlos desde su interfaz de setup usando un token de lectura de Hugging Face del propio usuario, que no se almacena de forma permanente. No se dispone de información sobre innovaciones técnicas adicionales como decodificación especulativa o mecanismos de atención lineal.

## Capacidades

- Generación de movimiento humano asistida por IA dentro de Unreal Engine.
- Continuación de animaciones existentes y edición de movimiento.
- Autoría de poses y flujos de trabajo sobre timeline.
- Retargeting de animaciones.
- Codificación de texto mediante LLM2Vec sobre Meta Llama 3 8B Instruct para condicionar la generación.
- Validación previa a la generación (Pre-Flight) de versión del runtime, Python, PyTorch, disponibilidad de CUDA, NVIDIA Kimodo, modelo de movimiento, adaptadores LLM2Vec, Meta Llama 3 y disponibilidad de los workers de backend.
- Integración como plugin de Unreal Engine 5.8 en Windows 64-bit.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión, audio o capacidades multilingües: no disponible en la información proporcionada.

## Casos de uso

- Producción de animación en Unreal Engine: el plugin emplea el runtime para generar movimiento humano directamente en el editor, lo que permite a estudios pequeños prototipar animaciones sin pipelines externos de captura.
- Continuación de clips existentes: a partir de una animación parcial, el modelo de movimiento Kimodo-SOMA-RP-v1.1 extiende la secuencia, útil para alargar ciclos de locomoción o transiciones.
- Edición y refinado de movimiento: los flujos de timeline y autoría de poses permiten ajustar animaciones generadas sin salir de Unreal Engine 5.8.
- Retargeting entre esqueletos: el runtime soporta retargeting, lo que facilita reutilizar animaciones entre personajes con rigs distintos.
- Previsualización rápida en preproducción: la generación condicionada por texto vía LLM2Vec permite explorar variantes de movimiento antes de comprometer recursos de captura o animación manual.
- Despliegue en estaciones de trabajo Windows con GPU NVIDIA: al requerir CUDA y Win64, encaja en equipos de artistas técnicos con GPUs dedicadas, con instalación gestionada desde el propio editor y verificación de checksum SHA-256.
- Diagnóstico de entorno en pipelines internos: el sistema de validación Pre-Flight sirve para comprobar que una máquina cumple los requisitos antes de lanzar trabajos de generación en lote.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Plataforma: Windows 64-bit exclusivamente en la versión 1.0.0.
- GPU: NVIDIA con soporte CUDA; no se especifica modelo mínimo ni VRAM requerida.
- VRAM estimada para inferencia: no disponible.
- GPUs recomendadas: no disponible (la información solo exige una GPU NVIDIA compatible con CUDA).
- Compatibilidad con GPU de consumo: no confirmada; no se indica qué tarjetas concretas funcionan.
- Almacenamiento: el paquete runtime ocupa 7,9 GB en el repositorio, más el espacio adicional de los pesos de Meta Llama 3 8B Instruct que el usuario debe obtener aparte.
- Opciones de despliegue: instalación gestionada desde Unreal Engine (Editor Preferences → Plugins → MotionSmith → Install MotionSmith Runtime), con extracción manual normalmente innecesaria y ruta por defecto `%LOCALAPPDATA%\MSR`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de generación de movimiento ni datos de rendimiento que permitan establecer una comparación con alternativas.

## Limitaciones y advertencias

- No es una aplicación autónoma: el repositorio está pensado para usarse con el plugin de Unreal Engine y no funciona de forma independiente.
- Dependencia de terceros: el paquete agrega componentes de NVIDIA Kimodo, LLM2Vec / McGill-NLP, Python, PyTorch, librerías de Hugging Face y otras dependencias, cada una sujeta a su propia licencia; no existe una licencia única aplicable al conjunto.
- Restricciones de redistribución: la model card advierte explícitamente de que no debe tratarse el archivo completo como un producto con licencia independiente ni asumirse que todos los componentes pueden redistribuirse al margen de sus licencias.
- Pesos de Llama 3 no incluidos: el uso requiere aceptar la licencia y los términos de acceso de Meta y disponer de un token de lectura de Hugging Face; el token se usa solo para la descarga solicitada y no se almacena de forma permanente.
- Plataforma limitada: solo Win64, Unreal Engine 5.8 y GPU NVIDIA con CUDA; no hay soporte documentado para Linux, macOS ni otras versiones del motor.
- Idiomas soportados: no disponibles, por lo que no puede confirmarse el comportamiento multilingüe del codificador de texto.
- Sesgos conocidos, riesgo de alucinación y limitaciones de contexto: no disponibles en la información proporcionada.
- Madurez: 0 descargas y 1 like en el momento de la consulta, lo que sugiere una adopción muy limitada y ausencia de validación comunitaria amplia.
- Uso comercial: condicionado a las licencias individuales de cada componente; debe revisarse el directorio `Licenses/` del paquete y el fichero `LICENSE` del repositorio antes de cualquier explotación comercial.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Serqan/MotionSmith-Runtime
- Paquete runtime: `releases/1.0.0/MotionSmithRuntime-1.0.0-Win64.zip` (SHA-256: `98acde53cc8c16d2496f5512978f1f5227075930417ebdd9db36ed123abddf03`)
- Licencias de terceros: directorio `Licenses/` dentro del paquete runtime y fichero `LICENSE` del repositorio
- Meta Llama 3: repositorio oficial de Meta en Hugging Face (no se proporciona URL concreta en la información disponible)
