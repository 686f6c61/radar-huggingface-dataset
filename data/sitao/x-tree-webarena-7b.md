# sitao/X-Tree-WebArena-7B

## Resumen

X-Tree-WebArena-7B es un modelo de lenguaje especializado en agentes web, desarrollado por Sitao Cheng y colaboradores en el marco del paper de ICLR 2027 "X-Tree: Tokenizing Reusable Experience for Efficient Agent Generalization". Se trata de un fine-tuning de Qwen/Qwen2.5-7B-Instruct orientado a la resolucion de tareas en WebArena, un benchmark de entornos web simulados con 694 tareas. El modelo incorpora una metodologia de entrenamiento que mina rutinas recurrentes de trayectorias de agentes en un arbol de habilidades reutilizables, sin llamadas a LLM adicionales, y usa ese arbol para guiar el aprendizaje por refuerzo offline.

El modelo resuelve el problema de la generalizacion eficiente en agentes web: en lugar de entrenar exclusivamente con trayectorias completas, descompone la experiencia en nodos de habilidad reutilizables (niveles 1-3) extraidos de 7.974 trayectorias exitosas de Go-Browse. Cada nodo actua como instancia de RL offline con GRPO, donde el modelo recibe el prefijo dorado y debe producir las acciones del nodo, con una recompensa que combina coincidencia de pasos y un bonus de finalizacion creciente con la profundidad.

Es relevante porque propone una receta concreta de RL offline (GRPO sobre nodos de arbol) aplicada a un modelo de 7,6 mil millones de parametros con licencia Apache 2.0, publicada junto con codigo, dataset y evaluacion reproducible sobre el benchmark WebArena.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Qwen2), fine-tuning de Qwen/Qwen2.5-7B-Instruct |
| Parametros totales | 7.615.616.512 |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (pesos en safetensors; cuantizaciones GGUF/AWQ no publicadas por el autor) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen2.5-7B-Instruct, un transformer denso de 7,6 mil millones de parametros. El entrenamiento consta de dos fases: primero un SFT sobre aproximadamente 4.000 trayectorias, y despues un RL offline con GRPO sobre los nodos del arbol X-Tree (niveles 1 a 3) minados a partir de 7.974 trayectorias exitosas de Go-Browse. En cada instancia de RL, el modelo observa el prefijo dorado y debe generar las acciones correspondientes al nodo; la recompensa puntua la coincidencia de pasos y anade un bonus de finalizacion que crece con la profundidad del nodo. La mineria del arbol de habilidades reutilizables se realiza sin llamadas a LLM, lo que reduce el coste computacional del pipeline de datos. El pipeline completo, incluida la receta de entrenamiento, esta disponible en el directorio `webarena/` del repositorio de codigo.

## Capacidades

- Generacion de texto en ingles con foco en tareas de agente web.
- Ejecucion de tareas multi-paso en entornos WebArena mediante el Go-Browse SolverAgent.
- Razonamiento secuencial orientado a acciones (prediccion de acciones a partir de prefijos de trayectoria).
- Capacidad de generalizacion a partir de habilidades reutilizables destiladas en el arbol X-Tree.
- Integracion con transformers y text-generation-inference (endpoints compatibles).
- No se documentan capacidades de vision, audio, tool calling generico ni modo de razonamiento explicito (etiquetas think).

## Casos de uso

