# OFEKAPP/OFEK

## Resumen

OFEK es un repositorio de Hugging Face publicado por OFEKAPP que distribuye los pesos y activos de una consola de generación de vídeo text-to-video para Apple Silicon, construida sobre el modelo LTX-2.5 de Lightricks y ejecutada mediante la librería MLX de Apple. El repositorio pesa 14,5 GB y se integra con Pinokio como lanzador de un clic. No es un modelo entrenado desde cero por OFEKAPP: la propia model card atribuye el mérito de las imágenes al modelo de Lightricks y describe OFEK como la capa de interfaz y orquestación que facilita su uso.

La propuesta es una consola con enfoque cinematográfico: el usuario marca ideas (personaje, lugar, época, luz, movimiento de cámara) y la herramienta redacta el prompt para LTX; además ofrece un modo autónomo que trocea una frase en planos y genera un prompt por plano, y gestión de proyectos con guardado automático. Todo se ejecuta localmente en el Mac, sin cuentas, publicidad ni envío de datos a servidores externos.

Su relevancia es acotada pero clara para el nicho: ofrece una vía gratuita y local de generación de vídeo en Mac con Apple Silicon desde 16 GB de memoria unificada, un rango en el que las alternativas de vídeo suelen requerir GPU dedicada. El coste es el rendimiento: alrededor de 10 minutos por un plano de 5 segundos a 768 píxeles de ancho en un Mac de 16 GB, según la medición del autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (consola sobre LTX-2.5/LTX-2, ejecutada con MLX; la model card no detalla la arquitectura del modelo base) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato MLX para Apple Silicon; no se especifican variantes) |
| Idiomas soportados | no disponible |
| Licencia | other ("ofek", con LICENSE.md en GitHub); documentación y activos bajo CC BY-NC-ND 4.0; código propietario; los modelos base conservan su licencia propia (NOTICE) |
| Formato de pesos | no disponible explícitamente; librería MLX, repo de 14,5 GB |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna, el número de parámetros ni el proceso de entrenamiento de los modelos implicados. La model card identifica LTX-2.5 (también referida como LTX-2) de Lightricks como el modelo de generación de vídeo subyacente, y sitúa a OFEK como una capa de software sobre él: interfaz tipo consola de cine, redacción asistida de prompts por selección de atributos, modo autónomo de descomposición en planos y persistencia de proyectos.

El apartado técnico diferencial es la ejecución nativa en Apple Silicon mediante MLX, con descarga gestionada por el lanzador de Pinokio y almacenamiento local. No se documentan fases de RLHF, DPO ni detalles del dataset de entrenamiento.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video) delega en LTX-2.5 vía MLX.
- Construcción guiada de prompts: selección de personaje, lugar, época, iluminación y movimiento de cámara para que la consola redacte el prompt.
- Modo autónomo: a partir de una sola frase, descompone la idea en varios planos y redacta un prompt para cada uno.
- Gestión de proyectos con guardado automático y reanudación del trabajo.
- Ejecución completamente local en Mac Apple Silicon, sin cuentas ni telemetría según el autor.
- Instalación en un clic mediante Pinokio.

## Casos de uso

- Previsualización de secuencias para guion: a partir de una frase, el modo autónomo genera un storyboard en vídeo de varios planos, útil para validar ritmo y puesta en escena antes de rodar.
- Prototipado de anuncios con selección de atributos: marcar personaje, localización, luz y movimiento de cámara permite iterar prompts coherentes sin conocimiento profundo de prompting de vídeo.
- Creación de contenidos para redes en un Mac: clips de 5 segundos a 768 píxeles de ancho con coste de render aproximado de 10 minutos en un Mac de 16 GB, sin servirá en la nube ni suscripción.
- Educación y talleres de IA generativa: el entorno local, gratuito y sin cuentas facilita demostraciones en aula sin dependencias externas ni problemas de privacidad.
- Flujos de trabajo con datos sensibles: al no enviarse nada fuera del Mac, es apto para material que no puede salir del equipo, con la advertencia de no generar vídeos de personas reales sin consentimiento.
- Exploración de estilos cinematográficos: combinaciones de época, iluminación y movimiento de cámara como matriz de pruebas para estudiar el comportamiento de LTX-2.5 ante variaciones de prompt.
- Integración en pipelines creativos locales: los proyectos persistentes permiten retomar trabajos largos y organizar varias piezas de un mismo encargo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento aportado por el autor es el tiempo de render: aproximadamente 10 minutos por un plano de 5 segundos a 768 píxeles de ancho en un Mac de 16 GB de memoria unificada.

