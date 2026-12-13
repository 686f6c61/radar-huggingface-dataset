# Snapkitty/sovereign-doorbell

## Resumen

Sovereign Doorbell es un repositorio de hardware y software de bajo nivel publicado por el usuario Snapkitty en Hugging Face. No se trata de un modelo de lenguaje ni de un modelo de IA: es un conjunto de artefactos que incluyen ensamblador x86_64, RTL en Chisel 6.2, pruebas formales en Lean 4 e Idris 2, y documentación de una arquitectura de disparo por hardware (doorbell) para una supuesta tela determinista denominada ORTHO-32-T. El autor declarado en la model card es Ahmad Ali Parr, vinculado a un fideicomiso denominado Bel Esprit D'Accord Irrevocable Trust.

El contenido describe un mecanismo de seis instrucciones para medir de forma determinista el tiempo de ida y vuelta de una escritura MMIO sobre PCIe en CPUs AMD Zen 4, usando una secuencia de barreras de memoria (sfence, lfence, rdtsc) y una lectura no publicada para forzar la serialización. El objetivo declarado es eliminar la varianza temporal en un entorno de hipervisor de tipo 1 con planificación TDMA.

La relevancia de esta ficha es limitada para el público habitual de evaluación de modelos: no hay pesos, no hay pipeline de inferencia, no hay tokenizador ni datos de entrenamiento. Las etiquetas del repositorio (hardware, asm, verilog) y la licencia personalizada (snapkitty-tri-license) confirman que se trata de un proyecto de ingeniería de sistemas, no de un modelo fundacional. Cualquier evaluación como modelo de IA debe concluir que no aplica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No es un modelo de IA; artefactos de hardware y bajo nivel (x86_64 asm, Chisel 6.2 RTL, Lean 4, Idris 2) |
| Parametros totales | no disponible (no aplica) |
| Parametros activos | no disponible (no aplica) |
| Longitud de contexto | no disponible (no aplica) |
| Tipos de cuantizacion | no disponible (no aplica) |
| Idiomas soportados | no disponible |
| Licencia | snapkitty-tri-license (la model card menciona BSL-1.1 en el badge) |
| Formato de pesos | no disponible (no hay pesos; el contenido es codigo fuente y RTL) |

## Arquitectura y entrenamiento

No existe entrenamiento ni arquitectura de red neuronal. El repositorio documenta un mecanismo de notificacion hardware denominado doorbell kick: el hipervisor escribe en una direccion MMIO vigilada por el hardware para indicar que hay trabajo listo. La model card describe el problema de la escritura publicada (posted write) en PCIe, donde la CPU retira la instruccion mov en 40-60 ciclos sin garantia de que el paquete haya llegado al fabric, y propone una secuencia de seis instrucciones que combina sfence para drenar buffers de write-combining, lfence y rdtsc para timestamps serializados, una escritura publicada, una lectura no publicada que no puede adelantar a la escritura previa segun las reglas de ordenacion de PCIe, y una resta final para obtener los ciclos exactos de ida y vuelta.

El resto de la arquitectura descrita incluye un puente ABI entre Windows x64 y System V AMD64 (woz_abi_thunk), una SMMU con SRAM de doble puerto en ping-pong (SmmuShadowRam), un walker de tablas de paginas con pipeline fijo de 3 ciclos, un cluster lockstep con desfase temporal de 2 ciclos, una red en chip determinista con planificacion TDMA y un ancla de fase theta = 89/2462, y un sello WORM con cadena SHA-256 y firma Ed25519. La model card afirma verificacion formal con Lean 4 e Idris 2 y cero sorry en las pruebas, pero no se aportan los artefactos de prueba en la informacion disponible.

## Capacidades

- No es un modelo de lenguaje: no genera texto, no razona, no escribe codigo de forma generativa ni resuelve matematicas.
- Define una primitiva de sincronizacion hardware para medir latencia de ida y vuelta de PCIe con precision de ciclo.
- Proporciona un puente ABI entre convenciones de llamada Windows x64 y System V AMD64.
- Documenta una SMMU con doble banco y un walker de tablas de paginas de latencia constante.
- Describe un cluster lockstep con aislamiento de fallos y compuerta NoC.
- Incluye un esquema de sellado WORM con cadena de hashes SHA-256 y firmas Ed25519.
- No soporta tool calling, function calling, agentes, razonamiento multi-paso ni capacidades multilingues.

