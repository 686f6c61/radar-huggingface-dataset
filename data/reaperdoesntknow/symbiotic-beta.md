# reaperdoesntknow/Symbiotic-Beta

## Resumen

Symbiotic-Beta (publicado por el autor bajo la marca SymLM / SymbioticLM) es un modelo de lenguaje experimental desarrollado por reaperdoesntknow (Convergent Intelligence LLC, Research Division) que parte del backbone Qwen2.5-0.5B y le superpone una capa de modulos simbolicos propios orientados al razonamiento matematico y a la introspeccion cognitiva. El modelo se presenta como un hibrido neuro-simbolico que combina la generacion token a token del transformer con mecanismos denominados DTE-HDM (memoria inspirada en ADN con codificacion helicoidal) y M.A.S.R.M (coordinacion multi-agente simbolica).

El ajuste se ha realizado sobre 25.000 ejemplos de MetaMathQA, lo que lo orienta a preguntas y respuestas matematicas y a inferencia estructurada, no a conversacion general. La model card lo describe explicitamente como un checkpoint en fase experimental, sin RLHF ni alineamiento de seguridad.

Es relevante ahora por dos motivos: por un lado, ejemplifica la corriente de investigacion en IA neuro-simbolica aplicada a modelos pequenos; por otro, sirve como caso de estudio de las discrepancias habituales entre lo que declara una model card y lo que contienen realmente los pesos publicados. El repositorio ocupa 35,9 GB y los safetensors declaran 3.569.725.840 parametros, un orden de magnitud muy superior a los 0,5B del modelo base citado, lo que conviene tener en cuenta antes de descargarlo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con modulos simbolicos adicionales declarados por el autor (DTE-HDM, M.A.S.R.M, QwenExoCortex, ThoughtDynamicsLNN, DNAConv) |
| Parametros totales | 3.569.725.840 (segun safetensors); el modelo base declarado es Qwen2.5-0.5B |
| Parametros activos | no disponible (no es un MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B, 32.768 tokens, aunque no confirmada para este checkpoint) |
| Tipos de cuantizacion | no disponible (solo safetensors en el repo; no se publican GGUF) |
| Idiomas soportados | ingles (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors (PyTorch, transformers) |

## Arquitectura y entrenamiento

La base es un transformer decoder-only de la familia Qwen2 (Qwen2ForCausalLM), sobre el que el autor declara haber acoplado una serie de modulos simbolicos: DTE-HDM para memoria de largo plazo con codificacion helicoidal, M.A.S.R.M para coordinacion de agentes simbolicos mediante atencion con compuertas, QwenExoCortex para proyectar estados ocultos a un espacio de fusion simbolica, y procesadores auxiliares (ThoughtDynamicsLNN, procesadores liquidos/cristalinos, razonamiento sobre grafos con DNAConv y una memoria rodante ThoughtMemory). La model card no detalla la implementacion concreta de estos modulos ni como se integran en el grafo de computo, y no se aportan publicaciones revisadas por pares que los respalden.

El entrenamiento se realizo sobre 25.000 ejemplos de MetaMathQA (el tag del repo menciona tambien OpenThoughts2-1M, aunque la model card solo cita MetaMathQA), con learning rate 3e-5, batch total de 1024, optimizador AdamW, scheduler coseno, 500 pasos de warmup, 3 epocas y precision mixta con AMP nativo. No se menciona RLHF ni DPO; el autor indica explicitamente que no hay alineamiento. La model card cita como fundamento teorico el "Analytic Foundations Theorem (AFT)", una propuesta de sustitucion del calculo clasico por convergencia integral, sin referencia bibliografica verificable.

## Capacidades

- Generacion de texto autorregresiva en ingles sobre el backbone Qwen2.
- Razonamiento matematico y resolucion de ecuaciones orientada a Q&A simbolico (entrenado sobre MetaMathQA).
- Generacion de pruebas matematicas en formato estructurado (con la advertencia de que la fluidez no garantiza validez).
- Modulos declarados de memoria de largo plazo y replay de contexto (DTE-HDM, ThoughtMemory).
- Razonamiento sobre grafos mediante DNAConv (declarado, sin detalles de implementacion).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes multi-paso: no confirmado; la model card menciona "agentes simbolicos" internos, no orquestacion externa de herramientas.
- Capacidades multilingues: limitadas al ingles.
- Modo thinking explicito, vision o audio: no disponible.

## Casos de uso

- Investigacion en IA neuro-simbolica: utilizar el checkpoint como banco de pruebas para estudiar como interactua un backbone Qwen2 con modulos simbolicos anadidos, comparando activaciones y estados ocultos frente al modelo base sin modificar.
- Generacion de Q&A matematico estructurado: el ajuste sobre MetaMathQA lo hace adecuado para producir pares pregunta-respuesta con pasos intermedios en dominios de algebra y aritmetica, siempre con verificacion posterior.
- Prototipado de asistentes de refuerzo educativo en matematicas: puede generar explicaciones paso a paso en ingles para ejercicios de nivel secundario, con supervision humana obligatoria por el riesgo de alucinacion.
- Reproduccion de experimentos de memoria y replay: los modulos DTE-HDM y ThoughtMemory permiten disenar experimentos sobre persistencia de contexto en secuencias largas, midiendo deriva de representaciones.
- Estudio de licencias y trazabilidad de modelos: util como caso practico para analizar discrepancias entre parametros declarados en la model card y pesos reales en safetensors, y para evaluar riesgos de supply chain en Hugging Face.
- Base para experimentos de destilacion o merging: al estar en formato transformers estandar, puede servir como punto de partida para pruebas de merge con Qwen2.5-0.5B y medir el efecto de los modulos adicionales.

## Benchmarks y rendimiento

La model card declara un model-index con el nombre "SymLM" pero sin resultados asociados. No se han publicado resultados de benchmarks en la informacion disponible.

| Benchmark | Resultado |
|---|---|
| MMLU | no disponible |
| HumanEval | no disponible |
| GSM8K | no disponible |
| MetaMathQA (exact match) | no disponible |

## Requisitos de hardware

- VRAM estimada para inferencia en FP16: en torno a 7 GB solo para pesos (3,57B parametros x 2 bytes), mas overhead de activaciones y KV cache; en la practica, 10-12 GB para contextos moderados.
- En cuantizacion de 8 bits: aproximadamente 4 GB de pesos; en 4 bits, unos 2 GB, aunque no se publican pesos cuantizados oficiales y habria que generarlos con herramientas externas.
- GPU recomendadas: A100 40 GB, H100 80 GB o L40S para FP16 sin restricciones; RTX 4090 (24 GB) y RTX 3090 (24 GB) suficientes en FP16; RTX 4070 Ti (16 GB) viable con margen ajustado.
- Cabe en GPU de consumo: si, en RTX 4090, 3090, 4080 y 4070 Ti en FP16; en GPUs de 8 GB solo con cuantizacion a 8 o 4 bits.
- Opciones de despliegue: transformers (libreria nativa), vLLM y TGI (compatibles con arquitectura Qwen2, aunque los modulos simbolicos podrian requerir codigo remoto con trust_remote_code), llama.cpp y Ollama solo si se generan GGUF a partir de los safetensors.
- Latencia y throughput estimados: no disponible; no se publican mediciones.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symbiotic-Beta | 3,57B (declarados) | no disponible | AFL-3.0 | Hugging Face | Ajuste experimental sobre MetaMathQA; sin benchmarks |
| Qwen2.5-0.5B (base) | 0,49B | 32.768 | Apache 2.0 | Hugging Face | Modelo base de referencia, ampliamente evaluado |
| Qwen2.5-Math-1.5B | 1,5B | 4.096 | Apache 2.0 | Hugging Face | Especializado en matematicas, con benchmarks publicados |
| DeepSeek-Math-7B | 7B | 4.096 | DeepSeek License | Hugging Face | Razonamiento matematico, requiere mas VRAM |

La comparacion directa es dificil porque Symbiotic-Beta no publica resultados y su numero de parametros no coincide con el del modelo base que declara. Frente a Qwen2.5-Math-1.5B, que ofrece evaluaciones verificables y licencia permisiva, Symbiotic-Beta aporta sobre todo el componente experimental neuro-simbolico, no una mejora demostrada en tareas estandar.

## Limitaciones y advertencias

- Entrenamiento limitado: solo 25.000 ejemplos de MetaMathQA, insuficiente para generalizacion amplia fuera del dominio matematico.
- Sin RLHF ni alineamiento: los outputs no estan ajustados para seguridad ni para seguir instrucciones; pueden aparecer respuestas toxicas o fuera de formato.
- Fluidez no equivale a correccion: el autor advierte que las pruebas generadas pueden ser invalidas; se recomienda verificacion formal.
- No optimizado para generacion abierta: el modelo prioriza logica y estructura sobre profundidad conversacional.
- Solo ingles: no hay soporte multilingue declarado.
- Discrepancia de parametros: la model card cita Qwen2.5-0.5B como base, pero los safetensors declaran 3,57B parametros y el repo ocupa 35,9 GB; conviene auditar el contenido antes de cargarlo en produccion.
- Riesgo de codigo remoto: los modulos simbolicos probablemente requieren trust_remote_code, lo que implica ejecutar codigo del autor; revisar antes de desplegar.
- Licencia AFL-3.0: permite uso comercial con condiciones (atribucion, inclusion de la licencia y del codigo fuente de modificaciones); no es tan permisiva como Apache 2.0 y conviene revisar compatibilidad con el producto.
- Sin benchmarks publicados: no hay evidencia cuantitativa de rendimiento frente a alternativas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset OpenThoughts2-1M: https://huggingface.co/datasets/open-thoughts/OpenThoughts2-1M
- Modelos relacionados: https://huggingface.co/reaperdoesntknow/Symbiotic-1B, https://huggingface.co/reaperdoesntknow/Symbiotic-8B, https://huggingface.co/reaperdoesntknow/Symiotic-14B
