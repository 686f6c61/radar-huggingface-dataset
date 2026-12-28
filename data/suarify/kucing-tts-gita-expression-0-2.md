# Suarify/kucing-tts-gita-expression-0.2

## Resumen
Kucing TTS: Gita Expression 0.2 es un modelo de texto a voz (text-to-speech) en malayo desarrollado por Suarify, distribuido como un único fichero ONNX cuantizado de 8,46 MB. Su rasgo diferencial es el control de estilo y expresión mediante etiquetas de texto: etiquetas de estilo (`[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`) que modifican tono, volumen y velocidad del habla antes del vocoder mediante multiplicadores fijos, y etiquetas de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) que insertan clips cortos con la voz de Gita.

La versión 0.2 no cambia los pesos respecto a 0.1: introduce un grafo compatible con WebGPU para facilitar la inferencia en navegador. Está publicado bajo licencia Apache-2.0 y su uso previsto es la síntesis de voz en malayo con matices expresivos controlables desde el propio texto de entrada, algo poco habitual en modelos de este tamaño.

No se han publicado datos sobre arquitectura interna, número de parámetros, longitud de contexto ni corpus de entrenamiento en la información disponible, por lo que la evaluación debe apoyarse en el tamaño del artefacto ONNX y en el comportamiento descrito por el autor.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no consta que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento
La información proporcionada no detalla la arquitectura del modelo (tipo de red, componentes del pipeline texto-a-espectrograma o vocoder). La model card sí indica que las etiquetas de estilo actúan antes del vocoder mediante multiplicadores fijos de pitch, loudness y velocidad, lo que implica un pipeline con una etapa de vocoder separada o al menos diferenciada, aunque no se especifica su diseño.

Tampoco se documentan el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO. El autor declara que no se ha publicado ninguna métrica de CER ni puntuación de escucha subjetiva para las variantes con expresión. La revisión 0.2 mantiene los pesos de 0.1 y solo cambia el grafo para que sea seguro en WebGPU.

## Capacidades
- Síntesis de voz en malayo a partir de texto plano.
- Control de expresión mediante etiquetas de estilo: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]` y `[penat]`.
- Inserción de eventos vocales con la voz de Gita: `[ketawa]`, `[hela]`, `[nangis]` y `[tercungap]`.
- Inferencia mediante la librería `kucing` en Python (`from kucing import Kucing`).
- Grafo ONNX compatible con WebGPU, orientado a despliegue en navegador.
- No consta soporte de tool calling, agentes, visión, audio de entrada ni razonamiento multi-paso; es un modelo exclusivamente de texto a voz.

## Casos de uso
- Atención al cliente en malayo: el modelo permite generar respuestas habladas con tono calmado (`[tenang]`) o empático (`[sedih]`) en flujos automatizados de voz, ajustando la expresión desde el propio texto de salida.
- Audiolibros y narración: uso de etiquetas de estilo por turno de diálogo para diferenciar estados emocionales de personajes sin necesidad de modelos separados por emoción.
- Contenido para redes sociales y vídeo corto: generación de voces con risas (`[ketawa]`) o suspiros (`[hela]`) integrados mediante etiquetas de evento, útiles para doblaje ligero en malayo.
- Sistemas de megafonía y avisos automáticos: síntesis en tiempo casi real con un fichero de 8,46 MB desplegable en dispositivos con recursos limitados.
- Aplicaciones web en navegador: gracias al grafo WebGPU-safe de la versión 0.2 y al formato ONNX, puede ejecutarse en cliente para lectura de texto en voz alta sin enviar datos a servidor.
- Prototipado de asistentes conversacionales en malayo: integración en pipelines de TTS para pruebas de usabilidad con variedad expresiva antes de escalar a modelos mayores.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la informacion disponible. El autor indica explícitamente que no existe CER ni puntuación de escucha publicada para las variantes con expresión.

## Requisitos de hardware
- VRAM estimada para inferencia: no disponible; el artefacto ONNX pesa 8,46 MB, lo que sugiere un modelo de tamaño muy reducido apto para CPU y GPU de gama baja.
- GPU recomendadas: no disponibles en la documentación; por tamaño del fichero, cualquier GPU moderna debería ser suficiente.
- Compatibilidad con GPU de consumo: previsiblemente sí, dado el tamaño del ONNX, aunque no hay confirmación explícita del autor.
- Opciones de despliegue: runtime ONNX (incluido ONNX Runtime Web con WebGPU) y la librería `kucing` en Python; no consta soporte documentado de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Kucing TTS: Gita Expression 0.2 | TTS malayo con etiquetas de estilo | no disponible (ONNX 8,46 MB) | no disponible | Apache-2.0 | Hugging Face |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre modelos comparables en la documentación proporcionada.

## Limitaciones y advertencias
- No hay métricas objetivas ni subjetivas publicadas (CER, MOS u otras) para las variantes con expresión, por lo que la calidad percibida no está verificada de forma independiente.
- Las etiquetas de estilo aplican multiplicadores fijos de pitch, volumen y velocidad antes del vocoder; el autor aclara que no son emociones actuadas, lo que limita el realismo expresivo.
- El modelo solo cubre malayo (ms); no consta soporte multilingüe.
- Riesgo de alucinación o artefactos de pronunciación: no evaluado en la documentación disponible.
- Sesgos de voz y pronunciación: no documentados.
- Licencia Apache-2.0 permite uso comercial, pero el autor exige declarar que la voz es sintética cuando se utilice y descarta cualquier garantía (modelo y salidas se ofrecen AS IS).
- El repositorio aparece con tamaño de 0,0 GB en Hugging Face pese a declarar un ONNX de 8,46 MB; conviene verificar la integridad de los ficheros antes de desplegar.
- No consta soporte de tool calling ni de funcionalidades fuera de la síntesis de voz.

## Enlaces
- Hugging Face: https://huggingface.co/Suarify/kucing-tts-gita-expression-0.2
