# reaperdoesntknow/Symbiotic-Beta

## Resumen

Symbiotic-Beta (publicado internamente como SymLM) es un modelo de lenguaje experimental desarrollado por reaperdoesntknow, bajo el sello de Convergent Intelligence LLC: Research Division. Se presenta como un modelo híbrido simbolico-neural que combina un backbone transformer congelado de Qwen2.5-0.5B con una serie de modulos simbolicos propios orientados al razonamiento interpretable y a la memoria de largo plazo. El objetivo declarado es fusionar la generacion neuronal a nivel de token con mecanismos de introspeccion simbolica y evolucion del pensamiento.

El modelo parte de Qwen/Qwen2.5-0.5B y se ajusta sobre MetaMathQA (25.000 ejemplos) y OpenThoughts2-1M, con especial enfasis en razonamiento matematico y generacion de pruebas. Aunque el checkpoint base tiene 0,5B parametros, el repositorio en safetensors declara 3.569.725.840 parametros totales, lo que sugiere que los modulos simbolicos anadidos (proyecciones, memorias y procesadores) incrementan sustancialmente el numero de pesos respecto al backbone original.

Es relevante ahora como ejemplo de investigacion en IA neuro-simbolica de codigo abierto, pero conviene tratarlo como un artefacto experimental: el propio autor lo describe como una fase temprana, sin RLHF ni alineamiento, y con datos de entrenamiento limitados. Su licencia AFL-3.0 permite uso comercial con obligaciones de atribucion y reciprocidad, lo que lo hace apto para exploracion pero no para produccion sin validacion exhaustiva.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2ForCausalLM) congelado + modulos simbolicos (DTE-HDM, M.A.S.R.M, QwenExoCortex, procesadores simbolicos) |
| Parametros totales | 3.569.725.840 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (heredada de Qwen2.5-0.5B, no confirmada en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors; no hay GGUF oficial) |
| Idiomas soportados | en (ingles) |
| Licencia | afl-3.0 |
| Formato de pesos | safetensors (transformers) |
| Tamano del repositorio | 35,9 GB |
| Modelo base | Qwen/Qwen2.5-0.5B |
| Datasets de entrenamiento | meta-math/MetaMathQA, open-thoughts/OpenThoughts2-1M |
| Version de transformers | 4.51.3 |
| Version de PyTorch | 2.7.0+cu126 |

## Arquitectura y entrenamiento

La arquitectura parte de un backbone Qwen2ForCausalLM congelado (Qwen2.5-0.5B) sobre el que se anaden varios modulos simbolicos: DTE-HDM (Dynamic Thought Evolution with Helical Encoding and DNA-Inspired Memory), que codifica contexto en capas espirales para dar continuidad al pensamiento; M.A.S.R.M (Multi-Agent Symbiotic Response Mechanisms), que coordina agentes simbolicos y neuronales mediante atencion con compuertas y capas de respuesta adaptativa; QwenExoCortex, que proyecta los estados ocultos del backbone a un espacio de fusion simbolica; y procesadores como ThoughtDynamicsLNN, procesadores Liquid/Crystalline, Graph Reasoning con DNAConv y una ThoughtMemory rotatoria. La model card menciona como fundamento teorico el Analytic Foundations Theorem (AFT), una formulacion basada en teoria de la medida que sustituye derivadas puntuales por convergencia integral sobre conjuntos evanescentes.

El entrenamiento se realizo sobre 25.000 ejemplos de MetaMathQA (y, segun los tags, tambien sobre OpenThoughts2-1M) con los siguientes hiperparametros: learning rate 3e-5, batch total 1024 (batch 16 x acumulacion 64), optimizador AdamW con betas (0,9; 0,999) y epsilon 1e-8, scheduler coseno con 500 pasos de warmup, 3 epocas y precision mixta nativa AMP. No se reporta RLHF, DPO ni ninguna fase de alineamiento. El autor describe el checkpoint como experimental y no detalla el numero total de tokens procesados ni la composicion exacta del dataset final.

## Capacidades

- Generacion de texto autoregresiva en ingles sobre el backbone Qwen2.5-0.5B.
- Razonamiento matematico y generacion de pruebas, con ajuste especifico sobre MetaMathQA.
- Preguntas y respuestas de tipo simbolico y logica de ecuaciones.
- Razonamiento estructurado por pasos, apoyado en los modulos de memoria y evolucion del pensamiento.
- Investigacion en IA neuro-simbolica: modulacion de atencion, replay de memoria e interfaces neural-simbolicas.
- Adaptacion a bajo recurso gracias al diseno modular de memoria y proyecciones.
- Uso como nucleo simbolico para agentes reflexivos y pipelines de evolucion de conocimiento.
- Soporte de tool calling / function calling: no disponible (no se documenta).
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking explicito con etiquetas think: no documentado.
- Capacidades multilingues: limitadas al ingles segun la model card.

## Casos de uso

