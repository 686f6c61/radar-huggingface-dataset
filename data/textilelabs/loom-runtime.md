# textilelabs/Loom-Runtime

## Resumen

Loom Runtime es una herramienta de ejecución (runtime) distribuida por Textile Labs que permite ejecutar localmente los denominados "Loom Connoisseur", un conjunto de asistentes especializados que responden mediante recuperación sobre ficheros de notas en lugar de generación libre. El paquete no es un modelo de lenguaje en sí, sino un motor de inferencia y recuperación empaquetado como wheel de Python que descarga bajo demanda el modelo base Loom Crucible 4.5 (unos 520 MB) y las notas del dominio elegido (2 a 3 MB).

El problema que resuelve es la imposibilidad de ejecutar este tipo de asistentes en herramientas convencionales como Ollama o llama.cpp, que no incorporan búsqueda sobre notas. Loom Runtime reproduce el motor del Loom Connoisseur Maker sin la parte de creación, ofreciendo las mismas respuestas y el mismo comportamiento de abstención explícita cuando la información no está en las notas.

Es relevante por su enfoque de despliegue: funciona en CPU, de forma totalmente offline tras la primera descarga, expone una API compatible con Ollama y OpenAI en `http://127.0.0.1:11435` y se instala con un único comando `pip`. La información pública disponible no detalla la arquitectura interna del modelo base ni sus parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (runtime de recuperación sobre el modelo base Loom Crucible 4.5) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | no disponible (el runtime se distribuye como wheel de Python; el modelo base se descarga en la primera ejecución) |

## Arquitectura y entrenamiento

Loom Runtime no es un modelo entrenado, sino un motor de ejecución que combina el modelo base Loom Crucible 4.5 con un fichero de notas específico de cada dominio (entre 2 y 3 MB). La respuesta se construye mediante búsqueda sobre esas notas, lo que explica el comportamiento de abstención característico ("That isn't in my notes") cuando la consulta queda fuera del corpus recuperable.

El paquete se distribuye como `loom_runtime-1.0.0-py3-none-any.whl`, requiere Python 3.10 o superior y verifica la huella (fingerprint) publicada del modelo base durante la primera descarga. No se han publicado detalles sobre el entrenamiento, la composición del dataset ni el uso de RLHF o DPO del modelo subyacente. El repositorio de Hugging Face ocupa 0.0 GB, lo que confirma que los pesos no se alojan en él.

## Capacidades

- Conversación interactiva en terminal mediante `loom run <connoisseur>`, con salida por `/bye`.
- Ejecución de paquetes de notas locales con `loom run ./archivo.loompack`.
- Servicio HTTP local con `loom serve`, que expone todos los connoisseurs instalados.
- Compatibilidad de API con Ollama: `/api/chat`, `/api/generate`, `/api/tags`.
- Compatibilidad de API con OpenAI: `/v1/chat/completions`, `/v1/models`.
- Gestión de connoisseurs instalados: `loom pull`, `loom list`, `loom rm`.
- Respuestas en bloque completo, no en streaming token a token.
- Funcionamiento offline en CPU tras la descarga inicial.
- Dominios disponibles: astronomía, biología, química, física, computación e historia de la Segunda Guerra Mundial.
- Soporte de connoisseurs propios generados con Loom Connoisseur Maker, compartiendo el directorio `~/loom-experts`.
- No se documentan capacidades de tool calling, agentes, visión, audio ni modo de razonamiento extendido.

## Casos de uso

