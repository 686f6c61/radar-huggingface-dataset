# Yuletye/osint-telephone

## Resumen

Yuletye/osint-telephone es un repositorio de Hugging Face que distribuye una aplicación Android de geolocalización de fotografías basada en OSINT. El autor, Yuletye, publica el APK junto con los pesos del modelo que ejecuta la inferencia localmente en el teléfono, sin enviar imágenes a ningún servidor externo. No se trata de un modelo de lenguaje, sino de un modelo de visión para geolocalización de imágenes.

El modelo subyacente es GeoCLIP (Vivanco et al., NeurIPS 2023, licencia MIT), construido sobre un CLIP ViT-L/14 de OpenAI comprimido a 8 bits con cabezas afinadas. El repositorio ocupa 1,4 GB y se distribuye en formato ONNX para su despliegue en Android.

Su relevancia es acotada: es un proyecto personal, con cero descargas y cero likes en el momento de la consulta, orientado a un caso de uso muy específico (determinar dónde y cuándo se tomó una foto). No hay información publicada sobre datos de entrenamiento propios, idiomas soportados ni benchmarks específicos del autor.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | CLIP ViT-L/14 (GeoCLIP) con cabezas afinadas |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (modelo de visión, no de texto) |
| Tipos de cuantización | 8 bits (compresión indicada en la model card) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | ONNX (repositorio de 1,4 GB; APK incluido) |

## Arquitectura y entrenamiento

La arquitectura se basa en GeoCLIP, propuesto por Vivanco et al. en NeurIPS 2023. GeoCLIP combina un codificador de imagen CLIP ViT-L/14 de OpenAI con un mecanismo de búsqueda de vecinos sobre una base de datos de coordenadas GPS, lo que permite estimar la localización de una imagen a partir de representaciones visuales. En este repositorio, el codificador CLIP se comprime a 8 bits y se le añaden cabezas afinadas, presumiblemente entrenadas por el autor sobre datos propios.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset de ajuste, ni si se aplicaron técnicas de RLHF o DPO (no aplicables en este tipo de modelo). Tampoco se detalla la innovación técnica más allá de la compresión a 8 bits y la ejecución íntegra en el dispositivo.

## Capacidades

- Geolocalización de fotografías: estima dónde y cuándo se tomó una imagen.
- Inferencia local en Android: el cálculo se realiza en el teléfono, sin envío de imágenes a servidores externos.
- Procesamiento de imágenes mediante CLIP ViT-L/14 cuantizado a 8 bits.
- Ejecución mediante ONNX Runtime en dispositivo móvil.
- No dispone de generación de texto, razonamiento, código ni matemáticas.
- No soporta tool calling ni function calling.
- No soporta agentes ni razonamiento multi-paso.
- Capacidades multilingües: no disponible (no es un modelo de lenguaje).
- No dispone de modo thinking, visión general ni audio.

## Casos de uso

- Verificación de metadatos fotográficos en investigación periodística: la aplicación permite estimar la ubicación de una imagen cuando los metadatos EXIF han sido eliminados, ejecutando el cálculo localmente para preservar la confidencialidad de las fuentes.
- Análisis forense en dispositivos móviles: un investigador puede instalar el APK en un teléfono aislado de red y procesar imágenes sin riesgo de filtración de datos.
- OSINT de campo para organizaciones de derechos humanos: permite geolocalizar imágenes de forma offline en entornos con conectividad limitada o vigilada.
- Docencia en geolocalización y visión por computador: sirve como ejemplo práctico de despliegue de GeoCLIP cuantizado en Android con ONNX.
- Auditoría de privacidad de imágenes propias: el usuario puede comprobar qué información de localización puede inferirse de sus fotos antes de publicarlas.
- Prototipado de aplicaciones móviles de geolocalización: el repositorio incluye el APK y los pesos, lo que facilita partir de una base funcional para desarrollos propios bajo licencia MIT.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica en el sentido tradicional; el modelo se ejecuta en el propio dispositivo Android.
- GPU recomendadas: no disponible; la inferencia se realiza en el hardware del teléfono.
- Compatibilidad con GPU de consumo: no aplica; el despliegue es móvil.
- Opciones de despliegue: APK para Android y pesos en formato ONNX (ejecutables con ONNX Runtime).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Yuletye/osint-telephone | CLIP ViT-L/14 (GeoCLIP) 8 bits, ONNX | no aplica | MIT | Hugging Face, 0 descargas |
| GeoCLIP (original, Vivanco et al.) | CLIP ViT-L/14 + búsqueda de vecinos GPS | no aplica | MIT | Repositorio académico |
| Im2GPS / Im2GPS3k | Redes de clasificación de escenas | no aplica | no disponible | Literatura académica |
| CLIP ViT-L/14 (OpenAI) | Transformer visión-lenguaje | 77 tokens de texto | MIT | Hugging Face, ampliamente usado |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la información proporcionada.

## Limitaciones y advertencias

- Proyecto personal con cero descargas y cero likes: no hay evidencia de validación por parte de la comunidad.
- No se documentan sesgos conocidos ni la composición del dataset de ajuste, lo que impide evaluar su comportamiento en regiones o tipos de imagen no representados.
- Riesgo de alucinación geográfica: el modelo puede asignar coordenadas plausibles pero incorrectas, especialmente en imágenes sin señales visuales distintivas.
- No se especifican los idiomas soportados ni la cobertura geográfica.
- La licencia MIT permite uso comercial, pero el autor no ofrece garantías ni soporte.
- El APK se distribuye sin firma verificable ni auditoría de seguridad pública; su instalación implica confiar en el binario del autor.
- La fecha de creación indicada (2026-11-02) es posterior a la fecha actual, lo que sugiere un posible error en los metadatos del repositorio.
- El modelo no es un LLM: no debe evaluarse con métricas de texto ni emplearse para tareas de generación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Yuletye/osint-telephone
- APK de la aplicación: https://huggingface.co/Yuletye/osint-telephone/resolve/main/app/osint.apk
- Paper de GeoCLIP (Vivanco et al., NeurIPS 2023): no disponible en la información proporcionada
- CLIP de OpenAI: no disponible en la información proporcionada
