# Zihant0513/SlimKV-Qwen2.5-14B-r2

## Resumen

SlimKV-Qwen2.5-14B-r2 es una variante comprimida del modelo Qwen2.5-14B-Instruct de Alibaba, publicada por el usuario Zihant0513 (vinculado al proyecto SlimKV del equipo NTU). El modelo aplica SlimKV, una tecnica de compresion conjunta del KV cache en las dimensiones de token y de feature, con el objetivo de reducir el consumo de memoria durante la inferencia en contextos largos sin reentrenar el modelo base desde cero. En concreto, el sufijo r2 indica una compresion de 2x en la dimension de feature de las representaciones KV de tipo beacon, correspondiente a la variante SlimKV-f2 del paper asociado (arXiv:2610.02953).

El modelo conserva la arquitectura transformer decoder-only de Qwen2.5-14B-Instruct, con 16.330.663.936 parametros reales en safetensors, y anade componentes personalizados (rankes latentes por capa, rama beacon con compresion de bajo rango y atencion en espacio latente sin reconstruccion) que requieren una implementacion de inferencia especifica. No se ha verificado que cargue con Transformers sin modificaciones.

Es relevante para desarrolladores e investigadores que trabajan con despliegues de contextos largos y quieren reducir la huella de memoria del KV cache, pero debe tratarse como un modelo de investigacion: la licencia del codigo SlimKV es distinta de la de los pesos y el ecosistema de herramientas compatible es limitado.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) con compresion SlimKV del KV cache (token + feature) |
| Parametros totales | 16.330.663.936 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-14B-Instruct, no confirmada en la informacion) |
| Tipos de cuantizacion | no disponible (repo solo con safetensors) |
| Idiomas soportados | en |
| Licencia | apache-2.0 (pesos); codigo SlimKV bajo licencia NTU para uso no comercial |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo parte de Qwen2.5-14B-Instruct, un transformer decoder-only con atencion por capas y RoPE, y le incorpora el esquema SlimKV descrito en el paper arXiv:2610.02953. SlimKV comprime simultaneamente la dimension de token y la dimension de feature del KV cache: la compresion por token se configura mediante el intervalo de beacon (factor n en la notacion tnfm) y la compresion por feature es fija por variante (factor m; en este repo m=2). El factor total nominal es el producto de ambos, de modo que combinaciones como t4f2 o t2f4 dan 8x, t8f2 o t4f4 dan 16x, y t16f2 o t8f4 dan 32x. Los rangos latentes por capa se asignan de forma adaptativa bajo un presupuesto global de features (seccion 3.3 del paper).

Tecnicamente, SlimKV aplica compresion de bajo rango a la rama beacon y realiza atencion en espacio latente sobre la memoria beacon durante la decodificacion, sin paso de reconstruccion. La memoria historica comprimida convive con una cola de tokens crudos a dimension completa y con sinks, lo que hace que la reduccion real de memoria sea menor que el factor nominal. La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO especificos para esta variante; se asume que el ajuste se limita a la adaptacion de los componentes de compresion sobre el modelo base.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de Qwen2.5-14B-Instruct.
- Razonamiento y matematicas de nivel medio-alto, segun las capacidades del modelo base.
- Generacion de codigo, sujeta a la degradacion que introduzca la compresion del KV cache.
- Compresion configurable del KV cache en tiempo de inferencia mediante el intervalo de beacon.
- Atencion sobre memoria comprimida en espacio latente sin reconstruccion.
- Soporte de tool calling y function calling: no confirmado para esta variante; el modelo base lo soporta, pero la implementacion SlimKV puede no preservarlo.
- Modo thinking o razonamiento extendido: no disponible.
- Vision o audio: no disponible.
- Capacidades multilingues: limitadas al ingles segun la model card, aunque el modelo base es multilingue.

## Casos de uso

