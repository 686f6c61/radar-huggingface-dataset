# Rupert-Griffin12/Naidan-Confession-Wall

## Resumen

Naidan-Confession-Wall (también titulado «校园留言墙 · Confession Wall») es un LoRA de generación de imágenes de texto a imagen publicado por Rupert-Griffin12, diseñado para producir capturas sintéticas de una interfaz de muro de confesiones o mensajes anónimos de campus universitario. No es un modelo de lenguaje, sino un adaptador de bajo rango que se aplica sobre el checkpoint base MOSS Image (en los ejemplos publicados, `pornmasterMoss_v1`) dentro de entornos como ComfyUI. El repositorio ocupa unos 0,1 GB y contiene un único archivo de pesos de 148,7 MB en formato safetensors.

El adaptador especializa al modelo base en un dominio visual muy acotado: cabecera centrada con «Anonymous Submitter / Campus Wall · Missed Connections», barra de estado negra, chip de marca temporal gris, burbujas blancas de remitente con avatares circulares a la izquierda, respuestas de administrador en verde lima a la derecha y una fotografía adjunta de aspecto de captura móvil sin editar. El prompt cue documentado es `confessionwallconcept` y funciona con texto de interfaz en chino y en inglés.

Su relevancia es de nicho: resulta útil para quien necesite generar datos sintéticos de interfaces sociales o material gráfico coherente para prototipos, siempre que se use con el checkpoint base adecuado y se respete la licencia MITNC-1.0, que excluye a Anthropic y a las partes relacionadas definidas en su sección 2.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | LoRA (adaptador de bajo rango) sobre checkpoint de difusión de texto a imagen; arquitectura del modelo base no disponible |
| Parámetros totales | No disponible (el archivo de pesos pesa 148,7 MB) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje) |
| Tipos de cuantización | No disponible; se distribuye en safetensors en precisión nativa sin cuantizar documentada |
| Idiomas soportados | Chino (`zh`) e inglés (`en`) |
| Licencia | MITNC-1.0 (etiquetada como `other`; excluye a Anthropic y partes relacionadas según su sección 2) |
| Formato de pesos | safetensors (archivo único `confessionwallconcept--v3428171.safetensors`) |

## Arquitectura y entrenamiento

Se trata de un LoRA de difusión de archivo único, pensado para cargarse sobre un checkpoint de texto a imagen compatible con el ecosistema MOSS Image y ejecutarse en ComfyUI. El repositorio no documenta el número de parámetros del adaptador, el rango de las matrices de bajo rango, el dataset de entrenamiento, el número de pasos de entrenamiento, ni si se emplearon técnicas como regularización o ajuste de capas específicas (por ejemplo, solo atención). Tampoco se indica qué componentes del modelo base modifica.

Los únicos parámetros de inferencia documentados provienen de los ejemplos publicados: checkpoint `pornmasterMoss_v1`, fuerza del LoRA 0,6, 50 pasos, CFG 3 y muestreador Euler con programación `sgm_uniform`. El autor señala que los ejemplos marcados con «＋» incluían otros LoRA adicionales además de este archivo. Se incluye un archivo `SHA256SUMS.txt` para verificación de integridad de los pesos.

## Capacidades

- Generación de texto a imagen especializada en capturas de interfaz de muro de mensajes o confesiones, con maquetación fija y reconocible.
- Representación de avatares circulares, burbujas de conversación de remitente y de administrador, y una fotografía adjunta de gran tamaño.
- Renderizado de texto de interfaz en chino e inglés (cabecera, marca temporal, etiquetas).
- Control de composición mediante indicaciones textuales sobre el remitente, las burbujas y los adjuntos, con una línea de texto corta citada como texto de interfaz.
- Integración en flujos de ComfyUI mediante el nodo estándar de carga de LoRA.
- No soporta razonamiento, código, matemáticas, tool calling ni capacidades de agente: es un adaptador de imagen.

## Casos de uso

- Generación de datos sintéticos de interfaz: producir capturas verosímiles de un muro anónimo para entrenar o evaluar modelos de clasificación de capturas móviles, sistemas OCR o detectores de contenido social, usando el cue `confessionwallconcept` junto con descripciones de avatar y adjunto.
- Prototipado de interfaz de producto: obtener mockups visuales de una pantalla de mensajes anónimos antes de construir el componente real, ajustando el texto de cabecera con citas cortas.
- Maquetación de escenas narrativas o de ficción: crear pantallas de conversación consistentes para novelas visuales, cómics o vídeos donde aparece un muro de confesiones de campus.
- Material de marketing o presentaciones: ilustrar una funcionalidad de foro o tablón anónimo con una captura estilizada que siga la paleta descrita (gris claro, burbujas blancas, respuestas verde lima).
- Evaluación de modelos base: servir como caso de prueba controlado de la fidelidad de un LoRA de dominio muy estrecho sobre MOSS Image, midiendo cuánto se mantiene la maquetación al cambiar la fuerza entre 0,5 y 0,8.
- Generación bilingüe de capturas: producir la misma pantalla con etiquetas en chino o en inglés para pruebas de localización de interfaz.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor solo documenta ajustes de inferencia y una galería de ejemplos cualitativos en Civitai y en su portafolio, sin métricas objetivas como FID, CLIP score ni comparativas cuantitativas.

## Requisitos de hardware

