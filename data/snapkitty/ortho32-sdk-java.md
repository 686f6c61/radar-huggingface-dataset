# Snapkitty/ortho32-sdk-java

## Resumen

ORTHO-32 Java SDK es la superficie de desarrollo oficial para JVM del sistema ORTHO-32, una arquitectura ORTHO determinista y aumentada con tensores. No se trata de un modelo de lenguaje ni de una red neuronal entrenada, sino de un kit de desarrollo (SDK) en Java 21 que permite a las aplicaciones programar contra las APIs tipadas del hardware ORTHO-32 (`OrthoDevice`, `FabricCommand`, `TensorJob`, `ExecutionTrace`, `TheoremResult`) sin acceder directamente a registros PCIe BAR, ventanas DMA ni MMIO en crudo.

El repositorio lo publica el usuario Snapkitty en Hugging Face, con el codigo fuente alojado en GitHub bajo la organizacion SNAPKITTYWEST. La arquitectura subyacente describe una ISA ORTHO de 32 bits con arbitraje determinista, una unidad de tensores TMUL de 4 ciclos, trazado con precision de ciclo (determinismo H=0) y 12 teoremas verificados mecanicamente en Lean4 y HOL Light. Los comandos de fabric se direccionan logicamente, se ordenan por epocas y se completan con marcas de tiempo de ciclo arquitectonico, no de reloj de pared.

Su relevancia actual reside en que ofrece un `SimulatorTransport` determinista que permite desarrollar, probar en CI y ejecutar ejemplos sin necesidad de hardware fisico, y en que el mismo codigo de aplicacion funciona contra simulador, FPGA, ASIC, PCIe, USB o Ethernet simplemente cambiando el transporte. El paquete se distribuye como artefacto Gradle `dev.ortho32:ortho32-sdk:0.1.0` con modulos separados, JARs de fuentes y Javadoc, y compilaciones reproducibles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | SDK Java (JVM) sobre ISA ORTHO de 32 bits con unidad de tensores TMUL de 4 ciclos |
| Parametros totales | no disponible (no es un modelo neuronal) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (API y documentacion en ingles) |
| Licencia | snapkitty-tri-license (licencia personalizada, enlazada en el repositorio) |
| Formato de pesos | no disponible; se distribuye como JARs Maven/Gradle y esquemas JSON |
| Version del SDK | 0.1.0 |
| Version de protocolo de fabric | 1 |
| Version de ABI de dispositivo | 2 |
| Toolchain requerido | Java 21, Gradle 8.x |
| Modulos | ortho-core, ortho-device, ortho-fabric, ortho-compute, ortho-tensor, ortho-trace, ortho-verify, ortho-security, ortho-agent, ortho-transport, ortho-system |
| Transportes | SimulatorTransport, PCIeTransport, USBTransport, EthernetTransport, NativeHostTransport (JNI) |
| Descargas en Hugging Face | 0 |
| Likes en Hugging Face | 0 |

## Arquitectura y entrenamiento

El SDK se organiza en once modulos Maven independientes que exponen paquetes Java bajo `org.ortho32`: core (runtime, sesion, contexto, version, resultado), device (identificador, informacion, capacidades y estado del dispositivo), fabric (comandos, completaciones, direccion, opcode, epoca y slot), compute (envio de computo escalar), tensor (tensor, forma, buffer, job, operacion, resultado y latencia), trace (traza de ejecucion, registro de ciclo, hash de traza y comparador), verify (identificador de teorema, resultado, estado y reporte de verificacion, verificacion cruzada), security (capacidad, permiso, contexto de seguridad y atestacion), agent (intencion, tarea, resultado y capacidad de agente), transport (interfaz interna y las cinco implementaciones) y system (utilidades y versionado).

El modelo de programacion es reactivo y tipado: objetos de valor inmutables, records, `CompletableFuture` para asincronia, `Flow.Publisher` para streaming, excepciones tipadas y recursos `AutoCloseable`. La jerarquia de ejecucion es Java Application, ORTHO Java SDK, ORTHO Protocol / Native Bridge, ORTHO Host Service, Transport, ORTHO Fabric y finalmente Hardware. El versionado sigue SemVer para la API publica y la compatibilidad se define por la tupla SDK-Version, Fabric-Protocol-Version y Device-ABI-Version, que `OrthoRuntime` comprueba al abrir sesion y falla rapido si hay desajuste.

No se dispone de informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones de decodificacion, ya que no es un modelo generativo. La innovacion tecnica destacable es el caracter determinista del simulador y del trazado por ciclo, junto con la verificacion mecanica de teoremas en Lean4 y HOL Light.

## Capacidades

