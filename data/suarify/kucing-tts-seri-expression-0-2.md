# Suarify/kucing-tts-seri-expression-0.2

## Resumen

Kucing TTS: Seri Expression 0.2 es un modelo text-to-speech (TTS) en malayo (código de idioma `ms`) desarrollado por Suarify, una voz sintética independiente del ecosistema Kucing TTS. Su particularidad es el control de expresividad mediante etiquetas de estilo y de eventos escritas directamente en el texto de entrada: las etiquetas de estilo (`[sedih]`, `[gembira]`, `[marah]`, etc.) modifican tono, volumen y velocidad de habla mediante multiplicadores fijos aplicados antes del vocoder, mientras que las etiquetas de evento (`[ketawa]`, `[nangis]`, etc.) insertan clips cortos locutados con la voz Seri.

El modelo se distribuye en formato ONNX cuantizado con un peso de 8.462.021 bytes (aproximadamente 8,46 MB), lo que lo sitúa en la categoría de TTS ultraligero apto para despliegue en navegador o dispositivos con recursos limitados. La versión 0.2 introduce un grafo compatible con WebGPU manteniendo sin cambios los pesos respecto a la 0.1.

Es relevante para desarrolladores que necesiten síntesis de voz en malayo con variación prosódica controlable sin reentrenamiento, y por su licencia Apache-2.0 permisiva. El autor advierte explícitamente de que no ha publicado métricas de CER ni puntuaciones de escucha para las variantes de expresión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con vocoder; detalles de arquitectura no publicados) |
| Parametros totales | no disponible (peso ONNX cuantizado de 8.462.021 bytes) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`, 8,46 MB) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no detalla la arquitectura interna del modelo: no se especifica si el sintetizador es un transformer, un modelo acústico de tipo flow matching o un sistema basado en difusión, ni el diseño concreto del vocoder. Lo que sí se documenta es el mecanismo de control expresivo: las etiquetas de estilo aplican multiplicadores fijos de pitch, loudness y speaking rate antes de la etapa de vocoder, de modo que no se trata de emoción "actuada" sino de una transformación determinista de los parámetros prosódicos. Las etiquetas de evento insertan clips cortos pregenerados con la voz Seri.

No se han publicado datos sobre volumen de entrenamiento, composición del dataset, proceso de alineación ni uso de RLHF o DPO. El autor indica que se trata de un modelo independiente de Suarify y que la versión 0.2 solo cambia el grafo para hacerlo compatible con WebGPU, sin modificar los pesos de la 0.1.

## Capacidades

- Síntesis de voz (text-to-speech) en malayo a partir de texto con etiquetas inline.
- Control de expresión mediante etiquetas de estilo: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Inserción de eventos vocales no lingüísticos: `[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`.
- Ejecución en ONNX Runtime; el grafo de la versión 0.2 es compatible con WebGPU.
- API de uso simple mediante la librería `kucing`: `Kucing('onnx/model_quantized.onnx')` y llamada con texto que incluye etiquetas.
- No se documentan capacidades de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso.

## Casos de uso

- Atención al cliente en malayo con respuestas habladas: el modelo permite generar locuciones en malayo para sistemas de respuesta de voz interactiva (IVR), ajustando el tono a `[tenang]` en mensajes informativos o `[sedih]` en comunicaciones de disculpa.
- Audiolibros y narración de contenidos cortos: las etiquetas de estilo permiten variar la prosodia entre pasajes narrativos sin necesidad de grabar ni reentrenar el modelo.
- Asistentes de voz en el navegador: al distribuirse como ONNX de 8,46 MB con grafo compatible con WebGPU, puede ejecutarse en cliente sin enviar el texto a un servidor, lo que reduce latencia y preserva la privacidad.
- Aplicaciones móviles o embebidas con presupuesto de memoria reducido: el tamaño del fichero cuantizado facilita su inclusión en apps con recursos limitados donde un TTS en la nube no es viable.
- Prototipado de videojuegos o personajes con barks y reacciones: las etiquetas de evento (`[ketawa]`, `[terkejut]`, `[tercungap]`) permiten insertar reacciones cortas sin clips grabados por separado.
- Accesibilidad y lectores de pantalla para contenido en malayo: el modelo puede leer texto de interfaz o documentos con variación de énfasis mediante etiquetas de estilo.
- Generación de contenido educativo o divulgativo en malayo: permite producir narraciones con cambios de registro (por ejemplo, `[gembira]` en secciones motivacionales y `[keliru]` en preguntas guía).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existe una puntuación de CER ni una evaluación de escucha publicada para las variantes de expresión.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explícita; el peso ONNX cuantizado ocupa 8,46 MB, por lo que el consumo de memoria será muy reducido en comparación con modelos TTS de mayor tamaño.
- GPU recomendadas: no disponible; el modelo está pensado para ejecutarse en ONNX Runtime, incluido WebGPU en el navegador.
- Compatibilidad con GPU de consumo: previsiblemente sí en cualquier GPU moderna con soporte de ONNX Runtime, dado el tamaño del fichero, aunque el autor no publica requisitos oficiales.
- Opciones de despliegue: ONNX Runtime (incluido WebGPU); la model card únicamente documenta la librería `kucing` con `Kucing('onnx/model_quantized.onnx')`. No se mencionan vLLM, llama.cpp, Ollama ni TGI (no aplicables a un TTS de este tipo).
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No se han facilitado datos de modelos comparables en la información disponible. El modelo pertenece a la categoría de TTS ultraligero para malayo con control de expresión por etiquetas; no se dispone de cifras de parámetros, contexto ni benchmarks de alternativas para establecer una comparación cuantitativa.

## Limitaciones y advertencias

- No hay métricas objetivas (CER) ni evaluaciones subjetivas de escucha publicadas para las variantes de expresión; la calidad percibida no está verificada por el autor.
- Las etiquetas de estilo aplican multiplicadores fijos de pitch, loudness y speaking rate; no son emociones "actuadas" y pueden sonar artificiales en algunos contextos.
- El modelo solo cubre el idioma malayo (`ms`); no se documenta soporte multilingüe.
- No se especifican sesgos conocidos ni limitaciones de contexto, ya que la arquitectura interna no está publicada.
- La licencia Apache-2.0 permite uso comercial, pero el autor descarga toda garantía y responsabilidad ("AS IS", sin garantía de ningún tipo).
- El autor solicita que se indique explícitamente cuando el audio generado sea sintético.
- El repositorio figura con tamaño de 0,0 GB en la información de Hugging Face, lo que puede indicar que los pesos no están incluidos directamente en el repo o que el cálculo de tamaño es incorrecto; conviene verificar la disponibilidad del fichero `onnx/model_quantized.onnx` antes de integrarlo en producción.
- El modelo tiene 107 descargas y 0 likes en el momento de la consulta, por lo que su adopción y validación comunitaria son muy limitadas.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-seri-expression-0.2
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la información proporcionada.