## Requisitos de hardware

- Mac con Apple Silicon (M1 o posterior) y al menos 16 GB de memoria unificada.
- macOS 14 (Sonoma) o superior.
- Aproximadamente 70 GB de espacio libre en disco para la instalación completa.
- Tamaño del repositorio en Hugging Face: 14,5 GB.
- No se contemplan GPU NVIDIA ni despliegue con vLLM, llama.cpp o TGI: la librería es MLX y el destino es Apple Silicon.
- Instalación mediante Pinokio en un clic; los archivos del repositorio los descarga el lanzador de OFEK.
- Rendimiento estimado por el autor: unos 10 minutos para un plano de 5 segundos a 768 píxeles de ancho en un Mac de 16 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto/duración | Licencia | Disponibilidad |
|---|---|---|---|---|
| OFEK (sobre LTX-2.5) | Consola text-to-video para Apple Silicon vía MLX | Clips de 5 s a 768 px como referencia del autor | "ofek" (other), código propietario, docs CC BY-NC-ND 4.0; modelo base con licencia propia | Local en Mac desde 16 GB, instalación vía Pinokio |
| LTX-2.5 / LTX-2 (Lightricks) | Modelo text-to-video base | no disponible | Licencia de Lightricks (consultar NOTICE) | Modelo subyacente de OFEK; disponible por separado según su propia licencia |
| OFEK-Kids (OFEKAPP) | Variante para público infantil | no disponible | no disponible | Repositorio OFEKAPP/OFEK-Kids en Hugging Face |

No se dispone de datos comparativos de rendimiento ni de especificaciones de parámetros que permitan contrastar OFEK con otros modelos de vídeo de forma cuantitativa.

## Limitaciones y advertencias

- No se publican datos de parámetros, arquitectura, contexto ni cuantizaciones: la evaluación técnica detallada del modelo base debe consultarse en la documentación de LTX-2.5.
- Rendimiento lento: alrededor de 10 minutos por 5 segundos de vídeo a 768 píxeles en un Mac de 16 GB, lo que limita la producción de piezas largas.
- Requiere 70 GB de disco libre y exclusivamente hardware Apple Silicon con macOS 14 o superior; no hay soporte para GPU NVIDIA ni para inferencia en servidores x86.
- Licencia mixta y restrictiva: el código es propietario y la documentación y los activos están bajo CC BY-NC-ND 4.0, con cláusula de no derivadas y no comercial; el modelo subyacente mantiene su licencia propia. Es necesario revisar el NOTICE y el LICENSE.md antes de cualquier uso comercial.
- El autor advierte de que todo vídeo generado es obra de una IA y debe declararse al compartirlo, y que no debe generarse vídeo de personas reales sin su consentimiento.
- Riesgo de alucinación y artefactos propio de los modelos text-to-video: no hay datos publicados sobre fidelidad temporal, coherencia de personajes ni estabilidad de cámara.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta: ecosistema de soporte y validación por la comunidad muy limitado.
- Idiomas soportados no especificados; la model card está en inglés y francés, pero no se documenta el idioma de los prompts aceptados.

## Enlaces

- Hugging Face: https://huggingface.co/OFEKAPP/OFEK
- Repositorio del lanzador Pinokio: https://github.com/OFEKAPP/ofek-pinokio
- Licencia: https://github.com/OFEKAPP/ofek-pinokio/blob/main/LICENSE.md
- Instalación vía Pinokio: https://pinokio.co/resolve?url=https://github.com/OFEKAPP/ofek-pinokio
- Variante infantil: https://huggingface.co/OFEKAPP/OFEK-Kids
- Instagram: https://www.instagram.com/ofekapp/
