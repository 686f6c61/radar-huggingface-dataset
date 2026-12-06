# vcruz305/Cyber-Frost-35B-SAGE-REXL3-3.89bpw

## Resumen

Cyber-Frost-35B-SAGE-REXL3-3.89bpw es una cuantización EXL3/REXL3 del modelo Cyber-Frost-35B de Blackfrost AI, a su vez derivado de Qwen4-35B-A3B. El pack lo publica el usuario vcruz305 y está pensado para servir el modelo en GPUs de consumo de 24 GB (RTX 4090, RTX 3090) manteniendo el contexto nativo de 262.144 tokens e incluso alcanzando 1M de tokens en GPUs de 32 GB o en un DGX Spark. El modelo base es un transformer híbrido con 40 capas que combina Gated DeltaNet (GDN) y atención dispersa QSA, con arquitectura MoE de 256 expertos enrutados top-8 más un experto compartido, encoder de visión multimodal y cabeza especulativa MTP integrada.

La cuantización emplea el método SAGE, una técnica de precisión mixta propia del autor (no publicada) sobre el formato EXL3, y rebaja los pesos a 3,89 bits por peso. El resultado ocupa 18,54 GiB en VRAM de dispositivo (17,71 GiB de texto y 0,83 GiB de visión), más un sidecar de 38,15 GiB en BF16 con la tabla n-gram hasheada que se sirve desde RAM o NVMe sin consumir VRAM. Frente al checkpoint BF16 de origen, el pack reporta un 95,11 % de acuerdo top-1 y una divergencia KL media de 0,0256.

Es relevante porque demuestra que un MoE multimodal de ~35B con contexto de 262K puede ejecutarse en una única GPU de 24 GB con pérdida de calidad medida y acotada, algo que hasta hace poco requería hardware de datacenter. El modelo está orientado a ciberseguridad (red-team y purple-team), programación, razonamiento y uso de herramientas, y se distribuye bajo licencia Apache 2.0.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | `Qwen4MoeForConditionalGeneration`: transformer híbrido de 40 capas con Gated DeltaNet + QSA (atención dispersa full-attention) y MoE; encoder de visión ViT; cabeza especulativa MTP |
| Parámetros totales | 9.951.848.944 (según safetensors del pack cuantizado); el modelo base se denomina 35B |
| Parámetros activos | 256 expertos enrutados top-8 + 1 experto compartido (número exacto de parámetros activos no disponible) |
| Longitud de contexto | 262.144 tokens nativo; hasta 1M en 32 GB+ / DGX Spark |
| Tipos de cuantización | EXL3/REXL3 con método SAGE (precisión mixta) a 3,89 bits por peso; tabla n-gram en BF16 sin cuantizar |
| Idiomas soportados | Inglés y multilingüe |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (EXL3 trellis); 3 shards de tronco + parche de mezclador MTP + `ngram_embedding.safetensors` |

## Arquitectura y entrenamiento

El modelo base es un transformer híbrido de 40 capas que intercala capas de Gated DeltaNet (un mecanismo de estado lineal recurrente) con capas QSA de atención full-attention dispersa. La componente MoE consta de 256 expertos enrutados con activación top-8 más un experto compartido, lo que reduce el coste de cómputo por token frente a un denso de tamaño equivalente. Incluye un encoder de visión ViT para entrada image-text-to-text, una cabeza especulativa MTP (multi-token prediction) integrada para decodificación especulativa, y una tabla n-gram hasheada almacenada en BF16 sin cuantizar que se sirve desde host.

No se dispone de información sobre el número de tokens de entrenamiento, la composición del dataset ni si hubo etapas de RLHF o DPO en la información proporcionada. La innovación técnica destacable de este pack es la cuantización SAGE, un método de precisión mixta sobre EXL3 (no publicado) que asigna distintos valores de `K` por tensor; los kernels leen `K` de cada tensor trellis en tiempo de carga. El pack incluye además soporte de decodificación especulativa mediante MTP y el modelo DFlash2 del mismo autor.

## Capacidades

- Generación de texto y razonamiento multi-paso.
- Programación y generación de código.
- Capacidades multimodales de visión (pipeline image-text-to-text).
- Uso de herramientas y function calling (tag `tool-use`).
- Orientación específica a ciberseguridad: red-team y purple-team.
- Capacidades multilingües (inglés y multilingüe).
- Decodificación especulativa integrada mediante cabeza MTP y DFlash2.
- Contexto largo de hasta 262K tokens nativo y 1M en hardware de 32 GB+.

## Casos de uso

- Análisis de seguridad ofensiva (red-team): el modelo puede generar y evaluar hipótesis de ataque, payloads de prueba y vectores de explotación en entornos controlados, aprovechando su especialización en ciberseguridad.
- Ejercicios purple-team: se usa para simular tanto atacante como defensor en un mismo flujo multi-turno, con contexto de 262K tokens para mantener el estado de un ejercicio completo.
- Revisión de código en pipelines CI/CD: soporta tool calling y puede integrarse como paso de análisis estático o revisión automática de parches, con decodificación especulativa para reducir latencia.
- Asistente de análisis de logs y tráfico de red: la ventana de 262K tokens permite ingerir volúmenes grandes de eventos y correlacionarlos en una sola pasada.
- Agente autónomo con uso de herramientas: el soporte de function calling y razonamiento multi-paso permite construir agentes que consulten APIs, ejecuten comandos y validen resultados.
- Análisis de documentos técnicos con imágenes: el encoder de visión permite procesar capturas de pantalla, diagramas de red o paneles de administración junto con texto.
- Despliegue en estación de trabajo con una RTX 4090: el footprint de 18,54 GiB permite servir el modelo localmente con contexto completo, útil para equipos que no pueden enviar datos a la nube.

