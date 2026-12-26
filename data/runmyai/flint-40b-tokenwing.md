# runmyai/Flint-40B-TokenWing

## Resumen

Flint 40B TokenWing es una redistribución optimizada del modelo Flint 40B de Recursive, preparada por runmyai para ejecutarse con su motor de inferencia TokenWing. Se trata de un modelo de arquitectura mixta de expertos (MoE) con 39.785.287.456 parámetros totales y aproximadamente 2,5 mil millones activos por token, lo que permite ejecutar un modelo de 40B en equipos con solo 16 GB de RAM sin necesidad de GPU.

El problema que resuelve es el de ejecutar modelos de gran tamaño en hardware de consumo: TokenWing aprovecha la estructura de expertos pequeños de Flint para transmitir desde SSD únicamente los expertos necesarios en cada paso, de modo que el modelo no tiene que residir completo en memoria. Incluye una ventana de contexto de hasta 262.768 tokens y está orientado a generación de código y texto conversacional.

Es relevante ahora porque demuestra una vía práctica de inferencia local de modelos MoE de gran escala en PCs convencionales, con licencia Apache 2.0 y compatibilidad con API estilo OpenAI. Los pesos son la cuantización UD-Q4_K_XL de Unsloth sin modificar en contenido, con el diseño de fichero reorganizado para lectura directa de expertos desde disco.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture of Experts (MoE) |
| Parametros totales | 39.785.287.456 (aproximadamente 40B) |
| Parametros activos | Aproximadamente 2,5B |
| Longitud de contexto | Hasta 262.768 tokens (262k) |
| Tipos de cuantizacion | GGUF UD-Q4_K_XL (Unsloth); formato TokenWing derivado del GGUF |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (TokenWing GGUF, diseño de fichero modificado para streaming de expertos) |

## Arquitectura y entrenamiento

Flint 40B emplea una arquitectura de mezcla de expertos compuesta por muchos expertos pequeños, de los cuales cada token activa solo unos pocos (aproximadamente 2,5B parámetros activos sobre 39,8B totales). Esta dispersión es la que permite el enfoque de TokenWing: el motor determina qué expertos se necesitan a continuación y los transmite desde SSD a memoria justo antes de usarlos, sin omitir ningún experto. El modelo acepta entrada de texto y está etiquetado como orientado a código y conversación.

Los detalles sobre datos de entrenamiento (número de tokens, composición del dataset, uso de RLHF o DPO) no están disponibles en la información proporcionada. La versión TokenWing no altera los pesos de la cuantización UD-Q4_K_XL de Unsloth; solo modifica el diseño del fichero para permitir la lectura directa de expertos desde disco y añade los datos específicos de TokenWing para este modelo.

## Capacidades

- Generación de texto conversacional y generación de código, según las etiquetas del repositorio (`code`, `text-generation`, `conversational`).
- Ejecución local offline y privada en PC con Windows o Linux.
- Ventana de contexto de hasta 262.768 tokens, adecuada para contextos de código extensos.
- Compatibilidad con API estilo OpenAI a través de `llama-server` de TokenWing, lo que permite integrarlo en aplicaciones existentes.
- Ejecución sin GPU (`--device none`) o con GPU opcional; el rendimiento escala con más memoria.
- No se documentan en la información disponible capacidades de visión, audio, tool calling ni agentes multi-paso.

## Casos de uso

- Asistente de código local: el modelo puede completar y explicar código en un entorno privado sin conexión, ejecutándose en un PC con 16 GB de RAM y NVMe, gracias a su orientación a código y a su ventana de 262k tokens.
- Revisión de repositorios extensos: la ventana de contexto de 262.768 tokens permite cargar varios ficheros de un proyecto en una misma conversación para análisis y refactorización.
- Chat conversacional privado: mediante la app Run My AI o `llama-server` con API compatible con OpenAI, se puede desplegar un chat local sin enviar datos a la nube.
- Integración en herramientas con API OpenAI: cualquier aplicación que consuma la API OpenAI-compatible puede apuntar a `http://localhost:8080` y usar Flint 40B como backend local.
- Prototipado en equipos sin GPU: con `--device none`, permite desarrollar y probar flujos de generación de texto y código en portátiles o estaciones sin tarjeta gráfica dedicada.
- Evaluación de arquitecturas MoE en local: útil para investigadores que quieran experimentar con modelos MoE de 40B y streaming de expertos desde SSD sin infraestructura de datacenter.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- RAM mínima recomendada: 16 GB para velocidad utilizable, según el autor; con menos memoria el modelo sigue funcionando pero más lento.
- Almacenamiento: SSD NVMe en PCIe 3.0 o superior; el repositorio ocupa 25,1 GB.
- GPU: no es necesaria; el modelo puede ejecutarse con `--device none`. No se especifican GPUs recomendadas ni VRAM estimada en la información disponible.
- Sistema operativo: Windows o Linux.
- Despliegue: motor TokenWing (`llama-server`) y aplicación Run My AI; el modelo es compatible con la API de OpenAI. No se documenta soporte para vLLM, Ollama o TGI en la información disponible.
- Latencia y throughput: no disponibles; el autor indica únicamente que más memoria implica mayor velocidad.

## Comparativa con modelos similares

No disponible: la información proporcionada no incluye datos de modelos comparables ni cifras de rendimiento para establecer una comparativa cuantitativa.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles en la información proporcionada.
- Riesgo de alucinación: como cualquier modelo generativo de texto, no se documentan evaluaciones de fiabilidad ni de alucinación.
- Idiomas: los idiomas soportados figuran como no disponibles, por lo que no se garantiza un rendimiento multilingüe específico.
- Licencia: Apache 2.0, permisiva para uso comercial; se debe conservar el aviso de licencia y la atribución a Recursive y a Unsloth por la cuantización.
- Dependencia del ecosistema TokenWing: el diseño de fichero está modificado para streaming de expertos, por lo que la ejecución óptima requiere TokenWing; no se documenta compatibilidad con otros motores.
- Requisitos de E/S: el rendimiento depende de un SSD NVMe en PCIe 3.0 o superior; discos más lentos degradarán la velocidad.
- Entrenamiento y composición del dataset no documentados, lo que limita evaluar sesgos y cobertura.
- El modelo no es obra de runmyai: es una redistribución optimizada del Flint de Recursive; conviene consultar la model card original para detalles del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/runmyai/Flint-40B-TokenWing
- Modelo base: https://huggingface.co/RecursiveSI/flint
- Cuantización de Unsloth: https://huggingface.co/unsloth/flint-GGUF
- Descarga de Run My AI: https://runmyai.org/download
- Motor TokenWing (releases): https://github.com/runmyai/tokenwing/releases/latest
- Documentación de inicio de TokenWing: https://github.com/runmyai/tokenwing/blob/main/docs/getting-started.md
- Cómo funciona TokenWing: https://runmyai.org/developers
- Repositorio Run My AI: https://github.com/runmyai/run-my-ai
- Repositorio TokenWing: https://github.com/runmyai/tokenwing
- Web de runmyai: https://runmyai.org
- Términos de uso: https://runmyai.org/terms
- Testimonios: https://runmyai.org/what-people-say
- Discord: https://runmyai.org/discord
