# OFEKAPP/OFEK

## Resumen

OFEK es un repositorio de Hugging Face publicado por OFEKAPP (autor identificado como Joseph) que empaqueta los pesos y recursos necesarios para ejecutar el modelo de generación de vídeo LTX-2 de Lightricks en Macs con Apple Silicon, a través de la librería MLX. No es un modelo entrenado por OFEKAPP, sino una distribución de inferencia orientada a un caso de uso muy concreto: la creación de vídeo texto-a-vídeo local, sin cuentas, sin publicidad y sin envío de datos a servidores externos.

El componente diferencial no es el modelo en sí, sino la aplicación que lo acompaña: OFEK, una "consola de cine" distribuida mediante Pinokio que genera prompts para LTX-2 a partir de selecciones del usuario (personaje, lugar, época, iluminación, movimiento de cámara), ofrece un modo autónomo que descompone una frase en planos y gestiona proyectos persistentes. El repositorio ocupa 14,2 GB y está etiquetado como `text-to-video` con soporte para macOS 14 o superior, Apple Silicon M1 o posterior y un mínimo de 16 GB de memoria unificada.

Su relevancia actual radica en que acerca la generación de vídeo con modelos de difusión de última generación a hardware de consumo de Apple, un segmento tradicionalmente excluido de los flujos de trabajo con CUDA, y lo hace con una licencia permisiva para uso no comercial y un enfoque explícito de privacidad local.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (el modelo subyacente es LTX-2 de Lightricks; la información proporcionada no detalla su arquitectura interna) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (formato de ejecución MLX para Apple Silicon) |
| Idiomas soportados | no disponible |
| Licencia | `other` (licencia personalizada "ofek"); documentación y assets bajo CC BY-NC-ND 4.0; código propietario; los modelos subyacentes conservan su propia licencia (ver NOTICE) |
| Formato de pesos | MLX (Apple Silicon); tamaño del repositorio: 14,2 GB |

## Arquitectura y entrenamiento

La información proporcionada no incluye detalles sobre la arquitectura del modelo subyacente. El repositorio declara explícitamente que el modelo de vídeo es LTX-2 de Lightricks y que "todo el mérito de las imágenes le corresponde a él"; OFEK actúa como capa de orquestación y distribución. La librería declarada en los metadatos es MLX, el framework de Apple para ejecución de modelos de aprendizaje automático en silicio de Apple, lo que implica una adaptación de los pesos para su ejecución en GPU integradas de las series M1 y posteriores.

No se dispone de información sobre datos de entrenamiento, número de tokens, composición del dataset, procesos de ajuste (RLHF, DPO) ni innovaciones técnicas del modelo base. La única información operativa relevante es el rendimiento declarado: aproximadamente 10 minutos de renderizado para un plano de 5 segundos a 768 píxeles de ancho en un Mac con 16 GB de memoria.

## Capacidades

- Generación de vídeo a partir de texto (pipeline `text-to-video`).
- Generación asistida de prompts: la consola permite seleccionar personaje, lugar, época, iluminación y movimiento de cámara, y compone el prompt para LTX-2.
- Modo autónomo: a partir de una sola frase, descompone la narración en planos y redacta el prompt de cada uno.
- Gestión de proyectos con guardado automático y reanudación del trabajo.
- Ejecución totalmente local en Apple Silicon, sin cuentas ni envío de datos.
- No se documentan capacidades de tool calling, razonamiento multi-paso, visión, audio ni multilingüismo del modelo; la interfaz de la consola se presenta en inglés y francés, pero eso corresponde a la aplicación, no al modelo.

## Casos de uso

- Creación de cortometrajes y piezas narrativas breves: el modo autónomo descompone una idea en planos y genera los prompts correspondientes, lo que permite a un creador individual producir secuencias de varios planos sin experiencia previa en ingeniería de prompts.
- Previsualización de guiones (animática): un guionista puede convertir escenas descritas en texto en clips de 5 segundos a 768 píxeles para validar ritmo, encuadre y continuidad antes de rodar.
- Producción de contenido para redes sociales: clips cortos generados localmente sin depender de servicios en la nube, con la ventaja de que nada del material sale del equipo.
- Educación y talleres de cine: la consola expone de forma explícita los elementos de un plano (personaje, lugar, época, luz, movimiento de cámara), lo que la convierte en una herramienta didáctica para enseñar lenguaje audiovisual.
- Prototipado de conceptos visuales en publicidad y diseño: generación rápida de variaciones de una misma escena cambiando iluminación o movimiento de cámara mediante las opciones de la consola.
- Flujos de trabajo con requisitos de privacidad: al ejecutarse íntegramente en el Mac, es adecuado para material confidencial que no puede enviarse a APIs externas.
- Experimentación con modelos de vídeo en hardware Apple: útil para investigadores que quieran evaluar LTX-2 en MLX sin montar un entorno CUDA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento proporcionado es empírico y de inferencia: aproximadamente 10 minutos para un plano de 5 segundos a 768 píxeles de ancho en un Mac con 16 GB de memoria unificada.

