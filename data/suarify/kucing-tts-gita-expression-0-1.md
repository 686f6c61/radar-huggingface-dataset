# Suarify/kucing-tts-gita-expression-0.1

## Resumen

Kucing TTS — Gita Expression 0.1 es un modelo de síntesis de voz (text-to-speech) desarrollado por Suarify, un autor independiente, especializado en malayo (`ms`) y distribuido en formato ONNX cuantizado. Se trata de una variante del modelo base Kucing TTS centrada en el control de expresividad emocional mediante etiquetas de estilo insertadas en el texto de entrada, que modifican parámetros prosódicos como la frecuencia fundamental (F0), la velocidad y la energía antes del vocoder.

El modelo resuelve un problema concreto: la falta de control expresivo en TTS de idiomas con menos recursos como el malayo. En lugar de requerir un modelo separado por emoción, permite alternar entre nueve estilos emocionales (`[sedih]`, `[gembira]`, `[marah]`, entre otros) y cuatro eventos sonoros (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) dentro de una misma síntesis, combinándolos libremente en una frase.

Es relevante por su tamaño reducido (8,46 MB en ONNX cuantizado), su licencia Apache-2.0 permisiva para uso comercial y su integración mediante una API Python mínima del paquete `kucing`. Está orientado a despliegues ligeros, prototipado rápido y aplicaciones de voz en malayo donde el control emocional aporta valor sin coste computacional elevado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (según tag `style_text_to_speech_2`); no se detalla la topología interna |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (modelo TTS, no de contexto textual) |
| Tipos de cuantizacion | ONNX cuantizado (`model_quantized.onnx`); no se especifican otros formatos |
| Idiomas soportados | Malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (cuantizado, 8,46 MB) |

## Arquitectura y entrenamiento

El modelo se etiqueta como `style_text_to_speech_2`, lo que apunta a la familia StyleTTS 2, una arquitectura de TTS que combina un codificador de estilo con un decodificador acústico y un vocoder, y que permite condicionar la prosodia mediante vectores de estilo. En esta variante, las etiquetas de expresión del texto (`[sedih]`, `[gembira]`, etc.) se traducen en modificaciones de F0, velocidad y energía aplicadas antes del vocoder, mientras que las etiquetas de evento (`[ketawa]`, `[nangis]`, etc.) insertan clips cortos grabados o sintetizados con la propia voz Gita.

No se dispone de información sobre el volumen de datos de entrenamiento, la composición del dataset, el número de tokens o si se aplicaron técnicas de RLHF o DPO. La model card no documenta el proceso de entrenamiento ni el corpus utilizado, y el repositorio tiene un tamaño de 0,0 GB, lo que sugiere que solo se publican los pesos ONNX cuantizados y no los checkpoints completos ni los datos.

## Capacidades

- Síntesis de voz en malayo a partir de texto con control expresivo mediante etiquetas de estilo.
- Nueve estilos emocionales: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Cuatro etiquetas de evento sonoro que insertan clips de voz: `[ketawa]` (risa), `[hela]` (suspiro), `[nangis]` (llanto), `[tercungap]` (jadeo).
- Combinación de múltiples etiquetas dentro de una misma frase, permitiendo transiciones emocionales y eventos intercalados.
- Modificación de prosodia (F0, velocidad, energía) antes del vocoder para cada estilo.
- Ejecución mediante el paquete Python `kucing` con una API de una sola línea.
- No se documenta soporte de tool calling, agentes, visión, audio de entrada ni modo de razonamiento (no aplica a un modelo TTS).
- Capacidad multilingüe limitada al malayo; no se declaran otros idiomas.

## Casos de uso

