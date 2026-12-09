# wmatejuk/midi-gpt-38M

## Resumen

midi-gpt-38M es un checkpoint de GPT-2 de pequeno tamano (38,6 millones de parametros totales, 38,09 millones sin contar embeddings) entrenado especificamente para la generacion de musica simbolica en formato MIDI. Lo desarrolla el autor independiente Wojciech Mat (usuario `wmatejuk` en Hugging Face) y se publica bajo el paraguas de un estudio de scaling laws aplicado a la generacion musical, segun las etiquetas de la model card. No es un modelo de lenguaje general: su vocabulario esta construido sobre una representacion tokenizada de eventos MIDI mediante la libreria `midi-codecs`, del mismo autor.

El modelo resuelve el problema de continuar o generar secuencias musicales simbolicas (notas, tiempos, dinamica, pedal de sustain) a partir de una prompt en MIDI. Su interes practico esta en que es un checkpoint pequeno, entrenado con un presupuesto de computo documentado (1,433e19 FLOPs) y 62.895 millones de tokens vistos, lo que lo convierte en un punto de referencia util para estudiar relaciones entre escala, datos y perdida de validacion en dominios musicales. La perdida de validacion final es 1,3055 y la mejor 1,3046.

La arquitectura es un transformer decoder-only estilo GPT-2 con 12 capas, 8 cabezas de atencion y una anchura de 512. Se distribuye en formato safetensors y es compatible con el ecosistema `transformers`, ademas de estar etiquetado como compatible con text-generation-inference y endpoints. La ficha tecnica es escasa en cuanto a licencia, idiomas y datos de entrenamiento detallados, por lo que muchos campos se indican como no disponibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (GPT-2), 12 capas, 8 cabezas, anchura 512 |
| Parametros totales | 38.616.064 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni otras) |
| Idiomas soportados | no disponible (dominio musical simbolico, no lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | safetensors |
| Parametros sin embeddings | 38.091.776 |
| Vocabulario | definido por el tokenizador del checkpoint y el codec `midi-codecs` |
| Iteracion de entrenamiento | 479.856 |
| Tokens vistos | 62.895.685.632 |
| Presupuesto de computo | 1,433e19 FLOPs |
| Perdida de validacion final | 1,3055148315429688 |
| Mejor perdida de validacion | 1,3046023559570312 |
| Tamano del repositorio | 0,2 GB |

## Arquitectura y entrenamiento

El modelo sigue la arquitectura GPT-2 clasica: un transformer decoder-only con 12 capas, 8 cabezas de atencion y dimension de modelo 512, lo que da lugar a 38.091.776 parametros no de embedding y 38.616.064 totales. La model card documenta de forma explicita el regimen de entrenamiento: 479.856 iteraciones, 62.895.685.632 tokens vistos y un presupuesto de computo de 1,433e19 FLOPs. Esta informacion sugiere que el checkpoint forma parte de una serie de experimentos de scaling laws, aunque la model card no detalla la composicion del dataset ni si hubo fases de RLHF o DPO.

La innovacion tecnica relevante no esta en la arquitectura sino en la representacion de entrada: el modelo no opera sobre texto sino sobre una tokenizacion de eventos MIDI implementada en la libreria `midi-codecs`. El preprocesador `FortepyanPreprocessor` aplica el mismo tratamiento del pedal de sustain (CC64) que los conjuntos de entrenamiento, y el codec por defecto es de tipo didadico, con la restriccion de que las alturas de piano deben estar en el rango 21-108. La decodificacion se realiza con `codec.untokenize(..., complete_notes=True)` para reconstruir notas completas y volcarlas a MIDI mediante `notes_to_midi`. No se documentan tecnicas como decodificacion especulativa, atencion lineal ni modos de razonamiento.

## Capacidades

- Generacion de musica simbolica en formato MIDI: continuacion de una prompt MIDI y generacion de nuevas secuencias de notas.
- Modelado de eventos musicales con tiempo, altura, dinamica y pedal de sustain, gracias al preprocesador Fortepyan y al codec didadico.
- Reconstruccion de notas completas a partir de tokens mediante `complete_notes=True`, lo que permite obtener archivos MIDI reproducibles.
- Integracion con el ecosistema `transformers` (`AutoModelForCausalLM`, `AutoTokenizer`) y con text-generation-inference.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documentan capacidades multilingues en lenguaje natural; el dominio es musical.

## Casos de uso

- Generacion de acompanamientos musicales: a partir de una melodia en MIDI se puede pedir al modelo que continue la secuencia y reconstruir la salida con `notes_to_midi`, util para prototipado rapido de arreglos.
- Composicion asistida en estudios de produccion: el modelo permite generar variaciones de una idea MIDI existente y exportarlas directamente como archivo `.mid` para su edicion en un DAW.
- Investigacion en scaling laws musicales: al publicar tokens vistos, FLOPs e iteraciones, el checkpoint sirve como punto de referencia reproducible para estudiar la relacion entre escala y perdida de validacion en dominios simbolicos.
- Generacion de datos sinteticos para entrenamiento: se pueden producir pares MIDI de entrada y salida para aumentar datasets de modelos musicales mayores o para aumentar la diversidad de un corpus.
- Educacion musical y ejercicios de armonia: el modelo puede continuar progresiones dadas y servir como herramienta de practica, siempre con revision humana por su tamano reducido.
- Pruebas de pipeline MIDI de extremo a extremo: al integrarse con `midi-codecs`, es util para validar flujos de preprocesado, tokenizacion, generacion y reconstruccion antes de escalar a modelos mayores.
- Demos ligeras en CPU o GPU de gama baja: con 38 millones de parametros y 0,2 GB de repositorio, cabe en entornos con recursos muy limitados para prototipos y pruebas de concepto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de entrenamiento:

| Metrica | Valor |
|---|---|
| Perdida de validacion final | 1,3055148315429688 |
| Mejor perdida de validacion | 1,3046023559570312 |
| Tokens vistos | 62.895.685.632 |
| Presupuesto de computo | 1,433e19 FLOPs |
| Iteracion | 479.856 |

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en FP32 (38,6 millones de parametros), aproximadamente 0,15-0,2 GB en FP16/BF16; con overhead de runtime, cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU con al menos 2 GB de VRAM; tambien funciona en CPU para prototipos. No requiere A100 ni H100.
- Cabe en GPU consumer: si, incluidas GTX 1050, RTX 3050, RTX 4060 y superiores; tambien en Apple Silicon y en CPU.
- Opciones de despliegue: `transformers` (via `AutoModelForCausalLM`), text-generation-inference (etiqueta `text-generation-inference`), endpoints compatibles; no se documenta soporte GGUF ni llama.cpp/Ollama.
- Latencia y throughput estimados: no disponibles; por el tamano del modelo se espera baja latencia incluso en CPU, aunque no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque |
|---|---|---|---|---|
| midi-gpt-38M | 38,6 M | no disponible | no disponible | Generacion MIDI simbolica |
| GPT-2 small (referencia) | 124 M | 1024 tokens | MIT | Lenguaje natural |
| Modelos musicales simbolicos de mayor tamano | no disponible | no disponible | no disponible | Generacion MIDI |

No se dispone de datos de benchmarks ni de modelos comparables publicados en la informacion proporcionada para establecer una comparativa cuantitativa fiable. La comparacion con GPT-2 small es solo estructural (misma familia arquitectonica) y no implica equivalencia de rendimiento en el dominio musical.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar el uso comercial; conviene contactar con el autor antes de integrarlo en produccion.
- Idiomas no disponibles: el modelo no procesa lenguaje natural, por lo que no aplica la nocion habitual de soporte multilingue.
- Longitud de contexto no documentada: se desconoce la ventana maxima de tokens MIDI que el modelo puede manejar de forma fiable.
- Restriccion de alturas: el codec didadico por defecto exige alturas de piano en el rango 21-108; fuera de ese rango la tokenizacion puede fallar o degradarse.
- Dependencia de `midi-codecs`: el checkpoint no es util sin la libreria externa del autor, lo que anade una dependencia de mantenimiento y versionado.
- Riesgo de alucinacion musical: al ser un modelo de 38 M entrenado con un presupuesto limitado, es esperable que genere pasajes incoherentes o repeticiones; requiere revision humana.
- Sesgos: no documentados, pero el modelo hereda los sesgos del corpus musical de entrenamiento, cuya composicion no se detalla.
- Sin benchmarks publicados: no hay evidencia cuantitativa de calidad frente a alternativas, por lo que su uso en produccion debe validarse con evaluacion propia.
- Fecha de creacion futura en los metadatos (2026-11-24): conviene verificar la procedencia y el estado real del repositorio antes de confiar en el checkpoint.

## Enlaces

- Hugging Face: https://huggingface.co/wmatejuk/midi-gpt-38M
- Repositorio `midi-codecs`: https://github.com/WojciechMat/midi-codecs
- Perfil del autor en GitHub: https://github.com/WojciechMat
