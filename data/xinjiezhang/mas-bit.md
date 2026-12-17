# XinjieZhang/MAS-BIT

## Resumen

MAS-BIT es un sistema multiagente para decodificacion end-to-end de actividad neuronal intracortical a texto (brain-to-text). Lo desarrolla un equipo academico encabezado por Xinjie Zhang (con Nima Mesgarani entre los coautores) y se apoya en el decodificador de texto Qwen3-ASR-1.7B como base congelada, sobre el que se anaden adaptadores LoRA y modulos especificos de dominio neuronal.

El sistema emplea tres agentes que comparten ese decodificador: un experto neuronal que lee representaciones continuas del encoder, un experto fonetico que lee posteriores de fonemas y un arbitro que combina los mensajes latentes de ambos con evidencia neuronal directa para producir la frase final. Un unico modelo se entrena conjuntamente sobre los participantes T12 (Brain-to-Text '24) y T15 (Brain-to-Text '25), y decodifica de forma greedy sin lexico, sin modelo n-gram ni reranker externo.

Su relevancia radica en que demuestra que un sistema multiagente con un backbone de reconocimiento de voz de 1.7B parametros puede alcanzar tasas de error de palabra (WER) del 6.929% en Brain-to-Text '24 y del 3.606%/3.892% (publico/privado) en Brain-to-Text '25, sin depender de componentes externos de lenguaje. El repositorio publicado solo contiene los pesos especificos del sistema (184 MB el checkpoint y 61 MB los pesos de inicializacion), no los pesos de Qwen3-ASR-1.7B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Sistema multiagente sobre decodificador Qwen3-ASR-1.7B con LoRA; incluye encoders neuronales, readouts de fonemas, proyector neuronal y embeddings de fonema y de rol |
| Parametros totales | No disponible (el checkpoint publicado pesa 184 MB; el backbone Qwen3-ASR-1.7B se descarga por separado) |
| Parametros activos | No disponible (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`mas_bit.safetensors` de 184 MB e `init.safetensors` de 61 MB) |

## Arquitectura y entrenamiento

MAS-BIT es un sistema multiagente construido sobre el decodificador de texto de Qwen3-ASR-1.7B. Tres agentes comparten ese decodificador: un experto neuronal que consume representaciones continuas del encoder, un experto fonetico que consume posteriores de fonemas y un arbitro que fusiona los mensajes latentes de ambos agentes con evidencia neuronal directa para generar la frase. El checkpoint liberado incluye los encoders neuronales, los readouts de fonemas, el proyector neuronal, los embeddings de fonema y de rol, y los adaptadores LoRA de los tres agentes. Los pesos de Qwen3-ASR-1.7B no se distribuyen en este repositorio y deben descargarse del repositorio oficial de Qwen.

El entrenamiento es conjunto sobre los participantes T12 (Brain-to-Text '24) y T15 (Brain-to-Text '25) con un unico modelo. La decodificacion es greedy y en precision simple, sin lexico, sin modelo n-gram y sin reranker de lenguaje externo, lo que constituye la principal innovacion tecnica declarada: el sistema obtiene resultados competitivos sin los componentes de post-procesado linguistico habituales en decodificacion neuronal. El archivo `init.safetensors` contiene los pesos iniciales del entrenamiento (encoders neuronales y readouts de fonemas de los checkpoints BIT liberados de T12 y T15). No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de RLHF o DPO.

## Capacidades

