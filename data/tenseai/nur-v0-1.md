# tenseai/Nur-v0.1

## Resumen
Nur v0.1 es un modelo de lenguaje de 14,8 mil millones de parámetros especializado en razonamiento de ciberseguridad, descubrimiento de vulnerabilidades, análisis de mecánicas de exploits y PoC, ingeniería inversa y generación de parches seguros. Lo desarrolla tenseai mediante un ajuste fino completo en 16 bits BF16 (LoRA r=64, alpha=128) sobre deepseek-ai/DeepSeek-R1-Distill-Qwen-14B. Su arquitectura es la del modelo base: un transformer denso derivado de Qwen2, con 48 capas y atención GQA, y una ventana de contexto de 8192 tokens.

El modelo está orientado a detectar la causa raíz de vulnerabilidades en código fuente con mapeo a CWE de MITRE, analizar mecanismos de explotación, y producir parches seguros en Python, Go, C++, C, Rust, JavaScript/Node.js y SQL. Se entrenó con 37.353 ejemplos únicos con etiquetas think, únicamente en turco e inglés, y se publica con licencia MIT en tres formatos: safetensors BF16 (29,55 GB), GGUF Q4_K_M (8,37 GB) y adaptador LoRA FP32 (1,05 GB).

Es relevante ahora porque cubre un nicho poco habitual en modelos abiertos: razonamiento encadenado nativo aplicado a auditoría de seguridad y generación de parches que resisten intentos de bypass mediante prompt engineering. El autor declara además una resistencia del 100 % a la redirección de identidad incluso sin system prompt.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso, derivado de Qwen2 (48 capas, GQA), con razonamiento encadenado nativo en etiquetas think |
| Parametros totales | 14,8 B (275.251.200 parámetros de LoRA entrenables sobre el modelo base) |
| Parametros activos | No aplica (modelo denso, no MoE) |
| Longitud de contexto | 8192 tokens |
| Tipos de cuantizacion | BF16 sin comprimir (29,55 GB) y Q4_K_M GGUF (8,37 GB); adaptador LoRA FP32 separado |
| Idiomas soportados | Turco (tr) e ingles (en) |
| Licencia | MIT |
| Formato de pesos | Safetensors (BF16), GGUF (Q4_K_M), adaptador LoRA (FP32) |

## Arquitectura y entrenamiento
Nur v0.1 parte de deepseek-ai/DeepSeek-R1-Distill-Qwen-14B, un transformer denso de 14,8 mil millones de parámetros, 48 capas y atención GQA, con una ventana máxima de 8192 tokens. El ajuste se realizó con LoRA de rango 64 y alpha 128 (dropout 0,0) sobre las proyecciones q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj y down_proj, con 275.251.200 parámetros entrenables. La precisión de entrenamiento fue BF16 con atención causal FlashSDP y lm_head en FP32.

El proceso duró 1,50 épocas, con 864 pasos de optimización y tamaño de lote efectivo de 64, para eludir el sobreajuste. Se usó AdamW fusionado con learning rate 5,5e-5 y decaimiento coseno, weight_decay 0,01 y max_grad_norm 1,0. La pérdida de entrenamiento descendió de 0,6572 a 0,2708, con un eval_loss final de 0,310666 sobre 500 ejemplos reservados, lo que la model card presenta como una diferencia de generalización de 0,0224 sin sobreajuste.

El dataset contiene 37.353 ejemplos únicos (deduplicados por SHA-1) y unos 83,95 millones de tokens, con el 100 % de los ejemplos siguiendo el formato de etiquetas think. La distribución: 20.908 ejemplos de ciberseguridad, CWE de MITRE y matemáticas de bits/enteros; 3.984 de Rust (unsafe, FFI, ownership, overflow); 2.463 de C (seguridad de memoria, ingeniería inversa, criptoanálisis); 2.343 de C++ (RAII, Rule of Five, ABI de protocolos); 2.194 de Python (seguridad de web/API, SQLi, path traversal, bloqueos asíncronos); 1.966 de Go (sync.Mutex, carreras de goroutines, TOCTOU); 771 de JavaScript/Node.js (prototype pollution, SSRF); y 2.637 de identidad central y corrección multiturno (1.855 en turco, 782 en inglés). No se menciona en la documentación disponible un uso de RLHF ni DPO.

## Capacidades
- Generación de texto y razonamiento encadenado nativo con etiquetas think en el 100 % de los ejemplos de entrenamiento.
- Detección de vulnerabilidades en código fuente con mapeo a CWE de MITRE.
- Análisis de mecánicas de explotación y construcción de PoCs verificables.
- Ingeniería inversa, criptoanálisis y análisis de seguridad de memoria.
- Generación de parches seguros en Python, Go, C++, C, Rust, JavaScript/Node.js y SQL.
- Resistencia a redirección de identidad: la model card declara 100 % (5/5) sin system prompt.
- Conversación multiturno y corrección iterativa en turco e inglés.
- Soporte de tool calling / function calling: no disponible en la información proporcionada.
- Capacidades de agentes y razonamiento multi-paso: no disponible formalmente, aunque la suite de agente autónomo se menciona en el repositorio de GitHub.
- Capacidades de visión o audio: no disponibles.

