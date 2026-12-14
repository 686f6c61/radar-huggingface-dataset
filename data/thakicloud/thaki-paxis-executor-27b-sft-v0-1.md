# ThakiCloud/Thaki-Paxis-Executor-27B-SFT-v0.1

## Resumen

Thaki-Paxis-Executor-27B-SFT-v0.1 es un adaptador LoRA de rango 32 entrenado sobre el modelo base Qwen/Qwen3.8-27B (Apache-2.0). Lo desarrolla ThakiCloud y corresponde al rol denominado Executor dentro de un agente de codigo orientado a la reparacion de errores en repositorios (bug fixing). El adaptador se publica como version experimental inicial, entrenada exclusivamente con supervised fine-tuning (SFT), sin refuerzo por retroalimentacion ni evaluacion a nivel de rol.

El modelo resuelve un problema acotado: especializar un tramo concreto del bucle agente (las interacciones en las que el agente escribe codigo o ejecuta comandos que modifican ficheros) para que se ajuste mejor a trayectorias correctas de reparacion de bugs. La model card es explicita sobre el alcance: la unica metrica verificada es la perdida de validacion sobre los turnos del rol Executor, que baja de 0,223 a 0,197 (un 11,6 % menos) respecto al modelo base. No se ha medido si el adaptador ejecuta mejor el rol ni si un agente que lo usa resuelve mas tareas.

La relevancia actual es doble: por un lado, ilustra el patron de especializacion por roles dentro de sistemas agente multimodelo; por otro, documenta con inusual honestidad la diferencia entre una perdida de validacion mas baja y una mejora real de rendimiento, algo que conviene tener presente al evaluar adaptadores publicados con pocas descargas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (PEFT) sobre Qwen3.8-27B, arquitectura hibrida del base (incluye proyecciones Mamba) |
| Parametros totales | No disponible (adaptador LoRA; el base es de 27B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; el autor indica que el servicio cuantizado NVFP4 no se ha evaluado |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (adapter_model.safetensors); variante con claves renombradas en peft-causal-lm/ |

## Arquitectura y entrenamiento

El adaptador aplica LoRA de rango 32 y alpha 64 con dropout 0,05 sobre todas las capas lineales del modelo base (496 modulos, incluidas las proyecciones Mamba de la arquitectura hibrida). El entrenamiento parte de Qwen3.8-27B en BF16, con tasa de aprendizaje 1e-4 y 3 epocas, seleccionando el mejor punto por perdida de validacion (epoca 1). El repositorio ocupa 1,9 GB y se distribuye en dos disposiciones de claves: una compatible con vLLM y `Qwen3_5ForConditionalGeneration` (claves con prefijo `...model.language_model.layers...`) y otra para `AutoModelForCausalLM` con PEFT (mismas tensiones, claves sin `language_model`).

Los datos son 479 trayectorias exitosas de reparacion de bugs generadas por harness-hub/Qwen3.8-27B-super-adapter sobre tareas de mutacion construidas a partir de librerias Python con licencias permisivas (MIT, BSD, Apache-2.0); no se usan datos propietarios ni de clientes. La perdida se calcula unicamente sobre los turnos del rol Executor (los que escriben codigo mediante `write_file` o comandos de shell que modifican ficheros); el resto de turnos de la conversacion actua como contexto sin contribucion a la perdida. La asignacion de turnos a roles es basada en reglas, no anotada manualmente. Los cuatro roles (Planner, Executor, Verifier, Recovery) se entrenan a partir de las mismas trayectorias, por lo que sus datos se solapan y los adaptadores no son especialistas independientes.

## Capacidades

- Generacion de codigo orientada a reparacion de bugs en Python: escritura de ficheros y emision de comandos de shell que modifican el repositorio.
- Tool calling / function calling: el entrenamiento se centra en turnos que invocan herramientas de escritura y ejecucion.
- Participacion en bucles agente multi-paso como rol Executor dentro de un sistema con Planner, Verifier y Recovery.
- Razonamiento sobre trayectorias de depuracion: el adaptador modela la prediccion de los turnos de ejecucion de trayectorias correctas.
- Capacidades multilingues: no disponibles (no se declaran idiomas ni se evaluan).
- Capacidades especiales: ninguna adicional documentada; no hay modo thinking, vision ni audio declarados.

## Casos de uso

- Reparacion automatica de bugs en repositorios Python: el adaptador se integra como rol Executor en un agente que recibe un fallo, planifica, ejecuta cambios en ficheros y verifica; su entrenamiento sobre trayectorias de bug fixing lo hace adecuado para este tramo concreto del flujo.
- Pipelines de CI con correccion asistida: ante un test que falla, el agente puede invocar al Executor para proponer y aplicar un parche en el arbol de trabajo, dejando la validacion al rol Verifier.
- Investigacion sobre especializacion por roles: util como punto de partida reproducible para estudiar si el SFT por rol mejora el rendimiento agregado del agente, dado que el autor publica la metodologia y las limitaciones.
- Generacion de parches en tareas de mutacion: encaja en entornos de evaluacion tipo mutation testing donde se introducen defectos controlados y se mide la capacidad de reparacion.
- Prototipado de agentes con vLLM: el repositorio incluye script de servicio y cliente de ejemplo, lo que facilita montar un entorno de pruebas con el adaptador cargado correctamente.
- Base para una siguiente version con RL: al ser una version SFT inicial, sirve como inicializacion para etapas posteriores de refuerzo o para comparar contra el modelo base en el mismo rol.

## Benchmarks y rendimiento

| Metrica | Modelo base | Adaptador | Variacion |
|---|---|---|---|
| Perdida de validacion (NLL de turnos del rol), media por fila | 0,163 | 0,127 | -22,1 % |
| Perdida de validacion agregada | 0,223 | 0,197 | -11,6 % |

La validacion se mide sobre 29 filas reservadas de 10 tareas, con remuestreo por tarea; el intervalo del 95 % para la media por fila del adaptador es [0,090, 0,173]. El propio autor advierte que esta metrica indica capacidad de prediccion de turnos Executor en trayectorias correctas conocidas, no rendimiento en tarea. No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) ni evaluaciones de resolucion de tareas en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la informacion proporcionada; depende del modelo base Qwen3.8-27B y de la cuantizacion elegida.
- El adaptador en si ocupa 1,9 GB en safetensors; el coste dominante es el modelo base.
- GPU recomendadas: no disponibles; el autor solo confirma que la carga se verifico en GPU con vLLM y PEFT.
- Compatibilidad con GPU de consumo: no confirmada; un base de 27B en BF16 excede la VRAM de las GPU de consumo habituales, por lo que requeriria cuantizacion, cuya evaluacion no se ha realizado.
- Despliegue: vLLM (script en `serve/serve_vllm.sh`) y PEFT con `AutoModelForCausalLM` (carpeta `peft-causal-lm/`). No se documentan llama.cpp, Ollama ni TGI.
- Advertencia critica de despliegue: con la disposicion de claves incorrecta, vLLM omite el adaptador de forma silenciosa y se ejecuta el modelo base.
- Latencia y throughput: no disponibles. El autor reporta que, con LoRA sobre esta arquitectura hibrida en vLLM, se han observado salidas bajo peticiones concurrentes distintas de las secuenciales.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Estado |
|---|---|---|---|---|---|
| Thaki-Paxis-Executor-27B-SFT-v0.1 | LoRA sobre base de 27B | No disponible | SFT por rol Executor para bug fixing en Python | Apache-2.0 | Experimental, sin evaluacion de rol |
| Qwen/Qwen3.8-27B (base) | 27B | No disponible | Modelo generalista | Apache-2.0 | Publicado |
| harness-hub/Qwen3.8-27B-super-adapter | Adaptador sobre base de 27B | No disponible | Adaptador docente usado para generar trayectorias | Apache-2.0 | Publicado |