## Requisitos de hardware

- Memoria: mínimo 16 GB de memoria unificada (Apple Silicon).
- Procesador: Apple M1 o posterior.
- Sistema operativo: macOS 14 (Sonoma) o superior.
- Espacio en disco: aproximadamente 60 GB libres (el repositorio en Hugging Face ocupa 14,2 GB; el espacio adicional corresponde a dependencias y archivos de trabajo).
- GPU: exclusivamente GPU integradas de Apple Silicon; no hay soporte declarado para GPU NVIDIA, AMD ni CPU x86.
- Despliegue: instalación en un clic mediante Pinokio (`https://pinokio.co/resolve?url=https://github.com/OFEKAPP/ofek-pinokio`). No se documentan opciones de despliegue con vLLM, llama.cpp, Ollama ni TGI, que no aplican a este formato MLX.
- Latencia y throughput: alrededor de 10 minutos por clip de 5 segundos a 768 píxeles de ancho en un Mac de 16 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Contexto / duración | Licencia | Disponibilidad |
|---|---|---|---|---|
| OFEK (distribución de LTX-2 en MLX) | Texto a vídeo, local en Apple Silicon | Clip de 5 s a 768 px (dato declarado) | Licencia "ofek" + licencias de los modelos subyacentes | Hugging Face + Pinokio |
| LTX-2 (Lightricks) | Texto a vídeo, modelo base | no disponible en la información proporcionada | La del modelo original (ver NOTICE) | Modelo original de Lightricks |
| OFEK-Kids (OFEKAPP) | Variante infantil de la consola | no disponible | no disponible | Hugging Face: OFEKAPP/OFEK-Kids |

No se dispone de datos suficientes en la información proporcionada para comparar parámetros, contexto o rendimiento con alternativas de la misma categoría (por ejemplo, otros modelos texto-a-vídeo ejecutables en local). La comparativa se limita a los vínculos declarados por el propio autor.

## Limitaciones y advertencias

- El repositorio no es un modelo entrenado por OFEKAPP: es una distribución y una aplicación sobre LTX-2. Cualquier limitación del modelo base se hereda.
- Licencia restrictiva para uso comercial: documentación y assets bajo CC BY-NC-ND 4.0 (no comercial, sin obras derivadas) y código propietario; además, cada modelo subyacente conserva su propia licencia, que debe consultarse en el archivo NOTICE.
- Dependencia exclusiva de Apple Silicon y macOS 14 o superior; no hay soporte para otros sistemas ni aceleradores.
- Requisito de 16 GB de memoria unificada y unos 60 GB de disco, lo que excluye equipos con configuraciones inferiores.
- Tiempo de renderizado alto para producción: unos 10 minutos por cada 5 segundos de vídeo a 768 píxeles en un equipo de 16 GB.
- Riesgo de alucinación visual y de artefactos propio de los modelos de difusión de vídeo; no se documentan métricas de calidad ni evaluaciones.
- El autor advierte explícitamente de que todo vídeo generado es obra de una IA, que debe indicarse al compartirlo y que no debe generarse vídeo de personas reales sin su consentimiento.
- No se documentan sesgos conocidos, cobertura idiomática ni limitaciones de contexto del modelo base.
- El repositorio registra 0 descargas y 0 "likes" en el momento de la consulta, y fue creado en diciembre de 2026; se trata de un proyecto muy reciente y con poca validación comunitaria.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OFEKAPP/OFEK
- Licencia: https://github.com/OFEKAPP/ofek-pinokio/blob/main/LICENSE.md
- Instalador de Pinokio: https://pinokio.co/resolve?url=https://github.com/OFEKAPP/ofek-pinokio
- Repositorio del lanzador en GitHub: https://github.com/OFEKAPP/ofek-pinokio
- Variante infantil: https://huggingface.co/OFEKAPP/OFEK-Kids
- Instagram del autor: https://www.instagram.com/ofekapp/
- Modelo base citado (LTX-2 de Lightricks): no se proporciona enlace en la información disponible.
