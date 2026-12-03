# Suarify/kucing-tts-elena-expression-0.1

## Resumen

Kucing TTS Elena Expression 0.1 es un modelo de sintesis de voz (text-to-speech) desarrollado por Suarify, especializado en malayo (`ms`) con soporte de etiquetas de expresion emocional. Se distribuye como un unico fichero ONNX cuantizado de 8,46 MB, lo que lo situa en la categoria de modelos TTS ultraligeros aptos para inferencia en CPU y dispositivos con recursos muy limitados.

El modelo se integra a traves de la libreria `kucing` y emplea el paradigma StyleTTS 2, segun los tags del repositorio. Su rasgo diferencial es la incorporacion de etiquetas inline en el texto de entrada: las etiquetas de estilo (`[sedih]`, `[gembira]`, `[marah]`, etc.) modifican la frecuencia fundamental (F0), la velocidad y la energia antes del vocoder, mientras que las etiquetas de evento (`[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`) insertan fragmentos de audio pregrabados con la voz de Elena.

Es relevante para proyectos que necesitan voces expresivas en malayo con un coste computacional minimo y licencia permisiva (Apache-2.0). El repositorio tiene un tamano declarado de 0,0 GB y un volumen de descargas muy bajo (52 descargas, 1 like en el momento de la consulta), lo que indica un modelo reciente y de nicho.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | StyleTTS 2 (tag `style_text_to_speech_2`), exportado a ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ONNX cuantizado (`onnx/model_quantized.onnx`, 8,46 MB) |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX (cuantizado) |

## Arquitectura y entrenamiento

El modelo sigue la familia StyleTTS 2, una arquitectura de TTS basada en difusion de estilo que separa la generacion de estilo (prosodia, timbre) de la sintesis acustica y emplea un vocoder para producir la forma de onda final. En esta variante, las etiquetas de estilo del texto actuan como condicionamiento que modifica F0, velocidad y energia antes de pasar por el vocoder; las etiquetas de evento insertan clips cortos pregrabados con la voz de Elena en lugar de sintetizarlos.

No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF/DPO. La model card unicamente indica que es un modelo independiente de Suarify, con licencia Apache-2.0, y que el artefacto distribuido es una exportacion ONNX cuantizada de 8,46 MB.

## Capacidades

- Sintesis de voz en malayo a partir de texto plano.
- Control de emocion mediante etiquetas de estilo inline: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Insercion de eventos vocales mediante etiquetas: `[ketawa]` (risa), `[hela]` (respiracion), `[nangis]` (llanto), `[tercungap]` (jadeo).
- Combinacion de multiples etiquetas en una misma frase (por ejemplo, `[sedih] ... [ketawa] ...`).
- Inferencia via ONNX Runtime a traves de la libreria `kucing`.
- No se documenta soporte de tool calling, agentes, vision ni audio de entrada.

## Casos de uso

- **Locucion para asistentes de voz en malayo**: el modelo genera respuestas habladas con entonacion emocional variable, adecuado para asistentes conversacionales que necesitan transmitir estados de animo (por ejemplo, `[tenang]` en respuestas de soporte, `[gembira]` en confirmaciones).
- **Audiolibros y narracion expresiva**: la combinacion de etiquetas de estilo y eventos permite narrar dialogos con cambios de emocion y efectos vocales (risas, suspiros) sin necesidad de grabaciones adicionales.
- **Prototipado rapido de interfaces de voz**: al pesar 8,46 MB y ejecutarse en ONNX, se puede integrar en demos web o aplicaciones moviles sin infraestructura GPU.
- **Contenido para redes sociales en malayo**: generacion de clips de voz con emociones marcadas para videos cortos, con coste de inferencia minimo.
- **Sistemas de atencion al cliente con voz**: respuestas sinteticas con tono controlado (`[tenang]`, `[kecewa]`) para modular la percepcion del usuario en flujos IVR.
- **Investigacion en TTS expresivo de bajos recursos**: como modelo ligero y de licencia permisiva, sirve de base para experimentos de control prosodico en malayo o para fine-tuning en otras lenguas austronesias.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- **VRAM estimada**: no aplica en la mayoria de despliegues; al ser un ONNX de 8,46 MB, la inferencia puede ejecutarse en CPU con huella de memoria de decenas de MB.
- **GPU recomendadas**: no se especifican; cualquier GPU con soporte ONNX Runtime (por ejemplo, RTX 3060 o superior) puede acelerar la inferencia, aunque no es necesario.
- **Consumer GPU**: si, cabe en cualquier GPU consumer e incluso en CPU y dispositivos embebidos.
- **Opciones de despliegue**: ONNX Runtime a traves de la libreria `kucing`; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI (no aplican a TTS).
- **Latencia y throughput**: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Tamano | Licencia | Contexto |
|---|---|---|---|---|---|
| Kucing TTS Elena Expression 0.1 | TTS StyleTTS 2 (ONNX) | malayo | 8,46 MB | Apache-2.0 | no disponible |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de informacion sobre modelos comparables en la documentacion proporcionada.

## Limitaciones y advertencias

- **Idioma unico**: solo soporta malayo (`ms`); no se garantiza un comportamiento correcto en otros idiomas.
- **Tamano de muestra reducido**: con 52 descargas y 1 like, no hay evidencia comunitaria sobre robustez en produccion.
- **Riesgo de alucinacion acustica**: como todo TTS, puede producir pronunciaciones incorrectas en palabras fuera del vocabulario de entrenamiento o en siglas y numeros.
- **Etiquetas de evento pregrabadas**: los clips de `[ketawa]`, `[hela]`, `[nangis]` y `[tercungap]` son fragmentos fijos, lo que puede generar discontinuidades de timbre respecto al texto sintetizado.
- **Sin datos de entrenamiento publicados**: no se puede evaluar sesgos de voz (genero, edad, acento) ni la composicion del corpus.
- **Licencia Apache-2.0**: permite uso comercial, pero el autor no ofrece garantias sobre el origen de los datos de entrenamiento ni sobre derechos de la voz clonada.
- **Falta de benchmarks**: no hay metricas objetivas (MOS, WER) que permitan comparar calidad con alternativas.

## Enlaces

- Hugging Face: https://huggingface.co/Suarify/kucing-tts-elena-expression-0.1
