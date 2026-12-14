# RakshithFury/Maatu-15m-base

## Resumen

Maatu 15M Base es un modelo de lenguaje para kannada de 15.040.622 parametros, entrenado desde inicializacion aleatoria por el autor independiente RakshithFury. Se trata de un checkpoint de tipo base (pretrained) orientado exclusivamente a completar texto: recibe un prompt en kannada y predice la continuacion, sin ajuste conversacional ni alineamiento por instrucciones. Su proposito es servir como banco de pruebas de bajo coste para experimentar con modelos de lenguaje de muy pequeno tamano en una lengua de bajos recursos como el kannada.

El modelo emplea la arquitectura nanochat GPT, con seis capas, anchura 384, seis cabezas de consulta y dos cabezas clave/valor (atencion agrupada), una ventana de contexto de 512 tokens y un tokenizador BPE a nivel de byte de 4.864 tokens ajustado sobre documentos kannada. El entrenamiento consumio 299.991.040 objetivos de siguiente token en 9.155 actualizaciones sobre una unica GPU NVIDIA RTX 5070 Ti de 16 GB, en 16 minutos y 13 segundos, usando BF16 y Adafactor.

Su relevancia es acotada pero clara: demuestra que es posible entrenar un modelo de lenguaje funcional para kannada en hardware de consumo y en menos de veinte minutos, con un pipeline reproducible basado en el codigo de Udgam English 125M y en el corpus AI4Bharat Sangraha Verified Kannada. Los resultados de evaluacion, sin embargo, muestran una capacidad de razonamiento cero-shot practicamente al nivel del azar, por lo que debe considerarse una pieza de experimentacion y no un modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only estilo nanochat GPT (6 capas, anchura 384, 6 cabezas de consulta, 2 cabezas clave/valor) |
| Parametros totales | 15.040.622 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | 512 tokens |
| Tipos de cuantizacion | no disponible (el autor solo documenta BF16 para entrenamiento e inferencia en GPU; no se publican pesos cuantizados) |
| Idiomas soportados | Kannada (kn) |
| Licencia | no disponible para los pesos; el codigo de inferencia incluido usa licencia MIT |
| Formato de pesos | safetensors (checkpoint PyTorch); tokenizador incluido en el repositorio |

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder-only con atencion agrupada (GQA): seis cabezas de consulta frente a dos cabezas clave/valor, lo que reduce el coste de memoria del cache KV. Consta de seis capas con anchura 384, una ventana de contexto de 512 tokens y un tokenizador BPE a nivel de byte de 4.864 tokens ajustado especificamente sobre documentos kannada. Los pesos se inicializaron de forma aleatoria, sin destilacion ni inicializacion desde otro modelo, aunque el pipeline de entrenamiento reutiliza el codigo de Udgam English 125M de Udgam Labs.

El corpus procede de ocho shards Parquet fijados de AI4Bharat Sangraha Verified Kannada (2,89 GB comprimidos, atribuidos a AI4Bharat bajo CC BY 4.0). La preparacion normalizo el texto, deduplico documentos exactos y descarto documentos con letras extranas o marcas combinantes; el conjunto de validacion se separo por hash de documento antes de ajustar el tokenizador. El conjunto empaquetado resultante tiene 585.937 filas y 299.999.744 objetivos de siguiente token disponibles (601 MB). El entrenamiento consumio 299.991.040 objetivos en 9.155 actualizaciones, con BF16 y Adafactor, sobre una RTX 5070 Ti de 16 GB. No se documenta RLHF, DPO ni ninguna fase de ajuste por instrucciones; el autor anuncia una version chat-tuned como trabajo futuro.

## Capacidades

- Generacion de texto por continuacion: completa prompts en kannada prediciendo los siguientes tokens, con capacidad de producir frases cortas legibles.
- Modelado de lenguaje puro: util como base para medir perplejidad y para experimentos de tokenizacion y preentrenamiento en kannada.
- Manejo de escritura kannada a nivel de byte: el tokenizador BPE a nivel de byte cubre los caracteres del silabario kannada.
- Sin soporte de tool calling ni function calling: no se documenta ninguna capacidad de este tipo.
- Sin soporte de agentes ni razonamiento multi-paso: el modelo es de completado simple y no tiene modo de pensamiento.
- Sin capacidades multimodales: no hay vision ni audio.
- Multilingue: no; el modelo esta entrenado unicamente en kannada y el pipeline descarta explicitamente documentos con letras extranas.

## Casos de uso

- Experimentacion academica con modelos de bajos recursos: sirve como punto de partida reproducible para estudiar el efecto del tamano, la tokenizacion y el corpus en una lengua de bajos recursos, con un coste de entrenamiento de minutos en una GPU de consumo.
- Pruebas de pipelines de preentrenamiento: permite validar de extremo a extremo un flujo de descarga de datos, normalizacion, deduplicacion, ajuste de tokenizador y entrenamiento antes de escalar a modelos mayores en kannada.
- Generacion de continuaciones cortas en herramientas de escritura: puede sugerir fragmentos breves de texto kannada en entornos controlados donde se filtren y revisen las salidas, dado que las continuaciones largas degradan con repeticiones y cambios abruptos de tema.
- Baseline para evaluacion comparativa: util como referencia minima en tareas como IndicCOPA o Belebele en kannada, para medir cuanto mejora un modelo mayor o un ajuste por instrucciones sobre este punto de partida.
- Investigacion sobre tokenizadores para escrituras indicas: el tokenizador BPE de 4.864 tokens a nivel de byte sobre kannada puede estudiarse y compararse con otros esquemas de segmentacion para lenguas dravidicas.
- Demostracion educativa de entrenamiento de LLM: el repositorio incluye un script de inferencia en PyTorch y las curvas de entrenamiento, lo que lo hace adecuado para talleres y material docente sobre como se entrena un modelo de lenguaje desde cero.

