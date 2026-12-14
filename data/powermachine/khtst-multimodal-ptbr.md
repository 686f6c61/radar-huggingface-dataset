# PowerMachine/khtst-multimodal-ptbr

## Resumen

KHTST (v16 KHMAMBAJEPA, con iteraciones posteriores hasta v23) es un modelo multimodal compacto orientado a portugués de Brasil, desarrollado por el usuario PowerMachine y publicado bajo licencia MIT. Se presenta como una arquitectura híbrida que combina un tronco causal Mamba-3 en proporción 5:1 (cinco capas Mamba por cada capa de atención NoPE exacta), con enrutamiento mediante mapas autoorganizados (S-SOM), clasificadores Jev autocalibrados y una ventana de contexto declarada de 393.216 tokens. El repositorio ocupa 0,5 GB, lo que sugiere un modelo de escala reducida pese a las ambiciones arquitectónicas descritas.

El modelo integra numerosos mecanismos experimentales: cuantización GSQ basada en Gumbel-Softmax con decaimiento analítico de tau, restricción RCO sobre la variedad de Stiefel con gradiente riemanniano, Random Forest con codebook Stiefel y decorrelación de árboles, optimización MuonClip más AdamW, y percepción conjunta de imagen, profundidad y representaciones vit_lra con detección paralela de escala de grises. La model card describe también un agente de ingeniería, matemáticas verificables, soporte para el robot LeRobot y 14 tareas declaradas.

Es relevante ahora porque documenta un esfuerzo de investigación independiente que combina ideas de SSM, MoE, atención SOM y optimización geométrica en un único artefacto, con una auditoría independiente integrada en la versión v23 que corrige errores de PCGrad, RoPE con offset de caché, tronco 5:1 real y checkpoints atómicos. No obstante, las métricas publicadas son internas (perplejidad, ratios de mejora en entrenamiento corto) y no hay resultados en benchmarks estándar, por lo que su rendimiento frente a modelos consolidados no está verificado de forma externa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Híbrida Mamba-3 + atención NoPE (proporción 5:1), SSM, enrutamiento S-SOM, MoE con Kohonen, Random Forest con codebook Stiefel |
| Parametros totales | no disponible |
| Parametros activos | no disponible (se menciona mixture-of-experts, sin cifras) |
| Longitud de contexto | 393.216 tokens (N_MAX_TOKENS declarado) |
| Tipos de cuantizacion | GSQ (Gumbel-Softmax) con decaimiento analítico de tau; cuantización vectorial; no se detallan formatos GGUF/AWQ/GPTQ |
| Idiomas soportados | Portugués (pt) y portugués de Brasil (pt-br) |
| Licencia | MIT |
| Formato de pesos | no disponible (repo de 0,5 GB; no se especifica safetensors, GGUF ni binario) |

## Arquitectura y entrenamiento

El tronco causal es híbrido: cinco capas Mamba-3 (SSM) por cada capa de atención NoPE exacta, con `n_camadas = 6` en la versión v23, lo que corrige una configuración anterior que entregaba L=3 sin ninguna capa NoPE. Sobre este tronco se añaden mecanismos de enrutamiento mediante mapas autoorganizados (S-SOM, growing-SOM), clasificadores Jev autocalibrados, un módulo de memoria tipo engram, GateGSQ en los mecanismos de atención y restricciones RCO sobre la variedad de Stiefel aplicadas también a las NoPE con cota estructural del logit (ℓ_max ≤ d/√dh), lo que deja QK-Clip estructuralmente inactivo. La optimización combina MuonClip y AdamW, con proyección PCGrad corregida en v23 para proyectar en el complemento ortogonal en lugar de reescalar.