No se dispone de datos de rendimiento comparables entre estos modelos en la informacion proporcionada; la unica comparacion cuantitativa publicada es la perdida de validacion frente al base.

## Limitaciones y advertencias

- Entrenado solo con trayectorias de reparacion de bugs en Python; no se declara nada sobre otros lenguajes, tareas de horizonte largo, calidad conversacional ni seguridad.
- No se ha medido si el adaptador ejecuta mejor el rol Executor que el modelo base, ni si un agente que lo usa resuelve mas tareas. La perdida de validacion mas baja no equivale a mejor rendimiento.
- El profesor usado para generar las trayectorias (HF Super) se entreno con conjuntos publicos de tareas agente, lo que puede introducir sesgos heredados.
- Los cuatro adaptadores de rol comparten trayectorias de entrenamiento y no son especialistas independientes; su comportamiento puede solaparse.
- Riesgo de alucinacion: no evaluado; al ser un modelo de generacion de codigo, los parches propuestos deben validarse siempre con tests.
- Sesgos conocidos: no documentados; la asignacion de turnos a roles es basada en reglas, lo que puede introducir ruido en la senal de entrenamiento.
- Restricciones de licencia: Apache-2.0 permite uso comercial, pero se deriva de Qwen3.8-27B y de trayectorias generadas por otro adaptador, ambos Apache-2.0; conviene revisar el fichero NOTICE.
- En produccion, la carga incorrecta de claves en vLLM hace que se sirva el modelo base sin aviso; verificar siempre que el adaptador se aplica.
- El servicio cuantizado NVFP4 no se ha evaluado; no hay garantias de comportamiento en ese modo.
- Bajo numero de descargas y ausencia de evaluacion independiente: tratarlo como material de investigacion, no como componente listo para produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ThakiCloud/Thaki-Paxis-Executor-27B-SFT-v0.1
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Adaptador docente usado para generar trayectorias: https://huggingface.co/harness-hub/Qwen3.8-27B-super-adapter
