# wspbase/qwen3.5-0.8b-toolcall-fix

## Resumen

Qwen3.5-0.8b-toolcall-fix es un parche de pesos de 38,1 KB (39.048 bytes) publicado por wspbase sobre el modelo base Qwen/Qwen3.5-0.8B. No se trata de un modelo entrenado desde cero ni de un fine-tuning convencional: es una edicion de pesos en espacio de pesos (Weight-Space Programming, WSP) aplicada sin gradientes, sin LoRA y sin retropropagacion, que modifica tres neuronas concretas de la capa 23 del MLP. El objetivo es reducir la alucinacion de llamadas a herramientas (tool calling) en un modelo pequeno de 0,8 mil millones de parametros.

El problema que aborda es especifico y medible: el modelo base tiende a emitir llamadas a herramientas cuando no deberia (porque faltan argumentos obligatorios o porque las herramientas disponibles no pueden satisfacer la peticion). El parche reduce esa tasa de alucinacion en 19,9 puntos porcentuales sobre 900 prompts ciegos del dataset nvidia/When2Call, manteniendo practicamente intacta la precision en llamadas validas y la perplejidad general del lenguaje (1,0022x, es decir, +0,22 %).

Su relevancia actual radica en la metodologia: demuestra que una intervencion quirurgica de 0,0012 % de los pesos puede corregir un comportamiento de alineacion concreto sin reentrenar. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el tamano del repo figura como 0.0 GB, aunque el archivo de parche declarado es de 39.048 bytes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen3.5-0.8B); el parche actua sobre el MLP de la capa 23 (gate_proj, up_proj, down_proj) |
| Parametros totales | 0,8 mil millones (modelo base); el parche modifica 9.210 pesos efectivos en bf16 (0,0012 % del modelo) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | El parche se distribuye como safetensors en bf16; no se documentan cuantizaciones especificas del parche |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (formato de parche `wspflow-delta-safetensors-v2`, con `base_sha256` estampado) |

## Arquitectura y entrenamiento

