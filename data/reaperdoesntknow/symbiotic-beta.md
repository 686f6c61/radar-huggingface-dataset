# reaperdoesntknow/Symbiotic-Beta

## Resumen

Symbiotic-Beta (SymLM) es un ajuste fino experimental del modelo Qwen2.5-0.5B desarrollado por el usuario reaperdoesntknow (Convergent Intelligence LLC: Research Division) que se presenta como un modelo híbrido simbolico-neural. La propuesta combina el backbone congelado de Qwen2ForCausalLM con modulos simbolicos propietarios denominados DTE-HDM (Dynamic Thought Evolution with Helical Encoding and DNA-Inspired Memory), M.A.S.R.M (Multi-Agent Symbiotic Response Mechanisms) y QwenExoCortex, orientados a razonamiento interpretable y memoria estructurada.

El modelo se ha entrenado sobre 25.000 ejemplos de MetaMathQA con el objetivo de reforzar razonamiento matematico y generacion de demostraciones simbolicas. La ficha del autor incluye referencias a un marco teorico propio (Analytic Foundations Theorem) y a una arquitectura de "procesadores simbolicos" (ThoughtDynamicsLNN, DNAConv, ThoughtMemory rodante) cuya implementacion concreta no se detalla en la model card.

Su relevancia es limitada pero interesante como caso de estudio de investigacion neuro-simbolica en modelos pequenos. Conviene senalar que los metadatos del Hub indican 3.569.725.840 parametros de pesos completos (muy por encima de los 0,5B del modelo base declarado), lo que sugiere que el repositorio incluye modulos adicionales no descritos con precision o que existe una discrepancia entre la model card y el contenido real del checkpoint.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2ForCausalLM) congelado + modulos simbolicos propietarios (DTE-HDM, M.A.S.R.M, QwenExoCortex) |
| Parametros totales | 3.569.725.840 (segun metadatos del Hub); modelo base declarado: Qwen2.5-0.5B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (solo safetensors en el repo) |
| Idiomas soportados | Ingles (en) |
| Licencia | AFL-3.0 (Academic Free License 3.0) |
| Formato de pesos | safetensors |
| Tamano del repositorio | 35,9 GB |
| Libreria | transformers 4.51.3 |
| Pipeline | text-generation |

## Arquitectura y entrenamiento

El backbone es Qwen2ForCausalLM (Qwen2.5-0.5B) mantenido congelado, sobre el que el autor anade un conjunto de modulos simbolicos. Segun la model card, estos incluyen DTE-HDM para memoria de largo plazo con codificacion helicoidal inspirada en ADN, M.A.S.R.M para coordinacion de agentes simbolico-neurales mediante atencion con compuertas, QwenExoCortex para proyectar estados ocultos al espacio de fusion simbolica, y procesadores como ThoughtDynamicsLNN, DNAConv y un ThoughtMemory rodante. No se proporcionan detalles de implementacion (dimensiones, numero de capas, coste computacional) ni codigo que permita verificar como se integran estas piezas en el forward pass.

El ajuste fino se realizo sobre 25.000 ejemplos de MetaMathQA. Los hiperparametros declarados son: learning rate 3e-5, train batch size 16, eval batch size 16, gradient accumulation 64 (batch total 1024), optimizador AdamW (betas 0.9/0.999, epsilon 1e-8), scheduler coseno con 500 pasos de warmup, 3 epocas y precision mixta Native AMP. No se menciona RLHF, DPO ni tecnicas de alineacion. El autor tambien referencia OpenThoughts2-1M como dataset, aunque no detalla su uso (posiblemente para datos de razonamiento). El entrenamiento se declara en fase experimental.

## Capacidades

- Generacion de texto en ingles con enfasis en razonamiento matematico y simbolico.
- Resolucion de preguntas y problemas estilo MetaMathQA (ecuaciones, logica estructurada, Q&A simbolico).
- Generacion de "demostraciones" y cadenas de razonamiento estructuradas, aunque sin garantia de correccion formal.
- Capacidades de introspeccion simbolica y memoria de contexto segun la propuesta del autor (no verificable sin codigo).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: declarado a nivel conceptual (M.A.S.R.M), sin evidencia empirica en la informacion disponible.
- Capacidades multilingues: limitadas al ingles.
- Modo thinking explicito: no disponible.
- Vision, audio u otras modalidades: no disponibles.

## Casos de uso

