# Penn-GMLR/NF-CoT

## Resumen

NF-CoT (Latent Reasoning with Normalizing Flows) es una familia de checkpoints de investigacion publicada por Penn-GMLR que propone un metodo alternativo de razonamiento para modelos de lenguaje: en lugar de generar cadenas de pensamiento en tokens discretos, el modelo razona en un espacio latente continuo mediante un normalizing flow autorregresivo que opera dentro del propio flujo causal del LLM. El flow muestrea los "pensamientos" latentes de izquierda a derecha en una sola pasada, con verosimilitud exacta, y el mismo LLM decodifica la respuesta condicionada por esos latentes.

El repositorio incluye cuatro variantes: `code-8b` (SFT en dos etapas sobre el subconjunto de Python de Ling-Coder-SFT, sobre Qwen3-8B-Base), `code-8b-rl` (el anterior tras GRPO con recompensas de tests unitarios, 150 pasos sobre KodCode + AceCode), `math-7b` (entrenado sobre las filas NuminaMath-CoT de R1-Distill-SFT, sobre DeepSeek-R1-Distill-Qwen-7B) y `math-vae` (encoder VAE y cabezas latentes afinadas de Qwen3-4B-Base, solo necesarias para entrenamiento).

Es relevante porque explora una linea de investigacion activa —razonamiento latente frente a CoT explicita— con una formulacion probabilistica concreta (normalizing flow con likelihood exacta) y publica checkpoints reproducibles para codigo y matematicas. El tamano del repositorio es de 59,9 GB, con pesos en bf16 en formato safetensors.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LLM transformer (backbone Qwen3-8B-Base / DeepSeek-R1-Distill-Qwen-7B) con normalizing flow autorregresivo para latentes y cabezas VAE |
| Parametros totales | No disponible de forma explicita; backbone de 8B (`code-8b`, `code-8b-rl`) y 7B (`math-7b`), mas bloques del flow y cabezas latentes |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos publicados en bf16) |
| Idiomas soportados | No disponibles |
| Licencia | No disponible |
| Formato de pesos | safetensors (bf16) + config.yaml |
| Dimension de latentes | 64 x 2560 (code-8b, code-8b-rl); 96 x 2560 (math-7b, math-vae) |
| Modelo base | Qwen/Qwen3-8B-Base; deepseek-ai/DeepSeek-R1-Distill-Qwen-7B |

## Arquitectura y entrenamiento

NF-CoT sustituye la generacion de tokens de razonamiento por un normalizing flow autorregresivo que se ejecuta dentro del flujo causal del propio LLM. El flow muestrea una secuencia de latentes continuos de izquierda a derecha en una unica pasada y con verosimilitud exacta; despues, el mismo backbone decodifica la respuesta final condicionada por esos latentes. El modelo almacena en cada carpeta `model.safetensors` con el backbone, los bloques del flow, la cabeza de salida del flow y las cabezas latentes del VAE, junto con un `config.yaml`.

El entrenamiento varia por variante. `code-8b` parte de Qwen3-8B-Base y aplica SFT en dos etapas sobre el subconjunto de Python de Ling-Coder-SFT, con 64 latentes de dimension 2560. `code-8b-rl` continua desde `code-8b` con GRPO usando recompensas de tests unitarios durante 150 pasos sobre KodCode y AceCode. `math-7b` parte de DeepSeek-R1-Distill-Qwen-7B y se entrena sobre las filas NuminaMath-CoT de R1-Distill-SFT, con 96 latentes de dimension 2560. `math-vae` contiene el encoder VAE y las cabezas latentes afinadas a partir de Qwen3-4B-Base, necesarias solo para entrenamiento; el encoder VAE de codigo es el Qwen3-4B-Base preentrenado y no se almacena. No se detallan en la informacion disponible el numero total de tokens de entrenamiento ni la composicion completa de los datasets.

## Capacidades

- Generacion de texto condicionada por razonamiento latente continuo (normalizing flow autorregresivo con verosimilitud exacta).
- Generacion de codigo: evaluada en HumanEval(+), MBPP(+) y LiveCodeBench v6.
- Razonamiento matematico: evaluada en AIME24/25, AMC23, MATH500, Minerva y OlympiadBench.
- Razonamiento en multiples pasos mediante latentes muestreados en una sola pasada, sin emitir tokens de CoT discretos.
- Aprendizaje por refuerzo con recompensas verificables (GRPO con tests unitarios) en la variante `code-8b-rl`.
- No se documenta soporte de tool calling, function calling, vision, audio ni modo thinking explicito en la informacion disponible.

## Casos de uso

