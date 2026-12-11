# yeshunguang12/NAI-SORA

## Resumen

NAI-SORA es un paquete de software de escritorio para Windows, distribuido a través de Hugging Face por el usuario yeshunguang12, que funciona como interfaz integral para la generación de imágenes mediante la API de NovelAI. No se trata de un modelo de lenguaje ni de un modelo generativo entrenado desde cero: el repositorio contiene una aplicación empaquetada (NAI-SORA.zip, unos 550 MB) junto con utilidades ONNX propias para tareas auxiliares como censura por regiones, escalado x2, eliminación de fondo y un diccionario de etiquetas coreano-inglés para Danbooru.

El peso real del repositorio son 6,2 GB, con 8.190.735.360 parámetros declarados en formato safetensors, que corresponden a los modelos auxiliares empaquetados (SORA ENGINE, SORA UPSCALER, SORA DICTIONARY y modelos de borrado). La generación de imágenes propiamente dicha se delega en los servidores de NovelAI, por lo que el modelo de difusión no se ejecuta en local; solo las tareas de posprocesado corren en la máquina del usuario.

La relevancia del proyecto es acotada: se dirige a un nicho muy concreto de usuarios de NovelAI que trabajan en coreano y necesitan una herramienta de ensamblado de prompts, validación en tiempo real y posproducción. Está marcado como `not-for-all-audiences` por incluir contenido para adultos y su licencia es propietaria (`nai-sora`, registrada como `other`). No es un modelo base reutilizable ni un checkpoint entrenado publicable.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (el repositorio contiene varios modelos ONNX auxiliares; no se especifica la arquitectura de cada uno) |
| Parámetros totales | 8.190.735.360 (según safetensors del repo) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | Coreano (interfaz y diccionario); etiquetas de Danbooru en inglés |
| Licencia | `nai-sora` (registrada como `other` en Hugging Face) |
| Formato de pesos | ONNX y safetensors (modelos auxiliares); la aplicación se distribuye como ZIP para Windows |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna de los modelos auxiliares. La model card describe tres componentes propios: SORA ENGINE (detección de regiones para censura e inpainting), SORA UPSCALER (escalado x2 con GPU) y SORA DICTIONARY (diccionario de etiquetas coreano-Danbooru). También se mencionan modelos de borrado incluidos en la distribución y modelos opcionales de eliminación de fondo y selección por clic que se descargan desde la propia aplicación.

No se detalla el volumen de datos de entrenamiento, la composición del dataset, ni si se emplearon técnicas de ajuste fino, RLHF o DPO. La model card remite a la ventana [SORA ENGINE] → [Modelo · licencias] dentro de la aplicación para consultar la procedencia y licencia de cada modelo auxiliar, pero esa información no está publicada en el repositorio. La generación de imágenes se realiza llamando a la API de NovelAI con un token persistente del usuario, de modo que el modelo de difusión subyacente no forma parte de este repositorio.

## Capacidades

- Ensamblado guiado de prompts por bloques: personaje, pose (más de 220 poses), vestuario, cuerpo, estado y expresión, con separación automática entre los campos principal, Character 1 y Character 2 de NovelAI.
- Validación en tiempo real de sintaxis (comas, pesos `1.2::tag::`), duplicados, conflictos entre etiquetas, etiquetas inexistentes en Danbooru y superación del límite de 1470 tokens de NovelAI.
- Generación de imágenes vía API de NovelAI con vista previa intermedia, inpainting, redibujado completo, modo referencia y generación automática por rangos.
- Diccionario coreano-Danbooru con búsqueda por hangul y consonantes iniciales, conversión de frases en coreano a etiquetas y exportación a CSV para otras herramientas como ComfyUI.
- Posprocesado local: escalado x2 por GPU, censura automática por regiones con mosaico o desenfoque, borrador de objetos, eliminación de fondo y eliminación de metadatos EXIF.
- Creación de cómics: bocadillos, efectos de sonido, viñetas de formas libres, guion a viñetas, exportación a PDF, tira vertical y PSD.
- Acceso remoto desde el móvil mediante QR y Tailscale, con generación y consulta del historial desde el teléfono.
- No soporta tool calling, function calling, razonamiento multi-paso ni procesamiento de lenguaje natural general: no es un modelo conversacional.

## Casos de uso