- Razonamiento matematico asistido: el ajuste sobre MetaMathQA permite resolver problemas aritmeticos y algebraicos paso a paso, util como borrador de soluciones que un humano o un verificador formal revisa despues.
- Generacion de pruebas formales como punto de partida: el modelo produce estructuras de prueba y logica de ecuaciones que sirven de esqueleto para su validacion en asistentes de demostracion.
- Investigacion en interfaces neuro-simbolicas: los modulos QwenExoCortex y ThoughtMemory permiten estudiar como se proyectan estados ocultos a un espacio simbolico y como afecta al replay de memoria.
- Prototipado de agentes reflexivos: M.A.S.R.M puede emplearse como banco de pruebas para coordinacion de agentes con feedback con compuertas en entornos de laboratorio.
- Experimentos de memoria de largo plazo: DTE-HDM ofrece una implementacion concreta de codificacion helicoidal del contexto para estudiar continuidad del pensamiento entre turnos.
- Educacion y divulgacion: sirve para demostrar de forma tangible las diferencias entre fluidez linguistica y correccion matematica en modelos pequenos.
- Base para fine-tuning academico: al ser un checkpoint pequeno y con licencia AFL-3.0, puede reutilizarse como punto de partida en proyectos de investigacion con requisitos de atribucion.

## Benchmarks y rendimiento

La model card declara un model-index con el nombre SymLM pero sin resultados asociados. No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio pesa 35,9 GB en safetensors, lo que implica que los pesos completos en fp32 no caben en GPUs de consumo. En fp16 serian aproximadamente 7,1 GB teoricos, pero el desajuste entre el tamano del repo y los 3,57B parametros sugiere pesos almacenados en mayor precision o duplicados.
- GPU recomendadas: A100 40 GB o H100 para cargar el checkpoint completo sin cuantizar; RTX 4090 (24 GB) podria alojarlo si se convierte a fp16 y se eliminan pesos redundantes.
- GPU de consumo: incierto. No hay versiones GGUF oficiales, por lo que llama.cpp u Ollama requeririan conversion manual y verificacion de que los modulos simbolicos son compatibles.
- Opciones de despliegue: transformers 4.51.3 con PyTorch 2.7.0; vLLM y TGI no estan confirmados para esta arquitectura modificada; llama.cpp no soportado de forma nativa.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Symbiotic-Beta | 3,57B (declarados) | no disponible | Neuro-simbolico sobre Qwen2.5-0.5B | AFL-3.0 | Hugging Face |
| Qwen2.5-0.5B (base) | 0,5B | 32.768 tokens (segun Qwen) | Transformer denso | Apache-2.0 | Hugging Face, ampliamente soportado |
| Qwen2.5-Math-1.5B | 1,5B | 4.096 tokens | Razonamiento matematico | Apache-2.0 | Hugging Face |
| Symbiotic-1B (mismo autor) | no disponible | no disponible | Neuro-simbolico | AFL-3.0 | Hugging Face (4 descargas) |

La comparacion directa con Qwen2.5-Math es la mas relevante por tarea: aquel esta entrenado a mayor escala y con soporte de ecosistema, mientras que Symbiotic-Beta apuesta por modulos simbolicos experimentales con solo 25.000 ejemplos de ajuste. Frente a su propio backbone, Symbiotic-Beta multiplica por siete el numero de parametros declarados a costa de perder compatibilidad con herramientas estandar.

## Limitaciones y advertencias

- Escala de entrenamiento limitada: solo 25.000 ejemplos de MetaMathQA, lo que restringe la generalizacion mas alla de la forma simbolica.
- Sin RLHF ni alineamiento: las salidas no estan ajustadas para seguridad ni para seguir instrucciones, y pueden alucinar con facilidad.
- Fluidez no implica correccion: el modelo puede producir pruebas matematicamente invalidas con apariencia formal; se recomienda verificacion externa.
- No optimizado para generacion abierta: prioriza logica y estructura sobre profundidad conversacional.
- Solo ingles: no hay soporte multilingue declarado.
- Contexto no confirmado: la model card no especifica la ventana de contexto efectiva tras la modificacion.
- Incompatibilidad potencial con tooling estandar: los modulos simbolicos anadidos pueden requerir codigo personalizado no incluido en el repositorio.
- Licencia AFL-3.0: permite uso comercial pero exige atribucion, inclusion del aviso de licencia y reciprocidad sobre modificaciones; conviene revisar las obligaciones antes de desplegar.
- Estado experimental: el propio autor lo etiqueta como fase temprana, sin garantias de estabilidad ni mantenimiento.
- Datos de parametros inconsistentes: el repo declara 3,57B parametros pero el backbone es de 0,5B, lo que dificulta estimar requisitos reales de memoria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset OpenThoughts2-1M: https://huggingface.co/datasets/open-thoughts/OpenThoughts2-1M
- Modelos relacionados del autor: https://huggingface.co/reaperdoesntknow/Symbiotic-1B, https://huggingface.co/reaperdoesntknow/Symbiotic-8B, https://huggingface.co/reaperdoesntknow/Symiotic-14B
