# zune218/supertonic-3-GGUF-q5

## Resumen

Supertonic-3 en formato GGUF cuantizado a q5_k es una version reducida del modelo de sintesis de voz Supertone/supertonic-3, desarrollado originalmente por Supertone, Inc. El repositorio zune218/supertonic-3-GGUF-q5 contiene un unico archivo `supertonic3-q5_k.gguf` de 83,8 MB, re-cuantizado a partir de la conversion f16 previa (191,1 MB) mediante la herramienta `crispasr-quantize` de CrispASR 0.8.57. El modelo esta pensado para su uso dentro del runtime CrispASR, que descomprime los pesos cuantizados al cargarlos.

El modelo base es un sistema text-to-speech con aproximadamente 99,5 millones de parametros, orientado a la sintesis de voz en coreano e ingles. La cuantizacion afecta unicamente a 116 matrices grandes del campo vectorial y del vocoder (`vf.*`, `voc.*`), de las cuales cinco, cuyas filas no encajan en bloques de 256 elementos, recurren a `q5_0`. El resto de tensores (predictor de duracion, codificador de texto, embedders, estilos de voz y tablas de texto) se mantienen en la precision original.

Su relevancia practica es acotada: se trata de una variante cuantizada de un modelo TTS pequeno, con cero descargas y cero likes en el momento de la consulta, y sin evaluacion subjetiva de calidad auditiva publicada. El interes reside en su tamano reducido (menos de 100 MB) y en la licencia Open RAIL-M heredada del modelo base, que impone restricciones de uso.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo de sintesis de voz con campo vectorial y vocoder; detalles del backbone no publicados en la model card) |
| Parametros totales | 99.471.200 (segun metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | q5_k (116 matrices `vf.*` y `voc.*`); cinco de ellas en q5_0 por incompatibilidad de bloques de 256 elementos; resto de tensores en precision original |
| Idiomas soportados | coreano (ko) e ingles (en) |
| Licencia | openrail (BigScience Open RAIL-M, heredada de Supertone/supertonic-3) |
| Formato de pesos | GGUF (archivo `supertonic3-q5_k.gguf`, 83,8 MB) |

## Arquitectura y entrenamiento

La model card no describe la arquitectura interna del modelo base. Los unicos datos tecnicos disponibles son los nombres de los tensores afectados por la cuantizacion: matrices del campo vectorial (`vf.*`) y del vocoder (`voc.*`), junto con componentes que permanecen sin cuantizar: predictor de duracion, codificador de texto, embedders, estilos de voz y tablas de texto. Esta organizacion es coherente con un pipeline TTS de dos etapas (codificacion de texto y generacion de representaciones acusticas con vocoder), pero no se especifica el tipo de red ni el numero de capas.

No hay informacion sobre el volumen de datos de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La modificacion realizada por zune218 se limita a la re-cuantizacion con `crispasr-quantize` 0.8.57, tipo `q5_k`, partiendo de `supertonic3-f16.gguf` del repositorio cstr/supertonic-3-GGUF. Como comprobacion, el autor indica que cuatro frases en coreano sintetizadas con este archivo y con la fuente f16 fueron transcritas de vuelta al mismo texto por un modelo ASR; la calidad auditiva no se midio.

## Capacidades

- Sintesis de voz (text-to-speech) a partir de texto en coreano e ingles.
- Generacion de audio en formato WAV mediante la linea de comandos de CrispASR (`--backend supertonic -m ... --tts "..." -l ko -o out.wav`).
- Soporte de estilos de voz: la model card menciona tensores de estilos de voz que se conservan en precision original, aunque no detalla cuantos estilos ni como seleccionarlos.
- Carga en runtime CrispASR 0.8.57 o superior, con descompresion de pesos cuantizados al cargar.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision ni audio de entrada. Es un modelo exclusivamente de generacion de voz.

## Casos de uso

- Sintesis de voz en coreano para prototipos y demos: el modelo permite generar audio en coreano desde texto con un unico archivo de 83,8 MB, adecuado para pruebas de integracion en aplicaciones de lectura en voz alta o asistentes basicos.
- Generacion de locuciones en ingles para contenido breve: con soporte de ingles, puede emplearse para narraciones cortas en entornos de desarrollo donde el tamano reducido del modelo facilita el despliegue en maquinas sin GPU dedicada.
- Integracion en pipelines de CrispASR: al estar empaquetado en GGUF y cargarse directamente con el backend `supertonic` de CrispASR, encaja en flujos existentes de transcripcion y sintesis que ya usen esa herramienta.
- Pruebas de regresion de calidad TTS: el procedimiento de verificacion del autor (sintetizar frases y transcribirlas con ASR para comprobar coincidencia de texto) puede reutilizarse como test automatizado de humo en CI para detectar degradaciones tras cambios de cuantizacion.
- Despliegue en entornos con memoria muy limitada: con 83,8 MB de pesos, es viable en contenedores pequenos o dispositivos embebidos que ejecuten CrispASR, siempre que se acepten las restricciones de la licencia Open RAIL-M.
- Evaluacion comparativa de cuantizaciones: sirve como referencia q5_k frente a la fuente f16 (191,1 MB) para medir el impacto de la cuantizacion en la fidelidad de la transcripcion inversa con ASR.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica verificacion reportada es cualitativa e indirecta: cuatro frases en coreano sintetizadas con el archivo q5_k y con la fuente f16 fueron transcritas al mismo texto por un modelo ASR. No hay metricas objetivas (MOS, WER, latencia) ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el archivo de pesos ocupa 83,8 MB y los pesos se descomprimen al cargar, por lo que el consumo en memoria sera superior al tamano del archivo, pero no se publica la cifra exacta.
- GPU recomendadas: no disponible. Por el tamano del modelo (99,5 M de parametros) es previsible que funcione en CPU, pero no hay datos publicados de rendimiento por GPU.
- Cabe en GPU de consumo: previsiblemente si, dado el reducido numero de parametros, aunque no se especifica ninguna GPU concreta.
- Opciones de despliegue: CrispASR 0.8.57 o superior con el backend `supertonic` (unica via documentada). No se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Formato | Disponibilidad |
|---|---|---|---|---|---|---|
| zune218/supertonic-3-GGUF-q5 | 99,5 M | no disponible | ko, en | openrail (Open RAIL-M) | GGUF q5_k (83,8 MB) | Hugging Face, 0 descargas |
| cstr/supertonic-3-GGUF | no disponible | no disponible | no disponible | no disponible | GGUF f16 (191,1 MB) | Hugging Face |
| Supertone/supertonic-3 | no disponible | no disponible | ko, en | openrail (Open RAIL-M) | no disponible | Hugging Face (modelo base) |

No se dispone de datos de rendimiento ni de otros modelos TTS comparables en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion solo afecta a las matrices `vf.*` y `voc.*`; cinco de ellas usan `q5_0` en lugar de `q5_k` por no encajar en bloques de 256 elementos, lo que introduce heterogeneidad en la precision.
- La calidad auditiva no fue medida por el autor; la unica comprobacion es la transcripcion inversa con ASR de cuatro frases en coreano, insuficiente para garantizar fidelidad en produccion.
- Cobertura linguistica limitada a coreano e ingles; no hay soporte documentado de castellano.
- Licencia BigScience Open RAIL-M: impone restricciones de uso basadas en el parrafo 5 y el Anexo A del archivo LICENSE, que deben cumplirse y transmitirse a los usuarios finales en caso de redistribucion.
- El modelo esta vinculado al runtime CrispASR; no se documenta compatibilidad con otras herramientas de inferencia GGUF.
- No hay informacion sobre sesgos, riesgo de alucinacion en la sintesis, ni comportamiento con entradas largas o caracteres especiales.
- Repositorio con cero descargas y cero likes en el momento de la consulta; sin evidencia de uso en produccion.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zune218/supertonic-3-GGUF-q5
- Modelo base: https://huggingface.co/Supertone/supertonic-3
- Conversion GGUF f16 de referencia: https://huggingface.co/cstr/supertonic-3-GGUF
