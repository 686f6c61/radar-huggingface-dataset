# reaperdoesntknow/Symbiotic-Beta

## Resumen

Symbiotic-Beta (publicado por el autor como SymLM) es un modelo de lenguaje presentado por reaperdoesntknow / Convergent Intelligence LLC como un "modelo hibrido simbolico-neural". Segun la model card, combina un backbone transformer congelado Qwen2ForCausalLM con una serie de modulos simbolicos propietarios (DTE-HDM, M.A.S.R.M, QwenExoCortex, procesadores liquidos y de memoria) orientados al razonamiento matematico e interpretable. Esta entrenado sobre MetaMathQA (25.000 ejemplos) y, segun los metadatos, tambien referencia OpenThoughts2-1M.

El dato tecnico mas relevante es la discrepancia entre el modelo base declarado (Qwen2.5-0.5B, unos 0,5 mil millones de parametros) y el recuento real de pesos en safetensors, que asciende a 3.569.725.840 parametros. El repositorio ocupa 35,9 GB, un tamano desproporcionado para un modelo de ese orden, lo que sugiere pesos almacenados en alta precision o artefactos adicionales. Conviene tratar estas cifras con cautela antes de cualquier uso en produccion.

Se trata de un checkpoint experimental, sin RLHF ni alineamiento, con licencia AFL-3.0 y solo idioma ingles. Su interes es principalmente de investigacion en interfaces neuro-simbolicas y razonamiento estructurado, no como modelo generalista de proposito general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM congelado) con modulos simbolicos adicionales segun la model card |
| Parametros totales | 3.569.725.840 (recuento real en safetensors); modelo base declarado: Qwen2.5-0.5B |
| Parametros activos | no disponible (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (no se publican GGUF ni variantes cuantizadas) |
| Idiomas soportados | ingles (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors, PyTorch (transformers) |

## Arquitectura y entrenamiento

La model card describe una arquitectura hibrida en la que un backbone Qwen2ForCausalLM congelado se combina con modulos simbolicos: Dynamic Thought Evolution with Helical Encoding and DNA-Inspired Memory (DTE-HDM), Multi-Agent Symbiotic Response Mechanisms (M.A.S.R.M), un QwenExoCortex que proyecta estados ocultos a un espacio de fusion simbolica, y procesadores como ThoughtDynamicsLNN, procesadores liquidos/cristalinos, Graph Reasoning con DNAConv y una ThoughtMemory rotatoria. No se aportan detalles verificables sobre el numero de parametros de estos modulos ni sobre como se integran en el grafo de computo, por lo que la descripcion debe tomarse como declaracion del autor.

El entrenamiento se realizo sobre 25.000 ejemplos de MetaMathQA durante 3 epocas, con learning rate 3e-5, batch total de 1024 (batch 16 x acumulacion 64), optimizador AdamW, scheduler coseno, 500 pasos de warmup y precision mixta con Native AMP. No se menciona RLHF, DPO ni ninguna fase de alineamiento. Las versiones de framework declaradas son Transformers 4.51.3, PyTorch 2.7.0+cu126, Datasets 3.5.0 y Tokenizers 0.21.1.

## Capacidades

- Generacion de texto autoregresiva sobre backbone Qwen2.
- Razonamiento matematico y generacion de pruebas en formato simbolico, ajustado sobre MetaMathQA.
- Respuestas de tipo Q&A estructurado y logica de ecuaciones segun la model card.
- Modulos de memoria a largo plazo y "replay" de pensamiento (DTE-HDM, ThoughtMemory) declarados por el autor.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; la model card menciona "agentes simbolico-neurales" internos, no un protocolo de agentes externo.
- Capacidades multilingues: limitadas al ingles.
- Capacidades especiales (vision, audio, modo thinking): no disponibles.

## Casos de uso

- Investigacion en IA neuro-simbolica: el modelo sirve como banco de pruebas para estudiar modulacion de atencion, memoria replay e interfaces entre representaciones neuronales y simbolicas, que es el uso declarado por el autor.
- Experimentos de razonamiento matematico acotado: para generar borradores de demostraciones o resoluciones de ecuaciones en ingles, siempre con verificacion posterior por un solver o un revisor humano.
- Prototipado de sistemas de cognicion adaptativa: util como "kernel simbolico" en pipelines de investigacion que quieran evaluar mecanismos de memoria y evolucion de pensamiento.
- Aprendizaje en entornos de bajos recursos: el diseno modular con memoria y proyecciones permite, segun el autor, obtener resultados con datasets pequenos (25.000 ejemplos), adecuado para laboratorios con poca capacidad de computo.
- Docencia y divulgacion: ejemplo practico de integracion de modulos simbolicos sobre un transformer pequeno para explicar arquitecturas hibridas.
- Evaluacion comparativa de tecnicas de alineamiento: al no tener RLHF, sirve como linea base para medir el efecto de fases posteriores de alineamiento en modelos pequenos.

## Benchmarks y rendimiento

El model-index declara un unico entry ("SymLM") sin resultados. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable. El recuento de 3,57 mil millones de parametros en FP16 implicaria del orden de 7 GB solo en pesos, pero el modelo base declarado es de 0,5 mil millones, por lo que la cifra real depende de la configuracion efectiva de los modulos simbolicos.
- GPU recomendadas: no disponibles; por el orden de magnitud, una GPU con 16 GB o mas (RTX 4090, A100 40 GB, H100) cubriria cualquier escenario razonable, pero no hay datos oficiales.
- Cabe en GPU de consumo: probablemente si en tarjetas de 8-16 GB si los pesos se cargan en FP16 y el total efectivo es el declarado; no confirmado.
- Opciones de despliegue: transformers (libreria declarada); no se publican pesos GGUF, por lo que llama.cpp u Ollama requeririan conversion propia. vLLM y TGI no estan confirmados para esta arquitectura con modulos personalizados.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| Symbiotic-Beta (SymLM) | 3,57 B declarados (base Qwen2.5-0.5B) | no disponible | AFL-3.0 | Hugging Face, transformers | Experimental, sin benchmarks |
| Qwen2.5-0.5B (base) | 0,49 B | 32.768 tokens (segun Qwen) | Apache 2.0 | Hugging Face, amplia cuantizacion | Modelo base generalista, alineado |
| Qwen2.5-1.5B | 1,54 B | 32.768 tokens (segun Qwen) | Apache 2.0 | Hugging Face, GGUF, vLLM | Alternativa generalista de tamano cercano |
| MetaMath-7B (alternativa especializada en matematicas) | 7 B | 4.096 tokens (tipico en la familia) | Apache 2.0 | Hugging Face | Especializado en MetaMathQA, con benchmarks publicados |

La comparacion con Qwen2.5 y MetaMath se basa en caracteristicas publicas de esos modelos; no hay datos de rendimiento de Symbiotic-Beta que permitan una comparacion cuantitativa.

## Limitaciones y advertencias

- Entrenamiento limitado: solo 25.000 ejemplos de MetaMathQA, segun el propio autor, insuficiente para generalizacion amplia.
- Sin RLHF ni alineamiento: los outputs no estan ajustados para seguridad ni para seguir instrucciones, y pueden alucinar.
- Fluidez no implica correccion: el autor advierte que la fluidez simbolica no garantiza pruebas matematicamente validas; se recomienda verificacion externa.
- No optimizado para generacion abierta: prioriza logica y estructura sobre profundidad conversacional.
- Solo ingles: sin soporte multilingue declarado.
- Discrepancia de parametros: el recuento real (3,57 B) no cuadra con el modelo base declarado (0,5 B); conviene auditar los pesos antes de usarlos.
- Licencia AFL-3.0: permite uso comercial con condiciones (atribucion y reciprocidad de licencia en obras derivadas); revisar los terminos antes de integrar en productos.
- Estado experimental: checkpoint en fase beta, sin benchmarks publicados ni validacion independiente.
- Repositorio de 35,9 GB: descarga y almacenamiento costosos para el tamano efectivo del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset OpenThoughts2-1M: https://huggingface.co/datasets/open-thoughts/OpenThoughts2-1M
- Modelos relacionados citados: https://huggingface.co/reaperdoesntknow/Symbiotic-1B, https://huggingface.co/reaperdoesntknow/Symbiotic-8B, https://huggingface.co/reaperdoesntknow/Symiotic-14B
- Paper o blog tecnico: no disponible
