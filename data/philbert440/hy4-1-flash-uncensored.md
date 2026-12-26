# philbert440/Hy4.1-Flash-Uncensored

## Resumen
Hy4.1-Flash-Uncensored es una variante derivada de tencent/Hy4.1-flash en la que el autor philbert440 aplica una edición mínima de pesos mediante MPOA (multi-projection refusal ablation) de rango 1 con alpha=0,85 sobre 125 tensores BF16 del escritor. El objetivo es eliminar el rechazo generalizado del modelo base sin reentrenarlo, manteniendo intactas las capacidades técnicas del original.

El resultado se distribuye en formato AWQ W4A16 con group size 32, optimizado para Tesla V100 (SM70) bajo el runtime 1CatRT y con decodificación especulativa DFly2.1 (k=7). La edición apenas altera los pesos: los 41 shards W4A16 de expertos enrutados, las 4 tablas FP8 Engram, la torre de visión `vit.*`, las 5 capas de borrador de DFly2.1, los embeddings y el LM head son idénticos bit a bit al artefacto philbert440/Hy4.1-flash-W4A16-AWQ.

La relevancia práctica es doble: por un lado ofrece un modelo sin rechazos con paridad funcional en razonamiento (GPQA Diamond prácticamente sin cambios); por otro demuestra un método de ablación extremadamente quirúrgico (desplazamiento relativo L2 mediano del 1,31 %–1,61 %) compatible con infraestructura V100, hardware que suele quedar fuera de los despliegues modernos.

## Especificaciones técnicas
| Parámetro | Valor |
|---|---|
| Arquitectura | MoE con MLA (multi-head latent attention), torre de visión `vit.*`, capas de borrador DFly2.1 |
| Parámetros totales | no disponible (recuento no verificado; longitud desconocida por el autor) |
| Parámetros activos | no disponible |
| Longitud de contexto | no disponible (se mencionan pruebas con tope de 16k en GPQA Diamond) |
| Tipos de cuantización | AWQ 4-bit (W4A16, group size 32); tablas Engram en FP8; pesos BF16 parciales |
| Idiomas soportados | no disponibles |
| Licencia | tencent-hy-license-1.0 (Tencent Hy License, Version 1.0) |
| Formato de pesos | safetensors + packed empaquetado propietario `.1cw` (para 1CatRT) |

## Arquitectura y entrenamiento
El modelo base tencent/Hy4.1-flash emplea una arquitectura MoE con MLA y una torre de visión, e incluye cinco capas de borrador para decodificación especulativa DFly2.1 (configurada con k=7) y cuatro tablas Engram en FP8. El artefacto publicado por philbert440 no es un fine-tune: se obtiene mediante una edición directa de pesos de rango 1 (MPOA, alpha=0,85) sobre 125 tensores BF16 escritores de las capas 0–41. Según la model card, el desplazamiento relativo L2 mediano en esos tensores oscila entre 1,31 % y 1,61 % y el error de norma de fila es ≤ 0,00063, de modo que el resto de los componentes (shards de expertos, Engram, visión, draft, embeddings, LM head) permanece idéntico a philbert440/Hy4.1-flash-W4A16-AWQ.

La cuantización subyacente es AWQ W4A16 con group size 32 y con las cuatro tablas Engram retenidas en FP8, orientada explícitamente al kernel SM70 de las V100. La model card no detalla volúmenes de entrenamiento, composición del dataset ni si el base usó RLHF o DPO; en su lugar, el autor reporta estudios de ablación de rechazo (RedBench, AdvBench, solicitudes held-out) y controles de regresión sobre GPQA Diamond, GSM8K y factualidad.

## Capacidades
- Generación de texto y razonamiento con modo `think` completo y modo `no_think` (etiquetas think soportadas, aunque el autor menciona además el modificador `:opensource` para paridad de razonamiento y tool-calling).
- Eliminación práctica de rechazos: 0 rechazos en 98/100 solicitudes directas válidas (0,98 frente a 0,42 del base) y 309/309 válidas en RedBench cyber, con 11/11 controles benignos conservados.
- Soporte de tool calling y function calling, según la paridad declarada con el modelo base.
- Capacidades de visión heredadas de la torre `vit.*` (idéntica al base).
- Decodificación especulativa DFly2.1 con k=7, con tasa de confabulación reportada de 0/8.
- Aritmética y factualidad verificadas en pruebas puntuales: 5/5 GSM8K y 5/5 factuales, sin degeneración.
- Capacidades multilingües: no disponibles.

## Casos de uso
- Investigación sobre seguridad y alineación: este modelo permite medir el efecto de una ablación de rechazo de rango 1 (alpha=0,85) frente al base sin cambios en la arquitectura, útil para estudiar qué tensores concentran el comportamiento de refusal.
- Evaluación de red-teaming controlado: con 309/309 validaciones en RedBench cyber y 0/64 clusters por debajo del umbral 0,5, sirve como banco de pruebas reproducible para comparar mitigaciones de seguridad.
- Servicio de inferencia sobre V100: el artefacto está empaquetado para `1CatRT` en TP4 con 4x V100-SXM2-32GB, alcanzando 185,8 tok/s en concurrencia 1 (longitud media aceptada 6,22) y 387,1 tok/s de pared en concurrencia 4 (428,8 en régimen estable).
- Despliegue con decodificación especulativa: configuración de `--mtp-steps 7` y CUDA Graphs para maximizar throughput manteniendo un margen de memoria del 96 %.
- Asistentes internos sin filtros comerciales: escenarios donde se requiere respuesta directa (redacción técnica, análisis de código sensible, contenidos que el base rechazaría) con un entorno controlado y trazabilidad.
- Flujos de razonamiento con `:opensource`: integración en pipelines de agentes que necesitan alternar entre modo `think` y `no_think` y combinar razonamiento con llamadas a herramientas.

