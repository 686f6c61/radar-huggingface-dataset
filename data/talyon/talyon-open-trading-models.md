# talyon/Talyon-Open-Trading-Models

## Resumen

Talyon Open Trading Models es una familia de modelos de IA financiera de pesos abiertos publicada por talyon, entrenada desde cero con validacion walk-forward anual y orientada a ejecucion de baja latencia en entornos controlados: Rust puro, WebAssembly en navegador, Android/iOS y CPU en la nube. La coleccion reune cuatro componentes principales: Nexus-Nano (especialista de decision tipo "System 1" de unos 19 KB en GGUF y unas 26 microsegundos por barra en un nucleo de CPU), Nexus-MoE Router (meta-router consciente de regimen), TradeLM INT8 (modelo de razonamiento financiero y de riesgo de unos 2,0 MB en GGUF v3, con unas 272 tokens por segundo en un nucleo de CPU) y varios especialistas no decisionales como MacroRegime, TiltGuard, TailRisk, ExecCost y NewsPulse v2.

Su relevancia radica en la combinacion de formatos de despliegue muy amplios (safetensors, GGUF v3 y ONNX Opset 17) con un enfoque de inferencia en el borde (edge AI) y paridad bit-exacta entre Rust y PyTorch para la variante INT8. El hecho de incluir las tres representaciones de pesos en el mismo repositorio facilita su integracion tanto en pipelines de Python como en motores nativos y en runtime web.

No obstante, la informacion disponible es limitada en aspectos clave: no se publican idiomas soportados, parametros totales, longitud de contexto, ni datos numericos de benchmarks en la model card, y el tamano del repositorio figura como 0,0 GB. La ficha refleja estos huecos de forma explicita.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia heterogenea: ChebyKAN + Temporal GDP + Engram + Oblivious GBDT + Sign-Equivariant (Nexus-Nano); meta-router con causal spread gating (Nexus-MoE Router); Dory-2.0 looped attention + Engram N-gram memory (TradeLM INT8) |
| Parametros totales | No disponible |
| Parametros activos | No disponible (existe un componente denominado Nexus-MoE Router, pero no se detallan parametros activos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF v3 cuantizado (vocabulario BPE embebido y metadatos `talyon.*`); TradeLM en INT8 con paridad bit-exacta Rust/PyTorch; safetensors sin cuantizar segun la model card |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | `.safetensors`, `.gguf` (v3), `.onnx` (Opset 17) |

## Arquitectura y entrenamiento

La familia no sigue un unico esquema transformer. Nexus-Nano se describe como un especialista de decision "System 1" que combina ChebyKAN (redes Kolmogorov-Arnold con bases de Chebyshev), un modulo Temporal GDP, memoria tipo Engram, un Oblivious GBDT y una capa de simetria sign-equivariante que garantiza la simetria exacta BUY <-> SELL. Nexus-MoE Router actua como meta-enrutador consciente del regimen de mercado, agregando senales de los especialistas con "causal spread gating" y un mecanismo de autorreparacion denominado LiveDriftGuard. TradeLM INT8 emplea una atencion en bucle Dory-2.0 junto con memoria N-gram tipo Engram para razonamiento financiero y de riesgo, con cuantizacion INT8 y paridad bit-exacta entre las implementaciones en Rust y PyTorch.

El entrenamiento se realizo desde cero con validacion walk-forward anual (folds por ano), lo que sugiere un diseno temporalmente out-of-sample para evitar fuga de informacion. No se especifican el numero de tokens de entrenamiento, la composicion del dataset, ni si se emplearon tecnicas de RLHF o DPO. Los especialistas no decisionales (MacroRegime, TiltGuard, TailRisk, ExecCost y NewsPulse v2) complementan a los modelos principales con funciones acotadas de regimen macro, control de sesgo (tilt), riesgo de cola, coste de ejecucion y analisis de noticias.

## Capacidades

- Generacion de decisiones de trading (BUY/SELL/HOLD) con simetria exacta entre compra y venta gracias a la capa sign-equivariante de Nexus-Nano.
- Enrutamiento meta de senales por regimen de mercado con causal spread gating y autorreparacion ante deriva (LiveDriftGuard).
- Razonamiento financiero y de riesgo en lenguaje natural en TradeLM INT8, orientado a tareas acotadas de analisis.
- Especialistas auxiliares: clasificacion de regimen macro, control de tilt, evaluacion de riesgo de cola, estimacion de costes de ejecucion y procesamiento de noticias (NewsPulse v2).
- Ejecucion de baja latencia: aproximadamente 26 microsegundos por barra en Nexus-Nano y unas 272 tokens por segundo en TradeLM INT8, ambos sobre un nucleo de CPU.
- Despliegue multiplataforma: Rust nativo, WebAssembly en navegador (WebGPU), Android/iOS (NNAPI/CoreML) y DirectML/TensorRT.
- Soporte de tool calling / function calling y de agentes multi-paso: no disponible.
- Capacidades multilingues: no disponible.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Motor de senales de trading de alta frecuencia en el borde: Nexus-Nano puede desplegarse en un servidor CPU o incluso en dispositivos empotrados y emitir una decision por barra en ~26 microsegundos, lo que permite reaccionar a ticks sin depender de la nube.
- Enrutamiento adaptativo por regimen: Nexus-MoE Router combinaria las salidas de varios especialistas y aplicaria causal spread gating para decidir que senal ponderar cuando cambian las condiciones de mercado, reduciendo falsos positivos en cambios bruscos.
- Razonamiento de riesgo en lenguaje natural: TradeLM INT8 generaria explicaciones breves y evaluaciones de riesgo sobre una operacion o cartera, con un coste computacional muy bajo (2 MB) apto para su inclusion en un panel de control local.
- Gestion de riesgo de cola y coste de ejecucion: los especialistas TailRisk y ExecCost se integrarian en un bucle de pre-trade para estimar perdidas extremas y costes de slippage antes de enviar la orden.
- Procesamiento de noticias para alertas: NewsPulse v2 analizaria titulares y notas para disparar avisos o filtrar senales antes de que lleguen al motor de decision.
- Filtros anti-tilt en trading discrecional: TiltGuard monitorizaria el comportamiento del operador o de la estrategia y bloquearia operaciones cuando detecte patrones de sesgo.
- Despliegue en navegador y apps moviles: gracias a WebAssembly, NNAPI y CoreML, los modelos pueden ejecutarse en el dispositivo del usuario final sin enviar datos financieros a un servidor.
- Educacion y evaluacion reproducible: la combinacion de safetensors, GGUF y ONNX junto con los cuadernos de benchmark publicos permitiria replicar experimentos en un entorno de investigacion.

## Benchmarks y rendimiento

La model card menciona una suite de benchmarks interactiva (Talyon-TradeBench v1.4) y un repositorio de auditoria, pero no incluye cifras concretas de rendimiento predictivo (por ejemplo, rentabilidad, Sharpe, acierto o F1) en la informacion disponible. Los unicos numeros publicados son metricas de eficiencia:

| Metrica | Modelo | Valor |
|---|---|---|
| Tamano del fichero | Nexus-Nano | ~19 KB (GGUF) |
| Latencia por barra (1 nucleo CPU) | Nexus-Nano | ~26 microsegundos |
| Tamano del fichero | TradeLM INT8 | ~2,0 MB (GGUF v3) |
| Velocidad de generacion (1 nucleo CPU) | TradeLM INT8 | ~272 tokens/s |
| Paridad numerica | TradeLM INT8 | bit-exacta Rust <-> PyTorch |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K u otros) en la informacion disponible.

