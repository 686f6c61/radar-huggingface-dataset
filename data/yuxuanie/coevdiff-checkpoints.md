# yuxuanie/CoevDiff-Checkpoints

## Resumen

CoevDiff-Checkpoints es un repositorio de pesos que agrupa 19 checkpoints resultantes de un estudio de ajuste fino con aprendizaje por refuerzo (GRPO) sobre modelos base Qwen3-4B, Qwen3-8B y deepseek-coder-6.7b-instruct. El objetivo del proyecto es la generacion conjunta de codigo y tests mediante un unico modelo de politica que alterna los roles de programador y de generador de aserciones, evaluando distintas variantes de asignacion de credito (ZeroCoder, WitnessShare, PublicPenalty, +TesterReward y +CoderCredit).

El repositorio no contiene un modelo por defecto en la raiz: cada subdirectorio es un modelo completo con su tokenizador y configuracion, entrenado sobre el mismo conjunto de 957 tareas del dataset APPS (Expanded Pool) durante 150 actualizaciones de GRPO. Se publican semillas 42, 43 y 44 para las dos intervenciones principales en los modelos Qwen3, y una unica semilla 42 para las sustituciones de componentes y para el par DeepSeek.

Es relevante ahora porque documenta de forma reproducible una comparativa controlada de metodos de recompensa para generacion co-evolutiva de codigo y tests, un area donde la mayoria de publicaciones no liberan los checkpoints intermedios ni las semillas. El tamano total del repositorio es de 16,1 GB, con pesos en formato safetensors y licencia heredada del modelo base (upstream-model-terms).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de los modelos base Qwen3-4B, Qwen3-8B y DeepSeek-Coder-6.7B-Instruct) |
| Parametros totales | 4B / 6.7B / 8B segun el subdirectorio |
| Parametros activos | no disponible (no son modelos MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (los limites de prompt y respuesta durante el entrenamiento fueron 4.096 y 6.144 tokens respectivamente) |
| Tipos de cuantizacion | no disponible (los checkpoints se publican en BF16/safetensors) |
| Idiomas soportados | ingles (en) |
| Licencia | other / upstream-model-terms (heredada del modelo base) |
| Formato de pesos | safetensors (shards: 2 para Qwen3-4B, 4 para Qwen3-8B, 3 para DeepSeek-Coder-6.7B) |

## Arquitectura y entrenamiento

Cada checkpoint es un ajuste fino completo de un modelo base con arquitectura transformer decoder-only. El entrenamiento utiliza GRPO (Group Relative Policy Optimization) con una unica politica que genera tanto programas como aserciones de test, alternando ambos roles. Se emplean 32 grupos de tareas por actualizacion, con 8 muestras de codigo y 8 muestras de aserciones por grupo, durante 150 actualizaciones. La configuracion de entrenamiento es BF16, temperatura 0,7, top-p 0,8, AdamW con tasa 1e-6 y coeficiente KL de 0,001.

Las variantes difieren en la funcion de recompensa y la asignacion de credito. ZeroCoder usa consenso sin etiquetas, credito por mutacion y actualizaciones alternas. WitnessShare asigna credito a los tests que distinguen una solucion consensuada de soluciones rivales y ajusta el muestreo de roles. PublicPenalty multiplica por 0,3 la recompensa base del tester cuando coincide con la entrada del enunciado, manteniendo fijos el scoring del coder y la alternancia de roles. +TesterReward sustituye solo la recompensa del tester y +CoderCredit sustituye ademas el credito del coder, conservando la alternancia. Las comprobaciones oficiales de correccion solo se usan en analisis offline, no durante el entrenamiento.

## Capacidades

- Generacion de codigo en un unico modelo de politica que tambien produce tests.
- Generacion de aserciones y tests unitarios para programas dados.
- Razonamiento multi-paso implicito en la alternancia coder/tester durante el entrenamiento, aunque en inferencia el modelo se usa como generador de texto estandar.
- Capacidades de generacion de texto general heredadas de Qwen3-4B, Qwen3-8B y DeepSeek-Coder-6.7B-Instruct.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada (depende del modelo base, no documentado en esta model card).
- Capacidades multilingues: limitadas al ingles segun la etiqueta de idioma.
- Modo thinking: no documentado en esta model card (los modelos base Qwen3 lo soportan mediante etiquetas think, pero no se detalla aqui).
- Vision y audio: no disponibles.

## Casos de uso

- Generacion co-evolutiva de codigo y tests en investigacion: el modelo permite reproducir y comparar variantes de recompensa (ZeroCoder, WitnessShare, PublicPenalty) sobre el mismo pool de 957 tareas de APPS, lo que facilita estudios controlados de asignacion de credito en RL para generacion de codigo.
- Evaluacion de metodos de recompensa en RL: los 19 endpoints permiten medir el efecto de cada intervencion manteniendo constantes el modelo base, la semilla y el numero de actualizaciones, algo util para validar metodologias antes de escalar a modelos mayores.
- Generacion de tests unitarios para funciones existentes: dado un programa generado o proporcionado, el modelo puede producir aserciones que actuan como tests, aprovechando el entrenamiento especifico en generacion de tests.
- Prototipado de pipelines de verificacion automatica: el modelo puede integrarse en un bucle donde el coder produce una solucion y el tester produce aserciones, y un ejecutor externo valida la correccion.
- Investigacion en aprendizaje por refuerzo con GRPO: la configuracion documentada (32 grupos, 8 muestras por rol, KL 0,001) sirve como referencia reproducible para experimentos similares sobre otros datasets.
- Analisis de robustez entre semillas: las semillas 42, 43 y 44 permiten estudiar la varianza de los metodos en Qwen3-4B y Qwen3-8B, util para estimar la fiabilidad de las mejoras reportadas.
- Fine-tuning posterior sobre tareas de codigo: los checkpoints pueden servir como punto de partida para ajustes adicionales en dominios especificos, dado que son modelos completos con tokenizador y configuracion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card describe la metodologia y el inventario de checkpoints, pero no incluye tablas de MMLU, HumanEval, GSM8K ni metricas comparativas. Las comprobaciones oficiales de correccion se mencionan como parte del analisis offline, pero no se reportan cifras.

## Requisitos de hardware

- VRAM estimada para inferencia en BF16: aproximadamente 8-9 GB para Qwen3-4B, 13-14 GB para DeepSeek-Coder-6.7B y 16-17 GB para Qwen3-8B, mas el overhead de activaciones y KV cache.
- GPU recomendadas: A100 40/80 GB, H100, L40S o RTX 4090 para los modelos de 4B y 8B en BF16; para cuantizacion en 4 bits, RTX 3090/4090 con 24 GB son suficientes para los tres tamanos.
- Cabe en GPU consumer: si, en RTX 4090 (24 GB) para los tres modelos en BF16 con contexto moderado; en RTX 3080/3090 (10-24 GB) con cuantizacion.
- Opciones de despliegue: transformers (documentado en la model card con AutoModelForCausalLM y AutoTokenizer), vLLM, llama.cpp, Ollama y TGI son compatibles en principio al ser modelos transformers estandar, aunque la model card solo documenta el uso con transformers.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| CoevDiff-Checkpoints (Qwen3-4B) | 4B | no disponible | GRPO co-evolutivo codigo/tests | upstream-model-terms | Hugging Face (19 checkpoints) |
| Qwen3-4B (base) | 4B | no disponible en esta ficha | LLM generalista | licencia Qwen3 | Hugging Face |
| DeepSeek-Coder-6.7B-Instruct | 6.7B | no disponible en esta ficha | Generacion de codigo | licencia DeepSeek | Hugging Face |
| Qwen3-8B (base) | 8B | no disponible en esta ficha | LLM generalista | licencia Qwen3 | Hugging Face |

La comparativa se limita a los modelos base enlazados en la model card; no se dispone de datos de rendimiento de CoevDiff frente a alternativas de la misma categoria (por ejemplo, CodeRL, PPOCoder u otros metodos de RL para codigo) en la informacion proporcionada.

## Limitaciones y advertencias

- Entrenado exclusivamente en ingles y sobre un pool reducido de 957 tareas de APPS, por lo que la generalizacion a otros dominios o idiomas no esta garantizada.
- La licencia es upstream-model-terms, heredada de los modelos base; es necesario revisar los terminos de Qwen3 y DeepSeek antes de cualquier uso comercial.
- No hay un modelo por defecto en la raiz del repositorio: es obligatorio seleccionar un subdirectorio concreto y cargarlo con el parametro subfolder o descargandolo localmente.
- Los checkpoints son solo el estado final de la actualizacion 150; no se incluyen estados del optimizador, trayectorias de entrenamiento ni actualizaciones intermedias, lo que limita el analisis de la dinamica de entrenamiento.
- El codigo de entrenamiento, el framework de diagnostico y los scripts de reproduccion del paper no estan disponibles en este repositorio (la URL del codigo figura como pendiente de confirmacion del autor).
- Riesgo de alucinacion en la generacion de tests: las aserciones producidas pueden ser incorrectas o triviales; se recomienda validacion con un ejecutor externo.
- El numero de descargas y likes es 0 en el momento de la consulta, lo que indica que el repositorio es reciente y no ha sido ampliamente validado por la comunidad.
- No se reportan benchmarks, por lo que no es posible verificar empiricamente las mejoras de cada variante sin ejecutar evaluaciones propias.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/yuxuanie/CoevDiff-Checkpoints
- Modelo base Qwen3-4B: https://huggingface.co/Qwen/Qwen3-4B
- Modelo base Qwen3-8B: https://huggingface.co/Qwen/Qwen3-8B
- Modelo base DeepSeek-Coder-6.7B-Instruct: https://huggingface.co/deepseek-ai/deepseek-coder-6.7b-instruct
- Dataset APPS (codeparrot/apps): https://huggingface.co/datasets/codeparrot/apps
- Repositorio de codigo de CoevDiff: URL anonima pendiente de confirmacion del autor (no disponible)
