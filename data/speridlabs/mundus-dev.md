# speridlabs/mundus-dev

## Resumen

Mundus Dev es un modelo de mundo 3D (world model) de código abierto desarrollado por Speridlabs que genera escenas 3D explorables a partir de texto, fotografías o ambos, ejecutándose localmente en una GPU de consumo. Es la versión abierta de Mundus, el modelo comercial de la compañía disponible en su plataforma.

El modelo resuelve el problema de la generación de entornos 3D completos y navegables sin necesidad de infraestructura en la nube, produciendo representaciones basadas en gaussian splatting que pueden visualizarse en editores como SuperSplat. Su relevancia radica en que ofrece generación de mundo 3D de alta calidad con requisitos de hardware accesibles (24 GB de VRAM), algo poco habitual en esta categoría.

Se distribuye en dos variantes: `fast`, que genera la zona visible desde el punto de partida en aproximadamente un minuto, y `dev`, que además completa las áreas ocultas para permitir recorrer la escena, con un tiempo de generación de 11 a 15 minutos en una RTX 4090.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de mundo 3D con diffusers; representación de salida mediante gaussian splatting) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | inglés (en) |
| Licencia | mundus-dev-open-weights (licencia propia, `license: other`) |
| Formato de pesos | safetensors; salida de escena en formato `.sog` |

## Arquitectura y entrenamiento

La información disponible indica que Mundus Dev utiliza la librería `diffusers` y etiquetas de gaussian splatting, lo que sugiere un pipeline de difusión que produce representaciones de escena mediante gaussian splatting. No se han publicado detalles sobre el número de parámetros, la composición del dataset de entrenamiento, el volumen de tokens o si se emplearon técnicas de refuerzo como RLHF o DPO. Tampoco se documenta ninguna innovación técnica concreta más allá de la propia capacidad de generar escenas 3D explorables y de completar áreas ocultas a partir de las visibles (variante `dev`).

La model card señala que Mundus Pro, la versión comercial, emplea una arquitectura completamente distinta, por lo que las decisiones de diseño de la versión abierta no son extrapolables a la versión de pago. No se dispone de información sobre el proceso de entrenamiento ni sobre el cómputo empleado.

## Capacidades

- Generación de escenas 3D explorables a partir de texto (text-to-3D).
- Reconstrucción de escenas 3D a partir de una a cuatro fotografías (image-to-3D), incluso tomadas desde posiciones distintas.
- Generación combinada de fotos y texto, donde el prompt describe lo que no aparece en las imágenes.
- Reconstrucción en 3D de panoramas de 360 grados.
- Variante `dev` con capacidad de completar las áreas ocultas desde el punto de partida, permitiendo recorrer la escena completa.
- Salida en formato `.sog`, compatible con el editor SuperSplat.
- Ejecución local en GPU de consumo, sin dependencia de servicios en la nube.
- No se documentan capacidades de tool calling, agentes, razonamiento multilingüe ni modos de pensamiento: el modelo no es un modelo de lenguaje, sino un modelo de mundo 3D.

## Casos de uso

- Previsualización rápida de entornos para videojuegos: la variante `fast` genera una escena desde el punto de vista inicial en aproximadamente un minuto, lo que permite iterar sobre prompts de diseño de niveles antes de comprometer recursos de producción.
- Reconstrucción de interiores a partir de fotos de móvil: con una a cuatro imágenes de una habitación tomadas desde posiciones distintas, el modelo completa la escena en todas las direcciones, útil para catalogación inmobiliaria o documentación de espacios.
- Generación de fondos y escenarios para cine o animación: a partir de texto se obtienen escenas 360 grados que pueden servir como entornos de fondo navegables o como base para composición posterior.
- Edición y prototipado con blockouts de Blender: el flujo documentado muestra cómo un blockout de Blender puede convertirse en múltiples mundos con distintos prompts, aplicable a previsualización de arte conceptual.
- Reconstrucción de espacios a partir de panoramas de 360 grados: capturas esféricas de cámaras de consumo se transforman en escenas 3D explorables, útil para turismo virtual o documentación patrimonial.
- Investigación en modelos de mundo: al ser de pesos abiertos y ejecutarse en una RTX 4090, sirve como base para experimentación académica en generación 3D y evaluación de técnicas de difusión aplicadas a escenas.
- Generación de escenas estilizadas para ilustración o cómic: los ejemplos de la galería incluyen escenas con estilo de dibujo a tinta, lo que permite generar entornos coherentes con estilos artísticos concretos mediante prompts descriptivos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

