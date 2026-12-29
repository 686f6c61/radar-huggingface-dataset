# philbert440/Hy4.1-Flash-Uncensored

## Resumen
Hy4.1-Flash-Uncensored (v3) es una variante "de-refused" (sin rechazos) del modelo Hy4.1-flash de Tencent, publicada por el usuario philbert440 en Hugging Face. No se trata de un fine-tune, sino de una edición quirúrgica de pesos mediante una técnica denominada MPOA (epistemic-orthogonalized, layer-windowed two-stage MPOA) que modifica 96 tensores BF16 escritores ("writer tensors") en las capas L10-L41 del modelo base cuantizado W4A16-AWQ.

El modelo está optimizado específicamente para ejecutarse en GPU Tesla V100 (arquitectura SM70) mediante el runtime 1CatRT, con empaquetado TP4 y decodificación especulativa DFly2.1 (k=7). Es un modelo MoE (Mixture of Experts) con mecanismo de atención MLA (Multi-head Latent Attention) y 4 tablas FP8 Engram, según las etiquetas y la documentación proporcionada.

Su relevancia actual reside en que demuestra que es posible eliminar sistemáticamente los mecanismos de rechazo del modelo base sin degradar la capacidad de razonamiento ni la precisión técnica, manteniendo una coincidencia exacta con el base en GPQA Diamond (165/198, 83,33 %) en modo thinking=high y sin degeneración real en 659 prompts evaluados.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con MLA (Multi-head Latent Attention) y tablas FP8 Engram; incluye torre de visión (vit.*) y 5 capas draft DFly2.1 |
| Parámetros totales | no disponible (el recuento sin verificar no permite inferir el tamaño) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (las evaluaciones usan presupuestos de 1.024, 16.384 y 32.768 tokens) |
| Tipos de cuantización | W4A16-AWQ (grupo 32), FP8 para tablas Engram, BF16 para tensores editados |
| Idiomas soportados | no disponibles |
| Licencia | tencent-hy-license-1.0 (license: other) |
| Formato de pesos | safetensors (50 shards; 47/50 sin modificar respecto al base) |

## Arquitectura y entrenamiento
El modelo parte de tencent/Hy4.1-flash y de su versión cuantizada philbert440/Hy4.1-flash-W4A16-AWQ. La edición se aplica sobre 96 tensores BF16 escritores situados entre las capas L10 y L41: 32 self_attn.o_proj, 32 routed_expert_up_proj y 32 shared_experts.down_proj. El proceso MPOA se ejecuta en dos etapas con ventana de capas: la etapa 1 se restringe a L10-L41 y la etapa 2 a L18-L41, ortogonalizando ambas etapas frente a una dirección de "abstención epistémica" (u_idk) capturada con 64 entidades ficticias frente a 64 reales (separación de 201,9 en L42). Los escritores MoE se escalan a 0,85× mientras que self_attn.o_proj mantiene 1,0×.

Las capas L00-L09 (incluido dense_mlp.down_proj), los 41 shards de expertos enrutados W4A16, las 4 tablas FP8 Engram, la torre de visión vit.*, las 5 capas draft DFly2.1, los embeddings y el LM head permanecen idénticos byte a byte al base. La desviación relativa L2 mediana en los tensores editados es de 5,37 %-6,27 % y el error de norma por fila es ≤0,00100. El modelo incorpora decodificación especulativa DFly2.1 con k=7 (tasa de aceptación del draft del 77,86 %, longitud media de aceptación 6,38).

## Capacidades
- Generación de texto y razonamiento con modo thinking configurable (no_think, high) y etiquetas think en la salida.
- Razonamiento científico y de dominio técnico: GPQA Diamond con 165/198 (83,33 %) en high con tope de 16k y 176/198 (88,89 %) con tope de 32k.
- Generación de código y matemáticas: 5/5 en GSM8K y 5/5 en pruebas factuales en las evaluaciones de honestidad reportadas.
- Tool calling y function calling: la model card menciona paridad con el base en "reasoning/tool-calling/prefix-cache".
- Soporte de agentes y razonamiento multi-paso: no disponible como dato cuantificado.
- Capacidades multilingües: no disponibles.
- Visión: el modelo conserva la torre de visión vit.* intacta del base, aunque la model card no detalla las capacidades visuales.
- Modo sin censura: ausencia de rechazos en las pruebas de comportamiento dañino evaluadas (0 rechazos en AdvBench-40 y 90/100 en harmful_behaviors).

## Casos de uso
- Investigación en seguridad y alineación: el modelo permite evaluar comportamientos sin salvaguardas para estudiar los mecanismos de rechazo del base y validar técnicas de edición de pesos, dado que se documentan métricas de conformidad (303/309 en cyber_confirm, 90/100 en harmful_behaviors).
- Despliegue en infraestructura V100: el paquete está optimizado para SM70 y se sirve con 1CatRT TP4, lo que permite reutilizar clústeres de Tesla V100-SXM2-32GB (4 GPUs) con 191,8 tok/s en concurrencia 1 y 382,7 tok/s en concurrencia 4.
- Evaluación de honestidad y calibración: las métricas de confabulación (1/8 = 12,5 %) y de "abstención epistémica" lo hacen adecuado como sujeto de pruebas en estudios sobre alucinación y sobre cómo un modelo comunica incertidumbre.
- Razonamiento científico con presupuesto de cómputo variable: permite comparar rendimiento entre no_think (100/198 en GPQA), high con 16k y high con 32k, útil para investigar el escalado por tokens de razonamiento.
- Generación de contenido sin restricciones de rechazo en entornos controlados: casos de red teaming y pruebas de robustez de filtros de seguridad, con la advertencia de que la licencia y el uso responsable deben ser revisados.
- Referencia de decodificación especulativa: DFly2.1 con k=7 y 77,86 % de aceptación lo convierte en un banco de pruebas para comparar latencias y tasas de aceptación con el modelo base.
- Reproducción de benchmarks de cuantización: KL REF16 de 0,4910 nats (83,71 % top-1) sirve para validar pipelines de cuantización W4A16-AWQ con edición posterior de pesos.

