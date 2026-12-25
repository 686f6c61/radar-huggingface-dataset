# talyon/Talyon-Open-Trading-Models

## Resumen

Talyon Open Trading Models es una familia de modelos financieros de pesos abiertos publicada por el usuario talyon en Hugging Face. El repositorio agrupa cuatro componentes orientados a trading algorítmico y ejecución de baja latencia: Nexus-Nano (un especialista de decisión tipo "System 1"), Nexus-MoE Router (un meta-router sensible al régimen de mercado), TradeLM INT8 (un modelo compacto de razonamiento financiero y de riesgo) y varios especialistas no decisionales como MacroRegime, TiltGuard, TailRisk, ExecCost y NewsPulse v2.

La propuesta técnica se centra en dos ideas: entrenamiento con "cero fuga de futuro" (validación walk-forward con años anteriores al año de test y evaluación con tickers no vistos) y despliegue en el borde con latencias de microsegundos en Rust puro, WebAssembly, móvil o CPU en la nube. Los modelos se distribuyen en tres formatos abiertos (safetensors, GGUF v3 y ONNX Opset 17) bajo licencia MIT.

Es relevante ahora porque combina formatos estándar de la comunidad (GGUF, ONNX, safetensors) con un enfoque de ejecución local extremadamente ligero (el GGUF de Nexus-Nano ocupa unos 19 KB y TradeLM unos 2 MB), lo que permite integrar inferencia financiera en dispositivos sin GPU. No obstante, el repositorio no publica información verificable sobre arquitectura detallada de todos los componentes, parámetros ni resultados de benchmarks.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Familia heterogénea: Nexus-Nano (ChebyKAN destilado + Temporal GDP + Engram + Oblivious GBDT + sign-equivariant), Nexus-MoE Router (MoE enrutado por régimen), TradeLM INT8 (Dory-2.0 looped attention + memoria N-gram Engram); resto de especialistas no disponible |
| Parametros totales | No disponible |
| Parametros activos | No disponible (Nexus-MoE Router se describe como router MoE, sin cifras) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | INT8 (TradeLM); GGUF v3 cuantizado (Nexus-Nano ~19 KB); resto no disponible |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors, GGUF v3, ONNX (Opset 17) |

## Arquitectura y entrenamiento

La model card describe una arquitectura modular poco convencional. Nexus-Nano se presenta como un especialista de decisión destilado que combina ChebyKAN, una capa Temporal GDP, memoria Engram, un GBDT "oblivious" y simetría exacta sign-equivariant entre compra y venta (BUY <-> SELL). TradeLM INT8 emplea Dory-2.0 con atención en bucle (looped attention) y memoria N-gram Engram, con paridad bit-exacta declarada entre implementaciones en Rust y PyTorch. Nexus-MoE Router añade enrutado por régimen de mercado con gating causal de spread y un mecanismo autorreparable denominado LiveDriftGuard.

El entrenamiento se declara "from scratch" y estrictamente sin fuga de futuro: validación walk-forward con pliegues en los que los años de entrenamiento son anteriores al año de test, y evaluación con tickers no vistos seleccionados aleatoriamente. No se especifican en la información disponible el número de tokens, la composición del dataset, ni el uso de RLHF o DPO. Tampoco hay detalle sobre hiperparámetros, presupuesto de cómputo ni tamaño real de los conjuntos de entrenamiento.

## Capacidades

- Generación de decisiones de trading (compra/venta) mediante Nexus-Nano, con simetría exacta entre las señales BUY y SELL.
- Enrutado de señales por régimen de mercado mediante Nexus-MoE Router, con gating causal de spread y mecanismo LiveDriftGuard.
- Razonamiento financiero y de riesgo en formato LLM compacto mediante TradeLM INT8, con velocidades declaradas de 270–720 tok/s en un núcleo de CPU.
- Especialistas no decisionales: MacroRegime (FRED), TiltGuard, TailRisk, ExecCost y NewsPulse v2.
- Ejecución en el borde: Rust puro, WebAssembly, Android/iOS y CPU en la nube.
- Inferencia local con coste declarado de 0 USD frente a aproximadamente 0,10 USD / 1M en hosting.
- Compatibilidad de despliegue multiplataforma vía ONNX (DirectML, CoreML, NNAPI, TensorRT, WebGPU) y GGUF.
- No se documentan capacidades de tool calling, agentes multi-paso, visión, audio ni multilingüismo en la información disponible.

## Casos de uso