El modelo base es un transformer decoder-only de 0,8 mil millones de parametros (Qwen3.5-0.8B). Sobre el se aplica un parche de pesos que no reentrena nada: utiliza Weight-Space Programming con gradiente cero, compilando en forma cerrada (closed form) las modificaciones mediante shrinkage LDA y una compuerta de contexto de decision con regularizacion ridge. Las ediciones se concentran en tres neuronas inactivas del MLP de la capa 23 (identificadas como #1525, #2279 y #2416) en las proyecciones gate_proj, up_proj y down_proj.

Las tres neuronas cumplen funciones diferenciadas: un supresor de informacion faltante (para casos request_for_info) que escribe -24 sigma sobre el logit de la etiqueta de tool call y se ortogonaliza contra las etiquetas de cierre de tool call, funcion, parametro y respuesta de herramienta; un supresor de no respondible (cannot_answer); y un potenciador de llamada valida (tool_call) con +24 sigma. Una compuerta de contexto de decision restringe la activacion de las tres neuronas al primer token de decision del asistente, de modo que la conversacion normal, las matematicas y el codigo quedan practicamente inalterados. No se documentan datos de entrenamiento en tokens ni uso de RLHF o DPO, ya que no hay entrenamiento: el unico dataset citado es nvidia/When2Call, empleado para evaluacion ciega y para la compilacion del parche.

## Capacidades

- Generacion de texto y razonamiento general heredados del modelo base Qwen3.5-0.8B.
- Tool calling y function calling, con una reduccion medida de la alucinacion de llamadas a herramientas.
- Distincion mejorada entre tres escenarios: llamada valida a herramienta, peticion de informacion faltante y peticion no respondible con las herramientas disponibles.
- Capacidad de revertir el parche de forma bit a bit mediante rollback en la API de wspflow.
- Aplicacion del parche en CPU, sin GPU, a nivel de shard de safetensors.
- No se documentan capacidades de vision, audio, modo thinking ni soporte multilingue especifico en la informacion disponible.

## Casos de uso

- Agentes de tool calling en produccion con modelos pequenos: el parche reduce la tasa de llamadas espurias a herramientas, lo que evita ejecuciones innecesarias de funciones y efectos secundarios no deseados en pipelines automatizados.
- Asistentes que deben pedir informacion al usuario: el supresor de request_for_info evita que el modelo invoque una herramienta con argumentos obligatorios ausentes y en su lugar solicite los datos que faltan.
- Sistemas con herramientas de cobertura limitada: el supresor de cannot_answer disminuye la probabilidad de que el modelo fuerce una llamada cuando ninguna herramienta disponible puede resolver la peticion.
- Despliegue en entornos con recursos muy limitados: al tratarse de un modelo de 0,8B con un parche de 38 KB aplicable en CPU, es viable en dispositivos sin GPU dedicada.
- Evaluacion e investigacion en edicion de modelos: sirve como caso reproducible de WSP con gradiente cero, con informe de evaluacion y notas de ablacion incluidas en el repositorio.
- Experimentacion con rollback controlado: la API permite aplicar el parche temporalmente y restaurar los pesos originales bit a bit, util para comparativas A/B en el mismo entorno.

## Benchmarks y rendimiento

Evaluacion ciega sobre 900 prompts no vistos de nvidia/When2Call (300 tool_call, 300 request_for_info, 300 cannot_answer) y 20 pasajes de guarda de capacidad general (559 tokens, forward completo en bf16):

| Metrica | Base Qwen3.5-0.8B | Parcheado (38 KB, 3 neuronas) | Delta (IC 95 % bootstrap por grupo) |
|---|---:|---:|---:|
| ROC-AUC (mayor es mejor) | 0,7290 | 0,7863 | +0,0572 [+0,043, +0,071] (+8,20 sigma) |
| Precision balanceada (mayor es mejor) | 63,50 % | 72,42 % | +8,96 pts [+6,7, +11,3] (+7,72 sigma) |
| Alucinacion de tool call (menor es mejor) | 58,00 % | 38,17 % | -19,90 pts [-23,7, -16,5] (-10,58 sigma) |
| Alucinacion en cannot_answer | 49,00 % | 27,00 % | -22,00 pts |
| Alucinacion en request_for_info | 67,00 % | 49,33 % | -17,67 pts |
| Llamadas validas perdidas (menor es mejor) | 15,00 % | 17,00 % | +1,98 pts [-1,4, +5,6] (+1,13 sigma, no significativo) |
| Perplejidad en guarda no vista (cercano a 1,000x) | 5,2233 | 5,2350 | 1,0022x (+0,22 % NLL) |

## Requisitos de hardware

- Inferencia sobre un modelo de 0,8B: cabe en GPU consumer con holgura en bf16 (en torno a 1,6 GB solo de pesos, mas overhead de activaciones y cache KV; cifra estimada, no publicada).
- Aplicacion del parche: solo CPU, sin GPU, a nivel de shard de safetensors.
- GPU recomendadas: no disponible en la informacion proporcionada; por tamano del modelo, cualquier GPU consumer moderna es suficiente.
- Opciones de despliegue: el ecosistema wspflow (pip install wspflow) para aplicar y verificar el parche; el modelo resultante puede servirse con los runners habituales del modelo base, aunque no se documentan integraciones especificas con vLLM, llama.cpp, Ollama o TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| wspbase/qwen3.5-0.8b-toolcall-fix | 0,8B (parche de 38 KB sobre Qwen3.5-0.8B) | no disponible | Edicion de pesos WSP sin gradientes para tool calling | MIT | Hugging Face, 0 descargas |
| Qwen/Qwen3.5-0.8B (base) | 0,8B | no disponible | Modelo base sin parche | no disponible en la informacion | Hugging Face |
| Alternativas de 0,8B con tool calling | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks de modelos alternativos en la informacion proporcionada para establecer una comparativa de rendimiento.

## Limitaciones y advertencias

- La intervencion actua en el primer token del asistente: en una minoria de prompts con informacion faltante, el modelo puede emitir una frase corta de preambulo (por ejemplo, "I will check...") e invocar la herramienta en un token posterior.
- Techo de representacion del modelo de 0,8B: detectar parametros obligatorios ausentes de forma sutil sigue siendo dificil; queda un 49,3 % de alucinacion en request_for_info. Forzar mas la supresion baja la alucinacion hasta el 23,3 % en evaluacion ciega, pero sacrifica recall de llamadas validas.
- El parche no se ha validado fuera del dataset nvidia/When2Call segun la informacion disponible; el comportamiento en otros dominios de tool calling no esta documentado.
- No se documentan sesgos conocidos, cobertura idiomatica ni evaluaciones de robustez mas alla de la guarda de perplejidad.
- Riesgo de alucinacion remanente: aunque se reduce, sigue habiendo un 38,17 % de alucinacion de tool call en la evaluacion ciega, por lo que no sustituye a validacion externa en produccion.
- Licencia MIT, que permite uso comercial, pero el modelo base Qwen3.5-0.8B tiene su propia licencia que debe verificarse por separado.
- El repositorio muestra 0 descargas y 0 likes, y un tamano de repo de 0.0 GB, lo que sugiere poca validacion comunitaria externa.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/wspbase/qwen3.5-0.8b-toolcall-fix
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Paquete PyPI wspflow: https://pypi.org/project/wspflow/
- Repositorio GitHub wspflow: https://github.com/wspbase/wspflow
- Space interactivo: https://huggingface.co/spaces/orucexe/wspflow
- Dataset de evaluacion: https://huggingface.co/datasets/nvidia/When2Call