Los únicos datos de rendimiento documentados son los tiempos de generación en una RTX 4090 con 24 GB de VRAM:

| Variante | Área generada | Tiempo en RTX 4090 | Memoria de sistema recomendada |
|---|---|---|---|
| `fast` | Zona visible desde el punto de partida | Aproximadamente 1 minuto | No especificada |
| `dev` | Zona visible más áreas ocultas | 11 a 15 minutos | 64 GB (32 GB funciona, unas 1,5 veces más lento) |

## Requisitos de hardware

- VRAM: 24 GB de memoria de GPU en ambas variantes. Para `dev` se requiere que ningún otro proceso esté usando la GPU.
- GPU recomendada: NVIDIA RTX 4090 con 24 GB y driver 580 o superior. No se mencionan otras GPU en la documentación disponible.
- Sistema operativo: Linux (x86-64) exclusivamente, según los requisitos documentados.
- Memoria del sistema: 64 GB recomendados para la variante `dev`; 32 GB funciona con una penalización de velocidad de aproximadamente 1,5 veces.
- Dependencias: `uv` para gestión de paquetes y un compilador de C (`gcc`). Python 3.12 aparece en los badges del repositorio.
- Despliegue: no se documenta soporte de vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje. El despliegue se realiza mediante el paquete `mundus` desde el repositorio de GitHub (`python -m mundus.sample`), y la variante `fast` está disponible en un Space de Hugging Face para uso en navegador.
- Latencia y throughput: aproximadamente 1 minuto por escena en `fast` y 11-15 minutos en `dev` sobre una RTX 4090. No se documentan métricas de throughput para generación por lotes.
- Almacenamiento: el repositorio de pesos ocupa 44,6 GB, por lo que se necesita espacio en disco suficiente antes de la descarga.

## Comparativa con modelos similares

No se dispone de información sobre modelos comparables en la documentación proporcionada. La model card menciona que Mundus Pro es un modelo más capaz con una arquitectura completamente distinta, pero se distribuye únicamente a través de la plataforma de Speridlabs y no se detallan sus especificaciones (parámetros, contexto, licencia ni benchmarks), por lo que no es posible establecer una comparativa cuantitativa fiable.

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Mundus Dev (`fast`/`dev`) | no disponible | no disponible | Sin benchmarks publicados; 1 min (`fast`) y 11-15 min (`dev`) en RTX 4090 | mundus-dev-open-weights | Pesos abiertos en Hugging Face y GitHub |
| Mundus Pro | no disponible | no disponible | no disponible | Propietaria (plataforma Speridlabs) | Servicio en la nube en app.speridlabs.com |
| Otros modelos 3D abiertos | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El modelo solo está documentado para inglés (`en`); no se especifica soporte de otros idiomas en los prompts.
- La variante `fast` solo genera lo visible desde el punto de partida y no incluye las áreas ocultas, por lo que no permite recorrer la escena.
- La variante `dev` exige la GPU completamente dedicada (sin otros procesos) y 64 GB de RAM recomendados; con 32 GB el tiempo se multiplica por aproximadamente 1,5.
- Los requisitos de plataforma son restrictivos: Linux x86-64, GPU NVIDIA con 24 GB y driver 580 o superior. No se documenta soporte para Windows, macOS ni GPU de otra familia.
- La licencia es `mundus-dev-open-weights` (`license: other`) con un archivo `LICENSE.md` propio; las condiciones exactas de uso comercial no aparecen detalladas en la información disponible y deben consultarse antes de cualquier despliegue en producción.
- No se han publicado benchmarks ni evaluaciones cuantitativas de calidad, lo que impide verificar objetivamente el rendimiento frente a alternativas.
- Al ser un modelo de generación, las salidas pueden contener artefactos geométricos o incoherencias espaciales (no se documentan tasas de error ni evaluaciones de calidad).
- No se dispone de información sobre sesgos del dataset ni sobre su composición.
- El repositorio ocupa 44,6 GB, lo que requiere espacio de almacenamiento considerable y un tiempo de descarga relevante.

## Enlaces

- Hugging Face: https://huggingface.co/speridlabs/mundus-dev
- Página del proyecto: https://speridlabs.com/research/mundus
- Plataforma Speridlabs (Mundus Pro): https://app.speridlabs.com/
- Repositorio de código: https://github.com/speridlabs/mundus-dev
- Space de demostración: https://huggingface.co/spaces/speridlabs/mundus-dev
- Editor SuperSplat: https://superspl.at/editor
- Licencia: https://huggingface.co/speridlabs/mundus-dev/blob/main/LICENSE.md