## Benchmarks y rendimiento

| Métrica | Valor |
|---|---|
| Acuerdo top-1 (greedy) frente a BF16 | 95,11 % |
| Divergencia KL media (float64, vocabulario completo) | 0,0256 |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. Las métricas anteriores miden la fidelidad de la cuantización respecto al checkpoint BF16 de origen, no la calidad absoluta del modelo.

## Requisitos de hardware

- VRAM de pesos en dispositivo: 18,54 GiB (17,71 GiB texto + 0,83 GiB visión).
- Sidecar n-gram: 38,15 GiB en BF16 servido desde NVMe o RAM; 0 bytes de VRAM.
- Caché KV por token: ~6.195 B (Q4), ~11.827 B (Q8) o 22.528 B (FP16) en las 10 capas QSA más la capa MTP; ~0,25 GiB fijos de estado GDN/conv y ~1,5 GiB de scratch.
- RTX 4090 / RTX 3090 (24 GB): contexto completo 262K–512K con KV Q4 y DFlash2/MTP; 262K con KV Q8. VRAM total estimada ~21,0 GiB (Q4 + DFlash2) o ~23,1 GiB (Q8).
- RTX 5090 (32 GB): contexto 262K–1M con KV FP16/Q8/Q4; ~25,8 GiB para 262K en FP16.
- 48 GB+ o 1x DGX Spark: contexto 1M en FP16; ~42,3 GiB para 1M.
- Despliegue: ExLlamaV3 (fork del autor) con TabbyAPI, según la receta publicada en GitHub; soporte de MTP y DFlash2 para decodificación especulativa.
- Latencia y throughput: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Cuantización | Licencia | Notas |
|---|---|---|---|---|---|
| Cyber-Frost-35B-SAGE-REXL3-3.89bpw | ~9,95B en safetensors (base 35B) | 262K nativo, hasta 1M | EXL3 3,89 bpw | Apache 2.0 | 95,11 % top-1 / 0,0256 KLD frente a BF16 |
| Cyber-Frost-35B-SAGE-REXL3-5.64bpw | igual | 262K nativo | EXL3 5,64 bpw | Apache 2.0 | 96,16 % top-1 / 0,0148 KLD; mayor fidelidad, mayor footprint |
| Blackfrost-AI/Cyber-Frost-35B (BF16) | base 35B | 262K nativo | BF16 sin cuantizar | Apache 2.0 | Checkpoint de referencia; requiere mucho más VRAM |

No se dispone de datos de benchmarks comparativos con otras familias de modelos en la información proporcionada.

## Limitaciones y advertencias

- El método de cuantización SAGE no está publicado, lo que dificulta auditar su comportamiento o reproducirlo.
- La pérdida de fidelidad es medible: 95,11 % de acuerdo top-1 implica que aproximadamente 1 de cada 20 tokens greedy difiere del BF16, con KLD de 0,0256.
- El sidecar n-gram de 38,15 GiB debe servirse desde NVMe o RAM; en hosts con menos de 64 GB de RAM el streaming desde disco añade latencia no cuantificada.
- El contexto efectivo depende del tipo de caché KV: usar FP16 a 262K exige ~25,8 GiB solo de caché, por lo que en 24 GB hay que recurrir a Q4/Q8.
- El modelo está orientado a ciberseguridad ofensiva; su uso en producción debe limitarse a entornos autorizados y con controles legales.
- Idiomas: aunque la etiqueta indica multilingüe, la model card solo detalla inglés; el rendimiento en castellano no está verificado.
- Riesgo de alucinación y sesgos: no se han publicado evaluaciones de sesgo ni de robustez en la información disponible.
- Requiere un fork específico de ExLlamaV3 y TabbyAPI; no es compatible con llama.cpp, Ollama o vLLM de forma directa según la información disponible.
- Licencia Apache 2.0 permite uso comercial, pero la procedencia del modelo base (Qwen4-35B-A3B) conviene verificarla por si hubiera condiciones adicionales.

## Enlaces

- Hugging Face del pack: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-3.89bpw
- Modelo base cuantizado: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B
- Modelo de origen: https://huggingface.co/Qwen/Qwen4-35B-A3B
- Variante de mayor precisión: https://huggingface.co/vcruz305/Cyber-Frost-35B-SAGE-REXL3-5.64bpw
- Modelo DFlash2 para decodificación especulativa: https://huggingface.co/Blackfrost-AI/Cyber-Frost-35B-DFlash2
- Receta de serving: https://github.com/vcruz305/Qwen4-35B-A3B-SAGE-EXL3-recipe
