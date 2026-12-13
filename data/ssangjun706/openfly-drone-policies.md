# ssangjun706/openfly-drone-policies

## Resumen

OpenFly drone policies es una coleccion de checkpoints de politicas de navegacion aerea entrenadas por el usuario de Hugging Face ssangjun706 a partir de dos backends distintos: pi0.5, del proyecto OpenPI, y GR00T N1.7, de NVIDIA. Ambos se han ajustado (fine-tuning) sobre el split de entrenamiento de OpenFly, un conjunto de datos de navegacion visual-lenguaje (VLN) para drones. El repositorio no contiene un modelo unico, sino varios bundles organizados por backend y experimento, cada uno con un fichero `drone_bundle.json` que describe el contrato de acciones, el commit del codigo de entrenamiento y el SHA-256 de cada fichero.

El objetivo es resolver tareas de navegacion aerea guiada por instrucciones en lenguaje natural: el agente recibe observaciones visuales y una orden textual y emite comandos de control de vuelo. Se trata, por tanto, de un modelo de robotica vision-lenguaje-accion (VLA) orientado a investigacion, no de un modelo de lenguaje generalista. El repositorio ocupa 34,4 GB en formato safetensors y se publico en noviembre de 2026.

La relevancia actual reside en que combina dos stacks VLA de referencia (OpenPI y GR00T) sobre un mismo benchmark aereo, lo que permite comparar directamente ambas aproximaciones bajo un contrato de acciones comun. No obstante, el autor advierte explicitamente de que son checkpoints de investigacion y no software de vuelo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Politicas VLA (vision-lenguaje-accion) sobre backends pi0.5 (OpenPI) y GR00T N1.7 (NVIDIA) |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors sin cuantizar declarada) |
| Idiomas soportados | no disponible (las instrucciones de navegacion dependen del dataset OpenFly) |
| Licencia | other (terminos upstream: Gemma para pi0.5, NVIDIA para GR00T N1.7 y Cosmos-Reason2) |
| Formato de pesos | safetensors, empaquetados en bundles por `<backend>/<experiment>/` |

## Arquitectura y entrenamiento

Cada bundle es un checkpoint de una politica VLA construida sobre un backbone distinto. El primero es pi0.5, del proyecto OpenPI, que hereda pesos base con terminos de licencia Gemma. El segundo es GR00T N1.7, de NVIDIA, cuyo ecosistema incluye el modelo Cosmos-Reason2 con su propia licencia. Ambos backends procesan observaciones visuales junto con instrucciones en lenguaje natural y producen acciones de control; el contrato exacto de acciones se documenta en el `drone_bundle.json` de cada experimento.

El ajuste se realiza sobre el split de entrenamiento de OpenFly, un dataset de navegacion aerea VLN. El repositorio de codigo asociado (github.com/ssangjun706/Drone) contiene el pipeline de entrenamiento, y la revision exacta evaluada para cada bundle queda registrada en `configs/model_registry.json` de ese repositorio. No se especifican en la informacion disponible el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. La trazabilidad es un punto destacado: cada fichero lleva su hash SHA-256 y se referencia el commit de codigo de entrenamiento, lo que facilita la reproducibilidad.

## Capacidades

- Navegacion visual-lenguaje: genera comandos de control de vuelo a partir de imagenes y una instruccion textual.
- Control de drones en entornos aereos simulados o experimentales, segun el contrato de acciones definido en cada bundle.
- Procesamiento multimodal: combina entrada visual con lenguaje natural.
- Dos variantes de politica comparables bajo un mismo contrato de acciones (pi0.5 y GR00T N1.7).
- Trazabilidad de artefactos mediante hashes SHA-256 y registro de revisiones.
- Soporte de tool calling: no disponible.
- Capacidades de agente multi-paso general: no disponible.
- Capacidades multilingues: no disponible.
- Modo thinking, vision general o audio: no disponible mas alla de la percepcion visual propia de la politica.