- Ejecución de decisiones en el borde: desplegar Nexus-Nano (~19 KB) en un dispositivo Android, iOS o en un navegador vía WASM para generar señales BUY/SELL en el rango de 12–25 µs por consulta en un solo núcleo de CPU, evitando el coste y la latencia de un servicio remoto.
- Gestión del régimen de mercado en tiempo real: usar Nexus-MoE Router para enrutar las señales de especialistas según el régimen detectado y aplicar el gating causal de spread antes de ejecutar órdenes.
- Evaluación de riesgo en cartera local: invocar TailRisk y TiltGuard desde un proceso en Rust para estimar exposición y recortar posiciones en bucle sin dependencias cloud.
- Control de coste de ejecución: consultar ExecCost antes de enviar una orden para estimar el coste real de ejecución según spread y condiciones de mercado y descartar operaciones no rentables.
- Análisis macroeconómico automatizado: emplear MacroRegime con datos de FRED para etiquetar el entorno macro y condicionar las decisiones del resto de especialistas.
- Procesado de titulares financieros: usar NewsPulse v2 en un pipeline de noticias para extraer señales a partir de titulares y pasarlas al router.
- Razonamiento financiero asistido en local: ejecutar TradeLM INT8 sobre una CPU para generar explicaciones o análisis textuales de riesgo sin enviar datos a un tercero.
- Backtesting reproducible: aprovechar los formatos safetensors/ONNX y la paridad Rust-PyTorch para reproducir validaciones walk-forward sin fuga de futuro en un entorno de investigación propio.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card enumera únicamente métricas de latencia y tamaño de artefacto (12–25 µs por consulta para Nexus-Nano en 1 núcleo de CPU, 270–720 tok/s para TradeLM INT8 en 1 núcleo, ~19 KB y ~2,0 MB respectivamente); no se han incluido MMLU, HumanEval, GSM8K ni resultados financieros comparables.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible; los artefactos son muy pequeños (~19 KB Nexus-Nano, ~2 MB TradeLM INT8), por lo que la inferencia declarada es en CPU o en el borde.
- GPU recomendadas: no se recomienda ninguna en concreto. La model card menciona DirectML, CoreML, NNAPI, TensorRT y WebGPU como backends ONNX compatibles.
- Cabe en GPU de consumo: sí, por tamaño de los artefactos, aunque no se aportan cifras de VRAM.
- Opciones de despliegue: Rust puro (crates/talyon-ai), WebAssembly, Android/iOS y CPU en la nube; los pesos GGUF v3 y ONNX Opset 17 son compatibles con runners GGUF y de ONNX Runtime (no se menciona vLLM, llama.cpp ni Ollama explícitamente).
- Latencia y throughput declarados: 12–25 µs por consulta para Nexus-Nano en 1 núcleo de CPU; 270–720 tok/s para TradeLM INT8 en 1 núcleo de CPU; coste 0 USD en local o ~0,10 USD por 1M en hosting.

## Comparativa con modelos similares

No disponible. En la información proporcionada no se incluyen modelos comparables de la misma categoría ni cifras de rendimiento que permitan una comparación cuantitativa con alternativas.

## Limitaciones y advertencias

- Advertencia explícita de riesgo: la model card indica que el trading conlleva riesgo sustancial de pérdida y que los resultados simulados, de backtesting y out-of-sample nunca garantizan beneficios futuros.
- Riesgo de alucinación y fallos en cambios de régimen reconocido por el autor: "cualquier modelo de IA puede equivocarse, alucinar o fallar durante cambios de régimen".
- Duración/alcance de la ventana de contexto: no disponible.
- Idiomas soportados: no disponibles.
- Licencia MIT: permite uso comercial, modificación y redistribución con atribución; no se documentan restricciones adicionales.
- Tamaño de los artefactos muy reducido (19 KB y 2 MB): la capacidad de razonamiento y generalización queda limitada a lo que el autor documenta y no se respalda en benchmarks públicos.
- Ausencia de benchmarks verificables y de detalles de entrenamiento (tokens, dataset, RLHF/DPO) limita la evaluación independiente.
- Repositorio con 0 descargas y 1 like en el momento de la consulta: sin validación comunitaria.
- El alcance del recuento de parámetros se declara sin verificar; no se debe inferir tamaño de pesos ni VRAM a partir de él.
- Reproducibilidad parcial: la paridad bit-exacta Rust ↔ PyTorch se declara, pero no se aportan scripts de verificación en la información disponible.

## Enlaces

- Hugging Face: https://huggingface.co/talyon/Talyon-Open-Trading-Models
- No se han encontrado otros enlaces (papers, blogs, repositorios ni demos) en la información disponible.
