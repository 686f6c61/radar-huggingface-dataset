# Snapkitty/asos-syscall-os

## Resumen

Snapkitty/asos-syscall-os es un repositorio alojado en Hugging Face que, pese a su identificador y a sus etiquetas de modelo, no contiene pesos de un modelo de lenguaje. Se trata de la documentación y el esqueleto de código de un proyecto de sistema operativo denominado Agentic Syscall Operating System (ASOS), una propuesta de núcleo Linux que sustituye la tabla de llamadas al sistema tradicional por una capa de intenciones evaluadas por agentes en el espacio de núcleo. El autor es Ahmad Ali Parr, bajo el colectivo SnapKitty.

El proyecto se encuentra en la fase 1 de un plan de cinco, con el ring buffer, las estructuras de payload de intención y el esqueleto de la trampa de syscall 450 marcados como completados, pero con cero compromisos, cero pruebas superadas y una cobertura del 0 %. No hay pipeline de inferencia, ni idiomas declarados, ni datos de entrenamiento, ni artefactos de pesos: el contenido es esencialmente un README bilingüe árabe-inglés con la arquitectura prevista y la estructura de directorios.

Su relevancia actual es, por tanto, la de un proyecto de investigación en fase temprana sobre sistemas operativos orientados a agentes, no la de un modelo evaluable para tareas de generación. Cualquier evaluador que llegue a esta ficha buscando un modelo de lenguaje debe saber que aquí no hay un modelo que ejecutar.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de lenguaje; proyecto de sistema operativo (kernel module en C, orquestador en Haskell, verificación en Lean 4) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible (la documentación está en árabe e inglés) |
| Licencia | Sovereign Source License (etiquetada como "other") |
| Formato de pesos | no disponible (no hay pesos; el repositorio contiene código fuente y documentación) |

## Arquitectura y entrenamiento

No existe entrenamiento ni arquitectura de red neuronal. La propuesta técnica descrita en la model card consiste en un módulo de núcleo Linux (kernel-module/) escrito en C que intercepta la syscall 450 y encamina payloads de intención desde un ring buffer de memoria compartida sin copia hacia un Kernel Agent Runtime. Este runtime se orquesta con componentes en Haskell (ResourceNegotiator, PolicyEngine, ErrorRecovery, TrustVerifier) y se prevé que pueda delegar inferencia en NPU o FPGA.

El plan de construcción contempla cinco fases: fundamento, despachador de núcleo, motor de políticas, biblioteca de espacio de usuario (libasos.c) y verificación formal con Lean 4 y Agda, incluyendo sellado criptográfico WORM y prevención de ataques de repetición. En el momento de la última actualización solo la fase 1 está en curso y ninguna prueba aparece como superada. No hay información sobre datos de entrenamiento, RLHF, DPO ni innovaciones de decodificación, porque el proyecto no entrena ningún modelo.

## Capacidades

- No ofrece generación de texto, razonamiento, código, matemáticas ni visión: no es un modelo de lenguaje.
- No soporta tool calling ni function calling en el sentido habitual de los LLM.
- La propuesta conceptual es que aplicaciones en espacio de usuario envíen intenciones en lugar de comandos imperativos (write, read) y que agentes del núcleo las resuelvan.
- Prevé recuperación autónoma ante errores mediante reparación de estado o degradación controlada.
- Prevé aceleración por hardware (NPU/FPGA) para la evaluación de intenciones en tiempo real.
- Prevé verificación formal de contratos de intención y auditoría criptográfica de transiciones de estado.
- Ninguna de estas capacidades está implementada y probada según los indicadores del propio repositorio.

## Casos de uso

- Evaluación de propuestas de investigación en sistemas operativos: el repositorio sirve para estudiar el diseño de una capa de intenciones en núcleo y compararlo con mecanismos de syscall tradicionales, sin poder ejecutarse como producto.
- Docencia sobre arquitecturas de núcleo y espacio de usuario: la estructura de directorios y el diagrama de flujo permiten ilustrar el recorrido de un payload desde la aplicación hasta el estado resuelto.
- Referencia para verificación formal: los esquemas previstos en Lean 4 y Agda pueden citarse como ejemplo de enfoque de pruebas de corrección en código de núcleo.
- Prototipado de módulos de núcleo Linux: el esqueleto de la trampa de syscall 450 y el ring buffer pueden reutilizarse como punto de partida en entornos de laboratorio aislados.
- Estudio de licencias no estándar: la Sovereign Source License es un caso práctico para analizar restricciones de uso comercial en publicaciones de código.
- No es adecuado para atención al cliente, generación de código en producción, análisis de documentos ni ninguna tarea de inferencia lingüística.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio declara 0/12 pruebas superadas y 0 % de cobertura, por lo que no existen métricas de rendimiento ni de corrección que reportar.

## Requisitos de hardware

- No aplica VRAM para inferencia, ya que no hay pesos de modelo.
- Requisitos de compilación declarados: Linux 5.15 o superior con soporte de módulos personalizados, GCC 11+ o Clang 14+, GHC 9.4+ y Lean 4.8+ para la fase 5.
- Arquitecturas objetivo: x86_64 o ARM64; NPU opcional.
- No cabe en GPU de consumo porque no se ejecuta en GPU; el despliegue previsto es como módulo de núcleo en una máquina Linux.
- Opciones de despliegue tipo vLLM, llama.cpp, Ollama o TGI no son aplicables.
- No hay datos de latencia ni throughput.

## Comparativa con modelos similares

No disponible. No se conocen modelos comparables en el sentido de modelos de lenguaje, y la comparación con otros proyectos de sistemas operativos orientados a agentes no está cubierta por la información proporcionada.

## Limitaciones y advertencias

- El repositorio no contiene un modelo entrenado ni pesos; tratarlo como tal llevaría a error.
- El proyecto está en fase 1 de 5, con 0 % de cobertura de pruebas y ninguna prueba superada según su propio README.
- La licencia Sovereign Source License declara que todo el código pertenece a Ahmad Ali Parr / SnapKitty Collective, lo que impide asumir permisos de uso comercial o de modificación sin revisar el texto completo.
- No hay idiomas declarados ni pipeline de inferencia; los metadatos de Hugging Face no reflejan un modelo funcional.
- Cargar módulos de núcleo personalizados conlleva riesgos de estabilidad y seguridad; cualquier prueba debe hacerse en entornos aislados.
- El diseño promete verificación formal y sellado criptográfico, pero ambas capacidades corresponden a fases no iniciadas.
- No se han publicado evaluaciones independientes ni auditorías de seguridad.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/Snapkitty/asos-syscall-os
- Código fuente en GitHub: https://github.com/SNAPKITTYWEST/asos-syscall-os
- Texto de la licencia: https://huggingface.co/Snapkitty/asos-syscall-os/blob/main/LICENSE