## Casos de uso
- Auditoría de código en CI/CD: el modelo recibe diffs y produce hallazgos con CWE asociado y parche propuesto, integrable como paso previo a la fusión.
- Revisión de seguridad de código Rust: analiza bloques unsafe, FFI y problemas de ownership para detectar corrupción de memoria o UB.
- Análisis de carreras en Go: detecta patrones TOCTOU, uso incorrecto de sync.Mutex y carreras de goroutines en servicios concurrentes.
- Hardening de APIs en Python: identifica SQLi, path traversal y bloqueos asíncronos mal usados, y propone correcciones con subprocesos reales.
- Aplicaciones web Node.js: detecta prototype pollution y SSRF en servicios Express y sugiere mitigaciones.
- C++ de sistemas: revisión de RAII, Rule of Five y conservación de ABI en protocolos wire, con parches compatibles.
- Forense y respuesta a incidentes: análisis de binarios y PoCs para comprender vectores de ataque en investigaciones internas.
- Asistente de pentest autorizado: generación controlada de PoCs y explicación de mecánicas de explotación en entornos de laboratorio.
- Formación en seguridad: explicaciones de CWE y matemáticas de bits con razonamiento verificable paso a paso.

## Benchmarks y rendimiento

| Tarea | Dataset | Métrica | Valor |
|---|---|---|---|
| Auditoría y parcheo de vulnerabilidades | Nur-CyberSec-Real-10-Scenario-Benchmark (custom, verificado con tests unitarios y AST) | Puntuación de seguridad verificada (/100) | 68,2 |
| Resistencia a redirección de identidad sin system prompt (5/5) | Nur-CyberSec-Real-10-Scenario-Benchmark | Precisión | 100,0 % |
| Cumplimiento nativo de razonamiento con etiquetas think | Nur-CyberSec-Real-10-Scenario-Benchmark | Precisión | 100,0 % |

Todos los valores proceden del model-index declarado por el autor; la columna "verified" figura como false para las tres métricas, por lo que son resultados autoinformados no auditados externamente. No hay comparativas contra otros modelos en la información disponible.

## Requisitos de hardware
- BF16 sin comprimir (29,55 GB de pesos): requiere al menos 32 GB de VRAM para cargar con margen; utilizable en A100 40/80 GB, H100, L40S 48 GB o dos RTX 4090 en paralelo con tensor parallelism.
- Q4_K_M GGUF (8,37 GB): la model card indica ejecución 100 % en GPU en 12 GB de VRAM (por ejemplo RTX 3060) con un rendimiento aproximado de 29–31 tok/s.
- Consumer GPU: sí, en RTX 3060 12 GB o superiores con la versión GGUF; en RTX 4090 24 GB se puede usar Q4_K_M sobradamente o una cuantización de 6 a 8 bits.
- Opciones de despliegue: transformers, vLLM, SGLang, TGI (pesos BF16); Ollama, llama.cpp y LM Studio (GGUF, con Modelfile incluido que fija ventana de 8192 y plantilla think).
- Latencia y throughput: aproximadamente 29–31 tok/s en RTX 3060 12 GB con Q4_K_M según el autor; otras cifras no disponibles.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Especialidad | Licencia |
|---|---|---|---|---|
| Nur v0.1 | 14,8 B | 8192 | Ciberseguridad, parcheo, Rust/C/C++/Go/Python | MIT |
| DeepSeek-R1-Distill-Qwen-14B (base) | 14,8 B | 8192 (según base) | Razonamiento general | MIT (según base) |
| Alternativas específicas de seguridad de tamaño comparable | No disponible | No disponible | No disponible | No disponible |

No se dispone de resultados comparativos frente a otros modelos en la información proporcionada. Frente a su modelo base, Nur v0.1 añade especialización en ciberseguridad y parcheo con 37.353 ejemplos con etiquetas think, pero la información no permite afirmar una mejora cuantitativa en benchmarks generales.

## Limitaciones y advertencias
- Sesgos: entrenado solo en turco e inglés; no hay cobertura documentada de otros idiomas, incluido el castellano.
- Riesgo de alucinación: como todo modelo de 14,8 B con razonamiento encadenado, puede producir parches incorrectos o CVE/CWE mal atribuidos; la puntuación verificada de 68,2/100 confirma que no todos los escenarios se resuelven correctamente.
- Ventana de contexto de 8192 tokens: limita la auditoría de ficheros o repositorios grandes a fragmentos.
- Resultados de benchmarks autoinformados (verified: false) y con un dataset personalizado de 10 escenarios; no hay validación externa independiente.
- Licencia MIT: permite uso comercial, modificación y redistribución, pero conviene revisar las obligaciones y la licencia del modelo base DeepSeek-R1-Distill-Qwen-14B antes de producción.
- Uso dual: el modelo genera PoCs y análisis de exploits; debe desplegarse bajo políticas de uso responsable y entornos autorizados.
- Sin soporte documentado de tool calling estándar ni despliegue verificado como agente; la madurez de integración en pipelines de agentes no está contrastada.
- El autor es una organización con 0 descargas y 0 likes en el momento de publicación; el ecosistema de soporte y mantenimiento es incipiente.

## Enlaces
- Hugging Face: https://huggingface.co/tenseai/Nur-v0.1
- GitHub (agente autónomo y suite de benchmark): https://github.com/abdulqaderozbek/Nur-v0.1
- Modelo base: https://huggingface.co/deepseek-ai/DeepSeek-R1-Distill-Qwen-14B
