# rajacharya/tara-nemotron

## Resumen

Tara Nemotron es un paquete de dos modelos empaquetados en un unico archivo comprimido (`tara-nemotron-q5_0.tar.gz`, 1,1 GB) orientado a la transcripcion de audio Hinglish (hindi-ingles code-switching) con etiquetado de hablantes en dispositivo. El autor del repositorio, rajacharya, no es el desarrollador original de ninguno de los dos modelos: se limita a convertir, cuantizar y empaquetar dos pesos existentes. El primer componente es `Trelis/tara`, un modelo de reconocimiento automatico del habla convertido al formato ggml de whisper.cpp y cuantizado a Q5_0; el segundo es `nvidia/Nemotron-3-Diarization`, un modelo de diarizacion de hablantes en formato GGUF con cuantizacion Q8_0.

La relevancia del paquete es practica: permite ejecutar en local, sin GPU dedicada y con whisper.cpp como runtime, un pipeline de transcripcion y separacion de interlocutores para conversaciones que alternan hindi e ingles, un escenario frecuente en atencion al cliente, soporte tecnico y contenido audiovisual del subcontinente indio. No se trata de un modelo nuevo entrenado desde cero, sino de una distribucion de inferencia lista para usar.

Las limitaciones de informacion son notables: la model card es muy escueta, no publica arquitectura detallada, numero de parametros, datos de entrenamiento ni resultados de benchmarks. Ademas, el autor advierte de que Tara introduce un token especial `<|mixedcode|>` que whisper.cpp 1.8.3 estandar no interpreta correctamente y requiere un parche. La licencia es mixta: Apache-2.0 para el componente Tara y OpenMDW-1.1 para el componente Nemotron.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (Tara deriva de un modelo ASR tipo Whisper convertido a ggml; Nemotron-3-Diarization es un modelo de diarizacion, arquitectura no detallada en la informacion disponible) |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q5_0 (Tara, ggml) y Q8_0 (Nemotron-3-Diarization, GGUF) |
| Idiomas soportados | hindi (hi) e ingles (en), con foco en Hinglish code-switching |
| Licencia | Apache-2.0 (Tara) y OpenMDW-1.1 (Nemotron-3-Diarization); licencia combinada `apache-2.0-and-openmdw-1.1` |
| Formato de pesos | ggml binario (`ggml-tara-q5_0.bin`) y GGUF (`Nemotron-3-Diarization.q8_0.gguf`), distribuidos dentro de un archivo `.tar.gz` |

## Arquitectura y entrenamiento

No se dispone de informacion sobre la arquitectura interna, el numero de tokens de entrenamiento ni el proceso de alineamiento de ninguno de los dos componentes. El unico dato tecnico verificable es el proceso de conversion aplicado por el autor del repositorio: Tara se convierte desde el formato original de Trelis al formato ggml de whisper.cpp y se cuantiza a Q5_0, mientras que Nemotron-3-Diarization se distribuye como GGUF con cuantizacion Q8_0. No se documenta si hubo RLHF, DPO ni ninguna otra etapa de ajuste.

La innovacion tecnica destacable es la extension del vocabulario de Tara con un token `<|mixedcode|>` para marcar segmentos de code-switching hindi-ingles. Esta modificacion rompe la compatibilidad con las versiones estandar de whisper.cpp (concretamente la 1.8.3), que malinterpretan el archivo y requieren un parche del runtime. El paquete combina asi un motor ASR especializado en Hinglish con un motor de diarizacion, pensados para encadenarse en un unico pipeline de transcripcion con etiquetas de hablante.

## Capacidades

- Reconocimiento automatico del habla en hindi, ingles y mezcla de ambos (Hinglish) mediante el componente Tara.
- Diarizacion de hablantes, es decir, asignacion de etiquetas de interlocutor a cada segmento de audio, mediante Nemotron-3-Diarization.
- Transcripcion con etiquetas de hablante combinando ambos modelos en un pipeline secuencial.
- Ejecucion en dispositivo mediante whisper.cpp, sin dependencia de servicios en la nube.
- Soporte de audio como unica modalidad de entrada; no se documentan capacidades de texto, vision ni tool calling.
- No se documentan capacidades de agentes, razonamiento multi-paso ni modo de pensamiento.

## Casos de uso