- Asistente de consulta científica offline: ejecutar `loom run physics` o `loom run chemistry` en un portátil sin conexión para resolver dudas dentro del corpus de notas del dominio, con abstención explícita fuera de él.
- Integración en aplicaciones existentes: apuntar una app que ya soporte Ollama o OpenAI al endpoint `http://127.0.0.1:11435` y seleccionar `loom-connoisseur-of-<campo>` como modelo, sin cambiar el código cliente.
- Despliegue en entornos con requisitos de privacidad: al no salir las preguntas del equipo, encaja en escenarios donde no se permite enviar consultas a servicios en la nube.
- Servicio multi-dominio local: `loom serve` levanta todos los connoisseurs instalados simultáneamente, útil para una estación de trabajo que cubra varias disciplinas.
- Creación de asistentes verticales: generar un connoisseur propio con Loom Connoisseur Maker y ejecutarlo con `loom run ./propio.loompack`, reutilizando el mismo motor.
- Docencia y divulgación: desplegar un asistente de historia (por ejemplo, `wwii-history`) en un aula con equipos sin GPU ni conexión estable.
- Pruebas de integración en CI: instalar el wheel y validar el contrato de las rutas `/api/chat` y `/v1/chat/completions` contra un servidor local sin depender de APIs externas.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Inferencia en CPU: el runtime está diseñado explícitamente para ejecutarse en CPU.
- Almacenamiento: aproximadamente 520 MB para el modelo base Loom Crucible 4.5 más 2 a 3 MB por cada fichero de notas de connoisseur.
- VRAM: no aplica según la documentación; no se especifican requisitos de GPU.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no documentada.
- Software: Python 3.10 o superior; instalación vía `pip` del wheel alojado en Hugging Face.
- Despliegue: CLI (`loom run`), servidor local (`loom serve`) y APIs compatibles con Ollama y OpenAI.
- Latencia y throughput: no disponibles; las respuestas llegan en un único bloque en lugar de token a token.

## Comparativa con modelos similares

| Herramienta | Tipo | Ejecución en CPU | Búsqueda sobre notas | API compatible | Licencia |
|---|---|---|---|---|---|
| Loom Runtime | Runtime de recuperación | Sí | Sí | Ollama y OpenAI | MIT |
| Ollama | Runtime de modelos | Sí | No | Ollama y OpenAI | MIT |
| llama.cpp | Motor de inferencia | Sí | No | OpenAI (servidor) | MIT |

La diferencia funcional declarada por el autor es que Ollama y llama.cpp no pueden buscar sobre notas y, por tanto, no pueden ejecutar un connoisseur. No se dispone de datos de rendimiento comparativo entre estas herramientas en la información proporcionada.

## Limitaciones y advertencias

- No es un modelo de lenguaje general: responde únicamente a partir de las notas del connoisseur y se abstiene fuera de ese corpus.
- Sin streaming: las respuestas se entregan completas, lo que puede afectar a la percepción de latencia en interfaces conversacionales.
- El modelo base se descarga en la primera ejecución; sin conexión inicial no es posible poner en marcha un connoisseur nuevo.
- En la primera instalación se realiza una petición a `config.json` de la página de Hugging Face para el recuento de descargas.
- No se documentan idiomas soportados, sesgos, tasas de alucinación ni evaluación de calidad de las respuestas.
- No se especifican requisitos de recursos más allá de CPU y espacio en disco; el rendimiento en equipos modestos no está cuantificado.
- Licencia MIT para el código; las condiciones de uso comercial del modelo base Loom Crucible 4.5 y de cada connoisseur no se detallan en esta ficha.
- El proyecto tiene un volumen de adopción muy bajo (53 descargas, 1 like) y fue creado en noviembre de 2026, por lo que la madurez y el soporte a largo plazo no están contrastados.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/textilelabs/Loom-Runtime
- Modelo base Loom Crucible 4.5: https://huggingface.co/textilelabs/Loom-Crucible-4.5
- Loom Connoisseur Maker: https://huggingface.co/textilelabs/Loom-Connoisseur-Maker
- Loom Connoisseur of Astronomy: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Astronomy
- Loom Connoisseur of Biology: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Biology
- Loom Connoisseur of Chemistry: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Chemistry
- Loom Connoisseur of Physics: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Physics
- Loom Connoisseur of Computing: https://huggingface.co/textilelabs/Loom-Connoisseur-of-Computing
- Loom Connoisseur of WWII History: https://huggingface.co/textilelabs/Loom-Connoisseur-of-WWII-History
- Sitio de Textile Labs: https://textilelabs.github.io
