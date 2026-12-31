# RogueWeights/LoomCore-Ergo-1.1T

## Resumen

LoomCore-Ergo-1.1T es una extracción del esqueleto ("Core OS") del modelo base Amazon-FMR/Ergo, un modelo MoE de 1,1 billones de parámetros totales (55B activos) desarrollado por Amazon. RogueWeights publica esta versión cuantizada en formato MLX, en la que se han eliminado los 16.128 expertos MoE enrutados (97,3 % del modelo) y se conserva intacto el backbone residual de 64 capas, los 63 expertos compartidos ReLU², los routers congelados y los embeddings y lm_head de 262K, todo cuantizado con la mezcla GeoQ4Mix (17,15 GB frente a los 2,21 TB en BF16 del original).

El paquete se completa con el injerto "Hermit Crab v4" (942 MB, cuantización Q4), un cartucho opcional de matemáticas y aritmética (4,44 GB, Q2) y un runtime autónomo en MLX para Apple Silicon. Es relevante porque demuestra una técnica de reducción extrema de modelos MoE masivos que permite ejecutar una arquitectura de 1,1T en un Mac con 24 GB de memoria unificada, con decodificación de unos 20 tokens por segundo y sin LLM anfitrión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con backbone residual SO(2) pitagórico de 64 capas (48 SWA-512 RoPE + 16 Global NoPE GQA, QK-Norm) y puente de conceptos platónicos en L47–L55 |
| Parametros totales | 1,1T en el modelo base; 4.711.808.768 en los pesos publicados en este repo |
| Parametros activos | 55B (modelo base completo); no disponible para el esqueleto extraído |
| Longitud de contexto | No disponible de forma explícita; atención SWA-512 y Global NoPE en 64 capas, con embeddings de 262K |
| Tipos de cuantizacion | GeoQ4Mix (Q8 en 8 capas de anclaje, Q6 en 56 capas de atención más L00 y embed/output, Q4 en los 63 expertos compartidos); Hermit Crab v4 en Q4; cartucho ALU/matemáticas Bal+Sort Q2; formato nativo MXFP4 en los cartuchos especialistas |
| Idiomas soportados | en, fr, de, es, ja, zh, ar, ru |
| Licencia | amazon-ergo-open-weights-license (other) |
| Formato de pesos | safetensors (17 fragmentos), MLX; cartuchos adicionales en MXFP4 |

## Arquitectura y entrenamiento

El modelo base Amazon-FMR/Ergo es un transformer MoE con 16.128 expertos enrutados por capa (97,3 % de los parámetros) y 63 expertos compartidos con activación ReLU². LoomCore-Ergo-1.1T extrae únicamente el esqueleto: el backbone residual de 64 capas con dos tipos de atención (48 capas de atención deslizante de ventana 512 con RoPE y 16 capas globales sin RoPE con GQA), normalización QK, un puente de conceptos platónicos en las capas L47–L55, los routers congelados y los embeddings y lm_head de 262K. La extracción se realizó con las herramientas scry y loom mediante streaming HTTP-206 de capas sin descarga completa.

El injerto Hermit Crab v4 añade un módulo router_moe adaptativo en profundidad, entrenado con 120M de tokens y cuantizado en Q4 con una retención del 98 % de la energía cúbica y sin capas eliminadas. El cartucho opcional alu_math_k256_balsort_q2_e92 aporta 256 expertos nativos de aritmética y matemáticas comprimidos 2,06× mediante Bal+Sort Q2, con un 92 % de energía conservada. La cuantización GeoQ4Mix mantiene una paridad de gauge de 3,1e-15.

## Capacidades

- Generación de texto y razonamiento de forma autónoma, sin LLM anfitrión, sobre el esqueleto congelado.
- Fluidez multilingüe en 8 idiomas (en, fr, de, es, ja, zh, ar, ru) con traducción EN→FR, ZH→EN y JA→EN.
- Ejecución de código Python runnable: búsqueda binaria, quicksort y aplanado de listas (3/3 verificados).
- Capacidad de "In-Context OS": extracción de pares clave-valor, copia literal y generación de JSON (3/3 verificados).
- Aritmética y matemáticas con el cartucho ALU opcional: multiplicaciones de 6 dígitos (987×654 = 645498), ecuaciones de primer grado y derivadas simbólicas.
- Enrutamiento de ALU activado por el propio router congelado de Ergo (AUROC 1,0000 en matemáticas frente a prosa, 11× de separación; 0/13 de falsos disparos en código, JSON, recuperación de KV y traducción).
- Transferencia entre idiomas en tareas de nivel doctoral mediante el puente L47–L55 (N=12 en DE/FR/ES).
- Compatibilidad con servidor HTTP compatible con OpenAI (/v1/chat/completions) y montaje en caliente de cartuchos.
- Capacidad de razonamiento declarada mediante etiquetas think en la model card: no disponible de forma explícita en los datos disponibles.

## Casos de uso

