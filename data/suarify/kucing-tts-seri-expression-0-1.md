# Suarify/kucing-tts-seri-expression-0.1

## Resumen

Kucing TTS — Seri Expression 0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, publicado bajo licencia Apache-2.0. Se distribuye como un artefacto ONNX cuantizado de 8,46 MB y está especializado en malayo (`ms`), incorporando un sistema de etiquetas de expresión que modifican la prosodia (F0, velocidad y energía) antes del vocoder, además de etiquetas de evento que insertan fragmentos cortos de audio.

El modelo resuelve un problema concreto: la generación de voz expresiva en malayo sin necesidad de infraestructura pesada. Al estar cuantizado y en formato ONNX, está pensado para inferencia ligera, potencialmente en CPU o en dispositivos con recursos limitados. La integración se realiza mediante la librería `kucing`, cargando directamente el fichero `onnx/model_quantized.onnx`.

Es relevante por su enfoque en control prosódico explícito mediante etiquetas en línea (estilos como `[sedih]`, `[gembira]`, `[marah]` y eventos como `[ketawa]`, `[nangis]`), un patrón poco común en modelos TTS de tamaño reducido y para una lengua con menor cobertura que el inglés. La información pública disponible es escasa: no se detallan arquitectura interna, datos de entrenamiento ni benchmarks.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (según tag `style_text_to_speech_2`); detalles internos no disponibles |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`) |
| Idiomas soportados | Malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (cuantizado); tamano del fichero 8,46 MB |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `style_text_to_speech_2`, lo que apunta a una arquitectura basada en StyleTTS 2, un sistema TTS que separa la generación de estilo prosódico de la síntesis acústica y emplea un vocoder para producir la forma de onda final. Según la descripción del autor, las etiquetas de estilo modifican F0, velocidad y energía antes del vocoder, mientras que las etiquetas de evento insertan clips cortos con la voz de Seri.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset, el uso de RLHF/DPO ni innovaciones técnicas adicionales (decodificación especulativa, atención lineal, etc.). El modelo se presenta como un desarrollo independiente de Suarify y se distribuye únicamente como ONNX cuantizado.

## Capacidades

- Síntesis de voz en malayo a partir de texto.
- Control de expresión mediante etiquetas de estilo: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Inserción de eventos vocales mediante etiquetas: `[ketawa]` (risa), `[hela]` (suspiro), `[nangis]` (llanto), `[tercungap]` (jadeo).
- Modulación de prosodia (F0, velocidad, energía) según la etiqueta de estilo.
- Inferencia ligera mediante ONNX cuantizado.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento.
- Capacidad multilingüe limitada al malayo según los metadatos.

## Casos de uso

- Síntesis de voz para asistentes conversacionales en malayo: el modelo permite generar respuestas habladas con tono adecuado al contexto (por ejemplo, `[tenang]` para soporte al cliente), usando el ONNX cuantizado para despliegue en servidores modestos.
- Audiolibros y narración expresiva: la combinación de estilos permite alternar emociones a lo largo de un texto, asignando `[sedih]`, `[gembira]` o `[terkejut]` según el pasaje para evitar una entonación monótona.
- Doblaje y contenido para redes sociales: la inserción de eventos como `[ketawa]` o `[tercungap]` aporta naturalidad a clips cortos en malayo sin necesidad de grabación humana.
- Sistemas de accesibilidad: conversión de texto a voz para lectores de pantalla o aplicaciones de asistencia en malayo, con control de velocidad y energía mediante etiquetas de estilo.
- Prototipado rápido de interfaces de voz: al ser un artefacto ONNX de 8,46 MB, se puede integrar en aplicaciones de escritorio o móviles para pruebas de concepto sin infraestructura GPU.
- Generación de contenido educativo: narración de materiales didácticos con matices emocionales (`[keliru]`, `[kecewa]`) para ilustrar diálogos o ejemplos.
- Preproducción de videojuegos: voces de personajes no jugadores con reacciones expresivas predefinidas mediante etiquetas de evento y estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el artefacto ONNX cuantizado ocupa 8,46 MB, por lo que la huella de memoria es muy reducida y probablemente apta para CPU.
- GPU recomendadas: no disponibles; por tamano, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) sería sobradamente suficiente, aunque no hay datos oficiales.
- Cabe en GPU consumer: sí, previsiblemente en cualquier GPU consumer e incluso en CPU, dado el tamano del fichero.
- Opciones de despliegue: ONNX Runtime mediante la librería `kucing` (ejemplo oficial de la model card); no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplicables a TTS).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de TTS en malayo ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- Información técnica muy limitada: no se publican arquitectura detallada, número de parámetros, datos de entrenamiento ni benchmarks, lo que dificulta evaluar su calidad de forma objetiva.
- Idioma restringido al malayo (`ms`); no se documenta soporte para otras lenguas.
- Riesgo de alucinación prosódica o de pronunciación incorrecta en textos con vocabulario fuera del dominio de entrenamiento; no hay datos al respecto.
- Las etiquetas de estilo y evento son sensibles al formato: deben escribirse exactamente como se documenta, y su efecto depende de la implementación de la librería `kucing`.
- Sesgos: no disponibles; al no publicarse la composición del dataset, no es posible evaluar sesgos de hablante, género o registro.
- Licencia Apache-2.0: permite uso comercial y modificación, pero debe conservarse el aviso de licencia; el modelo se declara desarrollo independiente de Suarify.
- Repositorio de 0,0 GB según metadatos, en aparente contradicción con el tamano del fichero ONNX indicado (8,46 MB); conviene verificar los artefactos antes de desplegar en producción.
- Fecha de creación en los metadatos (2026-11-29) resulta anómala; verificar la vigencia del repositorio.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-seri-expression-0.1
- No se han encontrado en la información proporcionada otros enlaces (papers, blogs, repositorios o demos).