## Benchmarks y rendimiento

| Test | Resultado | Referencia |
|---|---|---|
| Perplejidad en holdout completo de Sangraha (999.936 objetivos de siguiente token) | 26,02 | 4.864,88 en inicializacion aleatoria |
| Perplejidad en subconjunto de validacion fijo (262.144 objetivos) | 25,45 | 4.864,94 en inicializacion aleatoria |
| Perdida en subconjunto de validacion fijo (262.144 objetivos) | 3,24 | 8,49 en inicializacion aleatoria |
| IndicCOPA Kannada, verosimilitud de eleccion cero-shot | 51,4% (257/500) | 50% de azar uniforme |
| Belebele Kannada, verosimilitud de etiqueta A-D cero-shot | 28,0% (252/900) | 25% de azar uniforme; 27,9% de linea base "siempre B" |

Los resultados de IndicCOPA y Belebele indican una capacidad de razonamiento y comprension lectora cero-shot muy limitada, apenas por encima del azar. En IndicCOPA se puntuaron continuaciones candidatas completas con conectores causales en kannada; en Belebele se uso la plantilla de prompt de EleutherAI, con dos prompts truncados por la izquierda a 512 tokens.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en BF16 para los 15 millones de parametros, mas el cache KV de la ventana de 512 tokens; el modelo completo en BF16 ocupa aproximadamente 30 MB.
- GPU recomendadas: cualquier GPU con soporte CUDA y BF16; el autor entreno en una RTX 5070 Ti de 16 GB, pero el modelo cabe holgadamente en GPUs mucho menores.
- Cabe en GPU de consumo: si, en practicamente cualquier GPU consumer moderna; la inferencia por defecto es en CPU.
- Opciones de despliegue: script de inferencia PyTorch incluido en el repositorio (con `--device cuda` para GPU); no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; el autor no publica mediciones de latencia ni de tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Maatu 15M Base | 15.040.622 | 512 | Kannada | no disponible (pesos); MIT (codigo) | Hugging Face |
| Udgam English 125M | no disponible en la informacion proporcionada | no disponible | Ingles | no disponible en la informacion proporcionada | Hugging Face (udgamlabs); usado como base del pipeline |
| nanochat GPT (referencia de arquitectura) | no disponible en la informacion proporcionada | no disponible | Ingles | MIT (codigo) | GitHub de karpathy |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer una comparacion de rendimiento cuantitativa. La comparacion se limita a tamano, contexto, idioma, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo exclusivamente de completado de texto: no sigue instrucciones ni mantiene conversaciones; el autor anuncia una version chat-tuned como trabajo futuro.
- Razonamiento cero-shot practicamente nulo: 51,4% en IndicCOPA y 28,0% en Belebele, frente a lineas base de azar del 50% y 25% respectivamente.
- Salidas degradadas en generaciones largas: el autor advierte de repeticiones frecuentes, cambios abruptos de tema y afirmaciones sin respaldo.
- Ventana de contexto muy corta (512 tokens), insuficiente para documentos largos o dialogos multi-turno.
- Monolingue en kannada: el pipeline descarta documentos con letras extranas, por lo que no cabe esperar competencia en otros idiomas.
- Licencia de los pesos no disponible: antes de cualquier uso comercial debe aclararse con el autor; el codigo de inferencia es MIT, pero el corpus de entrenamiento (AI4Bharat Sangraha) tiene sus propios terminos (CC BY 4.0).
- Riesgo de alucinacion alto y sin mitigacion: no hay alineamiento ni filtrado posterior al preentrenamiento.
- Modelo de investigacion y experimentacion: no apto para produccion sin una evaluacion adicional exhaustiva y, previsiblemente, sin un ajuste posterior.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RakshithFury/Maatu-15m-base
- Arquitectura nanochat GPT (commit fijado): https://github.com/karpathy/nanochat/tree/92d63d4e8bb4df75c3b71618f31ddde2378b2bcd
- Codigo base Udgam English 125M: https://github.com/udgamlabs/udgam-english-125m
- Organizacion Udgam Labs en Hugging Face: https://huggingface.co/udgamlabs
- Dataset AI4Bharat Sangraha (shards verificados de kannada): https://huggingface.co/datasets/ai4bharat/sangraha/tree/8b813c3f62d37b2fa174d68c31e8b35ae2fe85e8/verified/kan
- Licencia CC BY 4.0 del corpus: https://creativecommons.org/licenses/by/4.0/
- Dataset IndicCOPA Kannada: https://huggingface.co/datasets/ai4bharat/IndicCOPA/blob/d356ef19a4eb287e88a51d07a56b73ba88c7f188/data/test.kn.jsonl
- Dataset Belebele Kannada: https://huggingface.co/datasets/facebook/belebele/viewer/kan_Knda
- Plantilla de prompt de EleutherAI para Belebele: https://github.com/EleutherAI/lm-evaluation-harness/blob/main/lm_eval/tasks/belebele/_default_template_yaml