## Casos de uso

- Investigacion en navegacion aerea VLN: usar los bundles como linea base reproducible sobre OpenFly para comparar pi0.5 frente a GR00T N1.7 en tareas de seguimiento de instrucciones.
- Evaluacion comparativa de backends VLA: al compartir contrato de acciones, permiten medir diferencias de rendimiento entre dos stacks sin reescribir el entorno de simulacion.
- Desarrollo de agentes aereos en simulador: integrar la politica en un simulador de drones para probar instrucciones como "vuela hacia el edificio rojo" y registrar trayectorias.
- Reproduccion de experimentos: gracias al `drone_bundle.json` y al registro de revisiones, un equipo puede reconstruir exactamente el checkpoint evaluado en un articulo o informe interno.
- Generacion de datos sinteticos de navegacion: ejecutar la politica en entornos simulados para producir trayectorias etiquetadas que alimenten otros modelos.
- Prototipado de interfaces lenguaje-accion: servir de banco de pruebas para disenar el contrato de acciones y el pipeline de percepcion antes de entrenar politicas propias.
- Auditoria de artefactos: verificar la integridad de los pesos mediante los SHA-256 publicados antes de desplegarlos en un entorno de investigacion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible. El repositorio completo ocupa 34,4 GB, pero incluye varios bundles y no se detalla el tamano de cada checkpoint individual.
- GPU recomendadas: no disponible en la informacion proporcionada. Por el tamano del repositorio, es previsible que se requieran GPUs de datacenter (A100, H100) para cargar los checkpoints completos, pero no hay confirmacion.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no se documentan en la model card. Al ser politicas de robotica con contrato de acciones propio, el despliegue depende del codigo de github.com/ssangjun706/Drone y del simulador o entorno de vuelo utilizado.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| OpenFly drone policies (pi0.5) | no disponible | no disponible | Navegacion aerea VLN | other (terminos Gemma) | Hugging Face |
| OpenFly drone policies (GR00T N1.7) | no disponible | no disponible | Navegacion aerea VLN | other (terminos NVIDIA) | Hugging Face |
| OpenPI pi0.5 (base) | no disponible | no disponible | Politica VLA generalista | terminos Gemma | Upstream OpenPI |
| NVIDIA GR00T N1.7 (base) | no disponible | no disponible | Politica VLA para robotica | terminos NVIDIA | Upstream NVIDIA |

La comparativa se limita a los propios backends upstream, ya que la informacion disponible no incluye otros modelos de navegacion aerea VLN con los que contrastar parametros, contexto o rendimiento.

## Limitaciones y advertencias

- Checkpoints de investigacion: el autor indica explicitamente que no son software de vuelo y no deben usarse para controlar drones reales sin validacion adicional.
- Licencia "other" con terminos upstream solapados: pi0.5 arrastra terminos Gemma y GR00T N1.7 los de NVIDIA y Cosmos-Reason2. El uso comercial requiere revisar cada licencia por separado.
- Sin datos de benchmarks: no hay evidencia publicada de rendimiento que permita estimar la calidad de las politicas.
- Idiomas no declarados: no se especifica en que idioma estan las instrucciones de navegacion del dataset OpenFly.
- Ausencia de informacion sobre sesgos, alucinacion y robustez en entornos no vistos.
- El repositorio agrupa varios bundles; es necesario identificar el experimento concreto y su revision registrada antes de evaluar o desplegar.
- Sin documentacion de cuantizacion ni de requisitos de hardware, lo que dificulta planificar el despliegue.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/ssangjun706/openfly-drone-policies
- Codigo de entrenamiento y registro de revisiones: https://github.com/ssangjun706/Drone
- OpenPI (backend pi0.5): no disponible en la informacion proporcionada
- NVIDIA GR00T N1.7 (backend): no disponible en la informacion proporcionada
- Dataset OpenFly: no disponible en la informacion proporcionada