- Creación de ilustraciones para NovelAI sin memorizar etiquetas: el usuario selecciona tarjetas de personaje, pose y vestuario, y la aplicación compone el prompt con la sintaxis correcta y avisa de conflictos antes de enviarlo.
- Producción de cómics cortos en coreano: a partir de un guion, la herramienta divide en páginas y viñetas, asigna pose y expresión por línea y genera cada viñeta al ratio correcto, con exportación a PSD para retoque posterior.
- Censura automatizada de contenido para adultos: SORA ENGINE detecta regiones y aplica mosaico o desenfoque, con retoque manual por pincel para las zonas no detectadas.
- Preparación de material para publicación: escalado x2, borrado de firmas y texto, eliminación de fondo y limpieza de EXIF para evitar filtrar prompts o ajustes en las imágenes finales.
- Uso compartido en estudio pequeño: varios artistas conectan sus móviles por Wi-Fi o Tailscale al mismo PC y generan o consultan el historial sin abrir puertos en el router.
- Integración con pipelines externos: el diccionario exporta CSV de traducciones y alias en coreano que pueden cargarse en ComfyUI u otras herramientas de autocompletado.
- Control de gasto en NovelAI: el modo [solo rango gratuito] bloquea las generaciones que consumen Anlas y muestra el coste estimado por imagen antes de lanzarla.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- Sistema operativo: Windows 10 u 11 (la aplicación no está disponible para Linux ni macOS).
- Dependencia de Microsoft Edge WebView2, incluida por defecto en Windows 11.
- VRAM estimada para inferencia: no disponible de forma explícita; los modelos auxiliares (escalado, censura, borrado) se ejecutan en GPU local, pero la model card no publica cifras de VRAM ni de latencia.
- GPU recomendadas: no disponible. La aplicación menciona que el escalado usa la tarjeta gráfica, sin especificar modelos compatibles.
- ¿Cabe en GPU de consumo? No disponible.
- Opciones de despliegue: aplicación de escritorio empaquetada con Python embebido (NAI-SORA.exe o `program\NAI-SORA.bat`); no se distribuye para vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo de lenguaje.
- Latencia y throughput: no disponibles. La generación de imágenes depende de la API remota de NovelAI, por lo que la latencia vendrá determinada por la red y la cola del servicio.
- Espacio en disco: el ZIP de distribución ocupa unos 550 MB y el repositorio completo 6,2 GB, aunque la descarga inicial solo requiere el ZIP y los modelos opcionales se bajan bajo demanda.

## Comparativa con modelos similares

| Herramienta | Tipo | Ejecución local | Idiomas de interfaz | Licencia | Precio |
|---|---|---|---|---|---|
| NAI-SORA | Interfaz de escritorio para NovelAI con modelos auxiliares ONNX | Parcial (posprocesado local; generación en la nube) | Coreano | Propietaria (`nai-sora`) | Gratuita (requiere suscripción a NovelAI) |
| Interfaz web oficial de NovelAI | Cliente web | No | Inglés y varios | Propietaria | Suscripción NovelAI |
| ComfyUI | Motor de grafos para difusión local | Sí | Inglés (extensiones en varios idiomas) | GPL-3.0 | Gratuita |
| Automatic1111 WebUI | Interfaz para Stable Diffusion local | Sí | Inglés (extensiones) | AGPL-3.0 | Gratuita |

No se dispone de datos de rendimiento comparativo entre NAI-SORA y estas alternativas, ya que la generación de imágenes se delega en la API de NovelAI y no se publican métricas propias.

## Limitaciones y advertencias

- El repositorio no contiene un modelo de difusión: sin un token válido de NovelAI, la función principal de generación no opera.
- Contenido para adultos: la model card advierte explícitamente de la presencia de poses y escenas sexuales y restringe el uso a personas adultas. El tag `not-for-all-audiences` lo confirma.
- Licencia propietaria `nai-sora` registrada como `other`: no se especifican los términos de uso comercial, redistribución ni modificación. Antes de usarlo en producción conviene consultar la ventana de licencias dentro de la aplicación.
- Interfaz y diccionario centrados en coreano; no hay traducción oficial al español ni a otros idiomas.
- Dependencia de la API de NovelAI: cambios en el servicio, en el formato del token o en los límites de Anlas pueden romper funcionalidad sin que el autor pueda corregirlo de inmediato.
- Ejecutable sin firma digital: Windows SmartScreen mostrará advertencias y el usuario debe habilitar la ejecución manualmente.
- Solo Windows 10/11: no hay soporte para Linux, macOS ni contenedores.
- El acceso remoto desde el móvil requiere configurar Tailscale o confiar en la red local; la model card indica que no se abren puertos en el router, pero la seguridad depende de la configuración de Tailscale del usuario.
- No se publican evaluaciones de sesgo, robustez ni tasas de alucinación, algo esperable al no ser un modelo de lenguaje, pero relevante si se usa el diccionario para generar prompts automáticamente.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yeshunguang12/NAI-SORA
- Descarga directa del paquete: https://huggingface.co/yeshunguang12/NAI-SORA/resolve/main/NAI-SORA.zip
- NovelAI (servicio subyacente): https://novelai.net
- Tailscale (acceso remoto): https://tailscale.com
- Danbooru (fuente de etiquetas): https://danbooru.donmai.us
- ComfyUI (herramienta compatible con la exportación CSV): https://github.com/comfyanonymous/ComfyUI
