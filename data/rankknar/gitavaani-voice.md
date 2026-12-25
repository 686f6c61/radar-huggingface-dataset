# rankknar/gitavaani-voice

## Resumen

Supertonic (publicado en el repositorio `rankknar/gitavaani-voice`) es un sistema de conversión de texto a voz (TTS) orientado a inferencia local en dispositivo, desarrollado originalmente por Supertone y distribuido en formato ONNX Runtime. Su propuesta de valor es ejecutar síntesis de voz sin llamadas a la nube ni dependencias de API externas, con huella reducida (el repositorio completo ocupa unos 0,2 GB) y soporte multiplataforma mediante ejemplos oficiales en Python, Node.js, navegador, Java, C++, C#, Go, Swift, Rust e iOS.

La versión documentada en la model card es Supertonic 3, que añade soporte para 31 idiomas, mejora la precisión de lectura y reduce los fallos de repetición y omisión. El proyecto mantiene una ruta de código compatible con v2 (rama `release/supertonic-2`) y publica estilos de voz predefinidos (M1-M5, F1-F5) que pueden combinarse con la herramienta Voice Builder para crear voces propias.

Es relevante ahora porque los sistemas TTS abiertos de alta calidad suelen requerir GPUs dedicadas o servicios en la nube; Supertonic apuesta por un grafo ONNX optimizado con OnnxSlim y un SDK (`pip install supertonic`) que permite integrar síntesis de voz en aplicaciones de escritorio, móviles y web sin infraestructura externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (los pesos se distribuyen como grafos ONNX Runtime; no se detalla la topología interna en la informacion proporcionada) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no aplica (modelo TTS, no de lenguaje) |
| Tipos de cuantizacion | no disponible (los assets publicados son grafos ONNX optimizados con OnnxSlim; no se especifican variantes cuantizadas) |
| Idiomas soportados | 31 idiomas en Supertonic 3; 5 idiomas en Supertonic 2 |
| Licencia | no disponible |
| Formato de pesos | ONNX (.onnx), distribuido via Git LFS; salida de audio en WAV de 16 bits |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo (tipo de decoder, codec de audio, número de capas o parámetros). Lo que sí se detalla es la infraestructura de ejecución: el modelo se sirve como grafo ONNX Runtime, con soporte de inferencia en navegador vía `onnxruntime-web`, procesamiento por lotes para mejorar el throughput y salida en WAV de 16 bits. Los modelos publicados han sido optimizados con OnnxSlim, una herramienta de poda de grafos ONNX.

No se dispone de información sobre el dataset de entrenamiento, el número de tokens o horas de audio utilizadas, la composición de las voces, ni sobre si se aplicaron técnicas de alineamiento, RLHF o ajuste fino con preferencias humanas. Tampoco se detalla la innovación técnica concreta que permite la inferencia en dispositivo más allá del uso de ONNX Runtime y la optimización del grafo. La model card incluye referencias a trabajos arXiv (2503.23108, 2509.11084, 2509.19091) como tags del repositorio, pero no se asocian explícitamente a componentes del sistema en el texto disponible.

## Capacidades

- Síntesis de voz (texto a audio) en local, sin llamadas a la nube ni API externas.
- Soporte de 31 idiomas en Supertonic 3 (5 idiomas en la versión 2).
- Estilos de voz predefinidos: M1, M2, M3, M4, M5 y F3, F4, F5, además de las voces base.
- Creación de voces personalizadas mediante Voice Builder, con propiedad permanente de la voz generada.
- Inferencia por lotes (batch) para aumentar el throughput.
- Ejecución en navegador mediante `onnxruntime-web` (inferencia en cliente).
- SDK de Python (`pip install supertonic`) con descarga automática de assets desde Hugging Face.
- Ejemplos oficiales de integración en Python, Node.js, web, Java, C++, C#, Go, Swift, Rust e iOS.
- Soporte de SDK para Flutter con compatibilidad en macOS.
- Salida de audio en WAV de 16 bits.
- No se documentan capacidades de clonación de voz en tiempo real, control de emoción, ni síntesis de audio distinto de voz.

## Casos de uso

