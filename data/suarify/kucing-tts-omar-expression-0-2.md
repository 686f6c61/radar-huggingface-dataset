# Suarify/kucing-tts-omar-expression-0.2

## Resumen

Kucing TTS Omar Expression 0.2 es un modelo de síntesis de voz (text-to-speech) en malayo, desarrollado por Suarify, que genera voz con la identidad de un hablante denominado Omar e incorpora etiquetas de expresión y de eventos para modificar la prosodia y añadir clips vocales. El repositorio distribuye un único grafo ONNX cuantizado de 8,46 MB, lo que lo sitúa en la gama de modelos TTS de muy bajo peso, apto para inferencia en el navegador (la versión 0.2 declara un grafo compatible con WebGPU) o en dispositivos con recursos limitados.

La relevancia del modelo es acotada pero clara: cubre el hueco de TTS en malayo con control de estilo ligero y sin dependencias de nube, bajo licencia Apache-2.0. Las etiquetas de estilo aplican multiplicadores fijos de tono, volumen y velocidad antes del vocoder, de modo que el efecto es una modulación prosódica determinista y no una emoción actuada; las etiquetas de evento insertan fragmentos cortos vocalizados por el propio Omar. Se trata de un modelo independiente de Suarify, no derivado de otro publicado.

La información disponible no detalla el backbone acústico, el vocoder ni los datos de entrenamiento, y el autor advierte explícitamente de que no se ha publicado ninguna métrica de error de caracteres (CER) ni puntuación de escucha para estas variantes con expresión.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | no disponible (modelo TTS con grafo ONNX; la model card no especifica el backbone acústico ni el vocoder) |
| Parámetros totales | no disponible (tamaño del artefacto ONNX cuantizado: 8.462.021 bytes, 8,46 MB) |
| Parámetros activos | no aplica (no es un modelo MoE) |
| Longitud de contexto | no aplica (síntesis de texto a voz; no disponible la longitud máxima de entrada) |
| Tipos de cuantización | ONNX cuantizado (`onnx/model_quantized.onnx`); no se detallan los esquemas concretos |
| Idiomas soportados | malayo (`ms`) |
| Licencia | Apache-2.0 |
| Formato de pesos | ONNX |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo: no indica tipo de red, número de parámetros, diseño del vocoder ni técnicas de decodificación. El único dato estructural disponible es el artefacto distribuido: un grafo ONNX cuantizado de 8,46 MB, con una variante 0.2 descrita como «WebGPU-safe graph» y con los pesos sin cambios respecto a la versión 0.1.

No se han publicado datos de entrenamiento (número de tokens, composición del corpus, si se usaron transcripciones etiquetadas con emoción, ni si hubo ajuste por preferencias). El control de estilo es determinista por diseño: las etiquetas de estilo modifican tono, volumen y velocidad de habla mediante multiplicadores fijos antes del vocoder, y las etiquetas de evento insertan clips cortos en la voz de Omar.

## Capacidades

- Síntesis de voz en malayo a partir de texto.
- Identidad vocal fija: hablante «Omar».
- Etiquetas de estilo: `[sedih]`, `[gembira]`, `[marah]`, `[takut]`, `[terkejut]`, `[tenang]`, `[keliru]`/`[bingung]`, `[kecewa]`, `[penat]`.
- Etiquetas de evento que insertan fragmentos vocales breves: `[ketawa]`, `[hela]`, `[nangis]`, `[tercungap]`.
- Control prosódico mediante multiplicadores fijos de tono, volumen y velocidad antes del vocoder (no es emoción actuada).
- Ejecución en inferencia ONNX, con grafo declarado compatible con WebGPU en la versión 0.2.
- No disponible: tool calling, capacidades de agente, razonamiento multi-paso, visión, audio de entrada, clonación de voz o cambio de hablante.

## Casos de uso

