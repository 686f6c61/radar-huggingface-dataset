# Younicorn/laya-typed-decisions-ONNX

## Resumen

`laya-typed-decisions-ONNX` es la distribucion en formato ONNX del modelo `convaiinnovations/laya-typed-decisions`, un clasificador de texto de la familia Laya (arquitectura ModernBERT) orientado a "typed decisions": la salida no es una etiqueta plana, sino una decision tipada y calibrada sobre entradas de sistemas (facturas, incidentes de seguridad, conversaciones de atencion al cliente, observabilidad de agentes). Lo publica el usuario Younicorn (variante "Youni Dynamic" de cuantizacion).

El repositorio agrupa todos los grafos ONNX en un unico lugar, con pesos externos junto a cada fichero (`onnx/{componente}_{precision}.onnx` con sus `*.onnx_data`), de modo que cualquier programa de ONNX Runtime (Python, C++, C#, transformers.js) puede cargarlos sin conversion adicional. El interes inmediato es de despliegue: permite ejecutar el modelo en GPU, CPU, WebGPU y WASM con cuatro precisiones medidas y con fidelidad respecto al grafo de referencia en float32 documentada.

El modelo base es de tipo encoder (ModernBERT), por lo que el proceso es de clasificacion y no de generacion libre; el repo ocupa 3,3 GB e incluye las cuatro precisiones publicadas (de 847 MB a 302 MB por programa cargado).

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ModernBERT (encoder transformer), exportado a grafos ONNX |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (ModernBERT, sin cifra publicada en la informacion disponible) |
| Tipos de cuantizacion | `fp16`, `q8f16` (8-bit), `yd-q4xf16` (Youni Dynamic, 5,3 bits de media), `yd-q4sf16` (Youni Dynamic, 4,5 bits de media) |
| Idiomas soportados | ingles (`en` en la model card; los metadatos de la ficha indican "no disponibles") |
| Licencia | Apache 2.0 |
| Formato de pesos | ONNX con pesos externos (`*.onnx_data`) |

## Arquitectura y entrenamiento

El modelo base `convaiinnovations/laya-typed-decisions` es un encoder basado en ModernBERT etiquetado en la model card con los descriptores `system-one`, `calibrated-decisions`, `rlcd` y `typed-decisions`, lo que sugiere un entrenamiento orientado a decisiones calibradas (el componente "system one" frente a un posible componente deliberativo) y con RLCD (reinforcement learning from contrastive distillation) en la fase de ajuste. No se publican en la informacion disponible el numero de parametros, la longitud de contexto, el volumen de tokens de preentrenamiento ni la composicion del dataset.

La aportacion tecnica de este repositorio es la exportacion y cuantizacion: se conservan cuatro grafos ONNX con fidelidad coseno frente al grafo float32 de referencia medida sobre entradas reales, y las variantes que perdian calidad o no aportaban nada fueron eliminadas. Las cuantizaciones "Youni Dynamic" usan precision mixta por capa con 5,3 y 4,5 bits de media respectivamente, siempre con computo en float16.

## Capacidades

- Clasificacion de texto con salida tipada y calibrada (etiquetas y estructura, no texto libre).
- Componentes especializados para dominios concretos: procesamiento de facturas, incidentes de seguridad, atencion al cliente y observabilidad de agentes.
- Ejecucion en multiplos entornos mediante ONNX Runtime: Python, C++, C#, transformers.js, WebGPU y WASM.
- Compatibilidad con Text Embeddings Inference y con endpoints compatibles (etiquetas `text-embeddings-inference`, `endpoints_compatible`).
- Soporte multilingue: solo ingles.
- Sin generacion de texto, tool calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Clasificacion de facturas en un pipeline de cuentas a pagar: cada documento extraido se envia al componente de facturas, que devuelve una decision tipada (por ejemplo, aceptar, revisar o rechazar) con calibracion explicita, lo que permite fijar umbrales de auto-aprobacion en funcion de la confianza.
- Triage de incidentes de seguridad en un SOC: el componente de seguridad clasifica alertas entrantes en categorias tipadas, reduciendo el volumen que llega a analistas humanos y manteniendo trazabilidad de la decision.
- Enrutado de conversaciones de atencion al cliente: el modelo asigna cada turno o conversacion a un tipo de caso y a una accion, y el caracter calibrado de la salida ayuda a derivar automaticamente a un agente humano los casos de baja confianza.
- Observabilidad de agentes: clasificacion de trazas y decisiones de agentes LLM para etiquetar comportamientos (bucle, llamada correcta a herramienta, salida invalida) y alimentar paneles de calidad.
- Clasificacion en el navegador con WebGPU o WASM: al no requerir backend, los grafos ONNX permiten filtrar y clasificar contenido en cliente con `onnxruntime-web` 1.30 o superior, evitando enviar datos sensibles a un servidor.
- Clasificacion de bajo coste en CPU para lotes nocturnos: la precision `yd-q4sf16` (302 MB, 559 MB de memoria en carga ligera) cabe en un proceso de CPU y permite procesar volumen alto sin GPU dedicada.
- Servicio de inferencia con Text Embeddings Inference: el repo es compatible con TEI y con endpoints compatibles, de modo que se puede desplegar como servicio de clasificacion detras de una API REST.

## Benchmarks y rendimiento

El autor publica mediciones de fidelidad, velocidad y memoria en una NVIDIA RTX 4070 Ti (12 GB) y un Intel i7-8700K con ONNX Runtime 1.29. La fidelidad es la similitud coseno frente al grafo float32 sobre entradas reales; una "run" es una llamada a todos los componentes con entradas grabadas.

| Precision | Tamano | Ejecucion | Fidelidad vs float32 | Velocidad | Memoria |
|---|---|---|---|---|---|
| `fp16` | 847 MB | GPU, CPU, WebGPU, WASM | 1.000 | 50,4 runs/s (GPU) | 1.081 MB |
| `q8f16` | 506 MB | GPU, CPU, WebGPU, WASM | 1.000 | 49,1 runs/s (GPU) | 791 MB |
| `yd-q4xf16` | 343 MB | GPU, CPU, WebGPU, WASM | 0,951 | 49,3 runs/s (GPU) | 629 MB |
| `yd-q4sf16` | 302 MB | GPU, CPU, WebGPU, WASM | 0,919 | 48,5 runs/s (GPU) | 559 MB |

No se han publicado resultados de benchmarks academicos (MMLU, GLUE y similares) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: no se publica VRAM dedicada; la memoria del proceso en carga ligera va de 559 MB (`yd-q4sf16`) a 1.081 MB (`fp16`), y con el pool de memoria por defecto de ONNX Runtime o lotes mayores aumenta.
- GPU utilizada en las mediciones: NVIDIA RTX 4070 Ti (12 GB). Funciona en cualquier GPU consumer actual mediante CUDA; las cifras de velocidad (48-50 runs/s) son de esa GPU.
- CPU: las cuatro precisiones se anuncian como ejecutables en CPU; las mediciones de CPU no se detallan (el autor indica que solo midio cada precision en las condiciones para las que esta pensada).
- Navegador: WebGPU y WASM requieren `onnxruntime-web` 1.30 o superior; con el import antiguo (`onnxruntime-web` plano) las capas de 8 bits no cargan y algunos grafos `fp16` dan salidas incorrectas.
- Despliegue: ONNX Runtime (Python, C++, C#, transformers.js) y compatibilidad con Text Embeddings Inference y endpoints compatibles. vLLM, llama.cpp y Ollama no aplican a este formato y tipo de modelo.
- Latencia y throughput: 48,5-50,4 runs/s en GPU segun precision (cada run ejecuta todos los componentes), segun las mediciones del autor.

## Comparativa con modelos similares

| Modelo | Arquitectura | Contexto | Formatos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `Younicorn/laya-typed-decisions-ONNX` | ModernBERT (encoder), clasificacion tipada | no disponible | ONNX (fp16, q8f16, 4-5 bits) | Apache 2.0 | Hugging Face, 90 descargas |
| `convaiinnovations/laya-typed-decisions` | ModernBERT (encoder) | no disponible | pesos originales (no detallados) | Apache 2.0 | Hugging Face (modelo base) |
| Clasificadores encoder tipo ModernBERT/BERT base | Transformer encoder | tipicamente 512-8192 tokens segun variante; no disponible para este modelo | safetensors, ONNX | variada | amplia |

La comparacion cuantitativa frente a alternativas extremas no esta disponible en la informacion proporcionada; como ventaja verificada, este repo es el unico del modelo base que ofrece todos los grafos ONNX en un solo lugar con fidelidad medida.

## Limitaciones y advertencias

- Solo soporta ingles; el uso con castellano u otros idiomas no esta garantizado.
- Es un clasificador, no un generador: no sirve para generacion de texto, codigo ni dialogos, solo para decisiones etiquetadas y tipadas.
- Riesgo de alucinacion no aplica en el sentido generativo, pero si el de clasificaciones incorrectas: las precisiones `yd-q4xf16` y `yd-q4sf16` bajan la fidelidad a 0,951 y 0,919, respectivamente, por lo que no son intercambiables con `fp16` en decisiones sensibles.
- Los datos de memoria y velocidad son de una unica configuracion (RTX 4070 Ti, ONNX Runtime 1.29) y con carga ligera; no representan el comportamiento en produccion con lotes grandes.
- Los grafos float32 de referencia no se publican, por lo que no es posible reproducir la fidelidad medida por el autor.
- No se documentan numero de parametros, longitud de contexto ni datos de entrenamiento, lo que dificulta evaluar sesgos y robustez.
- En navegador, los grafos de 8 bits exigen `onnxruntime-web` 1.30 o superior con el import `/webgpu`; versiones inferiores fallan o dan salidas incorrectas.
- Licencia Apache 2.0: permite uso comercial sin regalias, pero conviene revisar los terminos del modelo base `convaiinnovations/laya-typed-decisions` por si anaden restricciones especificas; no se detallan en la informacion disponible.
- El repositorio tiene 90 descargas y 0 likes: validacion externa minima.

## Enlaces

- Repositorio ONNX: https://huggingface.co/Younicorn/laya-typed-decisions-ONNX
- Modelo base: https://huggingface.co/convaiinnovations/laya-typed-decisions
