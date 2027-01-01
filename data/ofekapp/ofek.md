# OFEKAPP/OFEK

## Resumen

OFEK es un entorno de escritorio («consola de cine») desarrollado por OFEKAPP para ejecutar generación de vídeo texto-a-vídeo en Macs con Apple Silicon. No es un modelo de difusión propio: es una capa de orquestación que utiliza el modelo LTX-2 de Lightricks (referido en la model card como LTX-2.5) como motor de generación de imágenes en movimiento, y le añade una interfaz de trabajo por planos típica de un equipo de rodaje. Su propuesta es local-first: todo el proceso, desde la escritura del prompt hasta el render, ocurre en la máquina del usuario, sin envío de datos a servidores externos.

Técnicamente se distribuye a través de la librería MLX de Apple y se instala en un clic mediante Pinokio. El repositorio de Hugging Face ocupa 14,6 GB y la instalación completa requiere unos 70 GB de disco. Su público objetivo son creadores y cineastas independientes con hardware Apple, no investigadores que entrenen modelos.

Su relevancia actual es acotada pero concreta: demuestra que la generación de vídeo de alta calidad (LTX-2) puede ejecutarse en Apple Silicon con 16 GB de memoria unificada, un segmento de hardware que hasta hace poco quedaba fuera de las herramientas de vídeo open weight.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (wrapper sobre LTX-2 de Lightricks; distribución en MLX) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible (la interfaz y la documentación están en inglés y francés) |
| Licencia | other (licencia propia «ofek», definida en https://github.com/OFEKAPP/ofek-pinokio/blob/main/LICENSE.md) |
| Formato de pesos | no disponible (repo de 14,6 GB gestionado por el lanzador de Pinokio; librería mlx) |

## Arquitectura y entrenamiento

La model card no describe arquitectura, datos de entrenamiento ni proceso de entrenamiento del sistema OFEK, porque OFEK no entrena un modelo generativo: envuelve el modelo LTX-2 de Lightricks, al que la propia model card atribuye explícitamente «todo el mérito de las imágenes». La ejecución se apoya en MLX, el framework de Apple para Apple Silicon, y en un lanzador de Pinokio que descarga y gestiona los ficheros del repositorio de forma automática.

Lo que OFEK aporta por encima del modelo base es lógica de composición cinematográfica: un sistema de selección de atributos (personaje, lugar, época, luz, movimiento de cámara) que construye el prompt para LTX, un «modo autónomo» que descompone una frase del usuario en planos y genera un prompt por plano, y un sistema de proyectos con guardado automático. No se han publicado detalles sobre el pipeline de difusión subyacente, el número de pasos de muestreo ni el ajuste fino aplicado.

## Capacidades

- Generación de vídeo a partir de texto (pipeline text-to-video) mediante el modelo LTX-2 de Lightricks.
- Escritura asistida de prompts: el usuario marca opciones (personaje, lugar, época, iluminación, movimiento de cámara) y OFEK compone el prompt final.
- Modo autónomo: a partir de una frase, segmenta en planos y redacta un prompt para cada uno.
- Gestión de proyectos con guardado automático y reanudación del trabajo.
- Ejecución 100 % local en Apple Silicon, sin transmisión de datos a la nube.
- Interfaz bilingüe (inglés y francés) según la documentación.
- No se documentan capacidades de razonamiento, código, tool calling, agentes, visión o audio. El sistema no es un LLM conversacional.

## Casos de uso

- Previsualización de escenas para guion: un guionista describe un plano en una frase y el modo autónomo lo descompone en planos individuales, permitiendo ver un storyboard animado antes de rodar. Es adecuado porque la interfaz está diseñada exactamente en torno a la lógica de plano marca-plan.
- Producción independiente en Mac: creadores sin GPU NVIDIA pueden generar clips de 5 segundos a 768 px de ancho en unos 10 minutos en un Mac de 16 GB, con un flujo de trabajo reproducible mediante proyectos guardados.
- Generación iterativa de planos con control de atributos: gracias a la selección guiada de personaje, lugar, época, luz y cámara, se reduce el número de reintentos necesarios para obtener coherencia entre planos de una misma escena.
- Prototipado de videoclips y piezas cortas: el requisito de 16 GB de memoria y el almacenamiento de proyectos permiten iterar sobre una pieza musical con planes independientes que se reanudan entre sesiones.
- Enseñanza de cine y narrativa audiovisual: la descomposición automática de una idea en planos es útil como ejercicio docente para mostrar cómo se traduce una escena en decisiones de plano, luz y movimiento.
- Trabajo con requisitos de privacidad: al ejecutarse íntegramente en local sin envío de datos, encaja en proyectos editoriales o educativos que no pueden subir material a servicios en la nube.
- Integración en pipelines de Pinokio: al instalarse como aplicación Pinokio, se puede encadenar con otros scripts de ese ecosistema para automatizar lotes de generación.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

El único dato de rendimiento proporcionado es operativo: en un Mac de 16 GB, el render de un plano de 5 segundos a 768 píxeles de ancho tarda aproximadamente 10 minutos.

## Requisitos de hardware

- Mac con Apple Silicon (M1 o posterior).
- Mínimo 16 GB de memoria unificada.
- macOS 14 Sonoma o posterior.
- Unos 70 GB de espacio libre en disco (el repo de Hugging Face ocupa 14,6 GB; el resto corresponde a dependencias y modelos auxiliares gestionados por el lanzador).
- No es compatible con GPU NVIDIA ni AMD; el requisito de Apple Silicon es excluyente.
- VRAM estimada para inferencia: no disponible (en Apple Silicon no hay VRAM dedicada; el modelo compite por memoria unificada con el sistema).
- GPU recomendadas: el autor no ofrece una tabla por chip; el único punto de referencia medido es un Mac de 16 GB. No procede hablar de A100, H100 ni RTX 4090, ya que el sistema no se ejecuta en esas plataformas.
- Latencia/throughput: unos 10 minutos por plano de 5 s a 768 px en 16 GB. No se han publicado cifras para configuraciones mayores.
- Opciones de despliegue: instalación en un clic con Pinokio (https://pinokio.co/resolve?url=https://github.com/OFEKAPP/ofek-pinokio). No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no son aplicables a un pipeline de vídeo MLX).

## Comparativa con modelos similares

La información disponible no incluye fichas de alternativas comparables ejecutables en Apple Silicon para texto-a-vídeo, ni datos de benchmarks propios que permitan comparar rendimiento. Se indica «no disponible» para esta sección.

| Criterio | OFEK | Alternativas comparables |
|---|---|---|
| Naturaleza | Consola sobre LTX-2 para Apple Silicon | no disponible en la información proporcionada |
| Licencia | other (propia, «ofek») | no disponible |
| Contexto / parámetros | no disponible | no disponible |
| Rendimiento | 10 min por plano de 5 s a 768 px en Mac 16 GB | no disponible |
| Disponibilidad | Hugging Face + Pinokio | no disponible |

## Limitaciones y advertencias

- El modelo generativo subyacente es LTX-2 de Lightricks; los derechos y licencias de ese modelo están en el fichero NOTICE del directorio de OFEK y son independientes de la licencia del envoltorio.
- La licencia «ofek» es propietaria: la model card declara que personajes, logo, visuales, código, diseño y textos son propiedad de OFEK y están sujetos a «all rights reserved». No se especifican condiciones comerciales concretas en la información disponible; hay que consultar el LICENSE.md vinculado.
- La model card pide explícitamente indicar que los vídeos son generados por IA al compartirlos y prohíbe generar vídeos de personas reales sin su consentimiento.
- No se publican datos sobre sesgos, tasas de alucinación ni calidad de adherencia al prompt. Para un modelo de vídeo, el riesgo de artefactos visuales e incoherencia temporal es inherente y no está cuantificado aquí.
- Requisito de hardware muy restrictivo: excluye por completo Linux y Windows con GPU, y exige Apple Silicon con 16 GB o más.
- Tempos de render lentos: 10 minutos por cada 5 segundos de vídeo a 768 px dificulta la iteración agresiva y la generación de clips largos.
- Consumo de disco elevado: 70 GB de espacio libre.
- Idiomas: no hay datos sobre el idioma de los prompts que el modelo base entiende mejor; la interfaz está en inglés y francés, y la model card no se publica en castellano.
- Es un proyecto de autor único (OFEKAPP, creado en diciembre de 2026, con 0 descargas y 1 like en Hugging Face en el momento de la consulta): no hay evidencia de soporte mantenido ni de comunidad consolidada.

## Enlaces

- Repositorio de Hugging Face: https://huggingface.co/OFEKAPP/OFEK
- Instalación mediante Pinokio: https://github.com/OFEKAPP/ofek-pinokio
- Instalador Pinokio (resolver): https://pinokio.co/resolve?url=https://github.com/OFEKAPP/ofek-pinokio
- Licencia: https://github.com/OFEKAPP/ofek-pinokio/blob/main/LICENSE.md
- Modelo hermano para niños (OFEK-Kids): https://huggingface.co/OFEKAPP/OFEK-Kids
- Instagram: https://www.instagram.com/ofekapp/
