# Suarify/kucing-tts-arif-expression-0.2

## Resumen

Kucing TTS: Arif Expression 0.2 es un modelo de síntesis de voz (text-to-speech) en malayo desarrollado por Suarify, una variante del modelo base Kucing TTS centrada en la voz Arif con etiquetas de expresión emocional. El modelo resuelve la generación de habla sintética en malayo con variaciones prosódicas controlables mediante etiquetas de estilo y efectos vocales pregrabados (risas, suspiros, llanto, jadeos) que se insertan en el texto de entrada.

La versión 0.2 introduce un grafo ONNX compatible con WebGPU manteniendo los pesos de la versión 0.1 sin cambios. El artefacto es muy ligero: 8.462.021 bytes (8,46 MB) en formato ONNX cuantizado, lo que permite ejecución en navegador y en dispositivos con recursos limitados. La licencia es Apache-2.0.

El modelo está orientado exclusivamente al idioma malayo (`ms`) y no publica métricas objetivas de calidad (CER ni puntuaciones de evaluación por escucha), por lo que su adopción en producción requiere evaluación propia.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (red neuronal de síntesis de voz con vocoder; arquitectura interna no documentada) |
| Parametros totales | no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`) |
| Idiomas soportados | Malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no documenta la arquitectura interna ni los datos de entrenamiento. Se sabe que el modelo produce audio a partir de texto mediante un pipeline de dos etapas: las etiquetas de estilo modifican tono (pitch), volumen (loudness) y velocidad de habla antes del vocoder mediante multiplicadores fijos, no mediante emoción actuada. Las etiquetas de evento insertan clips cortos pregrabados con la voz Arif.

Los estilos disponibles son `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]` y `[penat]`. Los eventos disponibles son `[ketawa]`, `[hela]`, `[nangis]` y `[tercungap]`. La versión 0.2 solo cambia el grafo ONNX para ser seguro en WebGPU; los pesos son idénticos a los de 0.1.

## Capacidades

- Síntesis de voz (text-to-speech) en malayo con una única voz: Arif.
- Control prosódico por etiquetas de estilo (pitch, loudness y velocidad mediante multiplicadores fijos).
- Inserción de eventos vocales cortos pregrabados (risa, suspiro, llanto, jadeo).
- Ejecución en ONNX, con grafo compatible con WebGPU en la versión 0.2.
- Integración con la librería Python `kucing` (`from kucing import Kucing`).
- No se documentan capacidades de tool calling, agentes, razonamiento, visión ni multilingüismo.

## Casos de uso

- Síntesis de voz en aplicaciones web en malayo: el grafo ONNX compatible con WebGPU permite ejecutar la inferencia en el navegador sin servidor, adecuado para asistentes o lectores de texto del lado del cliente.
- Audiolibros y narración de contenido en malayo: las etiquetas de estilo permiten variar la entonación entre pasajes (por ejemplo, `[sedih]` o `[tenang]`) para dar matiz a la lectura.
- Prototipado de interfaces conversacionales en malayo: con 8,46 MB de pesos y ONNX, se puede integrar en prototipos de baja latencia en dispositivos modestos.
- Generación de avisos y mensajes de voz con efectos: los eventos `[ketawa]`, `[hela]` o `[tercungap]` permiten insertar expresiones vocales en mensajes de apps de mensajería o notificaciones.
- Contenido de redes sociales y vídeo en malayo: frases cortas con etiquetas emocionales para doblaje o locuciones rápidas, como los ejemplos de la model card (`[marah] Awak jangan buat macam tu lagi!`).
- Evaluación de TTS en entornos con restricciones de licencia permisivas: la licencia Apache-2.0 facilita su uso e integración en proyectos comerciales y de investigación, siempre que se indique que el habla es sintética.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explícitamente que no existe una puntuación CER ni una evaluación por escucha publicada para las variantes con expresión.

## Requisitos de hardware

- Tamaño del artefacto: 8,46 MB en ONNX cuantizado, lo que implica requisitos de memoria muy bajos (inferencia en CPU y GPU de gama baja viable).
- VRAM estimada para inferencia: no disponible de forma explícita; por el tamaño del modelo (8,46 MB de pesos) cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: no disponibles en la documentación; el grafo está declarado como seguro para WebGPU, por lo que puede ejecutarse en navegadores compatibles con WebGPU.
- Cabe en GPU consumer: sí, por el tamaño reducido del artefacto; no se especifican modelos concretos.
- Opciones de despliegue: ONNX Runtime (incluido WebGPU); la librería Python `kucing` carga `onnx/model_quantized.onnx`. No se documentan soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de datos de parámetros, contexto ni benchmarks de este modelo ni de alternativas comparables en la información proporcionada.

| Modelo | Tamaño | Idiomas | Licencia | Notas |
|---|---|---|---|---|
| Kucing TTS: Arif Expression 0.2 | 8,46 MB (ONNX cuantizado) | Malayo | Apache-2.0 | Voz Arif con etiquetas de estilo y eventos |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Calidad sin medir: no hay CER ni puntuación de escucha publicada para las variantes con expresión, por lo que la calidad real no está validada.
- Emoción no actuada: las etiquetas de estilo cambian pitch, loudness y velocidad con multiplicadores fijos; no representan emoción realista ni matices finos.
- Los eventos (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) son clips pregrabados insertados, no generados dinámicamente.
- Un solo idioma: solo malayo (`ms`); no hay soporte multilingüe.
- Una sola voz: Arif; no se documentan voces alternativas.
- Licencia Apache-2.0 sin garantía: el modelo y sus salidas se proporcionan «AS IS», sin garantía de ningún tipo ni cobertura de responsabilidad por parte de Suarify.
- Voz sintética: la model card pide declarar explícitamente que el habla es sintética cuando se use.
- Repositorio con tamaño de 0.0 GB reportado en Hugging Face y sin descargas relevantes (107), lo que indica un modelo poco validado por la comunidad.
- Riesgo de alucinación: no aplica en el sentido de generación de texto, pero la prosodia y los eventos pueden sonar artificiales o mal alineados con el texto.
- Sesgos conocidos: no disponibles.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-arif-expression-0.2
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información proporcionada.