El entrenamiento descrito se basa en un corpus real de 620 registros para las pruebas A/B de la versión v14, con 60 actualizaciones del optimizador y lote efectivo 2 mediante acumulación de gradiente. Se mencionan DPO, RLHF con hh-rlhf, destilación bidireccional, multi-token prediction y decodificación con RoPE de offset de caché corregido en v23 (antes el score de decode era constante para distintas posiciones). Las métricas publicadas son estructurales e internas: delta ortogonal de NoPE-Stiefel de 0,0, buffer RF-GSQ reducido de 347.136 a 1.356 bytes, error VQ de 1,05, entropía del selector de 0,87 y cinza_score de 0,69 en datos reales. No se especifica el número total de tokens de entrenamiento ni la composición completa del dataset.

## Capacidades

- Generación de texto y razonamiento causal en portugués de Brasil, con ventana de contexto declarada de 393.216 tokens.
- Procesamiento multimodal 3D: percepción conjunta de imagen, profundidad y nube de puntos, con detección paralela de escala de grises.
- Difusión y generación visual: se etiqueta stable-diffusion y diffusion entre las capacidades, sin detalle de implementación.
- Enrutamiento y clasificación mediante S-SOM, Random Forest con codebook Stiefel y clasificadores Jev autocalibrados.
- Memoria tipo engram y estado integral para retención de información a largo plazo en la ventana de contexto.
- Agente de ingeniería (engineer-agent) y matemáticas verificables (cinco variantes declaradas).
- Soporte para robótica con LeRobot (cuatro variantes declaradas).
- Cuantización vectorial y cuantización GSQ con decaimiento analítico de tau.
- Multi-token prediction y decodificación con posiciones absolutas propagadas.
- Destilación bidireccional y conocimiento destilado.
- No se documenta explícitamente soporte de tool calling ni function calling en la información disponible.
- No se documenta explícitamente modo thinking ni capacidades de audio.

## Casos de uso

- Procesamiento de documentos largos en portugués: la ventana declarada de 393.216 tokens permitiría ingerir contratos, expedientes o corpus normativos completos en una sola pasada, aunque la validación empírica de esa longitud no está publicada.
- Análisis multimodal de imágenes con profundidad: el módulo de percepción conjunta imagen + profundidad + vit_lra podría emplearse en inspección visual, reconstrucción de escenas o detección de escala de grises en flujos de control de calidad.
- Robótica con LeRobot: las cuatro variantes declaradas permitirían integrar el modelo en políticas de control para brazos o plataformas móviles, aunque no se aportan métricas de éxito en tareas físicas.
- Clasificación y enrutamiento de datos tabulares: el Random Forest con codebook Stiefel y buffer compacto (256×) podría usarse como clasificador ligero en pipelines de ingestión con memoria limitada.
- Agente de ingeniería para tareas de código y matemáticas verificables: el modelo declara soporte para resolución de problemas matemáticos con verificación y tareas de ingeniería, adecuado para entornos donde se requiera trazabilidad del razonamiento.
- Investigación en arquitecturas SSM híbridas: el repositorio incluye pruebas matemáticas, scripts de auditoría y telemetría, lo que lo hace útil como banco de pruebas para estudiar Mamba-3, Stiefel y PCGrad en un modelo pequeño.
- Generación de descripciones visuales en portugués: con métricas declaradas de CLIP score, CIDEr, BLEU, ROUGE-L y METEOR, podría aplicarse a captioning de imágenes en portugués de Brasil, si bien no se publican los valores numéricos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible. La model card incluye únicamente métricas internas de entrenamiento y pruebas estructurales:

| Metrica | Valor declarado | Contexto |
|---|---|---|
| Perplejidad baseline (60 updates) | 9,712 → 8,035 (1,209×) | Prueba A/B v14, corpus de 620 registros |
| Perplejidad v14 total (60 updates) | 9,752 → 5,707 (1,709×) | Mismo presupuesto de updates, lote efectivo 2 |
| Mejora con mismo presupuesto de datos | 1,123× | 60 lotes, lote doblado |
| Delta ortogonal NoPE-Stiefel | 0,0 | Métrica estructural exacta |
| Buffer RF-GSQ | 347.136 → 1.356 bytes | Reducción 256× |
| Error VQ | 1,05 | Cobertura del codebook |
| Entropía del selector | 0,87 | Afinamiento del enrutamiento |
| cinza_score | 0,69 | Datos reales, detección de escala de grises |
| Sonda de fidelidad v12 | 0,021 | Recarga de estado |
| RAM pico | 3.066 MB (límite 3.580 MB) | Entrenamiento |

