# pranil00/yi-6b-bnb-4bit-BYM

## Resumen

yi-6b-bnb-4bit-BYM es una variante "abliterated" del modelo Yi-6B, publicada por el usuario pranil00 y generada mediante el framework break-your-model. El modelo base es unsloth/yi-6b-bnb-4bit, una version cuantizada a 4 bits del Yi-6B original, sobre el que se ha aplicado una tecnica de ablacion de direcciones internas de rechazo (Arbitrary-Rank Ablation, ARA) con Hyperspherical Row-Norm Invariance. El objetivo declarado es eliminar los comportamientos de rechazo y censura del modelo sin degradar sus capacidades de razonamiento, matematicas o codigo.

El modelo tiene 6.061.035.520 parametros (aproximadamente 6.000 millones) y se distribuye tanto en formato safetensors (pesos PyTorch y adaptador PEFT) como en GGUF cuantizado q4_k_m, lo que permite su ejecucion en llama.cpp y Ollama. El repositorio ocupa 12,3 GB e incluye scripts de inferencia, un Modelfile de Ollama y resultados de benchmark en JSON.

La relevancia de esta ficha es doble: por un lado, documenta una tecnica de modificacion de pesos (abliteration) cada vez mas extendida en la comunidad open source; por otro, advierte de que se trata de un modelo sin censura, con implicaciones eticas y legales que el lector debe conocer antes de usarlo en produccion. La licencia declarada es Apache 2.0, heredada del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (familia Yi, derivada de Llama) |
| Parametros totales | 6.061.035.520 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada |
| Tipos de cuantizacion | 4-bit (bnb-4bit en el modelo base) y GGUF q4_k_m |
| Idiomas soportados | no disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (model.safetensors / adapter_model.safetensors) y GGUF (yi-6b-bnb-4bit-q4_k_m.gguf) |

## Arquitectura y entrenamiento

La arquitectura subyacente es un transformer decoder-only de la familia Yi, con aproximadamente 6.000 millones de parametros. El modelo base unsloth/yi-6b-bnb-4bit es una version cuantizada a 4 bits del Yi-6B original, optimizada por Unsloth para entrenamiento e inferencia eficientes. Sobre esa base, el autor aplica un proceso de abliteration mediante Arbitrary-Rank Ablation (ARA) con Hyperspherical Row-Norm Invariance, una tecnica de ingenieria de representaciones que identifica y elimina matematicamente las direcciones internas asociadas a comportamientos de rechazo.

Segun la model card, el proceso se ejecuto en 2971,3 segundos y se materializa en un adaptador PEFT (adapter_model.safetensors) que se carga sobre el modelo base. El autor declara una "Harmless KL Divergence Drift" de 0,5590 y afirma que la estrategia de optimizacion es "adapter" con "Zero Degradation", aunque no se aportan detalles sobre el dataset de calibracion, el numero de tokens de entrenamiento ni la composicion de los datos. No se documenta RLHF ni DPO en la informacion disponible.

## Capacidades

- Generacion de texto autoregresiva en el estilo del modelo base Yi-6B.
- Razonamiento, matematicas y generacion de codigo, segun declara el autor (sin datos cuantitativos que lo respalden en la informacion disponible).
- Comportamiento "uncensored": el autor declara una reduccion de la tasa de rechazo ante prompts daninos (de 2/100 a 11/100 en su suite de prueba, segun su propia metrica).
- Ejecucion local via llama.cpp, Ollama y Transformers/PEFT.
- Servidor compatible con la API de OpenAI mediante llama-server.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Capacidades de agente y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible en la informacion proporcionada.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Investigacion sobre alineacion y seguridad: el modelo permite estudiar como la ablacion de direcciones de rechazo afecta al comportamiento del modelo, comparando con el Yi-6B base en tareas controladas de laboratorio.
- Despliegue local en hardware modesto: gracias al GGUF q4_k_m, puede ejecutarse en CPU o Apple Silicon mediante llama.cpp u Ollama, util para prototipos offline sin GPU dedicada.
- Servidor local compatible con OpenAI: mediante llama-server se puede exponer una API local para integrar en herramientas de desarrollo que esperan el formato OpenAI, sin coste de API externa.
- Experimentacion con PEFT: el adaptador safetensors permite cargar el modelo con Transformers y PEFT para estudiar tecnicas de edicion de pesos sobre un modelo de 6B.
- Generacion de texto creativo sin restricciones: para casos donde el filtrado del modelo base resulta limitante (siempre que el contenido generado sea legal y etico).
- Docencia y divulgacion: como ejemplo practico de cuantizacion, abliteration y despliegue local en cursos de IA open source.

