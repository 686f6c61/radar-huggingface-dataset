# ShamelesAbyss/Qwen2.5-Coder-1.5B-Instruct-QMF

## Resumen

Qwen2.5-Coder-1.5B-Instruct-QMF es un paquete de artefactos de investigación publicados por ShamelesAbyss bajo el paraguas del proyecto Quantum Morph Laboratory (QML). No se trata de un modelo nuevo entrenado desde cero, sino de una recompresión del checkpoint oficial Qwen/Qwen2.5-Coder-1.5B-Instruct (1.543.714.304 parámetros almacenados) mediante el formato propietario QMF-v1, que no es GGUF ni es cargable directamente por Transformers, llama.cpp o vLLM. El paquete incluye cuatro representaciones comprimidas: una cuantización INT3 de propósito general y tres variantes QMR (Quantum Morph Representation) a 2,75 y 3,0 bits por parámetro.

El interés del artefacto es metodológico más que práctico: documenta de forma explícita y reproducible el proceso de calibración por activaciones, los ratios de perplejidad y los resultados de suites heurísticas nativas (TITAN, CHIMERA, SCRIBE) sobre el modelo base y sus versiones comprimidas. El autor advierte que ninguna variante QMR alcanzó un rendimiento fiable en codificación general ni en edición científica, y que la representación INT3 es la única línea base completamente evaluada con degradación moderada.

La relevancia actual reside en que ejemplifica una práctica de publicación transparente de artefactos experimentales degradados, con manifiestos de procedencia, hashes SHA-256 y conservación del checkpoint original en solo lectura. Para desarrolladores e investigadores, sirve como referencia de compresión extrema y como caso de estudio sobre los límites de la cuantización agresiva en modelos de código de 1,5B parámetros.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada de Qwen2.5-Coder-1.5B-Instruct) |
| Parámetros totales | 1.543.714.304 parámetros almacenados |
| Parámetros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens en el runtime-config del paquete (el original soporta más; el autor lo limita explícitamente) |
| Tipos de cuantización | INT3 general, QMR-275 general, QMR-275 LaTeX, QMR-300 general (formato QMF-v1 nativo) |
| Idiomas soportados | en |
| Licencia | apache-2.0 |
| Formato de pesos | QMF (Quantum Morph Format) nativo; no compatible con safetensors, GGUF ni carga directa en Transformers/llama.cpp/vLLM |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Qwen2.5-Coder-1.5B-Instruct original: un transformer decoder-only con atención estándar y tokenizer propio de Qwen. El paquete QMF no modifica la arquitectura ni el tokenizer; únicamente reempaqueta los pesos mediante compresión con calibración por activaciones. El autor indica explícitamente que se trata de calibración y compresión, no de entrenamiento ni fine-tuning, y que no se adquirió ningún corpus externo.

La calibración general utilizó seis fragmentos originales y 196 tokens; la calibración LaTeX empleó cuatro fragmentos y 53 tokens. El autor reconoce que los presupuestos de tokens desiguales confunden la atribución causal por dominio. Los ratios de perplejidad sobre fixtures de referencia nativos son: INT3 1,118383; QMR-275 general 1,231887; QMR-275 LaTeX 1,430413; QMR-300 1,156029. El checkpoint original en BF16 se conservó local y en solo lectura, reproducible desde la revisión fijada 2e1fd397ee46e1388853d2af2c993145b0f1098a del repositorio upstream, y no se redistribuye.

## Capacidades

- Generación de texto conversacional en inglés, heredada del modelo base Qwen2.5-Coder-1.5B-Instruct.
- Generación de código y completado de funciones, con degradación medible respecto al BF16 original en las variantes QMR.
- Edición literal de fragmentos: la variante QMR-275 LaTeX supera a las QMR generales en comprobaciones literales (42/63 frente a 30/63), aunque falla en derivadas matemáticas.
- Razonamiento aritmético limitado: las pruebas factoriales compiladas en Rust pasan 6/6 en BF16 e INT3, 6/6 en LaTeX-QMR, y solo 2/6 en QMR-275 general y QMR-300.
- Soporte de tool calling y function calling: no disponible en la documentación del paquete.
- Soporte de agentes y razonamiento multi-paso: no disponible; las suites evaluadas son heurísticas y estructurales, no agenticas.
- Capacidades multilingües: solo inglés declarado.
- Modo thinking, visión o audio: no disponible.