- Automatizacion de tareas web en entornos simulados: el modelo puede ejecutar las 694 tareas de WebArena a traves del SolverAgent de Go-Browse, evaluando su rendimiento con el script `webarena/eval/run_eval.sh`.
- Investigacion en RL offline para agentes: sirve como referencia reproducible para estudiar GRPO sobre nodos de habilidad y comparar con entrenamiento sobre trayectorias completas.
- Generacion de datos de entrenamiento para agentes: el arbol X-Tree asociado (dataset `sitao/X-Tree`) permite derivar instancias de RL y prefijos dorados para otros modelos.
- Fine-tuning adicional sobre dominios web especificos: al estar bajo Apache 2.0 y sobre Qwen2.5-7B-Instruct, puede adaptarse a nuevos entornos con SFT sobre trayectorias propias.
- Evaluacion de pipelines de agentes: util como baseline de agente web en benchmarks academicos y para validar infraestructura de evaluacion (sitios WebArena levantados).
- Despliegue en entornos de investigacion con recursos moderados: al ser un modelo de 7,6B, es viable en una unica GPU consumer de gama alta con cuantizacion, aunque el autor no publica pesos cuantizados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona la evaluacion sobre las 694 tareas de WebArena con el Go-Browse SolverAgent y el script `webarena/eval/run_eval.sh`, pero no incluye cifras de rendimiento.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16/FP16: aproximadamente 15-16 GB para pesos, mas overhead de activaciones y KV cache (el repo pesa 15,2 GB en safetensors).
- VRAM estimada con cuantizacion de 8 bits: aproximadamente 8-9 GB; con 4 bits: aproximadamente 5-6 GB (estimaciones generales para un modelo de 7,6B; el autor no publica cuantizaciones oficiales).
- GPU recomendadas: A100 40GB, H100, L40S o RTX 4090 (24 GB) para BF16; RTX 3090/4090 para cuantizaciones de 8 o 4 bits.
- Cabe en GPU consumer de gama alta (RTX 4090, 3090) en BF16 con margen ajustado, y con holgura en cuantizacion.
- Opciones de despliegue: transformers, text-generation-inference (TGI) y endpoints compatibles; no se documentan recetas para vLLM, llama.cpp u Ollama.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| X-Tree-WebArena-7B | 7,6B | No disponible | Agente web (WebArena), RL offline con GRPO | Apache 2.0 | Hugging Face, codigo y dataset publicos |
| Qwen/Qwen2.5-7B-Instruct | 7,6B | 32.768 tokens (segun model card de Qwen) | Modelo generalista instruct | Apache 2.0 | Hugging Face |
| Agentes web basados en Qwen2.5-7B (fine-tunes de la comunidad) | 7,6B | Variable | Agente web | Variable | Hugging Face |

El modelo base Qwen2.5-7B-Instruct es la referencia directa: X-Tree-WebArena-7B anade SFT y RL offline especificos para WebArena, a costa de especializarse en ingles y en tareas de agente web. No se dispone de cifras comparativas de rendimiento entre ambos en la informacion proporcionada.

## Limitaciones y advertencias

- Especializacion estrecha: entrenado para WebArena y el SolverAgent de Go-Browse; su rendimiento fuera de ese entorno no esta documentado.
- Solo ingles: la model card declara unicamente el idioma `en`.
- Riesgo de alucinacion en acciones: al predecir acciones sobre entornos web, puede generar selectores o pasos inexistentes; no se documentan mecanismos de verificacion.
- Dependencia del entorno: la evaluacion requiere que los sitios de WebArena esten levantados.
- Sin datos publicados de benchmarks, contexto maximo ni cuantizaciones oficiales.
- Licencia Apache 2.0 permite uso comercial, pero el modelo deriva de Qwen2.5-7B-Instruct (tambien Apache 2.0); conviene revisar los terminos del modelo base.
- Modelo con 0 descargas y 0 likes en el momento de la consulta: ecosistema y soporte comunitario limitados.
- No se documentan salvaguardas adicionales ni evaluaciones de sesgo.

## Enlaces

- Hugging Face: https://huggingface.co/sitao/X-Tree-WebArena-7B
- Paper (arXiv): https://arxiv.org/abs/2609.32993
- Hugging Face paper page: https://huggingface.co/papers/2609.32993
- Codigo: https://github.com/sitaocheng/X-Tree
- Project page: https://sitaocheng.github.io/xtree/
- Dataset X-Tree: https://huggingface.co/datasets/sitao/X-Tree
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-7B-Instruct