- Lectura de documentos en local: integrar el SDK de Python en una aplicación de escritorio que convierta artículos o informes en audio sin enviar el texto a servicios externos, aprovechando que el modelo corre íntegramente en dispositivo.
- Asistentes de accesibilidad en móvil: usar el ejemplo de iOS o el SDK de Flutter para leer notificaciones y contenido de pantalla en voz alta en el propio terminal, sin depender de conectividad.
- Síntesis de voz en el navegador: emplear `onnxruntime-web` para generar audio en el cliente en aplicaciones web educativas o de lectura, evitando costes de servidor y problemas de privacidad.
- Integración en aplicaciones de escritorio multiplataforma: aprovechar los ejemplos en C++, C#, Java, Go, Rust y Swift para incorporar TTS en herramientas nativas con un único formato de pesos ONNX.
- Generación de avisos y locuciones en sistemas embebidos o de automatización: usar la inferencia por lotes para pregenerar mensajes de voz (alertas, confirmaciones, instrucciones) en lotes nocturnos.
- Creación de voces de marca: emplear Voice Builder para generar una voz propia y desplegarla en los flujos de la aplicación con propiedad permanente, según indica la model card.
- Prototipado de pipelines de audio: combinar el SDK de Python con el ejemplo de Go o Node.js para generar corpus de voz sintética en pruebas de integración o en datasets de evaluación de ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona gráficos de precisión de lectura (WER) comparando Supertonic 3 con rangos medidos y con VoxCPM2, pero los valores numéricos no aparecen en el texto extraído y no se pueden reproducir sin inventar cifras.

## Requisitos de hardware

- Tamaño total del repositorio: aproximadamente 0,2 GB, lo que sugiere que los assets ONNX caben holgadamente en memoria de cualquier dispositivo moderno.
- No se especifica la VRAM necesaria; al tratarse de inferencia ONNX Runtime, es previsible que funcione en CPU y en GPUs de gama consumer, aunque no se confirma en la información disponible.
- No se indican GPU recomendadas (A100, H100, RTX 4090, etc.) en la model card.
- Opciones de despliegue documentadas: ONNX Runtime (Python, C++, C#, Java, Go, Swift, Rust), `onnxruntime-web` (navegador), Node.js y soporte Flutter.
- No se documentan latencias ni throughput medidos.
- Requisitos de runtime adicionales: Go necesita la librería C de ONNX Runtime; Java requiere un JDK (no solo JRE); C# apunta a .NET 9 o superior.

## Comparativa con modelos similares

| Modelo | Categoría | Idiomas | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Supertonic 3 | TTS en dispositivo | 31 | ONNX | no disponible | Hugging Face, GitHub, PyPI |
| VoxCPM2 | TTS | no disponible | no disponible | no disponible | mencionado en la model card como referencia de comparación |
| Supertonic 2 | TTS en dispositivo | 5 | ONNX | no disponible | rama `release/supertonic-2` |
| Supertonic 1 | TTS en dispositivo | no disponible | ONNX | no disponible | Hugging Face (modelos y demo) |

No se dispone de datos de parámetros, longitud de contexto ni licencias de los modelos comparables, por lo que la comparación se limita a categoría, idiomas y disponibilidad.

## Limitaciones y advertencias

- No se especifica la licencia en el repositorio `rankknar/gitavaani-voice`; antes de cualquier uso comercial debe verificarse la licencia del proyecto original Supertone y de los assets reutilizados.
- Este repositorio parece ser una copia o derivado del proyecto Supertonic de Supertone (la model card conserva los enlaces y la documentación originales); no consta que `rankknar` sea el autor original, por lo que conviene confirmar la procedencia de los pesos.
- La model card menciona fallos de repetición y omisión de texto en versiones anteriores; Supertonic 3 afirma reducirlos, pero no se aportan métricas verificables en el texto disponible.
- No se documentan sesgos conocidos por idioma, género o acento, aunque el conjunto de voces predefinidas (M1-M5, F1-F5) es limitado.
- No se especifican límites de longitud de texto por síntesis, ni comportamiento ante entradas muy largas o caracteres fuera del conjunto de entrenamiento.
- La información sobre precisión de lectura se presenta solo como gráficos en la model card; no hay cifras reproducibles en el texto.
- Al ser un modelo TTS y no un LLM, no aplican consideraciones de alucinación de texto, pero sí posibles errores de pronunciación o prosodia en idiomas con poca representación.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rankknar/gitavaani-voice
- Repositorio original Supertonic: https://github.com/supertone-inc/supertonic
- Modelos Supertonic 3: https://huggingface.co/Supertone/supertonic-3
- Demo Supertonic 3: https://huggingface.co/spaces/Supertone/supertonic-3
- Modelos Supertonic 1: https://huggingface.co/Supertone/supertonic
- Demo Supertonic 1: https://huggingface.co/spaces/Supertone/supertonic
- Rama Supertonic 2: https://github.com/supertone-inc/supertonic/tree/release/supertonic-2
- Documentación del SDK de Python: https://supertone-inc.github.io/supertonic-py
- Voces predefinidas: https://supertone-inc.github.io/supertonic-py/voices/
- Voice Builder: https://supertonic.supertone.ai/voice_builder
- OnnxSlim: https://github.com/inisis/OnnxSlim
- Git LFS: https://git-lfs.com
- Papers referenciados en los tags: arXiv 2503.23108, arXiv 2509.11084, arXiv 2509.19091