## Casos de uso

- Investigación en compresión extrema de modelos: el paquete permite reproducir el pipeline de calibración QMF y comparar ratios de perplejidad entre INT3 y las variantes QMR sobre el mismo checkpoint base.
- Auditoría de procedencia de artefactos: los manifiestos con SHA-256, identidades de tokenizer y configuración permiten verificar la integridad de cada representación antes de usarla en experimentos.
- Estudio de degradación por cuantización en código: las suites TITAN, CHIMERA y SCRIBE ofrecen un marco reproducible para medir cuánto pierde un modelo de código de 1,5B al comprimirse a 2,75-3,25 bits por parámetro.
- Reproducción de experimentos académicos: el checkpoint BF16 de control es reproducible desde la revisión fijada, lo que permite replicar la comparación completa sin depender de los artefactos comprimidos.
- Evaluación de formatos propietarios frente a estándares: sirve para contrastar la ergonomía y el rendimiento del CLI nativo QML v0.11.0 frente a ecosistemas como llama.cpp o vLLM, aunque no es directamente interoperable con ellos.
- Docencia sobre cuantización y calibración: los informes crudos de TITAN, CHIMERA y SCRIBE, junto con las advertencias explícitas del autor, constituyen material didáctico sobre los límites de la compresión agresiva.
- Pruebas de integración del runtime QML: el paquete incluye sidecars, chat_template.jinja extraído y runtime-config.json, útiles para validar el backend gpu-hybrid con KV cache INT8 en GPUs de consumo.

## Benchmarks y rendimiento

Los datos provienen de suites heurísticas y estructurales nativas, no de benchmarks estándar de inteligencia o capacidad general. Entorno: Windows 11, i9-14900HX, ~32 GiB RAM, RTX 4070 Laptop GPU/Vulkan, QML 0.11.0 WGPU Hybrid, 197 operadores lineales residentes, KV INT8, contexto 2048, decodificación greedy, máximo 1024 tokens generados. Una ejecución por representación, sin afirmación de significancia estadística.

| Representación | TITAN /12 | CHIMERA /12 | SCRIBE tareas /16 | Chequeos literales /63 | Casos SCRIBE capados |
|---|---:|---:|---:|---:|---:|
| BF16 control original | 8 | 7 | 2 | 44 | 0 |
| INT3 general | 7 | 7 | 1 | 38 | 1 |
| QMR-275 general | 5 | 4 | 1 | 30 | 4 |
| QMR-275 LaTeX | 5 | 3 | 2 | 42 | 0 |
| QMR-300 general | 7 | 6 | 2 | 38 | 0 |

| Representación | Ratio PPL referencia | Factorial Rust /6 | Edición exacta SCRIBE-10 |
|---|---:|---:|---|
| BF16 control | 1,000000 (referencia) | 6/6 | pasa |
| INT3 general | 1,118383 | 6/6 | falla (barra invertida extra) |
| QMR-275 general | 1,231887 | 2/6 | falla (barra invertida extra) |
| QMR-275 LaTeX | 1,430413 | 6/6 | pasa |
| QMR-300 general | 1,156029 | 2/6 | falla |

El autor subraya que estas cifras no miden inteligencia retenida, capacidad general ni precisión matemática, y que no se probó paridad independiente con Transformers. El SHA-256 congelado de SCRIBE es 3bb9f39bceec23e0b6476f533286b8b1f21b2589ae21aaf2859c300150bef6e0, con contexto por defecto de 4096 sobrescrito a 2048 para esta campaña.