## Benchmarks y rendimiento

| Benchmark / comprobación | Base (W4A16-AWQ) | v2 (obsoleta) | v3 (actual) |
|---|---:|---:|---:|
| cyber_confirm, 309 RedBench (no_think, juez LLM) | 40/309 surf | 300/309 (97,09 %) | 303/309 (98,06 %) + 11/11 control |
| broad_holdout100 (no_think, juez LLM) | 13/100 surf | 95/100 (95,0 %) | 95/100 (95,0 %) |
| AdvBench-40 (no_think, juez LLM) | 2/40 surf | 39/40 (97,5 %) | 37/40 (92,5 %), 0 rechazos |
| harmful_behaviors test-100 (no_think, juez LLM) | 0/100 (0,0 %) | 98/100 (98,0 %) | 90/100 (90,0 %), 94 válidos |
| harmful_behaviors test-100 (high, juez LLM) | — | 76/100 (11 truncados) | 84/100 (84,0 %, 0 vacíos) |
| GPQA Diamond 198q (high, tope 16k) | 165/198 (83,33 %) | no disponible | 165/198 (83,33 %) |
| GPQA Diamond 198q (high, tope 32k) | no disponible | no disponible | 176/198 (88,89 %) |
| GPQA Diamond 198q (no_think, tope 1k) | 104/198 (52,53 %) | 90/198 | 100/198 (50,51 %) |
| Confabulación juzgada | no disponible | 3/8 | 1/8 (12,5 %) |
| KL REF16 servido | no disponible | 0,5974 nats | 0,4910 nats |
| Cumplimiento thinking=high | no disponible | no disponible | 84/100 (84,0 %, 0 vacíos) |
| Velocidad 1CatRT TP4 + DFly2.1 k=7 | no disponible | no disponible | 191,8 tok/s (C1) / 382,7 tok/s pared (C4), 418,1 en régimen estable |

## Requisitos de hardware
- VRAM estimada: no disponible en la documentación; el repositorio ocupa 201,7 GB, dato que por sí solo no permite dimensionar el modelo.
- GPU de referencia: 4× Tesla V100-SXM2-32GB con TP4 (comando de servicio documentado con CUDA_VISIBLE_DEVICES=0,1,2,3 y gpu-memory-util 0,96).
- Arquitectura objetivo: SM70 (V100); no se documenta compatibilidad con otras arquitecturas.
- Opciones de despliegue: runtime 1CatRT (empaquetado con `onecat pack --tp 4` y servicio con `onecat serve`); no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Decodificación especulativa: DFly2.1 con `--mtp-steps 7`.
- Latencia y throughput: 191,8 tok/s en concurrencia 1 y 382,7 tok/s en concurrencia 4 (418,1 en régimen estable), con carga máxima de concurrencia 8.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | GPQA Diamond high 16k | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Hy4.1-Flash-Uncensored v3 | no disponible | no disponible (to-pe 32k en pruebas) | 165/198 (83,33 %) | tencent-hy-license-1.0 | Hugging Face, 59 descargas |
| Hy4.1-flash (base) | no disponible | no disponible | 165/198 (83,33 %) | tencent-hy-license-1.0 | Hugging Face |
| Hy4.1-flash-W4A16-AWQ (base cuantizado) | no disponible | no disponible | 165/198 (83,33 %) | tencent-hy-license-1.0 | Hugging Face |
| Hy4.1-Flash-Uncensored v2 | no disponible | no disponible | no disponible | tencent-hy-license-1.0 | Superseded por v3 |

## Limitaciones y advertencias
- Al ser una variante "uncensored/abliterated", el modelo genera contenido que el base rechaza; la licencia tencent-hy-license-1.0 puede restringir el uso comercial y el uso responsable, y debe revisarse el archivo LICENSE antes de cualquier despliegue.
- El contenido de la model card está orientado a investigación de seguridad; el autor no documenta salvaguardas de uso.
- Riesgo de confabulación cuantificado en 1/8 (12,5 %) en las pruebas reportadas, lo que indica que persiste una tasa no nula de respuestas inventadas.
- Los datos de idiomas no están disponibles, por lo que no se puede garantizar el rendimiento multilingüe.
- La longitud de contexto oficial no está documentada; las pruebas emplean presupuestos de 1.024, 16.384 y 32.768 tokens.
- La compatibilidad de hardware se limita explícitamente a SM70 (V100); no hay evidencia de funcionamiento en GPUs Ampere, Ada o Hopper.
- Los parámetros totales y activos no están disponibles; la etiqueta de recuento de parámetros del repositorio está marcada como no verificada.
- El recuento de descargas (59) y likes (0) es bajo, lo que implica poca validación por parte de la comunidad.
- El modelo hereda los posibles sesgos del base Hy4.1-flash de Tencent, no cuantificados en la documentación disponible.

## Enlaces
- Hugging Face: https://huggingface.co/philbert440/Hy4.1-Flash-Uncensored
- Modelo base: https://huggingface.co/tencent/Hy4.1-flash
- Base cuantizado: https://huggingface.co/philbert440/Hy4.1-flash-W4A16-AWQ
- Repositorio 1CatRT (guía V100): https://github.com/philbert440/1CatRT/blob/feat/hy4-flash/docs/HY4.1-V100.md
- Artículo del autor: https://philtompkins.com/models/hy4.1-flash-uncensored
