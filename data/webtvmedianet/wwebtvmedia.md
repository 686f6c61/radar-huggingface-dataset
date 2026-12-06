# webtvmedianet/wwebtvmedia

## Resumen

wwebtvmedia es un repositorio experimental publicado por el usuario webtvmedianet en Hugging Face que no debe confundirse con un modelo de lenguaje convencional. Se trata de un laboratorio generativo "end-to-end" que agrupa cuatro componentes entrenables en una sola GPU: un generador de codigo maquina RISC-V 64-bit (RV64IM) a partir de prompts en lenguaje natural, un generador de imagenes condicionado por texto (VAE + Rectified Flow Matching), un generador de codigo a nivel de byte con KV-cache exportable a ONNX y un vectorizador SVG diferenciable en PyTorch puro.

El componente principal es `CodeGenerator`, un transformer causal a nivel de byte de aproximadamente 10,8 millones de parametros que emite directamente palabras de 32 bits little-endian en ensamblador RV64IM, verificadas en bucle por un emulador SoC escrito en Python (`riscv_emu.py`) y ajustado con REINFORCE anclado por KL. El repositorio ocupa 0,1 GB y se distribuye bajo licencia MIT.

Es relevante por su enfoque poco habitual: generacion de binarios nativos verificables en lugar de texto, con un sandbox de memoria asimetrico (arena de codigo RWX en `0x8010_0000`, mailbox/stack en `0x8100_0000`) y un watchdog de 200.000 ciclos. No obstante, el modelo tiene cero descargas y cero likes en el momento de la consulta, y su model card mezcla varias lineas de trabajo independientes, por lo que debe evaluarse como prototipo de investigacion mas que como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer causal a nivel de byte (componente `CodeGenerator`); VAE + Rectified Flow Matching (`DriftNetwork`) para imagenes |
| Parametros totales | ~10,8 M (generador de codigo RV64IM); resto de componentes no disponible |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | en, code |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pth`, checkpoint `vast_outputs/code_checkpoint.pth`); exportacion ONNX (`wwebtvmedia_image_generator.onnx`, `wwebtvmedia_code_generator.onnx`) |

## Arquitectura y entrenamiento

El generador de codigo es un transformer causal a nivel de byte que produce palabras de 32 bits little-endian directamente, sin pasar por un ensamblador intermedio. El entrenamiento combina un ajuste supervisado (el checkpoint citado corresponde a la epoca 193 con perdida 0,000375) con un bucle de RL basado en REINFORCE anclado por KL (`train-riscv-rl`), donde la recompensa proviene de la verificacion del binario en el emulador RV64IM integrado. El emulador modela un SoC asimetrico con proteccion de memoria fisica (PMP), contador de ciclos y captura de traps (`mcause`, `mepc`, `mtval`), incluyendo instrucciones ilegales, accesos desalineados y faltas de lectura/escritura.

El segundo componente es un VAE condicionado por prompt combinado con un `DriftNetwork` de flow matching rectificado, con media movil exponencial (EMA) e integracion ODE RK4, entrenado sobre CIFAR-10 con captions sinteticos y exportado como grafo ONNX con batch dinamico. El tercer componente es el generador de codigo a nivel de byte con decodificacion autoregresiva O(n) mediante KV-cache y exportacion ONNX con estado, verificada bit a bit contra la decodificacion greedy de PyTorch. El cuarto es un rasterizador diferenciable de elipses en PyTorch puro (`svg_fit.py`) que optimiza primitivas vectoriales contra imagenes objetivo o SVGs generados por un LLM. No se detalla el numero de tokens de entrenamiento ni la composicion exacta del dataset en la informacion disponible.

## Capacidades

- Generacion de codigo maquina RISC-V 64-bit (`RV64IM`, ABI `lp64`) directamente desde prompts en lenguaje natural.
- Verificacion en bucle de los binarios generados mediante emulador RV64IM en Python puro con conteo de ciclos y PMP.
- Generacion de imagenes condicionadas por texto mediante VAE + flow matching rectificado (entrenado en CIFAR-10).
- Generacion de codigo a nivel de byte con decodificacion autoregresiva y KV-cache.
- Exportacion a ONNX con estado y batch dinamico para los componentes de codigo e imagen.
- Vectorizacion SVG diferenciable: optimizacion de primitivas (elipses) contra imagenes o SVGs.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: limitadas a ingles y codigo.
- Capacidades especiales: emulacion RV64IM integrada, RL con verificacion en bucle, integracion ODE RK4.

## Casos de uso

- Generacion de kernels RV64IM para plataformas RISC-V embebidas: el modelo emite palabras de 32 bits listas para cargar en una arena RWX a `0x8010_0000`, lo que permite prototipar rutinas aritmeticas (sumas, GCD) sin escribir ensamblador a mano.
- Verificacion automatica de binarios en CI: el emulador `riscv_emu.py` con watchdog de 200.000 ciclos y captura de traps permite validar que el codigo generado no incurre en instrucciones ilegales o accesos fuera de los limites PMP antes de desplegarlo.
- Investigacion en RL para generacion de codigo: el bucle REINFORCE anclado por KL con recompensa basada en ejecucion real es un banco de pruebas reproducible en una sola GPU para estudiar tecnicas de reward shaping en dominios verificables.
- Generacion de imagenes sinteticas de bajo coste: el pipeline VAE + DriftNetwork exportado a ONNX permite generar imagenes condicionadas por prompt en entornos sin GPU dedicada, util para prototipos de data augmentation.
- Vectorizacion de graficos para pipelines de diseno: `svg_fit.py` optimiza primitivas vectoriales contra imagenes objetivo, aplicable a conversion de raster a SVG en herramientas de diseno grafico.
- Despliegue en hardware RISC-V de bajo coste: los binarios generados son ejecutables nativamente en placas RV64GC como Milk-V Duo (desde unos 5-10 USD) o StarFive VisionFive 2, lo que abre la puerta a offloading de workers en SoC asimetricos.
- Emulacion y docencia de ISA RISC-V: el emulador puro en Python y los ejemplos verificados con `riscv64-linux-gnu-objdump` sirven como material didactico para estudiar codificacion de instrucciones y traps.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente aporta ejemplos verificados de ejecucion:

| Ejemplo | Prompt | Bytes generados | Resultado del emulador |
|---|---|---|---|
| Suma `a0 + a1` | "rv64: add two integers a + b" (a0=4, a1=5) | 8 B (`3305b50067800000`) | ok=True, a0=9, 2 ciclos |
| GCD `gcd(a, b)` | "rv64: gcd of a and b" (a0=48, a1=18) | 32 B | verificado con objdump y emulador |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con ~10,8 M de parametros el generador de codigo es extremadamente ligero y cabe holgadamente en cualquier GPU consumer moderna.
- GPU recomendadas: cualquier GPU consumer (RTX 3060 o superior) es suficiente para entrenamiento e inferencia del componente de codigo; la model card menciona instancias alquiladas en Vast.ai como opcion de entrenamiento.
- Cabe en GPU consumer: si, con amplio margen.
- Opciones de despliegue: PyTorch nativo, ONNX Runtime (grafos exportados), emulador RV64IM en Python puro y QEMU (`qemu-riscv64` / `qemu-system-riscv64 -machine virt`) para ejecutar los binarios generados.
- Latencia y throughput estimados: no disponible; el emulador reporta conteo de ciclos por ejecucion (2 ciclos en el ejemplo de suma), pero no se publican metricas de rendimiento del modelo.
- Hardware de destino de los binarios: placas RV64GC como StarFive VisionFive 2, Milk-V Duo, Sipeed LicheeRV Nano, Kendryte K230 y SiFive HiFive Premier P550 / Unmatched; FPGA soft-core (VexRiscv64, Rocket, CVA6) para coincidencia exacta con RV64IM. Los microcontroladores RV32 (ESP32-C3/C6, CH32V003) no son compatibles.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (generacion de binarios RISC-V o laboratorios generativos multimodales empaquetados). Se trata de un repositorio con cero descargas y cero likes, sin referencias a trabajos previos en la model card.

## Limitaciones y advertencias

- Proyecto con cero descargas y cero likes: sin evidencia de uso o validacion por parte de la comunidad.
- La model card agrupa cuatro lineas de trabajo heterogeneas (binarios RISC-V, imagenes, codigo byte-level, SVG); no queda claro el estado de madurez de cada componente ni si comparten pesos.
- El generador de codigo esta limitado a `RV64IM` (sin extensiones de coma flotante, atomics ni comprimidas `C`), lo que restringe el tipo de kernels que puede emitir.
- Los ejemplos verificados son funciones triviales (suma y GCD); no hay evidencia de generacion de codigo de mayor complejidad.
- Riesgo de alucinacion en la generacion de instrucciones: el emulador mitiga parcialmente este riesgo al verificar en bucle, pero no se documenta la tasa de exito fuera de los ejemplos citados.
- Idiomas soportados limitados a ingles y codigo; no se declara soporte de castellano.
- Licencia MIT: permite uso comercial, pero al ser un prototipo de investigacion conviene auditar los pesos y la procedencia de los datos (CIFAR-10 y captions sinteticos) antes de integrarlo en produccion.
- El componente de imagenes se entrena en CIFAR-10 (32x32), por lo que su calidad y resolucion estan acotadas a ese dominio.
- No se detalla el numero de tokens de entrenamiento ni la composicion del dataset, lo que dificulta evaluar la cobertura del modelo.

## Enlaces

- Hugging Face: https://huggingface.co/webtvmedianet/wwebtvmedia
- Emulador RV64IM integrado: `riscv_emu.py` (incluido en el repositorio)
- Vectorizador SVG diferenciable: `svg_fit.py` (incluido en el repositorio)
- Checkpoint citado: `vast_outputs/code_checkpoint.pth` (epoca 193, perdida 0,000375)
- Grafos ONNX: `wwebtvmedia_image_generator.onnx`, `wwebtvmedia_code_generator.onnx`
- QEMU RISC-V: https://www.qemu.org/
- StarFive VisionFive 2: https://www.starfivetech.com/
- Milk-V Duo: https://milkv.io/duo
- Sipeed LicheeRV Nano: https://wiki.sipeed.com/hardware/en/lichee/RV_Nano/1_intro.html
- Kendryte K230 (CanMV-K230): https://www.kendryte.com/
- SiFive HiFive Premier P550 / Unmatched: https://www.sifive.com/boards
