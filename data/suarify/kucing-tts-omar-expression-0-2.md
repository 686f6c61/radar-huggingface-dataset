# Suarify/kucing-tts-omar-expression-0.2

## Resumen

Kucing TTS: Omar Expression 0.2 es un modelo de sintesis de voz (text-to-speech) en malayo que incorpora etiquetas de expresion para modular la prosodia de la voz sintetizada. Lo desarrolla Suarify como modelo independiente bajo licencia Apache-2.0, y se distribuye en formato ONNX cuantizado de 8,46 MB, lo que lo situa en la categoria de TTS ultraligero apto para ejecucion en navegador o dispositivos con recursos limitados.

El modelo resuelve un problema concreto: dotar a una voz TTS en malayo de variacion expresiva sin necesidad de un actor o de un modelo generativo de gran tamano. Las etiquetas de estilo (por ejemplo, `[sedih]`, `[gembira]`, `[marah]`) aplican multiplicadores fijos de tono, volumen y velocidad de habla antes del vocoder, mientras que las etiquetas de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan fragmentos cortos de audio con la propia voz del modelo.

Es relevante ahora porque la version 0.2 introduce un grafo compatible con WebGPU manteniendo los pesos de la version 0.1, lo que facilita su despliegue en aplicaciones web interactivas. No se han publicado puntuaciones de CER ni evaluaciones de escucha para esta variante expresiva, y el propio autor advierte de que se trata de voz sintetica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (tag `style_text_to_speech_2`); grafo ONNX con vocoder |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (TTS por frase; sin ventana de contexto declarada) |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`) |
| Idiomas soportados | malayo (ms) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (8.462.021 bytes, 8,46 MB) |

## Arquitectura y entrenamiento

El modelo se etiqueta como StyleTTS 2, una familia de arquitecturas TTS que separa la generacion de estilo prosodico de la sintesis acustica y emplea un vocoder para producir la forma de onda final. En esta variante, las etiquetas de estilo se traducen en multiplicadores fijos de tono, volumen y velocidad que se aplican antes del vocoder; no se trata de emocion actuada ni de un modulo de estilo aprendido de forma condicional, sino de una transformacion determinista de la prosodia. Las etiquetas de evento insertan clips cortos grabados o sintetizados con la voz Omar.

No se dispone de informacion sobre el volumen de datos de entrenamiento, la composicion del corpus, el numero de tokens o si se aplicaron tecnicas de RLHF o DPO. La version 0.2 mantiene los pesos de 0.1 y solo cambia el grafo para hacerlo compatible con WebGPU, segun la model card.

## Capacidades

- Sintesis de voz en malayo a partir de texto con control expresivo mediante etiquetas.
- Etiquetas de estilo: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Etiquetas de evento: `[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`, que insertan fragmentos de audio con la voz del modelo.
- Control de prosodia mediante multiplicadores fijos de tono, volumen y velocidad.
- Ejecucion en navegador o en dispositivos ligeros gracias al grafo ONNX compatible con WebGPU.
- No soporta tool calling, function calling, agentes ni razonamiento multi-step: es exclusivamente un modelo TTS.
- No dispone de capacidades de vision, audio de entrada ni modo de razonamiento.
- Multilingue: limitado al malayo.

## Casos de uso

- Lectura de contenido en malayo en aplicaciones web: el modelo se integra como ONNX en el navegador y sintetiza frases con etiquetas de estilo para dar variedad a la locucion sin depender de un servidor.
- Asistentes de voz para personas con discapacidad visual: la ventana de ejecucion ligera y el control de velocidad permiten ajustar la locucion a preferencias del usuario en tiempo real.
- Prototipado rapido de interfaces conversacionales en malayo: el desarrollador puede generar dialogos de prueba con distintas emociones usando las etiquetas de estilo y evaluar la experiencia antes de invertir en un TTS de mayor calidad.
- Contenido educativo o de divulgacion: la insercion de eventos como `[ketawa]` o `[hela]` permite producir narraciones con pausas y reacciones naturales para materiales de aprendizaje.
- Audiolibros y podcasts de bajo coste: el modelo puede generar versiones preliminares de narracion en malayo para revision editorial antes de una produccion con voces profesionales.
- Sistemas embebidos y aplicaciones offline: con 8,46 MB en ONNX cuantizado, cabe en dispositivos con poca memoria y no requiere conexion a red, lo que resulta util en entornos con conectividad limitada.
- Juguetes interactivos o dispositivos de asistencia: la latencia baja y el consumo reducido permiten respuestas habladas inmediatas en hardware modesto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no se ha publicado una puntuacion de CER ni una evaluacion de escucha para las variantes expresivas.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB; el modelo ONNX ocupa 8,46 MB, por lo que el cuello de botella es la memoria del runtime y el buffer de audio, no los pesos.
- GPU recomendadas: cualquier GPU integrada o dedicada con soporte WebGPU; tambien funciona en CPU.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer (GTX 1050 en adelante) e incluso en moviles y navegadores.
- Opciones de despliegue: ONNX Runtime (CPU, CUDA, WebGPU), ejecucion en navegador mediante WebGPU, y el paquete Python `kucing` mostrado en la model card.
- Latencia y throughput estimados: no disponibles; no se han publicado mediciones.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de TTS en malayo con control expresivo por etiquetas y distribucion ONNX de este tamano.

## Limitaciones y advertencias

- Las etiquetas de estilo no representan emocion actuada: son multiplicadores fijos de tono, volumen y velocidad, por lo que la expresividad es limitada y predecible.
- No se han publicado metricas objetivas (CER) ni evaluaciones subjetivas de escucha para esta variante, lo que impide valorar su calidad frente a alternativas.
- El modelo solo cubre malayo; no se declara soporte para otros idiomas.
- Riesgo de alucinacion acustica o pronunciacion incorrecta en palabras no vistas durante el entrenamiento; no hay datos sobre el corpus para evaluarlo.
- Sesgos: no se documentan sesgos conocidos, pero al ser una voz unica (Omar) no representa la diversidad de hablantes del malayo.
- Licencia Apache-2.0: permite uso comercial, pero el autor solicita indicar explicitamente que la voz es sintetica cuando se utilice.
- La version 0.2 solo cambia el grafo para WebGPU; los pesos son identicos a 0.1, por lo que los defectos de la version anterior persisten.
- No es un modelo de lenguaje: no soporta tool calling, agentes ni razonamiento; su uso esta acotado a sintesis de voz.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-omar-expression-0.2
- No se han encontrado en la informacion proporcionada enlaces adicionales a papers, blogs, repositorios o demos.
