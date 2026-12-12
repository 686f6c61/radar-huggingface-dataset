# Suarify/kucing-tts-arif-expression-0.2

## Resumen

Kucing TTS: Arif Expression 0.2 es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, distribuido en formato ONNX con un tamaño de 8,46 MB. Forma parte de la familia Kucing TTS y se centra en la variante de voz "Arif" con etiquetas de expresión que modifican el tono, el volumen y la velocidad del habla antes del vocoder. No es un modelo de lenguaje generativo ni un transformer de gran escala: es un sistema TTS compacto orientado a la inferencia ligera, probablemente en navegador o en dispositivos con recursos limitados.

El modelo resuelve la necesidad de generar voz sintética en malayo con control estilístico básico mediante etiquetas textuales entre corchetes. Las etiquetas de estilo (`[sedih]`, `[gembira]`, `[marah]`, etc.) aplican multiplicadores fijos de prosodia, mientras que las etiquetas de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan clips cortos con la voz de Arif. La versión 0.2 mantiene los pesos de la 0.1 pero introduce un grafo compatible con WebGPU.

Es relevante ahora por su licencia Apache-2.0, su tamaño reducido y su despliegue vía ONNX, lo que facilita integrarlo en aplicaciones web y prototipos sin infraestructura GPU dedicada. No obstante, la información pública es escasa: no se han publicado métricas de calidad (CER ni puntuaciones de escucha) para las variantes de expresión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | TTS estilo StyleTTS 2 (según tag `style_text_to_speech_2`); detalles no disponibles |
| Parámetros totales | no disponible |
| Parámetros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | modelo ONNX cuantizado (`onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (8.462.021 bytes, 8,46 MB) |

## Arquitectura y entrenamiento

La model card etiqueta el modelo como `style_text_to_speech_2`, lo que sugiere una arquitectura inspirada en StyleTTS 2, un sistema TTS de dos etapas con modelado de estilo y vocoder. Sin embargo, no se proporcionan detalles sobre el backbone, el vocoder, la composición del dataset ni el número de horas de audio empleadas en el entrenamiento. Tampoco se documenta si hubo ajuste fino con datos expresivos o si las etiquetas de estilo se implementan como post-procesado determinista.

La innovación declarada en la versión 0.2 es un grafo "WebGPU-safe", es decir, compatible con ejecución en WebGPU, manteniendo los pesos idénticos a la versión 0.1. Las etiquetas de estilo no representan emoción actuada, sino multiplicadores fijos de pitch, loudness y velocidad aplicados antes del vocoder; las etiquetas de evento insertan clips pregrabados o sintetizados con la voz de Arif. No se dispone de información sobre RLHF, DPO ni datos de entrenamiento.

## Capacidades

- Síntesis de voz en malayo a partir de texto con una voz concreta ("Arif").
- Control de estilo mediante etiquetas de expresión: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Inserción de eventos sonoros con la voz de Arif: `[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`.
- Inferencia vía ONNX, con grafo compatible con WebGPU en la versión 0.2.
- Uso mediante la librería `kucing` (`from kucing import Kucing`).
- No dispone de tool calling, razonamiento multi-paso, visión, audio de entrada ni capacidades de agente.
- Capacidad multilingüe limitada al malayo.

## Casos de uso

- Síntesis de voz para aplicaciones web: el modelo ONNX de 8,46 MB puede ejecutarse en el navegador con WebGPU, generando audio en malayo sin enviar texto a un servidor.
- Prototipado de asistentes conversacionales en malayo: permite generar respuestas habladas con matices prosódicos básicos mediante etiquetas de estilo, útil para validar experiencias de voz antes de invertir en un TTS de mayor calidad.
- Audiolibros y contenido narrado breve: las etiquetas de estilo permiten alternar tono triste, alegre o calmado en fragmentos concretos, aunque sin actuación emocional real.
- Contenido educativo o de divulgación: inserción de eventos como `[ketawa]` o `[hela]` para dar naturalidad a diálogos y ejemplos.
- Pruebas de accesibilidad y lectura en voz alta: integración en lectores de pantalla o herramientas de lectura para usuarios de malayo, con un coste computacional mínimo.
- Demos y pruebas de concepto de TTS con control de estilo: útil para investigar la percepción de etiquetas prosódicas fijas frente a modelos con emoción aprendida.
- Generación de audio sintético para prototipos de videojuegos o chatbots: clips cortos con voz consistente y licencia permisiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card indica explícitamente que no se ha publicado CER ni puntuación de escucha para las variantes de expresión.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo ONNX pesa 8,46 MB, por lo que la memoria necesaria es mínima.
- GPU recomendadas: no requiere GPU dedicada; puede ejecutarse en CPU. Para WebGPU, cualquier GPU integrada o dedicada compatible con el estándar es suficiente.
- Cabe en cualquier GPU de consumo e incluso en dispositivos móviles y navegadores.
- Opciones de despliegue: ONNX Runtime (CPU o WebGPU), librería `kucing`, integración web vía WebGPU/WebAssembly.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 8,46 MB, se espera latencia baja, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Idioma | Licencia | Formato | Notas |
|---|---|---|---|---|---|---|
| Kucing TTS Arif Expression 0.2 | no disponible (ONNX 8,46 MB) | no disponible | ms | Apache-2.0 | ONNX | TTS con etiquetas de estilo y eventos |
| StyleTTS 2 | no disponible | no disponible | inglés principalmente | MIT (según implementación original) | PyTorch | Referencia arquitectónica; no específico de malayo |
| Piper TTS | modelos de decenas de MB | no disponible | múltiples | MIT | ONNX | TTS ligero para CPU; sin etiquetas de estilo equivalentes |
| Coqui TTS (variantes) | variable | no disponible | múltiples | MPL-2.0 / otras | PyTorch | Suite TTS generalista; modelos malayos limitados |

La comparación es aproximada: no se dispone de datos de rendimiento comparables ni de una evaluación objetiva de calidad para el modelo de Suarify.

## Limitaciones y advertencias

- No se han publicado métricas de calidad (CER, MOS) para esta variante de expresión, por lo que la calidad percibida no está validada públicamente.
- Las etiquetas de estilo aplican multiplicadores fijos de prosodia; no representan emoción actuada ni comprensión semántica del texto.
- El soporte lingüístico se limita al malayo; no se documentan otros idiomas.
- Riesgo de alucinación no aplica en el sentido de generación de texto, pero la síntesis puede producir pronunciaciones incorrectas en texto fuera del dominio de entrenamiento.
- Licencia Apache-2.0 permite uso comercial, pero se solicita indicar que la voz es sintética cuando se utilice.
- El modelo es independiente de Suarify; no se especifica la procedencia de los datos de voz ni posibles sesgos de la voz de Arif.
- No hay información sobre el dataset de entrenamiento, lo que dificulta evaluar sesgos o cobertura lingüística.
- El tamaño del repo es 0,0 GB según Hugging Face, aunque el archivo ONNX declarado es de 8,46 MB; posible inconsistencia en la metadata.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-arif-expression-0.2
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información proporcionada.