## Requisitos de hardware

- VRAM para inferencia: no disponible en cifras absolutas; por tamanos, Nexus-Nano (~19 KB) y TradeLM INT8 (~2,0 MB) caben holgadamente en cualquier dispositivo, incluso sin GPU.
- GPU recomendadas: no se especifica ninguna en concreto. La model card orienta el despliegue a CPU, navegador (WebGPU) y aceleradores moviles (NNAPI, CoreML) y de escritorio (DirectML, TensorRT).
- GPU de consumo: si, la familia cabe en cualquier GPU de consumo y, de hecho, no precisa GPU para funcionar en los tamanos indicados.
- Opciones de despliegue: Rust nativo (`talyon-ai`), WebAssembly, ONNX Runtime (DirectML, CoreML, NNAPI, TensorRT, WebGPU) y GGUF v3 (compatible con runtimes tipo llama.cpp). Paridad bit-exacta Rust/PyTorch para la variante INT8.
- Latencia y throughput estimados: ~26 microsegundos por barra en Nexus-Nano y ~272 tokens por segundo en TradeLM INT8 sobre un nucleo de CPU, segun la model card.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Talyon Open Trading Models | No disponible | No disponible | Especialista financiero edge con formatos safetensors/GGUF/ONNX | MIT | Hugging Face + GitHub |
| Modelos financieros fundacionales comparables | No disponible | No disponible | No disponible | No disponible | No disponible |

No se han encontrado en la informacion disponible modelos comparables de la misma categoria y tamano que permitan una comparativa cuantitativa fiable. Los modelos financieros de proposito general (por ejemplo, LLM financieros de mayor tamano) no son directamente equiparables a esta familia, orientada a inferencia de microsegundos y a un reparto de especialistas.

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan sesgos especificos. Al entrenarse con datos financieros historicos, es esperable un sesgo derivado de los periodos cubiertos por los folds walk-forward, pero no se detalla su composicion.
- Riesgo de alucinacion: la propia model card advierte que cualquier modelo de IA puede cometer errores, alucinar o fallar durante cambios de regimen. TradeLM INT8, al ser un modelo de lenguaje pequeno, es especialmente propenso a generar afirmaciones plausibles pero incorrectas si se le consulta fuera de su dominio.
- Limitaciones de contexto e idioma: no se publican la longitud de contexto ni los idiomas soportados, por lo que no es posible garantizar un rendimiento multilingue.
- Restricciones de licencia: MIT permite uso comercial, modificacion y redistribucion con atribucion. No obstante, el uso en produccion financiera requiere auditoria propia del codigo, los pesos y los resultados, tal como advierte la model card.
- Caveat de produccion: los resultados simulados, backtestados y out-of-sample nunca garantizan ganancias futuras; el trading conlleva riesgo sustancial de perdida total. La model card recomienda inspeccionar el codigo, los pesos y los resultados antes de cualquier uso real.
- Alcance de parametros: el recuento de parametros del repositorio figura sin verificar y no debe inferirse el tamano de los pesos ni los requisitos de VRAM a partir de el.
- Tamano del repositorio: aparece como 0,0 GB, lo que puede indicar un empaquetado parcial o una referencia a recursos externos; conviene verificarlo antes de descargar.

## Enlaces

- Hugging Face: https://huggingface.co/talyon/Talyon-Open-Trading-Models
- Suite de benchmarks (Talyon-TradeBench v1.4): https://talyontrading.com/benchmarks
- Repositorio de benchmarks y registro de auditoria v1.4: https://github.com/Jordan-Hall/talyon-tradebench
- SDK en Rust (`talyon-ai`): https://github.com/Jordan-Hall/talyon
