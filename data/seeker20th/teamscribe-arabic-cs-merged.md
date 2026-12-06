# seeker20th/teamscribe-arabic-cs-merged

## Resumen

TeamScribe Arabic code-switching Whisper (adapter merged) es un modelo de reconocimiento automatico del habla (ASR) derivado de Whisper, publicado por el usuario seeker20th en Hugging Face. Se trata de la fusion de un adaptador LoRA (`seeker20th/teamscribe-arabic-cs-lora`) sobre el checkpoint base `MohamedRashad/Arabic-Whisper-CodeSwitching-Edition`, de modo que los pesos resultantes equivalen a base mas adaptador pero se cargan directamente con `transformers`, sin necesidad de una etapa peft.

El modelo resuelve un problema operativo concreto: determinados entornos de ejecucion, como los Spaces de Hugging Face con ZeroGPU, no pueden cargar un adaptador peft al arrancar, porque peft solicita un tensor CUDA durante `from_pretrained` y no hay GPU adjunta fuera de la funcion decorada, lo que provoca el fallo del Space antes de servir peticiones. Esta copia fusionada elimina esa dependencia y permite el despliegue en esos runtimes.

Esta especializado en arabe con cambio de codigo (code-switching) arabe-ingles, con 1.543.304.960 parametros (aproximadamente 1,54 mil millones, coherente con la familia Whisper medium/large segun el checkpoint base) y pesos en bfloat16. La licencia es GPL-3.0, heredada del checkpoint base, lo que condiciona su uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer encoder-decoder (Whisper), adaptador LoRA fusionado en los pesos |
| Parametros totales | 1.543.304.960 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ventana de audio propia de Whisper; no especificada en la informacion) |
| Tipos de cuantizacion | no disponible (pesos publicados en bfloat16; el repo no documenta cuantizaciones) |
| Idiomas soportados | arabe (ar) e ingles (en), con cambio de codigo entre ambos |
| Licencia | GPL-3.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

La arquitectura es la de Whisper: un transformer encoder-decoder orientado a transcripcion de audio, con procesador asociado (`WhisperProcessor`) para la extraccion de caracteristicas mel y la tokenizacion del texto. Este repositorio no entrena desde cero ni introduce cambios arquitectonicos; aplica un adaptador LoRA sobre el checkpoint `MohamedRashad/Arabic-Whisper-CodeSwitching-Edition` y fusiona los pesos.

La fusion se ejecuto en float32 y los pesos publicados se volvieron a convertir a bfloat16, que es el tipo de dato en el que se distribuye el checkpoint base. Los datos de entrenamiento, hiperparametros, resultados y limitaciones estan documentados una sola vez, en el repositorio del adaptador (`seeker20th/teamscribe-arabic-cs-lora`), que referencia los datasets `edinburghcstr/ami` y `MohamedRashad/MGB-3-Arabic`. Las metricas declaradas son WER y CER. No se detalla en la informacion disponible el numero de tokens de audio, la composicion exacta del dataset ni si hubo etapas de RLHF o DPO (no aplicables de forma habitual en ASR).

## Capacidades

- Transcripcion de voz a texto en arabe e ingles, con manejo de enunciados con cambio de codigo entre ambos idiomas.
- Reconocimiento automatico del habla (pipeline `automatic-speech-recognition`) con soporte nativo en `transformers`.
- Carga directa sin peft, lo que habilita su uso en runtimes que no permiten adaptadores al inicio.
- Evaluacion mediante word error rate (WER) y character error rate (CER).
- Compatibilidad con endpoints (`endpoints_compatible` segun los tags del repositorio).
- No se documentan capacidades de tool calling, agentes, vision ni audio mas alla de la transcripcion.

## Casos de uso

