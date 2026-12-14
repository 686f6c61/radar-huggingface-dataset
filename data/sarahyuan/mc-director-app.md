# sarahyuan/mc-director-app

## Resumen

`sarahyuan/mc-director-app` no es un modelo de IA en sentido estricto, sino un paquete de despliegue en la nube de una aplicación denominada "墨川导演台" (Mochuan Director's Console). El repositorio contiene un archivo tar de 119,4 MB con el runtime de ComfyUI y los nodos propios de la aplicación, pero no incluye ni el código fuente del frontend o backend, ni los pesos de los modelos que la aplicación invoca, ni claves de API, bases de datos o códigos de licencia.

El paquete está pensado para instanciarse en una máquina Linux (por ejemplo, un servidor en la nube) y descomprimirse en el directorio `/root/mcminimaxh3`. La model card menciona que la versión del 23 de septiembre de 2026 incorpora los nodos del núcleo de Qwen-Image-2.1, lo que sugiere que la aplicación orquesta modelos de generación de imagen y posiblemente de voz (se citan Z-Image e IndexTTS) mediante flujos de ComfyUI.

Por tanto, esta ficha describe un artefacto de distribución de software, no un modelo con pesos publicados. No hay información sobre arquitectura, parámetros, contexto ni datos de entrenamiento, y la licencia del propio paquete no está declarada. La relevancia es limitada para quien busque un modelo evaluable; sí puede interesar a quien quiera reproducir el entorno de ejecución de esta aplicación concreta.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (el repositorio es un paquete de aplicación, no un modelo) |
| Parámetros totales | no disponible |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible (la model card remite a las licencias de los proyectos upstream: H3, Z-Image, IndexTTS) |
| Formato de pesos | no aplica; el artefacto es un archivo `package_new_20260923.tar` (119,4 MB) acompañado de un manifiesto JSON con hashes SHA-256 |

## Arquitectura y entrenamiento

No hay información sobre arquitectura ni entrenamiento porque el repositorio no contiene un modelo entrenado. El contenido es un paquete de despliegue que incluye el runtime de ComfyUI y nodos personalizados de la aplicación "墨川导演台". La model card indica que la versión del 23 de septiembre de 2026 añade los nodos del núcleo de Qwen-Image-2.1, y menciona como dependencias externas los pesos de H3, Z-Image e IndexTTS, que se distribuyen en sus respectivos proyectos upstream y no se incluyen aquí.

El paquete incorpora un manifiesto (`package_new_20260923_manifest.json`) con hashes SHA-256 por archivo, lo que permite verificar la integridad tras la descompresión. No se documentan procesos de entrenamiento, datasets, RLHF ni innovaciones de inferencia, ya que no aplican al artefacto.

## Capacidades

- Distribución de un entorno de ejecución basado en ComfyUI con nodos propios de la aplicación de dirección.
- Orquestación de modelos de generación de imagen (referencias a Qwen-Image-2.1 y Z-Image) y de síntesis de voz (referencia a IndexTTS) a través de los flujos definidos en el paquete.
- Verificación de integridad mediante manifiesto SHA-256.
- No incluye frontend ni backend de la aplicación, ni claves de API, bases de datos o códigos de licencia.
- No se documentan capacidades de tool calling, agentes, razonamiento multietapa ni soporte multilingüe del propio artefacto.
- No se documenta ningún modo de pensamiento ni capacidades de visión o audio propias.

## Casos de uso

- Replicación de un entorno de ComfyUI preconfigurado: descargar el tar, descomprimirlo en `/root/mcminimaxh3` y disponer de los nodos personalizados sin tener que resolver dependencias manualmente.
- Despliegue en instancias cloud Linux: la model card proporciona instrucciones con `wget` y `tar`, lo que facilita la puesta en marcha en servidores provisionados.
- Verificación de integridad de una instalación: comparar los hashes del manifiesto con los archivos descomprimidos para detectar corrupción o manipulación.
- Base para integrar los modelos upstream citados (Qwen-Image-2.1, Z-Image, IndexTTS) en un pipeline de generación de imagen y voz, siempre descargando los pesos desde sus repositorios originales y respetando sus licencias.
- Evaluación de la estructura de nodos de una aplicación de dirección creativa antes de decidir si se adopta o se reimplementa.
- Uso en espejos regionales: la model card indica sustituir `huggingface.co` por `hf-mirror.com` y usar rutas `/resolve/`, útil en entornos con acceso restringido a Hugging Face.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible para el paquete en sí; dependerá de los modelos upstream que se carguen en ComfyUI (Qwen-Image-2.1, Z-Image, IndexTTS), cuyos requisitos no se detallan en esta información.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: instancia Linux con acceso a red; descarga mediante `wget` y extracción con `tar` en `/root/mcminimaxh3`. El runtime incluido es ComfyUI.
- Latencia y throughput: no disponible.
- Espacio en disco: el paquete ocupa 119,4 MB comprimido y el repositorio 0,3 GB; a ello hay que sumar el espacio de los pesos upstream que se descarguen aparte.

## Comparativa con modelos similares

No disponible. No se conocen paquetes de despliegue equivalentes de esta aplicación con los que establecer una comparación fiable de parámetros, contexto, rendimiento o licencia.

## Limitaciones y advertencias

- No es un modelo: no contiene pesos ni permite inferencia por sí solo; requiere descargar los modelos upstream desde sus repositorios originales.
- La licencia del paquete no está declarada; la model card solo remite a las licencias de los proyectos upstream (H3, Z-Image, IndexTTS) y prohíbe redistribuir los pesos como activos propios.
- El repositorio excluye explícitamente el código fuente del frontend y del backend, así que no es posible auditar la lógica de la aplicación a partir de este paquete.
- No se documentan sesgos, riesgo de alucinación ni limitaciones idiomáticas del artefacto, porque no aplican a un paquete de despliegue.
- Las instrucciones de extracción asumen la ruta `/root/mcminimaxh3` y privilegios de root; conviene revisar el contenido antes de ejecutarlo en producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, lo que reduce la evidencia comunitaria sobre su funcionamiento.
- La fecha de creación (2026-09-22) y de actualización (2026-09-27) indican un artefacto muy reciente y sin historial de mantenimiento verificable.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sarahyuan/mc-director-app
- Espejo para descargas desde China: https://hf-mirror.com/sarahyuan/mc-director-app (sustituyendo `/blob/` por `/resolve/` según la model card)
- Proyectos upstream citados (sin enlace directo en la información disponible): Qwen-Image-2.1, Z-Image, IndexTTS, H3, ComfyUI