- Asistente de chat local en Apple Silicon: con 18,1 GB de RAM activa y 20,4 tok/s, el modelo permite conversaciones multi-turno completamente offline en un Mac con 24 GB de memoria unificada, sin depender de la nube.
- Traducción multilingüe embebida: el modelo mantiene fluidez verificada en 8 idiomas (EN, FR, DE, ES, JA, ZH, AR, RU) y traducciones limpias EN→FR, ZH→EN y JA→EN, adecuado para herramientas de traducción en local para desarrolladores.
- Generación y ejecución de código Python: el modelo produce funciones Python ejecutables (binary_search, quicksort, flatten, 3/3 verificados), útil como asistente de código en entornos sin conectividad.
- Extracción estructurada de datos y JSON: la capacidad de In-Context OS permite recuperar claves-valor y producir JSON consistente, útil en pipelines de ingesta de datos en local.
- Tutor de matemáticas y cálculo simbólico: con el cartucho ALU y el ruteo por AUROC 1,0, el modelo resuelve ecuaciones lineales (3x+7=22 → x=5), derivadas y multiplicaciones de 6 dígitos (987×654=645498), sin disparos falsos en prosa o código.
- Investigación mecanística e interpretabilidad: el release incluye los routers congelados, el puente platónico L47–L55 y métricas de energía cúbica, lo que hace viable estudiar representaciones internas y transferencia entre idiomas en un modelo de 1,1T en hardware de consumo.
- Evaluación de técnicas de reducción MoE: como caso de estudio reproducible de extracción de esqueleto (scry/loom, HTTP-206), cuantización GeoQ4Mix y montaje de cartuchos especialistas con paridad numérica de 3,1e-15.

## Benchmarks y rendimiento

| Configuración | RAM activa | Velocidad | Rendimiento verificado |
|---|---:|---:|---|
| Core + Hermit Crab v4 (Q4) | 18,1 GB | 20,4 tok/s | PPL neutral 13,09; WikiText-2 38,88; 3/3 Python; 3/3 In-Context OS; fluidez: EN 34,6, FR 35,1, DE 50,1, ES 59,2, JA 99,9, ZH 253,9 |
| + Cartucho alu_math (Q2) | 22,5 GB | 14–16 tok/s | Matemáticas N=32: 0/32 → 8/32; NLL 1,151; 32/32 top-5; p=0,0156 frente a control; PPL neutral 12,81 → 12,18 |
| + ALU de silicio por router | 18,1 GB | 20 tok/s | Matemáticas N=32: 32/32 (100 %); AUROC 1,0000; 0/13 falsos disparos; 987×654=645498 |
| + Cartuchos MXFP4 especialistas | 29 GB | 12–16 tok/s | N=40 AI Research: 13/40 top-5 (13:0, p=0,00024); N=12 DE/FR/ES transfer: NLL 3,806 (5/12 hits) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- Inferencia autónoma del Core + Hermit Crab v4: 18,1 GB de RAM activa, requiere un Mac Apple Silicon con ≥ 24 GB de memoria unificada.
- Con cartucho ALU/matemáticas: 22,5 GB activos (4,44 GB adicionales).
- Con cartuchos MXFP4 especialistas: ~29 GB.
- GPU recomendadas: Apple Silicon con memoria unificada (runtime MLX); no se indica soporte para GPU NVIDIA o AMD.
- No se proporciona estimación de VRAM para GPUs consumer convencionales (RTX 4090, etc.) en la información disponible.
- Opciones de despliegue: runtime MLX autónomo (runtime/quickstart.py con dependencias mlx, numpy, tokenizers) o CLI oficial loom con descarga de cartuchos y servidor OpenAI-compatible; no se menciona soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 20,4 tok/s en modo Core+Hermit Crab; 14–16 tok/s con cartucho ALU; 12–16 tok/s con cartuchos especialistas MXFP4.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye resultados de benchmarks estándar ni modelos comparables de la misma categoría (esqueleto MoE extraído y ejecutable en consola con entorno MLX).

## Limitaciones y advertencias

- El modelo publicado no es el modelo original completo: se han eliminado 16.128 expertos MoE enrutados (97,3 % del modelo base), por lo que la calidad reproduce solo el comportamiento del esqueleto congelado más los módulos y cartuchos opcionales, no la del 1,1T completo.
- El rendimiento en matemáticas complejas depende del cartucho ALU o del ALU de silicio: sin ellos, se reporta 0/32 en el conjunto N=32 de matemáticas sin fuga.
- Requisitos de plataforma: el runtime incluido es MLX y las cifras de velocidad son para Apple Silicon; no hay datos verificados de despliegue en Linux o GPU NVIDIA.
- Riesgo de alucinación no cuantificado en la información disponible; los experimentos reportados son de correlación (energía cúbica, penetrancia de arranques) y no garantizan fiabilidad en dominios fuera de los probados.
- La licencia amazon-ergo-open-weights-license ("other") puede imponer restricciones al uso comercial; se debe revisar LICENSE.md antes de producción.
- El cartucho de ALU de silicio puede añadir dependencias de cálculo no neuronal: para evaluación 100 % neuronal se recomienda --no-silicon-alu.
- Los idiomas árabe y ruso figuran en la tarjeta pero no se reportan métricas de fluidez o traducción para ellos.

## Enlaces

- [Hugging Face: RogueWeights/LoomCore-Ergo-1.1T](https://huggingface.co/RogueWeights/LoomCore-Ergo-1.1T)
- [Repositorio scry](https://github.com/rogueweights/scry)
- [Repositorio loom](https://github.com/rogueweights/loom)