- Investigacion sobre compresion de KV cache: el modelo sirve como banco de pruebas reproducible para medir el impacto de la compresion token-feature en calidad y latencia, comparando contra Qwen2.5-14B-Instruct sin comprimir.
- Despliegue de contextos largos con memoria limitada: en escenarios de resumen de documentos extensos donde el KV cache domina el consumo de VRAM, la compresion 2x en feature reduce la huella respecto al modelo base, a costa de requerir la implementacion SlimKV.
- Evaluacion academica de metodos de atencion eficiente: util para replicar los resultados de la Tabla 2 del paper y estudiar la asignacion adaptativa de rangos latentes por capa.
- Generacion de texto conversacional en ingles en entornos de investigacion: con prompts multi-turno donde se quiere medir la degradacion de calidad al aumentar el factor de compresion por token.
- Prototipado de pipelines de inferencia con vLLM o similar: solo si se integra previamente la implementacion SlimKV, ya que el modelo no carga de forma estandar en Transformers.
- Estudio de la relacion entre compresion y alucinacion: permite analizar si la compresion agresiva del historial incrementa las tasas de alucinacion en tareas de QA de contexto largo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card remite a la Tabla 2 y a las secciones 3.3 y 5.1 del paper arXiv:2610.02953 para las definiciones de compresion, pero no incluye cifras de MMLU, HumanEval, GSM8K ni de calidad de generacion para esta variante concreta.

## Requisitos de hardware

- VRAM estimada para inferencia en precision completa (bf16): aproximadamente 32,7 GB solo para pesos, mas el KV cache comprimido y las activaciones; en la practica supera los 40 GB en GPUs de 48 GB o mas.
- GPU recomendadas: A100 80 GB, H100 80 GB o H200 para inferencia comoda; A6000 48 GB puede ser justo segun la longitud de contexto.
- GPU de consumo: no cabe en RTX 4090 (24 GB) en bf16; requeriria cuantizacion, que no esta disponible en el repo.
- Opciones de despliegue: requiere la implementacion SlimKV del repositorio https://github.com/ntuliuteam/SlimKV; no se ha verificado la carga con Transformers, vLLM, llama.cpp, Ollama ni TGI sin modificaciones.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Compresion KV | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SlimKV-Qwen2.5-14B-r2 | 16,3 B | no disponible | 2x feature + token configurable | apache-2.0 (pesos), NTU no comercial (codigo) | Hugging Face, requiere implementacion propia |
| Qwen2.5-14B-Instruct | 14,7 B | 32.768 tokens (segun modelo base) | ninguna | apache-2.0 | Hugging Face, amplio soporte en vLLM, TGI, llama.cpp |
| Qwen2.5-14B-Instruct-AWQ o GPTQ | 14,7 B | 32.768 tokens | ninguna (solo cuantizacion de pesos) | apache-2.0 | Hugging Face, soporte en vLLM |

## Limitaciones y advertencias

- No se ha verificado la carga con Transformers sin modificaciones; es necesario usar la implementacion SlimKV, lo que limita la portabilidad.
- La licencia Apache 2.0 cubre los pesos, pero el codigo SlimKV se distribuye bajo licencia NTU solo para uso no comercial; el uso comercial combinado requiere revisar ambas licencias.
- El modelo solo declara soporte de ingles en la model card, aunque el base es multilingue; el comportamiento multilingue tras la compresion no esta documentado.
- La compresion del KV cache puede degradar la calidad en tareas de recuperacion de informacion de contexto largo; no hay cifras publicadas para cuantificarlo.
- Riesgo de alucinacion heredado del modelo base, potencialmente amplificado por la compresion del historial.
- Repositorio con muy poca traccion (98 descargas, 1 like) y sin comunidad de soporte; no recomendado para produccion sin validacion propia.
- No hay versiones cuantizadas (GGUF, AWQ, GPTQ) publicadas, lo que impide su uso en GPUs de consumo.
- El modelo base Qwen2.5-14B-Instruct tiene sesgos propios no auditados en esta variante.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Zihant0513/SlimKV-Qwen2.5-14B-r2
- Paper SlimKV: https://arxiv.org/abs/2610.02953
- Repositorio de codigo SlimKV: https://github.com/ntuliuteam/SlimKV
- Coleccion SlimKV en Hugging Face: https://huggingface.co/collections/Zihant0513/slimkv-6ad04fca65b3da5fceae5a21
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-14B-Instruct