## Casos de uso

- Medicion de latencia PCIe en hipervisores: la secuencia de seis instrucciones permite obtener el tiempo real de ida y vuelta de una escritura MMIO en lugar del tiempo de retirada de la CPU, util para caracterizar el fabric en sistemas Zen 4.
- Depuracion de ordenacion de memoria en drivers: el uso de sfence y lfence documentado sirve como referencia para garantizar que las escrituras previas se drenan antes de notificar al dispositivo.
- Integracion en entornos de virtualizacion determinista: el mecanismo encaja en arquitecturas con planificacion TDMA donde la jitter de temporizacion rompe la agenda de ranuras.
- Puente entre ABIs en modulos de kernel o hipervisor: el thunk descrito facilita llamar codigo compilado para System V desde un host Windows x64.
- Verificacion formal de rutinas de bajo nivel: el uso de Lean 4 e Idris 2 como herramientas de prueba puede servir de plantilla para validar rutinas de sincronizacion.
- Auditoria de integridad de eventos: el sello WORM con cadena SHA-256 y firma Ed25519 es aplicable a registros de eventos de hardware que requieran no repudio.
- Referencia docente sobre coherencia y ordenacion de memoria: la documentacion de barreras y lecturas no publicadas es material didactico para cursos de arquitectura de computadores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- No aplica VRAM: no hay pesos ni inferencia de red neuronal.
- CPU de referencia citada: AMD Zen 4, por su comportamiento de escrituras MMIO publicadas sobre PCIe.
- Entorno de ejecucion: hipervisor de tipo 1 con acceso a MMIO y capacidad de medir rdtsc de forma serializada.
- Herramientas de desarrollo mencionadas: Chisel 6.2 para RTL, Lean 4 e Idris 2 para pruebas formales, ensamblador x86_64.
- Opciones de despliegue: no disponible; no hay artefactos de inferencia (vLLM, llama.cpp, Ollama o TGI no aplican).
- Latencia y throughput: la model card cita 40-60 ciclos para la retirada de la escritura publicada, pero no proporciona cifras de ida y vuelta del fabric ni de throughput.

## Comparativa con modelos similares

No disponible. No existen modelos de IA comparables porque el repositorio no contiene un modelo de aprendizaje automatico. En el ambito de mecanismos doorbell y sincronizacion PCIe, las alternativas serian especificaciones de la propia industria (por ejemplo, las reglas de ordenacion de PCIe y las barreras de memoria de Intel y AMD), pero no se dispone de datos comparativos en la informacion proporcionada.

## Limitaciones y advertencias

- No es un modelo de IA: no debe evaluarse ni desplegarse como tal; las etiquetas de Hugging Face no implican capacidades generativas.
- La model card esta incompleta en la informacion proporcionada: el diagrama de la SMMU queda truncado y no se incluyen los artefactos de prueba formales.
- La licencia es ambigua: el campo license indica "other" con nombre snapkitty-tri-license, mientras el badge del README muestra BSL-1.1; es necesario revisar el archivo LICENSE antes de cualquier uso comercial.
- La model card declara "patent pending" sin numero de solicitud ni oficina, lo que no constituye una garantia legal.
- Las afirmaciones de verificacion formal ("zero sorry") no se pueden comprobar sin acceso a los directorios lean/ e idris/.
- El repositorio tiene cero descargas y cero likes, y no hay evidencia de revision independiente.
- Los identificadores del fideicomiso y el EIN citados en la model card no han sido verificados en la informacion disponible.
- El contenido esta orientado a hardware x86_64 y PCIe; no es portable a otros entornos sin trabajo adicional.

## Enlaces

- Hugging Face: https://huggingface.co/Snapkitty/sovereign-doorbell
- Repositorio GitHub citado: https://github.com/SNAPKITTYWEST/sovereign-doorbell
- Licencia: https://huggingface.co/Snapkitty/sovereign-doorbell/blob/main/LICENSE
