# talyon/Talyon-Open-Trading-Models

## Resumen

Talyon Open Trading Models es una familia de modelos de pesos abiertos orientada a finanzas y trading, publicada por el usuario talyon en Hugging Face bajo licencia MIT. El repositorio agrupa cuatro componentes diferenciados: un especialista de decisión (Nexus-Nano), un meta-router consciente de regimenes (Nexus-MoE Router), un modelo de razonamiento financiero compacto (TradeLM INT8) y varios especialistas no decisionales (MacroRegime, TiltGuard, TailRisk, ExecCost y NewsPulse v2). La propuesta se centra en inferencia de latencia muy baja (del orden de microsegundos por barra en Nexus-Nano) y despliegue en entornos edge: Rust nativo, WebAssembly, Android/iOS y CPU en la nube.

Los modelos se distribuyen en tres formatos: safetensors para PyTorch y Candle, GGUF v3 con vocabulario BPE embebido y metadatos `talyon.*`, y grafos ONNX Opset 17 para DirectML, CoreML, NNAPI, TensorRT y WebGPU. El autor indica que el entrenamiento se realizó desde cero con validación walk-forward anual.

Es relevante ahora por su enfoque poco habitual (modelos financieros de tamano extremadamente reducido, con formatos orientados a edge) y, sobre todo, por la corrección publicada el 27 de diciembre de 2026: el autor retira sus resultados de TradeBench v1.0 y v1.1 y advierte de que ninguno de los modelos tiene una ventaja de trading demostrada. La ficha refleja esa advertencia como caveat central.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia heterogenea: ChebyKAN + Temporal GDP + Engram + Oblivious GBDT (Nexus-Nano); meta-router MoE (Nexus-MoE Router); Dory-2.0 looped attention + Engram N-gram memory (TradeLM INT8) |
| Parametros totales | No disponible (el autor no publica recuento de parametros; el repo figura con 0.0 GB) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (TradeLM INT8); GGUF v3 cuantizado; ONNX Opset 17 |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF v3, ONNX (Opset 17) |

## Arquitectura y entrenamiento

La familia combina enfoques no estandar. Nexus-Nano es un especialista de decisión descrito como ChebyKAN destilado con componentes Temporal GDP, Engram, Oblivious GBDT y simetria exacta BUY/SELL (sign-equivariant). Nexus-MoE Router actúa como meta-router consciente de regimenes que combina senales de especialistas con gating causal de spread y un mecanismo de auto-reparacion denominado LiveDriftGuard. TradeLM INT8 emplea atención looped Dory-2.0 junto con memoria N-gram Engram para razonamiento financiero y de riesgo. Los especialistas no decisionales cubren regimen macro (FRED), control de sesgo (TiltGuard), riesgo de cola (TailRisk), coste de ejecución (ExecCost) y senal de noticias (NewsPulse v2).

El entrenamiento se realizó desde cero con folds walk-forward anuales. No se especifica el numero de tokens, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO. Como innovacion destacable, el autor reporta paridad bit-exacta entre Rust y PyTorch en INT8 para TradeLM, y una latencia de aproximadamente 26 µs por barra en Nexus-Nano sobre un solo nucleo de CPU.

## Capacidades

- Decision de trading de baja latencia (Nexus-Nano), con simetria exacta entre senales BUY y SELL.
- Enrutado consciente de regimenes que combina senales de multiples especialistas (Nexus-MoE Router).
- Razonamiento financiero y de riesgo en lenguaje natural (TradeLM INT8), con generacion de texto a unos 272 tok/s en un nucleo de CPU.
- Deteccion de regimen macroeconomico a partir de datos FRED (MacroRegime).
- Control de sesgo direccional (TiltGuard), estimacion de riesgo de cola (TailRisk) y modelado de coste de ejecucion (ExecCost).
- Procesamiento de senal de noticias (NewsPulse v2).
- Ejecucion en Rust nativo, WebAssembly, Android/iOS y CPU en la nube.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: no disponible.