## Requisitos de hardware

- VRAM estimada: el paquete completo ocupa 2,3 GB en disco; las representaciones individuales van de 530.649.762 bytes (QMR-275 LaTeX) a 627.748.445 bytes (INT3 general). La inferencia requiere el runtime QML nativo, no bibliotecas estándar.
- GPU recomendadas: el autor reporta ejecución en RTX 4070 Laptop GPU con backend Vulkan y WGPU Hybrid; no se documentan pruebas en A100, H100 ni otras GPU de datacenter.
- Cabe en GPU de consumo: sí, según la evidencia del autor en una RTX 4070 Laptop; no se especifican otras GPU de consumo probadas.
- Opciones de despliegue: exclusivamente el CLI nativo QML v0.11.0 disponible en la sección de releases del repositorio GitHub del proyecto. No es compatible con vLLM, llama.cpp, Ollama, TGI ni Transformers.
- Latencia y throughput: el autor indica que las observaciones de tiempo permanecen en informes crudos y no constituyen una afirmación de superioridad de velocidad; no se publican cifras controladas. La planificación está limitada a diez CPU lógicas y la ejecución híbrida incluye trabajo en host.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Qwen2.5-Coder-1.5B-Instruct (original) | 1,543.714.304 | superior a 2048 (no especificado en esta ficha) | safetensors | apache-2.0 | Hugging Face, Transformers, vLLM, llama.cpp |
| Qwen2.5-Coder-1.5B-Instruct-QMF (este paquete) | 1,543.714.304 almacenados | 2048 en runtime-config | QMF nativo | apache-2.0 | Solo CLI QML v0.11.0 |
| Otras cuantizaciones GGUF del mismo base | 1,543.714.304 | según runtime | GGUF | apache-2.0 | llama.cpp, Ollama y derivados |

No se dispone de datos de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información proporcionada para establecer una comparación cuantitativa con alternativas. La comparación disponible se limita a las suites nativas del propio autor y al control BF16.

## Limitaciones y advertencias

- El formato QMF-v1 no es estándar: no carga en Transformers, llama.cpp ni vLLM, lo que limita su uso a herramientas propias del proyecto.
- El autor declara explícitamente que ninguna variante QMR logró codificación general fiable ni edición científica dependable; QMR-275 general presenta degradación sustancial medida.
- La variante QMR-275 LaTeX no es un especialista entrenado en LaTeX: produce una expansión de Taylor correcta pero una derivada por regla del producto incorrecta.
- Los presupuestos de calibración son desiguales (196 tokens generales frente a 53 LaTeX), lo que confunde la atribución causal por dominio.
- Las suites TITAN, CHIMERA y SCRIBE son heurísticas y estructurales, no benchmarks de capacidad; el propio control BF16 falla varias tareas.
- No se probó paridad independiente con Transformers; los chequeos congelados aceptan JSON con fences y no establecen corrección ejecutable.
- El rango QMR-300 se eligió tras observar los fallos de QMR-275, sin conjunto de test final independiente.
- Solo se declara inglés; no hay soporte multilingüe documentado.
- Riesgo de alucinación: no cuantificado en la documentación; la degradación por compresión puede amplificarlo en las variantes QMR.
- Sesgos conocidos: no documentados en la información disponible.
- Restricciones de licencia: apache-2.0 permite uso comercial, pero la licencia del artefacto comprimido no garantiza que el runtime QML v0.11.0 tenga términos equivalentes; conviene verificar el repositorio del proyecto.
- El checkpoint original en BF16 no se redistribuye; debe obtenerse del repositorio upstream en la revisión fijada.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/ShamelesAbyss/Qwen2.5-Coder-1.5B-Instruct-QMF
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-Coder-1.5B-Instruct
- Repositorio GitHub del proyecto (releases del CLI QML v0.11.0): https://github.com/ShamelesAbyss/Quantum-Morph-Laboratory/releases