- VRAM para el LoRA en sí: despreciable (148,7 MB de pesos); la VRAM real la determina el checkpoint base MOSS Image, no documentado en el repositorio. Con un modelo de difusión de este tipo, se necesitan típicamente entre 8 y 12 GB en FP16 y menos de 8 GB con cuantización de 8 bits o resolución reducida.
- GPU recomendadas: RTX 4090 o superior (A100, H100) para lotes y resolución alta; RTX 3060 de 12 GB o RTX 4070 en adelante para inferencia a 512-768 px.
- Compatibilidad con GPU de consumo: sí, en tarjetas de 8 a 12 GB, siempre que el checkpoint base y el sampler se ajusten a la VRAM disponible.
- Despliegue: ComfyUI (flujo de referencia del autor), o cualquier frontend que cargue LoRA safetensors sobre un pipeline de difusión; no aplican vLLM, llama.cpp, Ollama ni TGI por no ser un modelo de lenguaje.
- Latencia y throughput: no disponibles. La configuración publicada de 50 pasos con Euler y CFG 3 implica, en una RTX 4090 a 512-768 px, un orden de magnitud de varios segundos por imagen, pero el repositorio no ofrece mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño de pesos | Dominio | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| Naidan-Confession-Wall | LoRA sobre MOSS Image | 148,7 MB | Muro de confesiones de campus | zh, en | MITNC-1.0 | Hugging Face y Civitai |
| Naidan-Gallery | LoRA sobre MOSS Image | no disponible | Galería móvil | no disponible | MITNC-1.0 (serie Naidan) | Hugging Face |
| Naidan-Discovery-Feed | LoRA sobre MOSS Image | no disponible | Feed de descubrimiento | no disponible | MITNC-1.0 (serie Naidan) | Hugging Face |
| Naidan-Afterplay-UI-Phone-App-Screens | LoRA sobre MOSS Image | no disponible | Pantallas de app móvil | no disponible | MITNC-1.0 (serie Naidan) | Hugging Face |

Las alternativas directas son los otros adaptadores de la misma colección de interfaces de Rupert-Griffin12; no se dispone de comparativas de rendimiento entre ellos ni de otros adaptadores de terceros con datos objetivos.

## Limitaciones y advertencias

- El repositorio es extremadamente pequeño en tracción (12 descargas, 1 like, dos días de antigüedad en el momento de la consulta), sin validación independiente de calidad.
- No se documenta el checkpoint base exacto requerido más allá de `pornmasterMoss_v1` en los ejemplos; usar otro checkpoint puede degradar o romper la maquetación.
- Riesgo de alucinación de texto: como todo modelo de difusión, el texto de interfaz puede salir malformado, especialmente en secuencias largas en chino o en idiomas distintos del inglés.
- Sesgos: el autor advierte que los ejemplos incluyen guiones y avatares estereotipados de campus; no hay evaluación de sesgos de género, etnia ni edad.
- El prompt cue `confessionwallconcept` es un punto de partida sugerido, no una garantía de reproducibilidad; los resultados dependen del checkpoint y de los LoRA adicionales cargados (los ejemplos marcados con «＋» usaban otros).
- Licencia MITNC-1.0: es una licencia de tipo «non-commercial» (isión del acrónimo del autor); conviene revisar el texto completo antes de cualquier uso comercial, y el uso de este archivo no libera las obligaciones de los derechos de terceros ni de los términos del modelo base.
- El uso de un checkpoint base con nomenclatura de contenido para adultos (`pornmasterMoss_v1`) puede chocar con políticas de moderación si se despliega en entornos productivos o compartidos.
- La etiqueta de la model card es `license: other` con `license_name: mitnc-1.0`; las herramientas de cumplimiento automáticas pueden no reconocerla.
- Se recomienda verificar la integridad del archivo con `SHA256SUMS.txt` antes de cargarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Rupert-Griffin12/Naidan-Confession-Wall
- Archivo de pesos: https://huggingface.co/Rupert-Griffin12/Naidan-Confession-Wall/resolve/main/confessionwallconcept--v3428171.safetensors?download=true
- Licencia: https://huggingface.co/Rupert-Griffin12/Naidan-Confession-Wall/blob/main/LICENSE
- Sumas SHA-256: https://huggingface.co/Rupert-Griffin12/Naidan-Confession-Wall/blob/main/SHA256SUMS.txt
- Portafolio del autor: https://rupert-griffin12-naidan-portfolio.static.hf.space/
- Guía de uso: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/guide
- Estadísticas: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/stats?work=3019461
- Serie Interfaces: https://rupert-griffin12-naidan-portfolio.static.hf.space/#/series/interfaces
- Listado original en Civitai: https://civitai.com/models/3019461
- Ejemplos en Civitai: https://civitai.com/images/146751318 · https://civitai.com/images/146751322 · https://civitai.com/images/146751323
- Colección en Hugging Face: https://huggingface.co/collections/Rupert-Griffin12/naidan-11-interfaces-6b339df4e85534b53d81794c
- Trabajos relacionados: https://huggingface.co/Rupert-Griffin12/Naidan-Afterplay-UI-Phone-App-Screens · https://huggingface.co/Rupert-Griffin12/Naidan-Gallery · https://huggingface.co/Rupert-Griffin12/Naidan-Discovery-Feed · https://huggingface.co/Rupert-Griffin12/Naidan-Social-Photo · https://huggingface.co/Rupert-Griffin12/Naidan-Chat-Photo · https://huggingface.co/Rupert-Griffin12/Naidan-Lock-Screen
