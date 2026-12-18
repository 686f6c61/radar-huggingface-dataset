# webtvmedianet/wwebtvmedia

## Resumen

wwebtvmedia es un repositorio experimental publicado por el usuario webtvmedianet en Hugging Face que agrupa varias piezas de una suerte de laboratorio generativo: un generador de codigo maquina RISC-V de 64 bits (RV64IM) a nivel de byte, un generador de imagenes condicionado por texto basado en VAE y flow matching, un generador de codigo autoregresivo con cache KV exportable a ONNX y un vectorizador SVG diferenciable. El componente principal es un transformer causal a nivel de byte de aproximadamente 10,8 millones de parametros (`CodeGenerator`) que emite instrucciones RV64IM directamente desde prompts en lenguaje natural, verificadas en bucle mediante un emulador SoC en Python puro (`riscv_emu.py`) y ajustadas con REINFORCE anclado por KL.

El modelo no es un LLM de proposito general ni compite en la categoria de modelos conversacionales: es un artefacto de investigacion muy compacto, orientado a la generacion de binarios para la ISA RV64IM bajo ABI LP64 y a la experimentacion con tecnicas de RL sobre generacion de codigo. Su relevancia actual es acotada pero interesante para quienes trabajan en compiladores, agentes de sintesis de codigo o despliegue en hardware RISC-V de bajo coste. El repositorio ocupa unos 0,5 GB e incluye pesos en PyTorch y exportaciones ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal a nivel de byte (`CodeGenerator`); incluye tambien un VAE con red de flujo rectificado (`DriftNetwork`) para imagenes |
| Parametros totales | ~10,8 millones (generador de codigo RV64IM); resto de componentes no disponible |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles y codigo (`en`, `code`) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`) y ONNX (`wwebtvmedia_code_generator.onnx`, `wwebtvmedia_image_generator.onnx`) |

## Arquitectura y entrenamiento

El generador de codigo es un transformer causal a nivel de byte que produce palabras de 32 bits little-endian correspondientes a instrucciones RV64IM. El entrenamiento combina preentrenamiento supervisado (el checkpoint citado en la model card corresponde a la epoca 193 con perdida 0,000375) y un ajuste posterior con REINFORCE anclado por KL (`train-riscv-rl`), donde la recompensa se obtiene ejecutando el binario generado en un emulador RV64IM en Python puro con contabilidad de ciclos, comprobacion de limites PMP y watchdog de 200.000 ciclos. El emulador modela un SoC asimetrico con un arena de codigo RWX en `0x8010_0000` (64 KB), una pila/mailbox RW en `0x8100_0000` (64 KB) y captura de traps (`mcause`, `mepc`, `mtval`).

El resto del repositorio incluye un generador de imagenes condicionado por prompt formado por un VAE y una red de flow matching rectificado con EMA e integracion ODE RK4, entrenado sobre CIFAR-10 con captions sinteticos y exportado como grafo ONNX de batch dinamico; un generador de codigo autoregresivo con cache KV de coste O(n) y exportacion ONNX con estado, verificado bit a bit frente a la decodificacion greedy en PyTorch; y un vectorizador SVG diferenciable (`svg_fit.py`) que optimiza primitivas vectoriales (elipses) contra imagenes objetivo o SVG generados por un LLM.

## Capacidades

- Generacion directa de codigo maquina RV64IM (instrucciones de 32 bits little-endian, sin extension C comprimida) a partir de prompts en lenguaje natural.
- Soporte de la base entera RV64I (aritmetica, desplazamientos, saltos, `JAL`/`JALR`, cargas y almacenes `LB`/`LH`/`LW`/`LD` y `SB`/`SH`/`SW`/`SD`, `LUI`, `AUIPC`, operaciones de palabra `*W`) y de la extension `M` (`MUL`, `MULH`, `MULHSU`, `MULHU`, `DIV`, `DIVU`, `REM`, `REMU`, `MULW`, `DIVW`, `DIVUW`, `REMW`, `REMUW`).
- Convencion de llamada LP64: argumentos en `a0`/`a1`, retorno en `a0`, centinela de retorno en `ra` (`0xFFFF_FFFF_FFFF_FFFC`) y salida mediante `ret` (`67 80 00 00`).
- Verificacion en bucle mediante emulador RV64IM integrado con contabilidad de ciclos y captura de traps (instruccion ilegal `mcause=2`, fallos PMP `mcause=5/7`).
- Generacion de imagenes condicionada por texto (VAE + flow matching) sobre CIFAR-10 con exportacion ONNX de batch dinamico.
- Generacion de codigo autoregresivo con cache KV y exportacion ONNX con estado.
- Vectorizacion SVG diferenciable en PyTorch puro.
- Capacidades multilingues limitadas a ingles y codigo.

## Casos de uso

- Sintesis de kernels RV64IM para experimentacion en compiladores: el modelo puede generar secuencias cortas de instrucciones (sumas, GCD, rutinas aritmeticas) que se validan automaticamente en el emulador integrado, lo que permite estudiar recompensas basadas en ejecucion sin necesidad de un toolchain externo.
- Prototipado de agentes de generacion de codigo con RL: el bucle REINFORCE con verificacion en emulador sirve como banco de pruebas para investigar tecnicas de ajuste por refuerzo en dominios donde la recompensa es binaria (el binario ejecuta o no ejecuta correctamente).
- Despliegue en placas RISC-V de bajo coste: los binarios generados son compatibles con cualquier nucleo RV64GC (subconjunto de `RV64IMAFDC`), por lo que pueden ejecutarse en placas como Milk-V Duo, Sipeed LicheeRV Nano, StarFive VisionFive 2 o Kendryte K230 en modo nativo o mediante un arnes ELF.
- Emulacion y validacion en QEMU: la maquina `virt` de QEMU coloca la DRAM en `0x8000_0000`, alineandose con el arena `0x8010_0000`, lo que facilita ejecutar los binarios generados fuera del emulador Python.
- Generacion de imagenes sinteticas de baja resolucion: el VAE con flow matching exportado a ONNX permite producir imagenes condicionadas por prompt en entornos con recursos muy limitados, util como componente de demostracion o de investigacion sobre flow matching.
- Vectorizacion de imagenes a SVG: `svg_fit.py` puede ajustar primitivas vectoriales a imagenes objetivo o a SVG generados por un LLM, util en pipelines de conversion raster a vectorial.
- Educacion e investigacion en arquitecturas RISC-V: el repositorio documenta de forma detallada el mapa de memoria, el modelo PMP y las convenciones de llamada, lo que lo convierte en material didactico para estudiar generacion de codigo maquina y verificacion formal ligera.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card incluye ejemplos verificados (suma de dos enteros y calculo de GCD) con desensamblado y resultado del emulador, pero no tablas comparativas con MMLU, HumanEval, GSM8K ni metricas equivalentes.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~10,8 millones de parametros en el generador de codigo, la huella en fp32 es de decenas de MB, por lo que cabe holgadamente en cualquier GPU consumer.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060 o superior) es suficiente para el generador de codigo; el entrenamiento se describe como viable en una sola GPU o en instancias alquiladas de Vast.ai.
- Cabe en GPU consumer: si, con margen amplio para el componente de codigo; el componente de imagenes (VAE + flow matching sobre CIFAR-10) tambien es de baja huella.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (grafos exportados con y sin estado), y ejecucion de los binarios generados en QEMU (`qemu-riscv64`, `qemu-system-riscv64 -machine virt`) o en hardware RISC-V real.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de generacion de codigo maquina RISC-V a nivel de byte con RL en bucle ni de VAE con flow matching condicionado por texto de este tamano.

## Limitaciones y advertencias

- El modelo es un artefacto de investigacion muy compacto (~10,8 millones de parametros) y no un LLM de proposito general: no debe esperarse razonamiento complejo, conversacion multi-turno ni cobertura amplia de tareas.
- La generacion de codigo maquina se limita a RV64IM bajo LP64; no emite instrucciones comprimidas (extension C) ni extensiones de punto flotante o vectoriales.
- Los binarios generados no son compatibles con microcontroladores RISC-V de 32 bits como ESP32-C3/C6 (`RV32IMC`) o CH32V003 (`RV32EC`) por diferencias de XLEN y por las instrucciones `*W` propias de RV64.
- El emulador integrado impone un watchdog de 200.000 ciclos y limites PMP estrictos; los programas generados que excedan esos limites fallaran aunque sean logicamente correctos.
- Riesgo de alucinacion en la generacion de instrucciones: el ajuste con RL y la verificacion en emulador mitigan parcialmente el problema, pero no lo eliminan; se recomienda validar siempre los binarios con `riscv64-linux-gnu-objdump` y ejecucion en emulador antes de usarlos.
- Cobertura linguistica limitada a ingles y codigo; no hay soporte declarado de castellano ni de otros idiomas naturales.
- La licencia MIT permite uso comercial y modificacion, pero el autor no ofrece garantias ni soporte; el numero de descargas y likes es cero en el momento de la consulta, lo que sugiere un proyecto recien publicado y sin validacion comunitaria.
- El repositorio mezcla varios componentes heterogeneos (generador de codigo, generador de imagenes, vectorizador SVG) bajo un mismo ID, lo que puede complicar su integracion en pipelines de produccion.

## Enlaces

- Hugging Face: https://huggingface.co/webtvmedianet/wwebtvmedia
- No se han encontrado en la informacion proporcionada otros enlaces (paper, blog, repositorio de codigo o demos) asociados al modelo.