- Lectura de avisos y notificaciones en malayo: el modelo sintetiza frases cortas con etiquetas de estilo como `[tenang]` o `[gembira]` para dosificar la prosodia del aviso, en un artefacto de 8,46 MB que puede servirse junto a una aplicación web ligera.
- Integración en el navegador mediante ONNX y WebGPU: la versión 0.2 publica un grafo descrito como compatible con WebGPU, lo que permite ejecutar la síntesis en el cliente sin enviar el texto a un servicio externo.
- Prototipado de asistentes conversacionales en malayo: las etiquetas de evento (`[ketawa]`, `[tercungap]`, `[hela]`) permiten añadir marcas de turno y rellenos naturales a respuestas generadas por un LLM.
- Accesibilidad y locución de interfaces: etiquetado de botones, alertas y estados de una interfaz en malayo, con la advertencia de que es voz sintética y debe declararse.
- Generación de audio para pruebas y demos: creación de clips de diálogo con marcas de decepción, sorpresa o cansancio para validar guiones antes de una grabación humana.
- Materiales de aprendizaje de malayo: frases de ejemplo del propio autor (`[keliru] Eh, saya pun tak faham...`, `[marah] Awak jangan buat macam tu lagi!`) sirven como banco de audio para practicar entonación y registro.
- Síntesis en entornos con recursos muy limitados: el tamaño del modelo permite empaquetarlo en aplicaciones de escritorio o móviles sin acelerador dedicado.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El autor indica que no ha publicado CER ni puntuación de escucha para las variantes con expresión. Tampoco hay datos de latencia ni de throughput.

## Requisitos de hardware

- VRAM estimada: no disponible; el artefacto ONNX ocupa 8,46 MB, de modo que el peso en memoria del fichero es despreciable frente a los modelos TTS habituales.
- GPU recomendadas: no disponibles; el autor no publica requisitos de hardware.
- GPU de consumo: no hay datos que confirmen compatibilidad con GPUs concretas; la model card solo menciona que el grafo de la versión 0.2 es «WebGPU-safe».
- Opciones de despliegue: inferencia ONNX (la model card muestra `Kucing('onnx/model_quantized.onnx')`), ejecución en navegador mediante WebGPU, y en general cualquier runtime que ejecute grafos ONNX.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Tamaño | Etiquetas de estilo/evento | Idioma | Licencia |
|---|---|---|---|---|---|
| Kucing TTS Omar Expression 0.2 | TTS (ONNX cuantizado) | 8,46 MB (fichero) | Sí (9 estilos, 4 eventos) | Malayo | Apache-2.0 |
| Otro TTS en malayo comparable | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información en la documentación proporcionada sobre modelos comparables de la misma categoría (TTS en malayo con control de prosodia), por lo que no se pueden establecer cifras de comparación.

## Limitaciones y advertencias

- No hay métricas de calidad publicadas: ninguna puntuación de CER, MOS ni prueba de escucha para las variantes con expresión.
- Las etiquetas de estilo no representan emoción actuada: aplican multiplicadores fijos de tono, volumen y velocidad antes del vocoder, por lo que la expresividad es acotada y predecible.
- El control de prosodia solo existe a través de un conjunto finito y cerrado de etiquetas; no hay control continuo de tono ni de duración.
- Un solo hablante (Omar) y un solo idioma (malayo); no hay soporte multilingüe ni clonación de voz.
- La documentación no especifica la arquitectura, los datos de entrenamiento ni el esquema de cuantización, lo que dificulta evaluar robustez y sesgos.
- Sesgos conocidos: no se ha publicado ningún análisis de sesgos; el corpus de entrenamiento no se describe, de modo que pueden existir sesgos dialectales o de registro no documentados.
- Riesgo de alucinación acústica: no hay datos sobre pronunciación de números, siglas o palabras fuera del dominio del corpus.
- Licencia Apache-2.0, con descargo de garantías explícito: el modelo y sus salidas se entregan «AS IS», sin garantía de ningún tipo y sin cobertura de responsabilidad por parte de Suarify para cualquier uso.
- Voz sintética: el autor pide declarar explícitamente el uso de voz sintética cuando se utilice; es un requisito relevante para despliegues en producción y para el cumplimiento normativo de etiquetado de contenido generado.
- La versión 0.2 no cambia los pesos respecto a 0.1: solo actualiza el grafo para hacerlo compatible con WebGPU.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Suarify/kucing-tts-omar-expression-0.2
- Paper: no disponible
- Blog del autor: no disponible
- Repositorio de código: no disponible (la model card referencia la librería `kucing`, sin enlace)
- Demo: no disponible