- Generacion de codigo asistida en pipelines de evaluacion: los checkpoints `code-8b` y `code-8b-rl` estan orientados a resolver problemas de programacion tipo HumanEval, MBPP y LiveCodeBench v6, utiles para comparar razonamiento latente frente a CoT explicita en tareas de sintesis de codigo.
- Investigacion en razonamiento latente: el modelo permite estudiar si el muestreo de latentes continuos con likelihood exacta mejora la eficiencia o la calidad frente a cadenas de pensamiento en tokens, usando los scripts de evaluacion incluidos.
- Refinamiento con RL verificable: `code-8b-rl` sirve como referencia para experimentos de GRPO con recompensas de tests unitarios sobre KodCode y AceCode, replicables con el codigo del proyecto.
- Evaluacion matematica de referencia: `math-7b` permite reproducir resultados en AIME24/25, AMC23, MATH500, Minerva y OlympiadBench con pass@1 promediado sobre 16 muestras.
- Entrenamiento de nuevas variantes: `math-vae` proporciona el encoder VAE y las cabezas latentes afinadas necesarias para entrenar modelos NF-CoT en el dominio matematico.
- Analisis de eficiencia de inferencia: al muestrear los latentes en una sola pasada, el modelo es adecuado para estudiar el coste computacional del razonamiento latente frente a la generacion de CoT token a token.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona los conjuntos de evaluacion previstos (HumanEval(+), MBPP(+), LiveCodeBench v6 para codigo; AIME24/25, AMC23, MATH500, Minerva y OlympiadBench para matematicas, con pass@1 promediado sobre 16 muestras), pero no incluye cifras de resultados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita. Como referencia, un backbone de 7B-8B en bf16 requiere del orden de 16 GB solo para pesos, mas los bloques del flow y las cabezas latentes; el repositorio completo ocupa 59,9 GB, aunque solo se descarga la carpeta del checkpoint elegido.
- GPU recomendadas: no disponibles en la informacion proporcionada. Por tamano de backbone, cabria esperar GPU de datacenter (A100, H100) o consumer de gama alta (RTX 4090) para bf16, pero no hay datos confirmados.
- Compatibilidad con GPU consumer: no confirmada; depende de la implementacion del flow y del VAE, que no se detalla.
- Opciones de despliegue: el proyecto requiere instalar el codigo NF-CoT (`pip install -e .` en el repositorio de codigo) y cargar el checkpoint con `nfcot.checkpoint.load_model`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque de razonamiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NF-CoT `code-8b` / `code-8b-rl` | Backbone 8B + flow | No disponible | Latentes continuos via normalizing flow | No disponible | Hugging Face (Penn-GMLR/NF-CoT) |
| NF-CoT `math-7b` | Backbone 7B + flow | No disponible | Latentes continuos via normalizing flow | No disponible | Hugging Face (Penn-GMLR/NF-CoT) |
| Qwen3-8B-Base | 8B | No disponible en esta ficha | CoT estandar en tokens | No disponible en esta ficha | Hugging Face (Qwen) |
| DeepSeek-R1-Distill-Qwen-7B | 7B | No disponible en esta ficha | CoT destilada de R1 | No disponible en esta ficha | Hugging Face (deepseek-ai) |

La comparativa se limita a los modelos base declarados, ya que no se dispone de resultados de benchmarks ni de especificaciones completas de los alternativos en la informacion proporcionada.

## Limitaciones y advertencias

- Licencia no disponible: no se puede confirmar si el uso comercial esta permitido; conviene contactar con los autores antes de cualquier despliegue en produccion.
- Idiomas soportados no disponibles: no hay garantia de comportamiento multilingue fuera de los dominios de entrenamiento (codigo Python y matematicas).
- Longitud de contexto no disponible: no se puede planificar el uso en tareas de contexto largo.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser checkpoints de investigacion sin datos de benchmarks publicados, el comportamiento en dominios abiertos es incierto.
- Dependencia de codigo externo: la inferencia requiere instalar el repositorio NF-CoT y usar `load_model`; no hay integracion documentada con servidores de inferencia estandar.
- Checkpoints de investigacion con 0 descargas y 0 likes en el momento de la consulta: no hay evidencia de uso en produccion ni de mantenimiento continuado.
- El checkpoint `math-vae` solo es necesario para entrenamiento; no debe usarse como modelo de generacion.
- No se documentan sesgos conocidos ni evaluaciones de seguridad en la informacion disponible.

## Enlaces

- Hugging Face: https://huggingface.co/Penn-GMLR/NF-CoT
- Paper (arXiv): https://arxiv.org/abs/2606.06447
- Repositorio de codigo: no disponible en la informacion proporcionada (la model card indica `pip install -e .` en el repositorio de codigo, sin enlace)
- Modelo base (code): https://huggingface.co/Qwen/Qwen3-8B-Base
- Modelo base (math): https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-7B