- Transcripcion de reuniones de equipos indios que alternan hindi e ingles: el pipeline aplica Tara para el texto y Nemotron para separar las intervenciones de cada participante, generando actas con hablante identificado.
- Atencion al cliente en centros de contacto: grabaciones de llamadas en Hinglish se transcriben y diarizan en local, lo que permite auditar conversaciones sin enviar audio a terceros.
- Subtitulado de contenido audiovisual: series, entrevistas y videos de YouTube en Hinglish se procesan con whisper.cpp para generar subtitulos con marcas de hablante.
- Documentacion clinica o legal: transcripcion de consultas o declaraciones bilingues con separacion de interlocutores para revisión posterior por un profesional.
- Investigacion en linguistica del code-switching: el token `<|mixedcode|>` facilita localizar y analizar los puntos de cambio de idioma en corpus orales.
- Prototipado en hardware de consumo: al estar cuantizado a Q5_0 y Q8_0 y ejecutarse con whisper.cpp, el paquete permite montar una demo de transcripcion diarizada en un portatil sin GPU dedicada.
- Analisis de calidad de soporte telefonico: la diarizacion permite medir tiempos de habla de agente y cliente y detectar solapamientos en la conversacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. El tamano del repositorio (1,1 GB) acota el peso de ambos archivos comprimidos, lo que sugiere un consumo de memoria moderado, pero no se publican cifras de VRAM.
- GPU recomendadas: no disponibles. El diseno con whisper.cpp y cuantizaciones Q5_0 y Q8_0 apunta a ejecucion en CPU y en GPU de consumo, pero no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: previsiblemente si, dado el formato ggml/GGUF y las cuantizaciones empleadas, aunque no se confirma con datos del autor.
- Opciones de despliegue: whisper.cpp (version 1.8.3 con parche obligatorio por el token `<|mixedcode|>`). No se documenta soporte para vLLM, TGI, Ollama ni llama.cpp.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Idiomas | Formato | Licencia | Notas |
|---|---|---|---|---|---|
| Tara Nemotron (este paquete) | ASR + diarizacion | hi, en (Hinglish) | ggml + GGUF | Apache-2.0 + OpenMDW-1.1 | Requiere parche de whisper.cpp; sin benchmarks publicados |
| Trelis/tara | ASR | no disponible en la informacion | no disponible | Apache-2.0 | Modelo base del componente ASR |
| nvidia/Nemotron-3-Diarization | Diarizacion | no disponible en la informacion | GGUF (Q8_0 en este paquete) | OpenMDW-1.1 | Modelo base del componente de diarizacion |
| Whisper original (OpenAI) | ASR | multilingue | ggml, safetensors | MIT | No especializado en Hinglish ni en diarizacion nativa |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card no documenta sesgos conocidos, tasas de alucinacion ni evaluaciones de calidad; se desconoce el comportamiento en acentos regionales distintos del corpus de entrenamiento original.
- El soporte linguistico se limita a hindi e ingles; no se garantiza un rendimiento correcto en otras lenguas ni en mezclas con un tercer idioma.
- La licencia es mixta y condicionada: el componente Tara es Apache-2.0, pero Nemotron-3-Diarization usa OpenMDW-1.1, cuyos terminos deben revisarse antes de un uso comercial. El archivo `LICENSES.md` del repositorio es la referencia contractual.
- El paquete no es un modelo unico: exige orquestar dos inferencias (ASR y diarizacion) y alinear sus salidas, lo que anade complejidad de integracion.
- whisper.cpp 1.8.3 estandar falla con el archivo de Tara por el token `<|mixedcode|>`; es imprescindible aplicar el parche indicado por el autor o el resultado sera incorrecto.
- El autor declara no estar afiliado ni respaldado por Trelis ni por NVIDIA; no hay garantia de mantenimiento, soporte ni actualizaciones del repositorio.
- El repositorio registra cero descargas y cero likes en el momento de la consulta, por lo que no existe validacion comunitaria del paquete.
- No se publican datos sobre latencia, throughput ni consumo de memoria, lo que impide dimensionar un despliegue en produccion con antelacion.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/rajacharya/tara-nemotron
- Modelo base ASR (Trelis/tara): https://huggingface.co/Trelis/tara
- Modelo base de diarizacion (nvidia/Nemotron-3-Diarization): https://huggingface.co/nvidia/Nemotron-3-Diarization
- Licencias del paquete: https://huggingface.co/rajacharya/tara-nemotron/blob/main/LICENSES.md
- Runtime whisper.cpp: no disponible en la informacion proporcionada
- Paper o blog tecnico: no disponible en la informacion proporcionada