- Decodificacion de actividad neuronal intracortical a texto (brain-to-text) de forma end-to-end.
- Tres roles especializados coordinados: experto neuronal, experto fonetico y arbitro.
- Decodificacion greedy sin lexico, sin modelo n-gram y sin reranker externo.
- Entrenamiento conjunto multi-participante (T12 y T15) en un unico modelo.
- Generacion de salidas en los formatos de submission de los benchmarks Brain-to-Text '24 y Brain-to-Text '25.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible (el termino "multiagente" se refiere a la arquitectura interna de decodificacion, no a agentes conversacionales).
- Capacidades multilingues: no disponible.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Decodificacion de habla intentada en interfaces cerebro-computador: el modelo convierte actividad neuronal intracortical en frases, lo que permite a personas con perdida del habla recuperar comunicacion mediante un sistema que no depende de un lexico ni de un modelo de lenguaje externo.
- Investigacion en neuroprotesis del habla: sirve como linea base reproducible para comparar arquitecturas de decodificacion neuronal sobre los benchmarks Brain-to-Text '24 y '25, con WER de referencia del 6.929% y del 3.606%/3.892%.
- Evaluacion de sistemas multiagente en dominios cientificos: el diseno de tres agentes con un arbitro que fusiona evidencia heterogenea (representaciones continuas y posteriores de fonemas) es un caso de estudio para arquitecturas de fusion de modalidades.
- Reproduccion de resultados academicos: el repositorio incluye script de evaluacion (`eval.py`) y formatos de submission, lo que facilita replicar los numeros publicados en el paper arXiv:2611.29457.
- Desarrollo de pipelines de decodificacion sin post-procesado linguistico: util en entornos donde no se puede desplegar un modelo de lenguaje externo por restricciones de latencia, privacidad o recursos, ya que el sistema decodifica de forma greedy y autocontenida.
- Punto de partida para fine-tuning en nuevos participantes: el archivo `init.safetensors` permite inicializar el entrenamiento con los encoders y readouts de los checkpoints BIT de T12 y T15, facilitando adaptaciones a nuevos sujetos o datasets.

## Benchmarks y rendimiento

Resultados publicados en la model card (WER en holdout, decodificacion greedy en precision simple):

| Benchmark | Holdout WER |
|---|---|
| Brain-to-Text '24 (T12) | 6.929% |
| Brain-to-Text '25 (T15), leaderboard publico | 3.606% |
| Brain-to-Text '25 (T15), leaderboard privado | 3.892% |

No se han publicado en la informacion disponible resultados de benchmarks generales (MMLU, HumanEval, GSM8K, etc.) ni comparativas numericas con otros sistemas de decodificacion neuronal.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. El checkpoint especifico pesa 184 MB, pero la inferencia requiere ademas los pesos de Qwen3-ASR-1.7B (backbone de 1.7B parametros), por lo que el consumo real dependera de la precision y del backend empleado.
- GPU recomendadas: no disponible. Por el tamano del backbone (1.7B), es razonable esperar que quepa en GPU de consumo, pero la informacion proporcionada no confirma requisitos minimos ni modelos concretos.
- Compatibilidad con GPU de consumo: no confirmada en la informacion disponible.
- Opciones de despliegue: el flujo documentado usa `hf download` para obtener el checkpoint y `python eval.py --eval_split holdout` desde el repositorio de codigo; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. La model card solo reporta resultados frente a los benchmarks Brain-to-Text '24 y '25, sin tablas comparativas con otros sistemas de decodificacion neuronal. El unico punto de referencia estructural es el backbone Qwen/Qwen3-ASR-1.7B, sobre el que MAS-BIT anade modulos especificos de dominio.

## Limitaciones y advertencias

- Dominio muy especifico: el modelo decodifica actividad neuronal intracortical y no es un modelo de texto general; no debe esperarse que responda a prompts convencionales.
- Dependencia de datos neuronales: requiere senales intracorticales preprocesadas con los encoders y formatos esperados por el pipeline; no se documenta en la informacion disponible el procedimiento completo de adquisicion y preprocesado.
- Entrenado solo con dos participantes (T12 y T15): la generalizacion a otros sujetos, implantes o protocolos no esta demostrada en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un decodificador de senales, los errores se miden como WER, pero no se reportan analisis de errores cualitativos.
- Sesgos conocidos: no disponibles.
- Limitaciones de contexto o idioma: no disponibles; los idiomas soportados no se especifican.
- Restricciones de licencia: licencia MIT, permisiva para uso comercial, pero los pesos de Qwen3-ASR-1.7B se rigen por su propia licencia y deben descargarse por separado.
- Caveat de produccion: el checkpoint publicado no incluye los pesos del backbone; cualquier despliegue debe gestionar ambas descargas y verificar compatibilidad de versiones del repositorio de codigo.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: ecosistema muy incipiente, sin validacion comunitaria extensa.

## Enlaces

- Hugging Face: https://huggingface.co/XinjieZhang/MAS-BIT
- Paper: https://arxiv.org/abs/2611.29457
- Codigo: https://github.com/BaochaiXue/Multi_Agent_System_for_BraIn_to_Text
- Modelo base: https://huggingface.co/Qwen/Qwen3-ASR-1.7B
