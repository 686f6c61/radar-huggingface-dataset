# zailiu12145/dettato

## Resumen

dettato es un sistema de transcripción musical automática (AMT) desarrollado por KobiMusic que convierte audio en representaciones MIDI simbólicas. El repositorio aquí descrito, publicado por el usuario zailiu12145, es un espejo (mirror) no modificado de los cuatro conjuntos de pesos de dettato 2.0.0, creado para dar servicio al port nativo en C++/GGML dentro de la aplicación HOT-Step (MIDI Studio y Cover Studio). No se trata de un modelo nuevo ni de un fine-tune: los ficheros son byte a byte idénticos a los del autor original.

El sistema se compone de cuatro modelos especializados que se ejecutan en cascada: un transcriptor (`dettato`) que convierte audio en notas, un reparador de evidencias (`dettato-evidence`) que elimina notas espurias y ajusta los tiempos, un agrupador (`dettato-grouper`) que asigna las notas a pistas de instrumento con nombre, y un transcriptor de percusión (`dettato-drums`) que detecta golpes de batería. El conjunto completo ocupa aproximadamente 0,1 GB, lo que lo convierte en un sistema muy ligero en comparación con los modelos de lenguaje habituales.

La relevancia de este repositorio es operativa: el registro de modelos de HOT-Step fija el hash sha256 de cada fichero pero carece de campo de revisión, de modo que un cambio aguas arriba rompería todas las descargas. Este espejo controlado garantiza estabilidad de las descargas. La licencia es Apache 2.0 para código y pesos, con la salvedad de que parte de los datos de entrenamiento (MUSDB18 e IRMAS) tiene licencia solo para investigación no comercial.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | No disponible (modelos específicos de transcripción musical; no se detalla en la información) |
| Parámetros totales | No disponible |
| Parámetros activos | No aplica (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantización | No disponible (pesos en safetensors; el port usa float32 en CPU) |
| Idiomas soportados | No aplica (modelo de audio a MIDI, no lingüístico) |
| Licencia | Apache 2.0 (pesos y código) |
| Formato de pesos | safetensors (`model.safetensors` + `config.json` por carpeta) |

Desglose de los cuatro componentes:

| Componente | Función | Tamaño |
|---|---|---|
| `dettato/` | Transcriptor: audio a notas | 61.227.952 B |
| `dettato-evidence/` | Reparador de evidencias: descarta notas espurias y ajusta tiempos | 19.731.388 B |
| `dettato-grouper/` | Agrupador: notas a pistas de instrumento con nombre | 11.603.972 B |
| `dettato-drums/` | Transcriptor de golpes de batería | 20.195.244 B |

## Arquitectura y entrenamiento

La información disponible no detalla la arquitectura interna de los modelos (no se especifica si son transformers, CNN, modelos híbridos o de otro tipo). Lo que sí se documenta es la organización funcional en cuatro etapas encadenadas: transcripción de notas, reparación de evidencias, agrupación por instrumento y transcripción de percusión. El port en C++/GGML se escribió a partir del código Python original y está fijado al commit `51ade0f09f2272f4674166026582185d26baaeaf` de upstream.

Respecto a los datos de entrenamiento, la model card advierte que los modelos grouper y drums usan parcialmente MUSDB18 e IRMAS, cuyos términos de licencia son solo para investigación no comercial. No se indica el número de tokens, horas de audio ni la composición completa del dataset. Tampoco se documenta si hubo RLHF, DPO u otras fases de ajuste. Una peculiaridad técnica relevante: la velocidad de las notas con altura definida no es una velocidad aprendida, sino que se calcula como `20 + 107 * confianza`, es decir, refleja la certeza del modelo sobre la nota y no la intensidad real de ejecución; solo los golpes de batería tienen velocidad aprendida.

## Capacidades

- Transcripción de audio a MIDI: convierte audio musical en notas con altura, tiempo de inicio, duración y velocidad.
- Reparación de evidencias: elimina notas espurias y ajusta los tiempos de las notas detectadas.
- Agrupación por instrumento: asigna las notas a pistas de instrumento con nombre.
- Transcripción de percusión: detección de golpes de batería con velocidad aprendida.
- Ejecución en cascada de las cuatro etapas de forma integrada.
- Funcionamiento en CPU (float32) y en GPU CUDA; el port también soporta Vulkan en tarjetas NVIDIA.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: es un modelo de audio a audio, no un modelo de lenguaje.
- Capacidades multilingües: no aplica.

## Casos de uso

- Digitalización de grabaciones musicales: convertir una grabación de audio en un fichero MIDI editable para su posterior tratamiento en un DAW, usando el transcriptor `dettato` como primera etapa.
- Separación de pistas por instrumento: a partir de una mezcla, emplear `dettato-grouper` para obtener pistas MIDI independientes con nombres de instrumento, útil para reorquestar o remezclar.
- Limpieza de transcripciones automáticas: aplicar `dettato-evidence` sobre la salida del transcriptor para eliminar notas falsas y ajustar los tiempos antes de exportar a notación.
- Transcripción de batería: usar `dettato-drums` para extraer patrones de percusión con velocidad aprendida, útil en producción de beats o en análisis rítmico.
- Integración en herramientas de edición musical: el port nativo en C++/GGML permite ejecutar las cuatro etapas dentro de una aplicación de escritorio (HOT-Step MIDI Studio y Cover Studio) sin depender de Python.
- Investigación en AMT: al ser pesos ligeros (0,1 GB en total) y Apache 2.0, sirven como referencia reproducible para comparar pipelines de transcripción musical.
- Automatización de flujos de conversión audio-MIDI: mediante la CLI `ace-midi --dettato-model <dir>`, que apunta a la carpeta con los cuatro modelos, se puede integrar la transcripción en scripts de procesamiento por lotes.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card solo menciona que el port se validó contra upstream 2.0.0 en `--device cpu` en float32, con el reparador de evidencias activado y desactivado, y que las puertas de validación y la dispersión medida se encuentran en `tools/dettato-reference/`. No se aportan cifras de MMLU, HumanEval, GSM8K ni métricas específicas de transcripción musical (como note F1 o frame accuracy).

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el conjunto total de pesos es de aproximadamente 0,1 GB, por lo que la huella de memoria es muy reducida en comparación con modelos de lenguaje.
- GPU recomendadas: no se especifican modelos concretos. Se ha medido CUDA y CPU; Vulkan funciona en tarjetas NVIDIA. AMD no se ha probado en hardware real.
- Cabe en cualquier GPU de consumo con holgura dada la escasa huella de los pesos; no se documentan requisitos mínimos.
- Opciones de despliegue: port nativo C++/GGML en HOT-Step, CLI `ace-midi`, y el código Python original de upstream (`engine/src/dettato/`). No se mencionan vLLM, llama.cpp, Ollama ni TGI, que no aplican a este tipo de modelo.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye modelos comparables de transcripción musical ni datos de rendimiento que permitan una comparación rigurosa.

## Limitaciones y advertencias

- La velocidad de las notas con altura definida no representa la intensidad de ejecución, sino la confianza del modelo (`20 + 107 * confianza`); solo la batería tiene velocidad aprendida.
- Los nombres de instrumento se mapean a los de HOT-Step; el programa de ensemble de cuerda 44 de dettato se escribe como 48.
- Una ejecución del grouper en GPU puede colocar algunas notas en una pista distinta que la ejecución en CPU, igual que ocurre en la ejecución GPU de upstream.
- Solo se han medido CUDA y CPU; Vulkan funciona en NVIDIA, pero AMD no se ha probado en hardware real.
- Riesgo de notas espurias y desajustes temporales si se omite la etapa de reparación de evidencias.
- Advertencia de datos de entrenamiento: parte de los datos de grouper y drums (MUSDB18 e IRMAS) tiene licencia solo para investigación no comercial; debe evaluarse antes de un uso comercial, aunque los pesos sean Apache 2.0.
- Este repositorio es un espejo no oficial; para citas y crédito debe referenciarse a KobiMusic como autor original.
- No es un modelo de lenguaje: no soporta generación de texto, razonamiento, código ni tool calling.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/zailiu12145/dettato
- Espejo original del port: https://huggingface.co/scragnog/dettato
- Modelos de KobiMusic en Hugging Face: https://huggingface.co/kobimusic
- Código fuente de dettato: https://github.com/kobimusic/dettato