- **Audiolibros y narración expresiva en malayo**: el modelo permite alternar estilos como `[tenang]` y `[sedih]` según el pasaje, y usar `[ketawa]` o `[nangis]` en diálogos, generando una narración con matices emocionales sin cambiar de modelo.
- **Asistentes de voz para atención al cliente**: con estilos como `[tenang]` o `[gembira]` se puede ajustar el tono según el contexto de la conversación, y el tamaño reducido del ONNX (8,46 MB) facilita el despliegue en servidores modestos o en el borde.
- **Contenido para redes sociales y podcasts**: la inserción de eventos como `[ketawa]` o `[tercungap]` permite generar clips con reacciones naturales de forma programática, útil para producción rápida de contenido en malayo.
- **Prototipado de interfaces conversacionales**: la API mínima (`Kucing('onnx/model_quantized.onnx')`) permite integrar TTS en prototipos de chatbots o IVR en pocas líneas, con licencia Apache-2.0 que no restringe el uso comercial.
- **Accesibilidad y lectura de textos**: conversión de texto a voz con control de énfasis emocional para aplicaciones de lectura asistida dirigidas a usuarios malayoparlantes, modulando el estilo según el tipo de contenido.
- **Videojuegos y experiencias interactivas**: personajes con reacciones vocales predefinidas mediante etiquetas de evento (`[ketawa]`, `[nangis]`) y cambios de estado emocional en tiempo de ejecución, aprovechando la ligereza del modelo cuantizado.
- **Generación de datasets de voz sintética**: producción de muestras etiquetadas por emoción en malayo para aumentar corpus de entrenamiento de otros sistemas, dado el control explícito de estilo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: el archivo ONNX cuantizado ocupa 8,46 MB, por lo que la inferencia es viable con muy poca memoria; no se publican cifras exactas de VRAM en uso.
- **GPU recomendadas**: no se especifican; por el tamaño del modelo, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería ser suficiente, e incluso la inferencia en CPU es plausible.
- **Consumer GPU**: sí, cabe holgadamente en cualquier GPU consumer e incluso en sistemas embebidos, dado el reducido tamaño del ONNX.
- **Opciones de despliegue**: el paquete `kucing` con ONNX Runtime; no se documentan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplican a un modelo TTS de este tipo).
- **Latencia y throughput**: no disponibles; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Contexto | Licencia | Formato | Tamaño |
|---|---|---|---|---|---|---|
| Kucing TTS — Gita Expression 0.1 | TTS con control emocional | Malayo | no aplica | Apache-2.0 | ONNX cuantizado | 8,46 MB |
| Coqui TTS (XTTS) | TTS multilingüe con clonación | Varios | no aplica | MPL-2.0 / Coqui CPML | PyTorch | Cientos de MB a GB |
| Piper TTS | TTS ligero | Varios | no aplica | MIT | ONNX | Decenas de MB |
| StyleTTS 2 (base) | TTS con estilo | Inglés principalmente | no aplica | MIT | PyTorch | Cientos de MB |

La comparativa se ofrece a título orientativo; no se dispone de datos de rendimiento objetivos para confrontar este modelo con las alternativas citadas, y las cifras de tamaño y licencia de los otros modelos pueden variar según la variante concreta.

## Limitaciones y advertencias

- **Idioma único**: solo soporta malayo (`ms`); no se declaran capacidades en otros idiomas.
- **Sesgos**: no se documentan sesgos conocidos, pero al ser un modelo entrenado por un autor independiente sin corpus publicado, no es posible evaluar la representatividad de las voces ni de los estilos.
- **Alucinación y artefactos**: no se documentan métricas de calidad (MOS, WER) ni pruebas de robustez ante textos fuera de dominio; la síntesis puede degradarse con entradas atípicas o muy largas.
- **Cobertura emocional limitada**: las etiquetas de estilo y evento son un conjunto cerrado de nueve estilos y cuatro eventos; combinaciones no previstas pueden producir resultados inconsistentes.
- **Licencia**: Apache-2.0 permite uso comercial, pero conviene verificar que los clips de evento y las voces utilizadas no tengan restricciones adicionales no reflejadas en la model card.
- **Madurez**: versión 0.1, con 47 descargas y 0 likes en el momento de la consulta, sin benchmarks publicados; no se recomienda para producción crítica sin evaluación previa.
- **Documentación escasa**: no se detallan datos de entrenamiento, arquitectura interna ni requisitos de hardware, lo que dificulta la reproducibilidad.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-gita-expression-0.1
- Paquete `kucing` (referenciado en la model card, sin URL directa): no disponible
- Paper de StyleTTS 2 (arquitectura de referencia): no disponible en la información proporcionada
- Repositorio o demo del autor: no disponible