- Transcripcion de reuniones bilingues arabe-ingles: el modelo esta ajustado especificamente para el cambio de codigo, de modo que puede transcribir intervenciones que alternan ambos idiomas sin segmentar manualmente por idioma.
- Subtitulado de contenido audiovisual en medios arabes con terminologia tecnica en ingles: el ajuste sobre datos tipo MGB-3 busca mejorar la precision en ese dominio frente al checkpoint base.
- Despliegue en Hugging Face Spaces con ZeroGPU: al cargarse con `transformers` sin peft, evita el fallo de arranque descrito en la model card y permite servir una demo de transcripcion.
- Integracion en pipelines de transcripcion por lotes: al ser un checkpoint estandar de Whisper, se puede encadenar con procesadores y herramientas del ecosistema transformers para procesar archivos de audio en servidor.
- Prototipado de asistentes de voz para atencion al cliente en entornos arabofonos con prestamos del ingles: la transcripcion previa alimentaria etapas posteriores de comprension o busqueda.
- Investigacion en ASR con cambio de codigo: sirve como punto de partida reproducible para comparar frente al checkpoint base y al adaptador sin fusionar, dado que la licencia GPL-3.0 permite inspeccionar y modificar los pesos.

## Benchmarks y rendimiento

Los unicos datos disponibles provienen del repositorio del adaptador y se midieron sobre el adaptador, no sobre este archivo fusionado. El conjunto de evaluacion es un subconjunto de 160 segmentos de MGB-3.

| Modelo | Metrica | Valor |
|---|---|---|
| Checkpoint base (`Arabic-Whisper-CodeSwitching-Edition`) | WER | 0,498 |
| Con adaptador (`teamscribe-arabic-cs-lora`) | WER | 0,387 |

No se han publicado en la informacion disponible resultados de MMLU, HumanEval, GSM8K ni otras metricas estandar, ni mediciones de CER, latencia o throughput.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 1.543.304.960 parametros en bfloat16 los pesos ocupan aproximadamente 3,1 GB, por lo que el consumo real dependera del lote y de la longitud de audio.
- GPU recomendadas: no especificadas en la informacion. Por tamano, el modelo es compatible con GPUs de consumo, aunque el autor no documenta ninguna.
- Cabe en GPU de consumo: previsiblemente si, dado el tamano de los pesos, aunque no se confirma en la documentacion.
- Opciones de despliegue: `transformers` (soporte nativo y verificado en la model card); otros runners como vLLM, llama.cpp, Ollama o TGI no estan documentados para este repositorio.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Notas |
|---|---|---|---|---|---|
| seeker20th/teamscribe-arabic-cs-merged | 1.543.304.960 | no disponible | ar, en | GPL-3.0 | Adaptador fusionado, carga sin peft |
| MohamedRashad/Arabic-Whisper-CodeSwitching-Edition | no disponible | no disponible | ar, en | no disponible | Checkpoint base; WER 0,498 en el subconjunto de 160 segmentos |
| seeker20th/teamscribe-arabic-cs-lora | no disponible | no disponible | ar, en | no disponible | Adaptador LoRA; WER 0,387 en el mismo subconjunto |

No se dispone de datos suficientes para comparar con otras familias de ASR (por ejemplo, variantes de Whisper de otros autores) en parametros, contexto y rendimiento dentro de la informacion proporcionada.

## Limitaciones y advertencias

- La metrica de WER 0,387 procede del adaptador y no se ha vuelto a medir sobre este archivo fusionado; el rendimiento de la copia publicada no esta verificado de forma independiente.
- El ajuste se centra en arabe con cambio de codigo arabe-ingles; el rendimiento fuera de ese dominio o en otros idiomas no esta documentado.
- Licencia GPL-3.0: impone obligaciones de copyleft que pueden ser incompatibles con productos propietarios; conviene revisar el uso comercial antes de integrarlo.
- Riesgo de alucinacion y de transcripciones incorrectas inherente a los modelos ASR, especialmente en audio con ruido, solapamiento de hablantes o acentos no representados en el entrenamiento.
- No se documentan sesgos conocidos ni evaluaciones de robustez en la informacion disponible.
- El repositorio tiene 0 descargas y 0 likes, y fue creado y actualizado el mismo dia, por lo que no cuenta con validacion de la comunidad.
- No se especifican limitaciones de longitud de audio ni de contexto; el comportamiento con audios largos no esta documentado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/seeker20th/teamscribe-arabic-cs-merged
- Repositorio del adaptador LoRA: https://huggingface.co/seeker20th/teamscribe-arabic-cs-lora
- Checkpoint base: https://huggingface.co/MohamedRashad/Arabic-Whisper-CodeSwitching-Edition
- Dataset AMI: https://huggingface.co/datasets/edinburghcstr/ami
- Dataset MGB-3 Arabic: https://huggingface.co/datasets/MohamedRashad/MGB-3-Arabic