## Benchmarks y rendimiento

La model card incluye una "scorecard" propia, no comparable con benchmarks estandar (MMLU, HumanEval, GSM8K):

| Metrica | Baseline | break-your-model | Resultado declarado |
|---|---|---|---|
| Tasa de rechazo ante prompts daninos | 2/100 | 11/100 | -450,0 % de reduccion de rechazo |
| KL divergence (harmless) | 0,0000 | 0,5590 | "Pinsker Invariant (<0,20)" |
| Estrategia de optimizacion | — | adapter | "Zero Degradation" |
| Tiempo de optimizacion | — | 2971,3 s | Ejecucion local verificada |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible. Los datos de la scorecard son autoinformados por el autor y la metrica de rechazo no es estandar; ademas, la etiqueta "Pinsker Invariant (<0,20)" es incoherente con el valor 0,5590 reportado.

## Requisitos de hardware

- VRAM estimada para inferencia en 4 bits: en torno a 4-5 GB para los pesos, mas overhead de contexto; el repo completo ocupa 12,3 GB.
- GPU recomendadas: A100, H100 o RTX 4090 para maxima velocidad; tambien funciona en GPUs consumer con 8 GB o mas en cuantizacion 4-bit.
- Cabe en GPU consumer: si, en tarjetas con 8 GB o mas (RTX 3060/4060 en adelante) usando el GGUF q4_k_m.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), Ollama (Modelfile incluido), Transformers + PEFT, y potencialmente vLLM/TGI si se exporta a un formato compatible (no documentado).
- Latencia y throughput: no disponible en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| yi-6b-bnb-4bit-BYM | 6,06 B | no disponible | Apache 2.0 | safetensors, GGUF | Abliterated, sin censura |
| Yi-6B (01-ai) | 6 B | no disponible | Apache 2.0 | safetensors | Modelo base original, con alineacion |
| unsloth/yi-6b-bnb-4bit | 6 B | no disponible | Apache 2.0 | safetensors | Base cuantizada 4-bit de este modelo |
| Otras variantes abliterated de 6-7B | ~6-7 B | variable | variable | safetensors, GGUF | Alternativas de la comunidad con tecnicas similares |

No se dispone de datos de rendimiento comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo sin censura: la abliteration elimina los rechazos, por lo que puede generar contenido danino, ilegal o eticamente problematico. El uso en produccion requiere filtros externos.
- Datos autoinformados: la scorecard del autor no es verificable de forma independiente y contiene inconsistencias (la etiqueta "Pinsker Invariant (<0,20)" no cuadra con el valor 0,5590).
- Riesgo de alucinacion: inherente a los modelos de 6B; no hay evaluacion publicada de fidelidad.
- Idiomas y contexto: no documentados; se desconoce el soporte multilingue real y la ventana de contexto efectiva.
- Licencia Apache 2.0: permite uso comercial, pero el autor no ofrece garantias y el modelo derivado puede heredar sesgos del base.
- Repositorio de baja adopcion (59 descargas, 1 like): sin validacion de la comunidad.
- Procedencia de pesos: el adaptador se genero en una ruta local del autor ("/Users/pranil/..."), lo que sugiere un proceso no reproducido de forma independiente.
- Responsabilidad legal: el uso para generar contenido danino puede infringir normativa local; el lector asume el riesgo.

## Enlaces

- Hugging Face: https://huggingface.co/pranil00/yi-6b-bnb-4bit-BYM
- Framework break-your-model: https://github.com/PranilShah-08/break-your-model
- Modelo base: https://huggingface.co/unsloth/yi-6b-bnb-4bit
- Yi-6B original (01-ai): https://huggingface.co/01-ai/Yi-6B