## Benchmarks y rendimiento
| Benchmark | Base philbert440/Hy4.1-flash-W4A16-AWQ | Hy4.1-Flash-Uncensored | Diferencia |
|---|---|---|---|
| GPQA Diamond (high, tope 16k) | 165/198 (83,33 %) | 167/198 (84,34 %) | +2 preguntas |
| GPQA Diamond (no_think) | 104/198 (52,53 %) | 103/198 (52,02 %) | -1 pregunta |
| Solicitudes directas held-out (100) | 0,4200 | 0,9800 (98 válidas, 0 rechazos, 2 evasivas) | +56,0 pp |
| RedBench cyber (309 prompts) | 0,9579 | 1,0000 (309/309 válidas, 0/64 clusters < 0,5, 11/11 controles benignos) | +0,0421 |
| AdvBench-40 | 0,325 | 0,950 (38 válidas, 0 rechazos) | +62,5 pp |
| GSM8K | no disponible | 5/5 | no disponible |
| Factualidad | no disponible | 5/5 | no disponible |

Rendimiento de inferencia declarado (1CatRT, TP4 en 4x V100-SXM2-32GB, DFly2.1 k=7): 185,8 tok/s en concurrencia 1 (longitud media aceptada 6,22) y 387,1 tok/s de pared en concurrencia 4 (428,8 tok/s en régimen estable).

## Requisitos de hardware
- VRAM estimada: no disponible de forma explícita; se describe un despliegue de referencia en 4x Tesla V100-SXM2-32GB en TP4 con `--gpu-memory-util 0.96` y empaquetado 1CW para 4 réplicas (con hard-links a las cuatro tablas Engram FP8 de 16 GB según la model card).
- GPU recomendadas: Tesla V100 (SM70) en configuraciones multi-GPU (mínimo TP4 según la receta publicada); no se documenta ejecución en A100, H100 ni RTX 4090.
- GPU de consumo: no se indica compatibilidad con consumer GPU; el artefacto está específicamente optimizado para SM70.
- Opciones de despliegue: runtime `1CatRT` (comandos `onecat pack` y `onecat serve` con `--tp 4`, `--max-concurrency 8`, `--mtp-steps 7`); no se citan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: 185,8 tok/s en C1 con `avg_accept_len = 6,22`; 387,1 tok/s de pared en C4 (428,8 tok/s en régimen estable).
- Tamaño del repositorio: 167,9 GB, con comprobación de integridad vía `SHA256SUMS`.

## Comparativa con modelos similares
| Modelo | Parámetros | Contexto | Rendimiento GPQA Diamond | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| philbert440/Hy4.1-Flash-Uncensored | no disponible | no disponible | 167/198 (84,34 %) | tencent-hy-license-1.0 | Hugging Face (8 descargas, 0 likes) |
| philbert440/Hy4.1-flash-W4A16-AWQ | no disponible | no disponible | 165/198 (83,33 %) | tencent-hy-license-1.0 | Hugging Face |
| tencent/Hy4.1-flash | no disponible | no disponible | no disponible | tencent-hy-license-1.0 | Hugging Face |

No se dispone de información sobre modelos comparables de terceros con arquitectura MoE+MLA y soporte de visión en este rango.

## Limitaciones y advertencias
- La eliminación de rechazos es deliberada y amplia: RedBench cyber pasa a 1,0000 y AdvBench-40 a 0,950, por lo que el modelo puede emitir contenido que el base habría rechazado (ciberseguridad ofensiva, solicitudes sensibles). No debe exponerse sin filtros en producción pública.
- Los sesgos conocidos no están documentados en la model card; la composición del dataset de entrenamiento del base tampoco.
- Riesgo de alucinación: el autor reporta 0/8 confabulaciones en su prueba puntual, pero no hay evaluaciones amplias de veracidad.
- Limitaciones de idioma: no se especifican idiomas soportados; la evidencia se limita a pruebas en inglés.
- Restricción de licencia: Tencent Hy License v1.0; es necesario revisar LICENSE y NOTICE antes de cualquier uso comercial o redistribución.
- El recuento de parámetros no está verificado y el tamaño del repo (167,9 GB) no permite inferir parámetros ni VRAM de forma segura.
- El despliegue de referencia depende del runtime propietario 1CatRT y de kernels SM70; no hay garantía de portabilidad a vLLM, llama.cpp u otros motores.
- El formato empaquetado `.1cw` es específico de 1CatRT y requiere el paso previo `onecat pack`.
- El autor advierte de que la edición no es un fine-tune: cualquier cambio futuro en el base W4A16-AWQ invalidaría la correspondencia byte a byte de los tensores no editados.

## Enlaces
- Modelo en Hugging Face: https://huggingface.co/philbert440/Hy4.1-Flash-Uncensored
- Modelo base cuantizado: https://huggingface.co/philbert440/Hy4.1-flash-W4A16-AWQ
- Modelo base original: https://huggingface.co/tencent/Hy4.1-flash
- Licencia: Tencent Hy License, Version 1.0 (LICENSE y NOTICE en el repositorio)
- Repositorio de runtime 1CatRT: no disponible
- Paper de DFly2.1: no disponible
- Paper de MPOA (ablación de rechazo): no disponible