No se aportan valores de CLIP score, CIDEr, BLEU, ROUGE-L ni METEOR pese a que figuran como métricas declaradas.

## Requisitos de hardware

- VRAM estimada: no disponible con precisión; el repositorio ocupa 0,5 GB y el pico de RAM registrado en entrenamiento fue de 3.066 MB, lo que sugiere que la inferencia en FP32 podría caber en GPUs de consumo con 8-12 GB.
- GPU recomendadas: no se especifican. Por el tamaño del artefacto, una RTX 4090 o RTX 3090 serían suficientes para inferencia en precisión completa; A100/H100 solo tendrían sentido para entrenamiento o para explotar la ventana de contexto completa.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño del repo, aunque no hay confirmación oficial.
- Opciones de despliegue: no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI. El proyecto incluye scripts propios (`scripts/04_treinar.py`), kernels Cython, IPC con header de 256 bytes y checkpoint atómico con SHA-256.
- Latencia y throughput: no disponibles. La arquitectura Mamba-3 en el 83% de las capas podría ofrecer ventajas de throughput frente a atención completa, pero no se publican mediciones.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de la misma categoría, y las características declaradas (Mamba-3 híbrido con S-SOM, Random Forest con codebook Stiefel, RCO en Stiefel) no corresponden a ninguna familia consolidada de modelos multimodales en portugués. Como referencia cualitativa, modelos abiertos multilingües de escala pequeña como Qwen2.5 o Llama 3.2 disponen de benchmarks públicos, mientras que KHTST no los aporta, por lo que una comparación numérica sería especulativa.

## Limitaciones y advertencias

- Ausencia total de benchmarks estándar publicados: no hay MMLU, HumanEval, GSM8K ni evaluaciones multimodales verificables de forma externa.
- El corpus de entrenamiento descrito en las pruebas es de solo 620 registros, lo que limita la generalización y hace probable un sobreajuste a dominios concretos.
- El modelo está orientado exclusivamente a portugués y portugués de Brasil; no se declara soporte de castellano ni de otros idiomas.
- La ventana de 393.216 tokens está declarada pero no se aportan mediciones de rendimiento en contextos largos (needle-in-a-haystack, RULER u otras).
- Riesgo elevado de alucinación en tareas de matemáticas y código, ya que las capacidades declaradas no van acompañadas de métricas de exactitud.
- La model card contiene afirmaciones muy numerosas y heterogéneas (más de 40 etiquetas) que mezclan mecanismos de investigación con capacidades de producto; conviene tratar cada claim como no verificado.
- La auditoría independiente de v23 refutó cinco claims de versiones anteriores, lo que indica que documentación previa contenía errores; la reproducibilidad depende de scripts y telemetría internos.
- Licencia MIT: permite uso comercial, pero al no haber evaluación de sesgos ni de seguridad, el despliegue en producción requiere auditoría propia.
- El proyecto parece mantenerse por un único autor, sin comunidad ni soporte documentado; la fecha de creación (2026-09-18) y actualización (2026-10-18) son recientes y el número de descargas y likes es cero.
- No se especifica el formato de pesos ni la compatibilidad con runtimes estándar, lo que puede dificultar la integración en pipelines existentes.

## Enlaces

- Hugging Face: https://huggingface.co/PowerMachine/khtst-multimodal-ptbr
- Repositorio de pruebas matemáticas: `docs/matematica/27` y `docs/matematica/35` (referenciados en la model card, sin URL pública)
- Auditoría independiente: `auditoria_independiente/` (referenciada en la model card, sin URL pública)
- Telemetría de métricas: `telemetria_out/metricas_v14.json` (referenciado en la model card, sin URL pública)
- Script de entrenamiento: `scripts/04_treinar.py` (referenciado en la model card, sin URL pública)
- No se han encontrado papers, blogs, demos ni repositorios externos en la información disponible.