- Investigacion en IA neuro-simbolica: el modelo sirve como banco de pruebas para estudiar la integracion de modulos simbolicos (memoria helicoidal, atencion con compuertas) sobre un backbone transformer pequeno y congelado. Es adecuado porque el autor expone la arquitectura conceptual y permite reproducir el ajuste fino sobre MetaMathQA.
- Experimentos academicos de razonamiento matematico de baja escala: util para comparar estrategias de fine-tuning sobre Qwen2.5-0.5B con 25.000 ejemplos de MetaMathQA, midiendo si los modulos adicionales aportan mejora frente al backbone sin modificar.
- Generacion de explicaciones matematicas en entornos educativos controlados: el modelo puede producir soluciones paso a paso en ingles para problemas de algebra o aritmetica, siempre que un verificador externo valide el resultado, dado que el autor advierte que la fluidez no implica correccion.
- Prototipado de agentes reflexivos: la propuesta de M.A.S.R.M y ThoughtMemory rodante puede servir como base para prototipos de agentes con memoria persistente, aunque requiere implementar el codigo de los modulos (no incluido en la informacion disponible).
- Fine-tuning posterior sobre dominios matematicos especificos: al partir de un backbone pequeno (0,5B) y con licencia AFL-3.0, es viable reentrenar sobre datasets propios de menor tamano en una unica GPU consumer.
- Estudio de la brecha entre model card y checkpoint: util como caso practico para auditar repositorios de Hugging Face donde los metadatos de parametros (3,57B) no coinciden con el modelo base declarado (0,5B), ejercicio relevante para investigadores que evaluan modelos de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El model-index del autor declara una entrada "SymLM" con la lista de resultados vacia (`"results": []`), por lo que no existen metricas verificables de MMLU, GSM8K, HumanEval ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma fiable, porque los metadatos del Hub indican 3,57B parametros (lo que implicaria ~7 GB en fp16 y ~3,5-4 GB en cuantizacion 4-bit), mientras que la model card declara Qwen2.5-0.5B como base (~1 GB en fp16). El tamano del repositorio (35,9 GB) sugiere la presencia de multiples checkpoints o modulos adicionales.
- GPU recomendadas: para el escenario de 0,5B, cualquier GPU consumer moderna (RTX 3060 12 GB, RTX 4070, RTX 4090) es suficiente. Para el escenario de 3,57B, se recomienda RTX 4090 (24 GB) o A100/H100 para entrenamiento o inferencia en fp16 con contexto largo.
- Cabe en GPU consumer: si, en ambos escenarios, siempre que se use cuantizacion 4-bit u 8-bit para el caso de 3,57B.
- Opciones de despliegue: transformers (libreria declarada). No hay pesos GGUF publicados, por lo que llama.cpp y Ollama requeririan conversion manual. vLLM y TGI no estan verificados para esta arquitectura personalizada.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Enfoque | Disponibilidad |
|---|---|---|---|---|---|
| Symbiotic-Beta (SymLM) | 0,5B base / 3,57B en metadatos | No disponible | AFL-3.0 | Neuro-simbolico + MetaMathQA | Hugging Face, 2.284 descargas |
| Qwen2.5-0.5B (base) | 0,49B | 32.768 tokens | Apache 2.0 | Transformer decoder estandar | Hugging Face, ampliamente usado |
| Qwen2.5-Math-1.5B | 1,5B | 4.096 tokens | Apache 2.0 | Razonamiento matematico (CoT, tool-integrated) | Hugging Face, benchmarks publicados |
| DeepSeek-R1-Distill-Qwen-1.5B | 1,5B | 131.072 tokens | MIT | Razonamiento destilado con modo thinking | Hugging Face, benchmarks publicados |

Frente a Qwen2.5-0.5B, Symbiotic-Beta anade modulos simbolicos y fine-tuning en MetaMathQA, pero carece de benchmarks publicados que demuestren mejora. Frente a Qwen2.5-Math-1.5B y DeepSeek-R1-Distill-Qwen-1.5B, modelos especializados en matematicas con evaluaciones verificables, Symbiotic-Beta no ofrece resultados comparables y su licencia AFL-3.0 es mas restrictiva que Apache 2.0 o MIT.

## Limitaciones y advertencias

- Escala de entrenamiento limitada: solo 25.000 ejemplos de MetaMathQA, insuficiente para generalizacion amplia segun el propio autor.
- Sin RLHF ni alineacion: los outputs no estan ajustados para seguridad ni para seguir instrucciones, con riesgo alto de alucinacion.
- Fluidez no implica correccion: el autor advierte explicitamente que las demostraciones generadas pueden ser matematicamente invalidas; se recomienda verificacion externa.
- No optimizado para generacion open-domain: prioriza logica y estructura sobre profundidad conversacional.
- Discrepancia de parametros: los metadatos del Hub (3.569.725.840) no coinciden con el modelo base declarado (Qwen2.5-0.5B), lo que impide estimar con precision los requisitos de hardware.
- Idiomas: solo ingles.
- Licencia AFL-3.0: permite uso comercial con condiciones (atribucion, inclusion de la licencia), pero es menos permisiva que Apache 2.0 o MIT; conviene revisar los terminos antes de uso en produccion.
- Modulos simbolicos sin codigo publico: la model card describe DTE-HDM, M.A.S.R.M, QwenExoCortex y procesadores asociados, pero no se proporciona implementacion verificable; el modelo puede comportarse en la practica como un simple fine-tuning de Qwen2.5-0.5B.
- Fase experimental: el propio autor declara el checkpoint como experimental, no apto para produccion.
- Repositorio de gran tamano (35,9 GB) para un modelo declarado de 0,5B, lo que sugiere checkpoints redundantes o artefactos no documentados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/Symbiotic-Beta
- Perfil del autor (Convergent Intelligence LLC: Research Division): https://huggingface.co/reaperdoesntknow
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-0.5B
- Dataset MetaMathQA: https://huggingface.co/datasets/meta-math/MetaMathQA
- Dataset OpenThoughts2-1M: https://huggingface.co/datasets/open-thoughts/OpenThoughts2-1M
- Modelos relacionados del autor: https://huggingface.co/reaperdoesntknow/Symbiotic-1B, https://huggingface.co/reaperdoesntknow/Symbiotic-8B, https://huggingface.co/reaperdoesntknow/Symiotic-14B