## Casos de uso

- Investigacion academica sobre modelos financieros compactos: los pesos en safetensors y ONNX permiten reproducir experimentos de decision y razonamiento con requisitos de computo minimos, adecuado para estudiar arquitecturas como ChebyKAN o atención looped en dominios financieros.
- Prototipado de pipelines de senales en edge: Nexus-Nano (~19 KB en GGUF) puede ejecutarse en microcontroladores o dispositivos moviles con latencia de decenas de microsegundos, util para validar ideas de ejecucion de baja latencia antes de escalar.
- Simulacion y backtesting de estrategias: los especialistas MacroRegime, TailRisk y ExecCost permiten construir entornos de simulacion que modelan regimen, riesgo de cola y costes, sin usar los pesos para operar en real.
- Monitorizacion de deriva de modelos en produccion: el componente LiveDriftGuard del meta-router sirve como referencia para disenar mecanismos de auto-reparacion y deteccion de cambios de regimen en sistemas de ML financiero.
- Analisis de noticias financieras: NewsPulse v2 puede emplearse en tareas de extraccion y clasificacion de senal informativa, integrado en pipelines de investigacion sobre impacto de noticias.
- Educacion y formacion en IA financiera: TradeLM INT8 (~2 MB) permite ejecutar un modelo de razonamiento financiero en portatiles o navegadores via WebAssembly, util para demostraciones docentes y talleres.
- Evaluacion de formatos de despliegue: el repositorio sirve como caso practico para comparar safetensors, GGUF v3 y ONNX en terminos de portabilidad y rendimiento en distintos runtimes.

## Benchmarks y rendimiento

El autor retira expresamente los resultados de TradeBench v1.0 y v1.1 por contener fallos. No se han publicado resultados de benchmarks validos en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no disponible. El autor no publica recuento de parametros y el repo figura con 0.0 GB; no debe inferirse tamano de pesos ni VRAM a partir de ese dato.
- GPU recomendadas: no disponible. El enfoque declarado es CPU y edge (Rust, WebAssembly, Android/iOS, DirectML, CoreML, NNAPI, TensorRT, WebGPU).
- Cabe en GPU consumer: no disponible; el diseno apunta a ejecucion en CPU y dispositivos moviles.
- Opciones de despliegue: Rust nativo (`crates/talyon-ai`), WebAssembly en navegador, Android/iOS, ONNX Runtime (DirectML, CoreML, NNAPI, TensorRT, WebGPU), PyTorch y Candle via safetensors, y GGUF v3.
- Latencia y throughput reportados por el autor: Nexus-Nano ~26 µs por barra en un nucleo de CPU; TradeLM INT8 ~272 tok/s en un nucleo de CPU; coste declarado de $0 en local o ~$0,10 por 1M en hosting.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye modelos comparables de la misma categoria (modelos financieros de pesos abiertos o especialistas de decision de baja latencia).

## Limitaciones y advertencias

- El autor retira los resultados de TradeBench v1.0 y v1.1 y afirma que ninguno de los modelos tiene una ventaja de trading demostrada; en todas las barras horarias de cuatro pares de divisas entre 2021 y 2026, un modelo entrenado igual que el modelo intradia perdio dinero.
- Uso declarado solo para investigacion, no para operar.
- Riesgo de alucinacion y de fallo en cambios de regimen, segun la propia advertencia del autor.
- Sesgos conocidos: no disponible.
- Limitaciones de contexto e idioma: no disponible.
- Licencia MIT: permite uso comercial, pero el autor desaconseja explicitamente el uso para trading real.
- El recuento de parametros no esta verificado y el tamano del repo es 0.0 GB; no deben inferirse requisitos de memoria a partir de esos datos.
- El pipeline de Hugging Face figura como no disponible.

## Enlaces

- Hugging Face: https://huggingface.co/talyon/Talyon-Open-Trading-Models
- Pagina de benchmarks y explicacion de la correccion: https://talyontrading.com/benchmarks