- API Java estable y tipada para dispositivos ORTHO-32, con objetos de valor inmutables y records.
- Envio de trabajos de tensores mediante `TensorJob` y operaciones como `TMUL`, con resultado que incluye ciclos y hash de traza.
- Trazado con precision de ciclo y comparacion de trazas mediante `TraceComparator` y `TraceHash`.
- Verificacion de teoremas con `TheoremId`, `TheoremResult` y verificacion cruzada.
- Modelo de seguridad basado en capacidades, permisos, contexto de seguridad y atestacion.
- Soporte de agentes con `AgentIntent`, `AgentTask`, `AgentResult` y `AgentCapability`.
- Simulador determinista integrado (`SimulatorTransport`) para desarrollo offline, CI y pruebas sin hardware.
- Abstraccion de transporte: el mismo codigo funciona sobre simulador, PCIe, USB, Ethernet o JNI nativo.
- Esquemas JSON publicados para `FabricCommand`, `FabricCompletion`, `ExecutionTrace`, `TheoremResult` y `Attestation`.
- Comprobacion de compatibilidad de versiones al abrir sesion.
- No se documentan capacidades de generacion de texto, vision, audio ni tool calling de modelos generativos.

## Casos de uso

- Desarrollo y pruebas de controladores ORTHO-32 sin hardware: el `SimulatorTransport` permite ejecutar la suite completa de integracion en CI con resultados deterministas, eliminando la dependencia de un dispositivo fisico.
- Automatizacion de pruebas de regresion de trazas: con `ExecutionTrace` y `TraceComparator` se pueden comparar trazas por ciclo entre versiones del SDK o del firmware y detectar cambios de comportamiento en el arbitraje.
- Verificacion formal en pipelines de integracion: los resultados de `TheoremResult` y la verificacion cruzada Lean4/HOL Light pueden incorporarse como puerta de calidad antes de desplegar en FPGA o ASIC.
- Prototipado de aplicaciones de computo tensorial en JVM: envio de operaciones `TMUL` con `CompletableFuture` y consumo de resultados mediante `Flow.Publisher` para integrar aceleracion tensorial en servicios Java existentes.
- Despliegue en entornos remotos de fabric: `EthernetTransport` permite que un servicio Java controle un fabric ORTHO remoto sobre UDP/TCP sin reescribir la logica de aplicacion.
- Control de acceso y auditoria: el modulo de seguridad con capacidades, permisos y atestaciones sirve para restringir que sesiones pueden emitir comandos de fabric y dejar rastro verificable.
- Integracion de agentes autonomos sobre hardware especializado: `AgentIntent` y `AgentTask` permiten modelar tareas de agente que se traducen en comandos de fabric ordenados por epoca.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona caracteristicas medibles de la arquitectura subyacente (unidad TMUL de 4 ciclos, determinismo H=0, 12 teoremas verificados), pero no incluye cifras de throughput, latencia ni comparaciones numericas.

## Requisitos de hardware

- VRAM estimada para inferencia: no aplica; no es un modelo neuronal.
- GPU recomendadas: no aplica.
- Cabe en GPU consumer: no aplica.
- CPU y memoria: se requiere Java 21 y Gradle 8.x para compilar; el simulador no necesita hardware ORTHO.
- Hardware opcional: dispositivo ORTHO-32 accesible por PCIe, USB o Ethernet, o mediante el puente JNI al ORTHO Host Service.
- Opciones de despliegue: artefacto Gradle `dev.ortho32:ortho32-sdk:0.1.0`, JARs por modulo, JAR agregado `ortho32-sdk.jar`, fuentes y Javadoc, con metadatos de publicacion Maven, compilaciones reproducibles, checksums y bloqueo de dependencias.
- Latencia y throughput: no disponibles; la model card solo indica que las completaciones llevan marcas de tiempo de ciclo arquitectonico en lugar de reloj de pared.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada SDKs comparables de la misma categoria (superficies de desarrollo Java para arquitecturas ORTHO deterministas con unidad de tensores y verificacion formal).

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona sobre lenguaje natural y no dispone de ventana de contexto ni de capacidades multimodales.
- La licencia es `snapkitty-tri-license`, una licencia personalizada; deben revisarse sus terminos en el enlace del repositorio antes de cualquier uso comercial.
- El repositorio registra 0 descargas y 0 likes, y la version publicada es 0.1.0; se trata de software en fase temprana con posible inestabilidad de API pese a la promesa de SemVer.
- La documentacion y los ejemplos estan en ingles; no se declaran idiomas soportados.
- La URL de clonado indicada en la model card apunta a `github.com/ortho32/ortho32-sdk-java`, mientras que la fuente citada al inicio es `github.com/SNAPKITTYWEST/ortho32-sdk-java`; conviene verificar cual es el repositorio canonico.
- El determinismo H=0 y la verificacion de teoremas se describen en la model card, pero no se aportan artefactos de validacion independientes en la informacion disponible.
- El uso en produccion requiere gestionar la compatibilidad de la tupla SDK, protocolo de fabric y ABI de dispositivo; un desajuste provoca fallo al abrir sesion.
- No se documentan sesgos, riesgo de alucinacion ni limitaciones de contexto por no tratarse de un modelo generativo.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/ortho32-sdk-java
- Licencia: https://huggingface.co/Snapkitty/ortho32-sdk-java/blob/main/LICENSE
- Codigo fuente citado en la model card: https://github.com/SNAPKITTYWEST/ortho32-sdk-java
- URL de clonado indicada en las instrucciones de compilacion: https://github.com/ortho32/ortho32-sdk-java
